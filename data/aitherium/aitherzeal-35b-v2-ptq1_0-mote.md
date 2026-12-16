# Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE

## Resumen

AitherZeal-35B-v2-PTQ1_0-MoTE es un modelo multimodal de tipo Mixture-of-Ternary-Experts (MoTE) desarrollado por Aitherium, derivado de Qwen/Qwen4-35B-A3B mediante destilacion secuencial a nivel de secuencia (SFT) y entrenamiento con cuantizacion consciente (QAT) con profesor congelado y KL simetrica. Emplea expertos enrutados a 1,75 bits por peso (tipo GGUF 143, rotacion Walsh-Hadamard por bloques de 512) y exporta los pesos en formato GGUF con un peso en GPU de 8,81 GiB y 21,93 GiB totales, incluyendo 13,11 GiB de embeddings por capa en Q5_0 residentes en RAM del host.

El modelo esta disenado para despliegue local en estaciones de trabajo con GPU de consumo (RTX 5090), ofreciendo vision nativa mediante proyector ViT de 27 capas, decodificacion especulativa MTP (Multi-Token Prediction) con cabezas draft de 1 capa, y una ventana de contexto de hasta 1.016.167 tokens (1M+) con 24/24 aciertos en la suite de evaluacion. Su relevancia actual radica en combinar un tamano efectivo de 35B en un espacio de 8,81 GiB de VRAM con capacidades agenticas, tool calling estricto y contexto extremo, todo bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Ternary-Experts (MoTE), transformer con expertos enrutados a 1,75 bpw |
| Parametros totales | 39.401.452.672 (metadatos del Hub); 35B-A3B nominales |
| Parametros activos | 3B (A3B, segun el modelo base Qwen4-35B-A3B) |
| Longitud de contexto | Hasta 1.016.167 tokens (1M+) |
| Tipos de cuantizacion | PTQ1_0 (tipo GGUF 143, 1,75 bpw en expertos enrutados), Q5_0 (embeddings por capa), Q8_0 y F16 (proyector multimodal) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B y se somete a un proceso de dos etapas: destilacion secuencial a nivel de secuencia mediante SFT y, a continuacion, QAT con profesor congelado y divergencia KL simetrica, incorporando dropout estocastico de router con probabilidad p = 0,08. La cuantizacion ternaria PTQ1_0 aplica rotacion Walsh-Hadamard por bloques de 512 sobre los expertos enrutados, logrando 1,75 bits por peso en dichos expertos mientras mantiene los embeddings por capa en Q5_0 (13,11 GiB en RAM del host) y el cuerpo principal en 8,82 GiB de VRAM.

La innovacion tecnica principal es la combinacion de cuantizacion ternaria agresiva con entrenamiento consciente de cuantizacion, lo que permite reducir el peso en GPU a 8,81 GiB sin colapso de calidad (0,7377 +/- 0,0029 en la suite AitherBench de 345 tareas). Ademas, el modelo soporta decodificacion especulativa mediante cabezas MTP de 1 capa (236,08 MiB para v2 con blk.40, 252,58 MiB para v1), alcanzando 168,17 tok/s en generacion de codigo nueva y 179,33 tok/s en ediciones JSON/codigo con paridad greedy sin perdidas en 18/18 casos hasta 16K de contexto. El proyector multimodal (mmproj) es un ViT de 27 capas con merger espacial 2x2, disponible en Q8_0 (580,7 MiB) y F16 (855,9 MiB).

## Capacidades

- Generacion de texto y razonamiento en ingles con ventana de contexto de hasta 1M+ tokens.
- Vision nativa: procesamiento de imagenes mediante proyector ViT de 27 capas, con OCR de planos de ingenieria y lectura de indicadores (4/4 en pruebas de OCR de pixeles).
- Tool calling / function calling estricto: 5/5 en evaluacion OpenAI tool-calling, con tool_reach = 0,9333 y workflow = 0,9333 en AitherBench.
- Razonamiento agentico multi-paso: routing_model = 0,9333 en la suite de 345 tareas.
- Decodificacion especulativa MTP: cabezas draft de 1 capa con 2,8-4,3 tokens por paso y 0 diferencias greedy en RTX 5090 y DGX Spark.
- Soporte de LoRAs intercambiables en caliente (25-36 MiB).
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text).
- Modo de contexto largo verificado hasta 1.016.167 tokens con 24/24 aciertos.

