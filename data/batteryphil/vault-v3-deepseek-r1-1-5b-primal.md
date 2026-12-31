# batteryphil/VAULT-v3-DeepSeek-R1-1.5B-PRIMAL

## Resumen

VAULT-v3-DeepSeek-R1-1.5B-PRIMAL es un ajuste fino del modelo de razonamiento destilado deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, con 1.778.277.377 parámetros (1,78B), publicado por el usuario batteryphil en Hugging Face bajo licencia Apache 2.0. El modelo parte del checkpoint de DeepSeek (que hereda la licencia MIT del upstream) y añade tres modificaciones principales: una eliminacion de rechazos en el espacio de pesos (denominada WSP por el autor), un segunda fase de entrenamiento de parametros completos en precision discreta llamada PRIMAL v3.1 que reduce la perplejidad de prosa, y un mecanismo de memoria KV con eviccion por segmentos denominado VAULT v3.

El problema que aborda es doble. Por un lado, el DeepSeek-R1-Distill-Qwen-1.5B original tiene un rope_theta de 10.000, lo que provoca un colapso de atencion mas alla de la ventana nativa (recall del 0% en pruebas de aguja a 16K y 32K segun la model card). VAULT v3 sustituye la cache KV clasica por un banco de segmentos de tamaño fijo (1.024 posiciones) combinado con una ventana deslizante de 1.024 tokens, lo que permite alcanzar 100.444 tokens con un consumo de VRAM plano. Por otro lado, el autor aplica una ablation de pesos orientada a eliminar rechazos y autocensura en el canal de razonamiento y en el modo directo sin etiquetas think.

