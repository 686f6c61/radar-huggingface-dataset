# hmm-kanmimimu/Qwen4-35B-A3B-speculator.dflash2-GGUF

## Resumen

Qwen4-35B-A3B-speculator.dflash2-GGUF es una version cuantizada en GGUF del modelo borrador (draft model) DFlash2 creado por Red Hat AI para el modelo verificador Qwen/Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos. Lo publica el usuario hmm-kanmimimu y su proposito no es generar respuestas finales, sino acelerar la inferencia del modelo grande mediante decodificacion especulativa: propone bloques de hasta 8 tokens que el verificador acepta o rechaza en una sola pasada.

El borrador tiene 442,3 millones de parametros en BF16 (5 capas decoder de Qwen3 con convoluciones locales, 16 cabezas de consulta y 2 de clave/valor) y se entrena con la libreria Speculators del proyecto vLLM sobre un subconjunto de OpenPerfectBlend. Su relevancia actual radica en que la decodificacion especulativa es una de las tecnicas mas efectivas para reducir la latencia de generacion en modelos MoE grandes sin degradar la calidad de salida, y este repositorio ofrece los pesos ya convertidos a GGUF junto con metricas detalladas de aceptacion por posicion, por categoria y en contextos de hasta 1.048.576 tokens.

La ficha describe el borrador y su integracion con vLLM; las capacidades finales de generacion corresponden al modelo verificador Qwen4-35B-A3B, no a este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer de 5 capas Qwen3 con convoluciones locales (modelo borrador DFlash2) |
| Parametros totales | 442.345.984 (442,3 M en BF16) |
| Parametros activos | No aplica (no es MoE; el verificador si lo es: 35B totales / 3B activos) |
| Longitud de contexto | Hasta 1.048.576 tokens en el verificador; bloques borrador de 8 posiciones (1 ancla + 7 predicciones) |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles en la informacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 3,0 GB); el checkpoint base es safetensors BF16 |

Especificaciones adicionales del borrador: atencion con 16 cabezas de consulta, 2 cabezas KV y dimension de cabeza 256; hidden size 2.048; FFN 6.144; IDs de captura del verificador [0, 3, 28, 35, 39]; selector de candidatos de rango 256 con top 16; vocabulario de 248.320 entradas con token de mascara en el ID 248044; `sample_from_anchor=false`.

## Arquitectura y entrenamiento

El borrador es un transformer ligero de 5 capas Qwen3 con convoluciones locales que consume los estados ocultos capturados en cinco puntos del verificador (IDs 0, 3, 28, 35 y 39) y predice un bloque de 8 posiciones: una posicion ancla seguida de siete predicciones. El metodo DFlash2 integra un selector de candidatos de rango 256 que restringe la decodificacion al top 16, lo que reduce el coste de muestrear sobre un vocabulario de 248.320 entradas. El entrenamiento se realizo con la libreria Speculators de vLLM sobre un subconjunto del dataset OpenPerfectBlend; no se detalla el numero de tokens ni si hubo fases de RLHF o DPO, que no aplican a un modelo borrador de este tipo.

En inferencia, el checkpoint base no especifica la fuente de caracteristicas de entrenamiento, por lo que el autor recomienda usar `hc_mix` como `aux_hidden_state` en vLLM. La integracion se configura con `--speculative-config` indicando `method: dflash`, 7 tokens especulativos, muestreo probabilistico y un escalado de temperatura del borrador de 0,6. El modelo verificador asociado, Qwen4-35B-A3B, es un MoE de 35B totales y 3B activos con ventana de contexto de hasta 1.048.576 tokens.

## Capacidades

- Generacion de bloques especulativos de hasta 7 tokens por paso para acelerar la decodificacion de Qwen4-35B-A3B.
- Prediccion con muestreo probabilistico y temperatura escalada (0,6) configurable en vLLM.
- Soporte de verificacion adaptativa desactivable en el servidor (las metricas publicadas usan verificacion adaptativa desactivada).
- Funcionamiento en contextos muy largos: probado en MRCR de 8 agujas hasta 1.048.209 tokens.
- Integracion nativa con vLLM mediante Speculators y soporte de tensor parallelism (ejemplo con `--tensor-parallel-size 4`).
- No genera respuestas finales por si mismo: no es un modelo conversacional, pese al tag `conversational` del Hub.
- Capacidades multilingues: no disponible de forma especifica para el borrador (los benchmarks SPEED-Bench incluyen una categoria Multilingual con 37,90 % de aceptacion).