## Casos de uso

- **Asistente de codigo agentico en local**: el modelo puede gestionar tareas de edicion de codigo multi-paso con tool calling estricto (5/5) y decodificacion especulativa MTP que alcanza 168-179 tok/s, adecuado para integrarse en flujos de trabajo de desarrollo con GPU RTX 5090 sin coste por token.
- **Analisis de documentacion tecnica con imagenes**: gracias al proyector ViT de 27 capas y OCR de planos de ingenieria (4/4), puede extraer informacion de diagramas, planos y capturas para generar documentacion o responder preguntas sobre ellos.
- **Procesamiento de repositorios completos**: con 1M+ tokens de contexto y 24/24 aciertos en la prueba de contexto largo, es adecuado para analizar codebases extensos, resumir cambios en pull requests grandes o mantener conversaciones multi-turno con historial muy largo.
- **Orquestacion de agentes con routing de herramientas**: el modelo actua como orquestador (routing_model = 0,9333) seleccionando y encadenando herramientas en flujos de automatizacion, con soporte de LoRAs intercambiables en caliente para adaptar comportamiento sin recargar el modelo.
- **Atencion al cliente tecnica multirronda**: la ventana de 1M tokens permite mantener contexto de conversaciones largas con historial de incidencias, y el tool calling habilita consultas a sistemas internos (CRM, ticketing) en una sola pasada.
- **Generacion de codigo en pipelines de CI/CD**: con 168,17 tok/s en codigo nuevo y 179,33 tok/s en ediciones JSON/codigo, puede integrarse en revisiones automatizadas, generacion de tests o correccion de errores de compilacion en entornos de integracion continua.
- **Despliegue en portatiles de 12 GB**: la variante 128E (5,49 GiB en GPU, 66,7% en AitherBench, 55-73 tok/s) permite ejecutar el modelo en portatiles con RTX 5070 Laptop para tareas de asistencia local sin conexion.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| AitherBench (345 tareas, 23 dimensiones) | 0,7377 +/- 0,0029 (345/345 juzgadas) | RTX 5090, batch=1, coste 0,00 USD |
| tool_reach | 0,9333 | AitherBench |
| workflow | 0,9333 | AitherBench |
| routing_model | 0,9333 | AitherBench |
| Prueba de contexto largo | 24/24 (100,0%) | 36K a 1.016.167 tokens |
| Throughput batch=1 | 86,9-90,1 tok/s | RTX 5090, contexto largo |
| TTFT en cache | 116-218 ms | RTX 5090, KV en tq2 (4,805 GiB) |
| MTP v1 (codigo nuevo) | 168,17 tok/s | RTX 5090 |
| MTP v1 (ediciones JSON/codigo) | 179,33 tok/s | RTX 5090 |
| MTP v1 paridad greedy | 18/18 sin perdidas | Hasta 16K de contexto |
| MTP v2 (blk.40) | 2,8-4,3 tok/step, 0 diferencias greedy | RTX 5090 y DGX Spark |
| Vision encode (caliente) | 118,14-126,82 ms | RTX 5090 |
| Vision decode | 57,11-57,66 tok/s (132,93 tok/s E2E) | RTX 5090 |
| OCR de planos e indicadores | 4/4 (100%) | RTX 5090 |
| Variante 128E en AitherBench | 66,7% (228/345) | Portatil 12 GB |
| Variante 128E throughput | 55-73 tok/s | RTX 5070 Laptop |

## Requisitos de hardware

