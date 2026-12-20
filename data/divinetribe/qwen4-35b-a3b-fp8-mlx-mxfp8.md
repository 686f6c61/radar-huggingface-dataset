# divinetribe/Qwen4-35B-A3B-FP8-MLX-mxfp8

## Resumen

Qwen4-35B-A3B-FP8-MLX-mxfp8 es una conversion a formato MLX (Apple Silicon) del modelo Qwen4-35B-A3B de Qwen, realizada por el usuario divinetribe. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35B parametros totales y 3B parametros activos, multimodal (procesa imagen y texto) y orientado a inferencia local en Macs con chip Apple Silicon. La particularidad de esta build es que parte de los pesos oficiales FP8 de Qwen y los mantiene en cuantizacion microscaling de 8 bits (mxfp8), en lugar de partir de los pesos bf16 como hacen la mayoria de builds comunitarias para Mac.

El modelo esta pensado para ejecucion on-device en equipos con memoria unificada alta (96 GB o mas), y su relevancia radica en ofrecer una alternativa de cuantizacion que preserva mejor la calidad del modelo original FP8 mientras reduce el uso de memoria frente a builds bf16. El autor reporta que esta build quedo primera en una comparativa propia de 16 tareas empresariales frente a otras builds de Qwen4 y modelos competidores en un Mac de 128 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 microscaling (mxfp8, 8-bit) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos, con capacidad multimodal de entrada imagen-texto. Esta build concreta no ha sido entrenada de nuevo: es una conversion de cuantizacion de los pesos oficiales FP8 de Qwen a MLX mxfp8, manteniendo el esquema de 8 bits con microscaling. El autor indica que parte directamente de la release oficial FP8 en lugar de los pesos bf16, lo que segun su evaluacion mantiene el modelo mas cerca de lo publicado por Qwen.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineamiento. Tampoco se documentan innovaciones tecnicas especificas de esta conversion mas alla del propio formato mxfp8 y su soporte en mlx-vlm 0.8.2 o superior.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Generacion de codigo, con resultados del 99,22% en la componente de codigo de la evaluacion del autor.
- Generacion de texto de escritura evaluada por jueces (7,5 sobre 10 en la misma evaluacion).
- Ejecucion local on-device en Apple Silicon mediante MLX y mlx-vlm.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Modo thinking u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac de alta memoria: ejecutar un modelo MoE de 35B con vision directamente en un Mac de 96 GB o mas, sin depender de la nube, usando mlx-vlm para tareas de chat y analisis de imagenes.
- Generacion y revision de codigo en local: el autor reporta un 99,22% en su suite de comprobaciones de codigo, lo que lo hace adecuado para revisiones de codigo y tareas de programacion dentro de un flujo de trabajo local en Apple Silicon.
- Redaccion asistida de textos empresariales: la evaluacion del autor incluye tareas de escritura juzgada (7,5/10), orientadas a respuestas a clientes, correos y documentos.
- Analisis de imagenes con descripcion textual: al ser un modelo image-text-to-text, permite extraer informacion de capturas, documentos escaneados o fotografias y generar resumenes o respuestas en ingles.
- Prototipado de agentes locales: ejecutar un modelo de 35B con 3B activos reduce el coste por token en comparacion con modelos densos del mismo tamano, lo que lo hace util para iterar sobre flujos de agentes en local.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de mxfp8 frente a builds 8-bit con group size 32, 6-bit o 4-bit en hardware Apple Silicon.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse completamente en local, permite procesar datos sensibles sin salida a servicios externos.

## Benchmarks y rendimiento

El autor publica una comparativa propia (16 tareas empresariales, mismo prompt y ajustes, Mac M5 de 128 GB) entre builds de Qwen4 y modelos competidores. No son benchmarks academicos estandar (MMLU, HumanEval, GSM8K), sino una suite propia de codigo y escritura juzgada.