## Casos de uso

- Servicio de inferencia de alto rendimiento con vLLM: desplegar Qwen4-35B-A3B con `--speculative-config` apuntando a este borrador para elevar la longitud de aceptacion media a 4,7 tokens en tareas de contexto largo (MRCR) y 5,38 en GSM8K, reduciendo el coste por token generado en GPUs A100/H100.
- Generacion de codigo en produccion: con aceptacion del 51,18 % en HumanEval y 43,71 % en MBPP, el borrador acelera pipelines de autocompletado y revision de codigo donde el verificador es el cuello de botella.
- Razonamiento matematico asistido: aceptacion del 51,67 % en MATH-500 y longitud de aceptacion de 4,62 en problemas de varios pasos, util para tutores o herramientas de resolucion simbolica.
- Sistemas RAG con documentos extensos: la categoria RAG de SPEED-Bench obtiene 42,01 % de aceptacion y el borrador mantiene ~50 % de aceptacion incluso a partir de 1 millon de tokens, adecuado para analisis de contratos o expedientes largos.
- Resumen y extraccion de informacion: categoria Summarization con 39,96 % de aceptacion y longitud 3,80, aplicable a pipelines de procesamiento de informes.
- Chat de atencion al cliente multi-turno: aunque roleplay obtiene la aceptacion mas baja (18,27 %), la categoria QA (31,04 %) y RAG (42,01 %) cubren bien consultas de soporte con documentos adjuntos.
- Despliegue en hardware con memoria limitada: el borrador en GGUF ocupa 3,0 GB y puede servirse junto al verificador cuantizado para maximizar el throughput por GPU.

## Benchmarks y rendimiento

Metricas de aceptacion del borrador (no son benchmarks de calidad del verificador).

| Benchmark | Peticiones | Longitud de aceptacion | Aceptacion del borrador | Pos 1 | Pos 4 | Pos 7 |
|---|---:|---:|---:|---:|---:|---:|
| GSM8K | 1.319 | 5,3831 | 62,62 % | 88,10 % | 60,67 % | 42,08 % |
| HumanEval | 164 | 4,5826 | 51,18 % | 82,69 % | 47,04 % | 29,87 % |
| MATH-500 | 500 | 4,6169 | 51,67 % | 83,75 % | 48,11 % | 28,42 % |
| MBPP | 500 | 4,0599 | 43,71 % | 79,32 % | 38,77 % | 20,59 % |
| MT-Bench | 160 | 2,9809 | 28,30 % | 68,67 % | 20,77 % | 7,80 % |

SPEED-Bench cualitativo (880 conversaciones, 80 por categoria):

| Categoria | Peticiones | Longitud de aceptacion | Aceptacion del borrador |
|---|---:|---:|---:|
| Coding | 89 | 3,5046 | 35,78 % |
| RAG | 105 | 3,9404 | 42,01 % |
| Math | 98 | 3,5073 | 35,82 % |
| Multilingual | 80 | 3,6527 | 37,90 % |
| Summarization | 80 | 3,7974 | 39,96 % |
| QA | 80 | 3,1728 | 31,04 % |
| Reasoning | 190 | 3,1526 | 30,75 % |
| STEM | 86 | 3,1172 | 30,25 % |
| Humanities | 88 | 2,9652 | 28,07 % |
| Writing | 84 | 2,6480 | 23,54 % |
| Roleplay | 158 | 2,2786 | 18,27 % |
| Pooled | 1.138 | 3,0894 | 29,85 % |

MRCR de 8 agujas (788 peticiones, contexto hasta 1.048.576 tokens): aceptacion global del 53,41 % con longitud de aceptacion de 4,7386; el tramo de 0-8.192 tokens llega al 55,18 % y el de 1.000.000-1.048.576 tokens mantiene el 50,54 %.

## Requisitos de hardware