- VRAM para inferencia: 8,81 GiB en GPU para los pesos del cuerpo principal; 21,93 GiB totales incluyendo 13,11 GiB de embeddings Q5_0 en RAM del host.
- VRAM adicional para vision: 580,7 MiB (mmproj Q8_0) o 855,9 MiB (mmproj F16).
- VRAM para KV cache en contexto largo: 4,805 GiB en tq2 para alcanzar 1M+ tokens.
- GPU recomendadas: RTX 5090 (referencia de rendimiento), DGX Spark (verificado con MTP v2), RTX 5070 Laptop para la variante 128E (5,49 GiB en GPU).
- Cabe en GPU de consumo: si, en RTX 5090 (24 GB) y en portatiles de 12 GB con la variante 128E.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), endpoints compatibles con la API de OpenAI (tag endpoints_compatible), y despliegue con MTP para decodificacion especulativa.
- Latencia y throughput estimados: 86,9-90,1 tok/s en batch=1 con contexto largo, 116-218 ms de TTFT en cache, 168-179 tok/s con MTP v1, y 132,93 tok/s E2E con vision en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherZeal-35B-v2-PTQ1_0-MoTE (este) | 35B-A3B (39.401.452.672) | 1M+ | 0,7377 en AitherBench 345 tareas; 24/24 en 1M ctx | Apache-2.0 | Hugging Face, GGUF |
| AitherZeal-35B-v2.1-PTQ1_0-MoTE | 35B-A3B | 1M+ | 0,8894 en AitherBench 65 items; 128-145 tok/s en RTX 5090 | Apache-2.0 | Hugging Face, GGUF |
| AitherZeal-35B-Engineer-v1-Mixed | 35B-A3B | no disponible | 75,42% en AitherBench 345 tareas; 56,58 tok/s en DGX Spark | Apache-2.0 | Hugging Face, GGUF |
| AitherZeal-35B-v2-128E-PTQ1_0-MoTE | 35B-A3B (poda 128E) | no disponible | 66,7% (228/345) en AitherBench; 55-73 tok/s en RTX 5070 Laptop | Apache-2.0 | Hugging Face, GGUF |

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte para ingles (en); no hay datos de rendimiento en castellano ni en otros idiomas.
- Cuantizacion ternaria agresiva (1,75 bpw en expertos enrutados): aunque el QAT mitiga la perdida, la precision efectiva es inferior a modelos en FP16/BF16, con un 0,7377 en AitherBench 345 tareas frente al 0,8894 de la variante v2.1 en la suite de 65 items.
- Dependencia de embeddings Q5_0 en RAM del host (13,11 GiB): el despliegue requiere al menos 22 GiB de memoria total entre GPU y host, lo que limita su uso en sistemas con poca RAM.
- Riesgo de alucinacion: no se han publicado datos especificos de tasas de alucinacion; como modelo de 35B con cuantizacion ternaria, cabe esperar mayor propension a errores factuales que modelos de mayor precision.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B impone sus propios terminos que deben verificarse antes de produccion.
- La evaluacion principal (AitherBench) es una suite propia de Aitherium de 345 tareas deterministas, no benchmarks estandar de la comunidad (MMLU, HumanEval, GSM8K); no hay resultados publicados en dichos benchmarks estandar.
- El rendimiento reportado (86,9-90,1 tok/s, 168-179 tok/s con MTP) se ha medido en RTX 5090 con batch=1; en hardware inferior el throughput puede degradarse significativamente.
- El tag "qwen4" y la existencia de Qwen/Qwen4-35B-A3B como modelo base no se corresponden con una familia publicada conocida; se recomienda verificar la procedencia del modelo base antes de su uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante v2.1: https://huggingface.co/Aitherium/AitherZeal-35B-v2.1-PTQ1_0-MoTE
- Variante Engineer: https://huggingface.co/Aitherium/AitherZeal-35B-Engineer-v1-Mixed
- Variante 128E (archivo GGUF): https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE/blob/main/AitherZeal-35B-v2-128E-PTQ1_0-MoTE.gguf
- Variante LB2 (WebGPU): https://huggingface.co/Aitherium/AitherZeal-35B-v2-LB2-v2
- Modelo frontier AitherApex-552B: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Full384
- Repositorio aitherkvcache: https://github.com/Aitherium/aitherkvcache
- Release 128E: https://github.com/Aitherium/aitherkvcache/releases/tag/aitherzeal-35b-v2-128e-ptq1-mote
- Paper referenciado (arxiv:2504.11651): https://arxiv.org/abs/2504.11651
