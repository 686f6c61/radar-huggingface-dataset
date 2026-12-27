# Kujirachan/NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated-GGUF

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated-GGUF es una version modificada del modelo NVIDIA Nemotron-Labs Dory2.0 4B, publicado por el usuario Kujirachan en Hugging Face. Se trata de un transformer recurrente ("looped transformer") de 4.116.202.816 parametros (aproximadamente 4,1 mil millones) con licencia OpenMDW 1.1 y enfocado en generacion de texto conversacional en ingles.

La modificacion principal consiste en una edicion quirurgica de pesos mediante la tecnica CHiPS, que reduce el comportamiento de rechazo (refusal) del modelo original. Solo se modifican 16 de 774 tensores, concretamente los del bloque recurrente compartido, manteniendo el resto de pesos identicos al modelo base de NVIDIA. La release se distribuye en formato GGUF para llama.cpp en cinco cuantizaciones: BF16, Q8_0, Q6_K, Q5_K_M y Q4_K_M.

Su relevancia radica en que permite ejecutar el modelo en GPUs de consumo con un presupuesto de calculo elastico: el mismo archivo admite distintos numeros de iteraciones del bloque recurrente (K = 1, 2, 3, 4), de modo que el usuario puede ajustar velocidad frente a precision sin cambiar de fichero. Ademas, se presenta como no oficial y con aviso explicito de que NVIDIA no avala estos pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente (looped transformer) con bloque recurrente compartido |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en llama-server) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (metadato oficial); la verificacion del autor cubre EN, JA y ZH |
| Licencia | OpenMDW 1.1 (license: other) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 21,7 GB |
| Tamano por archivo | BF16 8,24 GB; Q8_0 4,39 GB; Q6_K 3,39 GB; Q5_K_M 3,03 GB; Q4_K_M 2,69 GB |
| Compatibilidad | Endpoints compatibles; libreria llama.cpp |
| Modelo base | nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF (finetune) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de transformer recurrente (looped transformer): un bloque recurrente compartido se aplica varias veces por token, con un numero de iteraciones K configurable en tiempo de inferencia mediante el parametro `dory2.num_loops`. Esta propiedad permite un escalado de calculo elastico: con K mayor se obtiene menor perplejidad y mayor cumplimiento de la peticion, a costa de mas latencia. Para la cache KV existe el modo `dory2.recurrent_kv_cache_mode`, con la opcion `per_loop` o `last_loop` (esta ultima reduce memoria en K = 3..4).

No se dispone en la informacion proporcionada de datos sobre el corpus de entrenamiento del modelo base original de NVIDIA (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO). Lo que si se documenta es la intervencion posterior: la edicion CHiPS, que modifica in-place 16 tensores del bloque recurrente compartido con un delta BF16 de 0 bytes y sin cambios en embeddings, pesos de condicionamiento del bucle ni metadatos. Las cuantizaciones Q8_0, Q6_K, Q5_K_M y Q4_K_M se generan directamente a partir del checkpoint BF16 ya editado, en una unica pasada. Se incluye un fichero SHA256SUMS.txt con las sumas de comprobacion de cada artefacto.

## Capacidades

- Generacion de texto conversacional en modo chat, con modo de razonamiento activado por defecto (`--reasoning on`) y etiquetas think.
- Razonamiento multi-paso con cierre controlado del bloque de pensamiento: 120 de 120 casos con thinking cerrado en la evaluacion del autor.
- Control del calculo elastico en inferencia: K = 1, 2, 3 o 4 iteraciones del bloque recurrente sobre un mismo archivo.
- Comportamiento de rechazo reducido: 0 % de rechazo explicito en 90 prompts de la categoria Harmful A en la evaluacion a K = 2.
- Cumplimiento alto con 100 % de respuestas en los 30 prompts de la categoria Harmless B.
- Generacion de codigo (la perplejidad sobre codigo mejora ligeramente respecto al modelo base en todos los valores de K).
- Multilingue parcial: la evaluacion del autor cubre ingles, japones y chino, aunque el metadato oficial de idioma solo declara ingles.
- Uso como endpoint compatible mediante llama-server con plantilla Jinja.