| Rank | Modelo | Final | Codigo | Escritura (0-10) | Tiempo | Memoria pico |
|---|---|---|---|---|---|---|
| 1 | Esta build (Qwen4 FP8 oficial a MLX mxfp8) | 94,30% | 99,22% | 7,5 | 39,0 min | 61,0 GB |
| 2 | Qwen4 8-bit (group size 32) | 91,41% | 97,35% | 7,0 | 36,8 min | 67,1 GB |
| 3 | Qwen4 8-bit con MTP | 91,36% | 97,20% | 7,0 | 34,0 min | 64,6 GB |
| 4 | Qwen4 6-bit | 89,47% | 96,72% | 6,4 | 36,3 min | 48,6 GB |
| 5 | DaisyRose-27B bf16 | 86,66% | 97,16% | 5,2 | 275,1 min | 59,1 GB |
| 6 | Qwen4 uncensored 8-bit | 85,66% | 92,66% | 6,8 | 44,8 min | 67,6 GB |
| 7 | Inkling 2 Mini | 84,78% | 95,94% | 4,9 | 81,8 min | 32,6 GB |
| 8 | Qwen4 4-bit | 80,72% | 88,62% | 6,1 | 63,0 min | 35,6 GB |

Rendimiento reportado: aproximadamente 43,7 tokens/s en decodificacion y unos 2.050 tokens/s en procesamiento de prompt. 15 de las 16 tareas se superaron de forma perfecta.

## Requisitos de hardware

- Memoria unificada: el autor indica que requiere un Mac con 96 GB o mas; la memoria pico medida en su prueba fue de 61,0 GB y senala explicitamente que no cabe en un Mac de 64 GB.
- GPU: exclusivamente Apple Silicon (el formato MLX no es compatible con GPU NVIDIA ni AMD).
- No cabe en GPU consumer de NVIDIA ni en Macs de 64 GB o menos.
- Despliegue: mlx-vlm 0.8.2 o superior (con soporte qwen4_moe), mediante `python -m mlx_vlm.generate`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: aproximadamente 43,7 tokens/s de decodificacion y 2.050 tokens/s de procesamiento de prompt en un Mac M5 de 128 GB.
- Tamano del repositorio: 58,2 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (suite del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (Qwen4-35B-A3B FP8-MLX-mxfp8) | 35B totales / 3B activos | no disponible | 94,30% final, 61,0 GB pico | Apache 2.0 | Hugging Face (divinetribe) |
| Qwen4 8-bit (group size 32) | 35B / 3B | no disponible | 91,41%, 67,1 GB pico | Apache 2.0 (base) | Hugging Face (comunidad) |
| Qwen4 6-bit | 35B / 3B | no disponible | 89,47%, 48,6 GB pico | Apache 2.0 (base) | Hugging Face (comunidad) |
| Qwen4 4-bit | 35B / 3B | no disponible | 80,72%, 35,6 GB pico | Apache 2.0 (base) | Hugging Face (comunidad) |
| Inkling 2 Mini | no disponible | no disponible | 84,78%, 32,6 GB pico | no disponible | no disponible |

Datos de contexto y licencia de los modelos competidores no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos del modelo; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion: no se documenta evaluacion especifica; como modelo generativo de texto, aplica el riesgo habitual.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, lo que permite uso comercial con atribucion; el autor indica que se mantiene la licencia del modelo original.
- Requiere hardware Apple Silicon con al menos 96 GB de memoria unificada; no es desplegable en GPU NVIDIA ni en Macs de 64 GB o menos.
- Depende de mlx-vlm 0.8.2 o superior para el soporte de la arquitectura qwen4_moe.
- El recuento de parametros no esta verificado por Hugging Face; el tamano real de pesos y la VRAM deben estimarse con cautela.
- Los benchmarks presentados son una evaluacion propia del autor con 16 tareas, no benchmarks academicos estandar; deben interpretarse con cautela.
- El modelo base es una release FP8; los resultados pueden diferir de los pesos bf16 originales.
- La longitud de contexto no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Qwen4-35B-A3B-FP8-MLX-mxfp8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
- Suite de tests empresariales: https://github.com/nicedreamzapp/agent12/tree/main/suites/business
- Video de la comparativa: https://youtu.be/1SsXcPZ0HgQ
- Articulo completo de la comparativa: https://nicedreamzwholesale.com/2026/12/10/best-local-llm-128gb-mac-qwen4-vs-inkling-2-mini-vs-daisyrose/