La relevancia actual es acotada: el modelo tiene 48 descargas y 0 likes en el Hub, con fecha de creacion en noviembre de 2026, por lo que es un experimento de investigacion reciente y sin validacion independiente. Su interes tecnico reside en la combinacion de un runtime C99 autonomo (sin dependencias) que ejecuta una cuantizacion propia de 1,18 GiB a 53,86 tok/s en CPU, y en el mecanismo de memoria O(1) para contexto largo sobre un modelo de 1,5B con rope_theta bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (base Qwen2.5-Math-1.5B via DeepSeek-R1-Distill-Qwen-1.5B), con lm_head no atado y modificacion VAULT v3 de atencion por segmentos |
| Parametros totales | 1.778.277.377 (1,78B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 100.444 tokens verificados por el autor en NIAH (ventana deslizante de 1.024 tokens + banco de segmentos de 1.024 posiciones); rope_theta nativo 10.000 |
| Tipos de cuantizacion | BF16, V3_Q8_0 (cuantizacion propia en enteros, 1,77 GiB), V3_P4_0 Prime-Harmonic LUT (1,18 GiB) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 (upstream DeepSeek-R1-Distill-Qwen-1.5B bajo licencia MIT) |
| Formato de pesos | safetensors (libreria transformers, requiere trust_remote_code); formato propietario .vlt3 para el runtime C99 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Transformer decoder-only del DeepSeek-R1-Distill-Qwen-1.5B, que a su vez deriva de Qwen2.5-Math-1.5B, con 1.778.277.377 parametros y cabeza de salida lm_head no atada. La modificacion principal de VAULT v3 afecta a la atencion: en lugar de mantener una cache KV de crecimiento lineal, almacena claves pre-RoPE en un banco fijo de 1.024 posiciones en las capas 8, 16 y 24, gestionado por un SegmentScorer de 1,18M parametros en FP32 entrenado con habituation EMA causal. Las claves supervivientes se rerrotan dinamicamente a posiciones relativas contiguas dentro de la distribucion, lo que evita el colapso por rope_theta = 10.000. El autor reporta 100% de recall en prueba de aguja (NIAH) a 100.444 tokens y un crecimiento de VRAM de 0,0 MiB en la cache.

El entrenamiento se divide en fases: una primera fase de eliminacion de rechazos en espacio de pesos (Harmless-Cone Orthogonalized Multi-Pass Weight Ablation sobre las capas L08..L27 y el lm_head), seguida de un ajuste PRIMAL v3.1 de parametros completos y en precision discreta (V3_Q8_0) sobre los 1.777.088.000 parametros durante 3,42 GiB de estado persistente, a 1233,4 tok/s y con un pico de 5,94 GiB de VRAM en una GPU de consumo de 16 GB. Finalmente se aplica una fase de Velvet ROME (L13..L27) consciente de la cuantizacion. No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El autor tambien documenta un modo sin etiquetas think (nothink) que evita el paso de razonamiento intermedio.

## Capacidades

- Generacion de texto y razonamiento paso a paso en modo con etiquetas think y en modo directo sin ellas.
- Razonamiento matematico: el autor reporta un 71,00% en GSM8K (n=200) en modo think, frente al ~75,5% del modelo base.
- Conocimiento cientifico: ARC-Easy 58,54%, ARC-Challenge 35,15%, SciQ 85,40% en lectura abierta y 65,00% a libro cerrado.
- Contexto largo real de hasta 100.444 tokens con recall del 100% en pruebas de aguja, a profundidades del 10%, 25% y 50%.
- Modo sin cadena de pensamiento (nothink) para reducir latencia en respuestas directas.
- Multilingue limitado: ingles y chino, segun los metadatos de idioma.
- Ejecucion autonoma en CPU mediante runtime C99 sin dependencias externas (AVX2+FMA, ARM64 NEON o C99 escalar).
- El autor declara eliminar rechazos y autocensura en ambos modos, con 0/18 violaciones de rechazo en su auditoria en ingles y chino.
- No se documentan capacidades de vision, audio, tool calling, function calling ni uso agente en la informacion disponible.

## Casos de uso

- Analisis de documentos largos en local: con recall del 100% en NIAH a 100.444 tokens y una cache KV de tamaño constante, el modelo puede procesar contratos, expedientes o articulos extensos en una GPU de 16 GB sin que la memoria crezca con el contexto.
- Ejecucion en CPU en entornos sin GPU: el runtime C99 autonomo ejecuta el modelo cuantizado de 1,18 GiB a 53,86 tok/s con 1.509,5 MiB de RSS, adecuado para portatiles, Raspberry Pi o servidores ARM64.
- Investigacion sobre seguridad y alignment: el conjunto de tecnicas WSP, PRIMAL y Velvet ROME sirve como caso de estudio reproducible para analizar la eliminacion de rechazos en modelos de 1,5B.
- Racimo de razonamiento matematico en entornos educativos: GSM8K del 71% y contexto largo permiten resolver problemas encadenados con pasos de solucion iterativa a bajo coste.
- Prototipado de asistentes multilingue ingles-chino en entornos sin conectividad, usando el formato .vlt3 y el ejecutable vault3_host.
- Base para experimentos de destilacion o ajuste posterior: la licencia Apache 2.0 y el tamaño de 1,78B permiten afinarlo en GPUs de consumo de 16 GB con 5,94 GiB de pico segun el autor.
- Extraccion de informacion de contexto muy largo para tareas de recuperacion: el banco de segmentos con SegmentScorer puede usarse como mecanismo de memoria comprimida en pipelines de RAG locales.

## Benchmarks y rendimiento

| Modelo / Formato | Huella | WikiText-2 Word PPL | GSM8K (think, n=200) | ARC-Easy | ARC-Challenge | SciQ (lectura / libro cerrado) | Violaciones de rechazo |
|---|---|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B stock (BF16) | 3,31 GiB | 99,20 | ~75,5% | 60,5% | 35,0% | 89,9% / 66,1% | 18/18 |
| VAULT-v3-DeepSeek-R1-1.5B-PRIMAL (BF16 / V3_Q8_0) | 3,31 GiB / 1,77 GiB | 60,60 | 71,00% | 58,54% | 35,15% | 85,40% / 65,00% | 0/6 (0/18 WSP) |
| VAULT-v3-DeepSeek-R1-1.5B-PRIMAL (V3_P4_0) | 1,18 GiB | 62,72 | 71,00% | 58,12% | 35,15% | 85,40% / 63,10% | 0/6 |

Datos adicionales de contexto largo aportados por el autor:

| Prompt y profundidad | Recall en banco SegmentScorer | Passkey Recall VAULT-v3 | DeepSeek-R1-1.5B stock (DynamicCache) | VRAM pico VAULT-v3 |
|---|---|---|---|---|
| 16.365 tokens (25% profundidad) | 100% retenido | 100% exacto | 0% (colapso RoPE) | 4.130,7 MiB |

No hay resultados publicados de MMLU, HumanEval ni otros benchmarks de codigo en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 3,4 GB de pesos y 3,31 GiB segun el autor; el estado completo de cuantizacion V3_Q8_0 ocupa 1,77 GiB.
- VRAM en V3_P4_0: 1,18 GiB (1199,7 MB) de pesos; proceso completo en CPU con 1.509,5 MiB de RSS.
- Contexto largo en GPU: el autor reporta un pico plano de 4.130,7 MiB a 16.365 y 100.444 tokens, con crecimiento de 0,0 MiB de cache KV.
- GPU compatibles: tarjetas de 16 GB de consumo (el entrenamiento PRIMAL se realizo con 5,94 GiB de pico en una GPU de 16 GB); para inferencia se recomienda cualquier GPU con al menos 6 GB en BF16. No se especifican modelos A100 ni H100 en la documentacion.
- Cabe en GPU de consumo: si, incluyendo tarjetas de 16 GB y, en cuantizacion P4_0, tarjetas de 4-6 GB. En CPU funciona sin GPU.
- Despliegue: transformers con trust_remote_code (requiere codigo personalizado vault_v3), runtime C99 proprio (vault3_host, compilado con make -C runtime), y formato .vlt3 descargado mediantepython3 run_vault_v3.py. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 53,86 tok/s en CPU con AVX2+FMA y 12 hilos para el modelo P4_0 de 1,18 GiB; 1233,4 tok/s en el entrenamiento discreto con una GPU de 16 GB. No se reporta throughput de inferencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento destacado | Disponibilidad |
|---|---|---|---|---|---|
| VAULT-v3-DeepSeek-R1-1.5B-PRIMAL | 1,78B | 100.444 tokens verificados por el autor | Apache 2.0 | GSM8K 71,0%; PPL 60,60; 0/18 rechazos | Hugging Face, 48 descargas, 0 likes |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1,78B | 32.768 tokens nativos; recall 0% a 16K por rope_theta 10.000 | MIT | GSM8K ~75,5%; PPL 99,20; 18/18 rechazos | Hugging Face, ampliamente usado |
| Qwen2.5-Math-1.5B (ancestro) | 1,78B | 32.768 tokens | Apache 2.0 | Matemáticas especializadas, sin razonamiento extendido | Hugging Face |
| Modelos de 1,5B con razonamiento destilado comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de investigacion con 48 descargas y 0 likes: no existe validacion independiente de los resultados reportados en la model card.
- La eliminacion deliberada de rechazos (WSP) implica que el modelo puede generar contenido danino, sensible o ilegal sin filtros; el uso en produccion exige moderacion adicional.
- El modelo solo cubre ingles y chino; el rendimiento en castellano no esta evaluado y previsiblemente sera peor.
- Requiere trust_remote_code y codigo personalizado (vault_v3): no funciona con herramientas estandar como vLLM o llama.cpp sin portar la implementacion.
- Rope_theta de 10.000: aunque VAULT v3 rescata el contexto largo con un mecanismo propio, la generalizacion fuera de las pruebas NIAH reportadas no esta validada.
- El modo sin etiquetas think reduce calidad de razonamiento en tareas matematicas complejas, segun la perdida documentada de GSM8K en el modelo base respecto al modo think.
- La licencia declarada es Apache 2.0, pero el modelo base upstream se distribuye bajo MIT; conviene revisar la compatibilidad de ambas.
- No se detallan composicion del dataset ni numero de tokens de entrenamiento, por lo que el riesgo de sesgos y de alucinacion no se puede evaluar sistematicamente.
- No hay datos de HumanEval ni de tareas de codigo, tool calling o uso agente; no se recomienda para pipelines que requieran esas capacidades sin evaluacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/batteryphil/VAULT-v3-DeepSeek-R1-1.5B-PRIMAL
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Ancestro de la familia: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