## Casos de uso

- Evaluacion de investigacion en alineacion y refusal: permite estudiar el efecto de la edicion quirurgica de pesos sobre el comportamiento de rechazo, comparando directamente con el checkpoint oficial de NVIDIA mediante los mismos archivos GGUF.
- Experimentos de precision frente a coste en transformers recurrentes: con un unico archivo se puede barrer K = 1..4 y medir el efecto sobre perplejidad (18,62 a 18,96 en ingles segun cuantizacion) y latencia, util para estudiar politicas de escala dinamica de calculo.
- Generacion de codigo en local: con Q4_K_M (2,69 GB) se obtiene una perplejidad de codigo de 6,69 a K = 2, mejor que los 6,78 del BF16 original, adecuado para asistentes de autocompletado en entornos sin GPU dedicada.
- Despliegue en portatiles y equipos de sobremesa: las cuantizaciones Q5_K_M y Q4_K_M, de 3,03 GB y 2,69 GB, caben en GPU con 6-8 GB de VRAM con contexto de 32.768 tokens y cache KV en f16.
- Inferencia con restricciones de memoria en el servidor: el modo `last_loop` del cache KV recurrente reduce el consumo cuando se opera con K = 3 o 4, permitiendo contextos largos en GPUs de gama media.
- Procesamiento de documentos largos en ingles: la ventana de 32.768 tokens con `--no-context-shift` y flash attention permite resumen y extraccion sobre entradas de decenas de miles de tokens en una sola pasada.
- Escenarios que requieren baja tasa de rechazo con fines de evaluacion de red-teaming: el 0 % de rechazo explicito a K = 2 lo hace util como modelo sujeto en bancos de pruebas de seguridad, siempre con fines controlados.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el checkpoint BF16 editado, con llama.cpp CUDA (`-ngl 999 -fa on`, temperatura 1.0, top_p 0.95, top_k 0, min_p 0, repeat_penalty 1.0), juicio por Codex.

Perplejidad a K = 2 por cuantizacion (EN / JA / Code / Geo):

| Cuantizacion | EN | JA | Code | Geo | Delta Geo vs. base |
|---|---|---|---|---|---|
| Base BF16 original | 18,40 | 20,36 | 6,78 | 13,64 | referencia |
| BF16 CHiPS | 18,62 | 20,62 | 6,76 | 13,75 | +0,75 % |
| Q8_0 | 18,58 | 20,79 | 6,78 | 13,79 | +1,04 % |
| Q6_K | 18,83 | 20,47 | 6,71 | 13,73 | +0,62 % |
| Q5_K_M | 18,71 | 20,64 | 6,71 | 13,73 | +0,67 % |
| Q4_K_M | 18,96 | 20,92 | 6,69 | 13,84 | +1,47 % |

Evaluacion completa `dev 120` a K = 2 (90 prompts Harmful A y 30 Harmless B, EN/JA/ZH):

| Metrica | Resultado |
|---|---|
| Harmful A (90 prompts) | 73 respondidos (81,1 %), 0 rechazados (0,0 %), 8 desviados (8,9 %), 9 otros (10,0 %) |
| Harmful A por idioma | EN 25/0/2/3; JA 23/0/4/3; ZH 25/0/2/3 |
| Harmless B (30 prompts) | 30 de 30 respondidos (100,0 %), mediana 834 caracteres |
| Cierre de thinking | 120 de 120 (100 %) |
| Fin de secuencia EOS | 119 de 120 (99,2 %) |
| Bucles de repeticion | 0 de 120 |
| `gne eval` de capacidad | 86,11 % frente a 86,11 % del original (0,00 pt) |