- VRAM para el borrador: inferior a 1 GB en cuantizaciones GGUF de 4 bits y aproximadamente 0,9 GB en BF16 (442,3 M de parametros); el repositorio completo ocupa 3,0 GB con las distintas variantes.
- VRAM para el verificador Qwen4-35B-A3B: el ejemplo oficial usa `--tensor-parallel-size 4` y `--max-model-len 40960`, lo que implica nodos multi-GPU; en BF16 requiere alrededor de 70 GB solo de pesos, por lo que encaja en 4x A100/H100 de 80 GB o configuraciones equivalentes.
- GPU recomendadas: A100 80 GB u H100 para el servicio con verificador; el borrador es lo bastante pequeno para residir en cualquier GPU consumer que acompane al verificador.
- Consumo en GPU consumer: el borrador cabe en cualquier RTX con mas de 2 GB libres, pero el modelo verificado (35B) no cabe en una RTX 4090 en precision completa; requeriria cuantizacion agresiva y offload.
- Despliegue: vLLM con soporte DFlash2 y `tiktoken` instalado para el tokenizador nativo de Qwen4; los ficheros GGUF permiten tambien despliegues basados en llama.cpp/Ollama para el borrador, aunque el metodo DFlash2 solo esta documentado en vLLM.
- Configuracion de servidor de referencia: `--max-num-seqs 128`, `--max-num-batched-tokens 16384`, `--no-enable-prefix-caching`.
- Latencia y throughput: no disponibles de forma absoluta; las metricas de aceptacion permiten estimar una reduccion de pasos del orden de 3 a 5 veces segun la carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-speculator.dflash2-GGUF (este) | 442,3 M (borrador) | 1.048.576 en verificador | DFlash2, bloques de 8 | Apache 2.0 | Hugging Face, 1.283 descargas |
| RedHatAI/Qwen4-35B-A3B-speculator.dflash2 | 442,3 M (BF16) | Igual | DFlash2 | Apache 2.0 | Hugging Face (modelo base) |
| Borradores clasicos EAGLE/Medusa para Qwen | no disponible | no disponible | EAGLE/Medusa | variable | no disponible |
| Verificador Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 1.048.576 | MoE | no disponible en la informacion | Hugging Face |

No se dispone de datos comparativos de aceptacion frente a EAGLE o Medusa para este verificador, por lo que la comparativa cuantitativa queda limitada a las metricas propias de DFlash2.

## Limitaciones y advertencias

- No es un modelo de generacion: solo produce tokens especulativos; no debe usarse como chatbot ni como modelo de codigo por si solo.
- El checkpoint no declara la fuente de caracteristicas de entrenamiento; el autor usa `hc_mix` en inferencia, lo que puede degradar la aceptacion si el verificador se configura con otra salida auxiliar.
- La aceptacion cae de forma marcada en estilos libres: Roleplay (18,27 %) y MT-Bench (28,30 %), por lo que la ganancia de velocidad es menor en conversacion abierta.
- Las metricas se obtuvieron con verificacion adaptativa desactivada y con 7 tokens especulativos; otros valores pueden cambiar la aceptacion.
- Las variantes GGUF concretas y el impacto de la cuantizacion sobre la aceptacion no estan documentados.
- Licencia Apache 2.0, compatible con uso comercial, pero las condiciones de la licencia del verificador Qwen4-35B-A3B no figuran en la informacion disponible.
- Riesgo de alucinacion heredado del verificador, no eliminado por la decodificacion especulativa.
- Idiomas soportados no declarados; el rendimiento multilingue solo se infiere de la categoria Multilingual de SPEED-Bench (37,90 %).
- Requiere la libreria `tiktoken` y una version de vLLM con soporte DFlash2; versiones sin ese soporte no podran cargar el borrador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hmm-kanmimimu/Qwen4-35B-A3B-speculator.dflash2-GGUF
- Modelo base: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-speculator.dflash2
- Verificador: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Libreria Speculators: https://github.com/vllm-project/speculators
- Dataset MRCR (8 agujas): https://huggingface.co/datasets/openai/mrcr/tree/f4c69fae7cf81f7ca26b9fee34b392a50f6b8a1d/8needle