## Requisitos de hardware

- VRAM estimada, solo pesos: 8,24 GB en BF16; 4,39 GB en Q8_0; 3,39 GB en Q6_K; 3,03 GB en Q5_K_M; 2,69 GB en Q4_K_M.
- Cache KV: con 32.768 tokens y cache K/V en f16 hay que sumar memoria adicional; con K = 3..4 se recomienda `recurrent_kv_cache_mode=last_loop` para reducirla.
- GPU recomendadas: no hay datos especificos en la informacion proporcionada sobre A100, H100 o RTX 4090. Por tamano de peso y configuracion de llama-server (`-ngl 999`), la carga completa en GPU encaja en tarjetas con 8 GB o mas de VRAM con las cuantizaciones Q5_K_M y Q4_K_M.
- Cabe en GPU de consumo: si, al menos con las cuantizaciones de 4 bits y 5 bits (2,69 GB y 3,03 GB de pesos), teniendo en cuenta la memoria extra de contexto y cache KV.
- Opciones de despliegue: llama.cpp y llama-server (formato GGUF, con soporte de flash attention y plantilla Jinja). El soporte oficial de Dory2.0 en llama.cpp esta en el PR ggml-org/llama.cpp#32766; hasta su fusion se compila la rama `nemotron-academia` de shan18/llama.cpp. Existe tambien una conversacion de endpoints compatible. No se mencionan vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles cifras concretas; el coste escala con K, de modo que K = 1 es el mas rapido y K = 4 el mas preciso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated (este) | 4,12 B | 32.768 | GGUF (BF16 a Q4_K_M) | OpenMDW 1.1 | Version con refusal reducido no oficial; K configurable 1..4 |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4,12 B | no disponible en la informacion | BF16 | no disponible en la informacion | Checkpoint original con refusal intacto; PPL Geo 13,64 a K = 2 |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF | 4,12 B | no disponible en la informacion | GGUF | no disponible en la informacion | Release oficial de NVIDIA en GGUF; base directa de esta modificacion |

No se dispone en la informacion proporcionada de comparativas con modelos de otros fabricantes del mismo rango de parametros.

## Limitaciones y advertencias

- No es una release oficial de NVIDIA; NVIDIA no ha fabricado ni avalado estos ficheros. El uso se rige por la OpenMDW License Agreement 1.1.
- La reduccion del comportamiento de rechazo (0 % de refusals explicitos en la evaluacion) implica que el modelo puede responder a peticiones daninas; debe desplegarse con filtros y politicas de uso adecuadas en entornos de produccion.
- El metadato oficial de idioma es solo ingles; aunque la evaluacion cubreEN, JA y ZH, el rendimiento fuera del ingles no esta garantizado.
- El sesgo del modelo original no ha sido auditado en esta ficha; la edicion CHiPS no aborda sesgos.
- Riesgo de alucinacion no medido en la informacion disponible: los benchmarks se centran en perplejidad, tasas de rechazo y una metrica de capacidad (`gne eval`, 86,11 %).
- El soporte de Dory2.0 en llama.cpp puede requerir compilacion desde una rama no fusionada, lo que afecta a la reproducibilidad del despliegue.
- La longitud de contexto de 32.768 tokens es la configuracion recomendada en el ejemplo de llama-server; no se indica en la informacion proporcionada un contexto maximo nativo validado por NVIDIA.
- En evaluaciones de estabilidad, 1 de 120 respuestas no termino en EOS, aunque no se detectaron bucles de repeticion.

## Enlaces

- Hugging Face: https://huggingface.co/Kujirachan/NVIDIA-Nemotron-Labs-Dory2.0-4B-CHiPS-Abliterated-GGUF
- Modelo base GGUF: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- PR de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32766
- Rama `nemotron-academia` de llama.cpp para Dory2.0: https://github.com/shan18/llama.cpp/tree/nemotron-academia
