# metask-ai/MetaDlm-35B-A3B

## Resumen

MetaDlm-35B-A3B es un modelo de lenguaje multimodal de tipo block-diffusion desarrollado por Metask Lab, publicado con licencia Apache-2.0 y construido sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de un modelo MoE de 35.040 millones de parametros totales con 3.000 millones activos, al que se le ha acoplado una arquitectura de doble flujo denominada OVERTONE que permite decodificacion paralela por difusion manteniendo intactos los pesos del modelo base (0 B de mutacion de pesos).

El modelo destaca por combinar tres capacidades poco habituales en un mismo checkpoint: una ventana de contexto nativa de 1.048.576 tokens (1M), comprension de imagen y video con 27 capas de procesamiento visual (hasta 224K), y decodificacion paralela de largo contexto con una aceleracion de 2,04x a 2,37x. Su arquitectura emplea Gated DeltaNet junto con capas de atencion y un drafter paralelo de solo lectura que consume 1,35 GiB adicionales de VRAM en tiempo de ejecucion.

Es relevante porque propone una via alternativa a la decodificacion autorregresiva clasica para modelos fronterizos, con verificacion exacta contra el modelo base y rendimiento declarado de hasta 3.265,6 tokens por segundo en una sola H200 con 32 peticiones concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-diffusion con MoE y Gated DeltaNet; doble flujo OVERTONE (drafter paralelo de solo lectura + verificador del modelo base) |
| Parametros totales | 35,04 B (35B) |
| Parametros activos | 3 B (MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, con custom_code) |

## Arquitectura y entrenamiento

MetaDlm-35B-A3B parte de Qwen/Qwen4-35B-A3B congelado y le superpone la arquitectura OVERTONE, un esquema de doble flujo que separa la generacion de borradores (drafting) de la verificacion. El drafter es una capa paralela de solo lectura, de profundidad completa, que anade 1,35 GiB de memoria GPU en runtime; el verificador mantiene intactos los pesos del modelo base, de modo que la salida final se valida de forma exacta contra el modelo original. El bloque MoE conserva 35B parametros totales con 3B activos por token, y la columna vertebral incorpora capas Gated DeltaNet (atencion lineal recurrente) junto con atencion estandar.

El modelo se distribuye como un unico checkpoint multimodal que cubre texto, imagen y video (hasta 224K), con 27 capas dedicadas a comprension visual. La decodificacion por difusion en bloques permite generar varios tokens en paralelo y verificar el bloque completo; en modo `auto` el sistema conmuta a una estrategia ligera de verificacion de 4 tokens para lotes grandes, lo que explica el pico de throughput declarado. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento avanzado, con resultados declarados muy altos en matematicas (AIME 2026 y MATH-500) y razonamiento cientifico (GPQA Diamond).
- Comprension de imagen y video (pipeline `image-text-to-text`, modalidad video hasta 224K) con 27 capas visuales.
- Razonamiento de largo contexto nativo de 1M tokens, evaluado en AA-LCR con un 77 % de acierto.
- Decodificacion paralela por difusion en bloques con verificacion exacta contra el modelo base.
- Capacidades multilingues limitadas a ingles y chino.
- Integracion con SGLang para despliegue de alto rendimiento (tag `sglang`).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto nativo, el modelo puede ingerir contratos, expedientes o bases de codigo completas en una sola pasada y responder preguntas de razonamiento sobre ellos, evaluado en AA-LCR con 77 % de acierto.
- Revision de video para supervision industrial: las 27 capas visuales y el soporte de video hasta 224K permiten describir y auditar grabaciones de planta, detectando anomalias en secuencias largas sin trocear el material.
- Asistente matematico y cientifico de precision: los resultados declarados (93,75 % en AIME 2026 avg@8, 98,2 % en MATH-500, 84,85 % en GPQA Diamond) lo hacen adecuado para tutoria STEM y resolucion de problemas de nivel avanzado.
- Servicio de inferencia de alto rendimiento: con SGLang y decodificacion paralela, alcanza hasta 3.265,6 tok/s en una H200 con 32 peticiones concurrentes, util para APIs de chat o generacion masiva donde la latencia por token es critica.
- Procesamiento de informes financieros o legales con tablas e imagenes: al combinar entrada de imagen y texto en un mismo pipeline, puede extraer datos de graficos y tablas escaneadas y razonar sobre ellos en un unico flujo.
- Generacion de codigo asistida por contexto de repositorio: el contexto de 1M tokens permite cargar un repositorio mediano completo y generar parches o explicaciones con visibilidad total del proyecto.
- Analisis de contenido audiovisual en chino e ingles: el soporte bilingue permite transcribir, resumir y clasificar material en ambos idiomas sin modelos auxiliares.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Razonamiento matematico | AIME 2026 (avg@8) | Accuracy (%) — modo Auto | 93,75 |
| Razonamiento matematico | MATH-500 | Accuracy (%) — modo Auto | 98,2 |
| Razonamiento cientifico | GPQA Diamond | Accuracy (%) — modo Auto | 84,85 |
| Conocimiento fronterizo | Humanity's Last Exam (solo texto) | Accuracy (%) — modo Auto | 23,4 |
| Razonamiento de largo contexto | AA-LCR (n=100) | Accuracy (%) — modo Auto | 77,0 |

La model card incluye ademas una comparativa declarada frente a otros modelos de difusion, con una puntuacion agregada de "Core Intelligence (9 suites)" de 72,32 para MetaDlm-35B-A3B, frente a 70,24 de Clover-35B-A3B-Preview, 61,04 de Mercury 2.5, 60,37 de DiffusionGemma 26B-A4B y 46,62 de LLaDA2.2-Flash. El pico de throughput declarado es de 3.265,6 tok/s en una H200 con 32 peticiones concurrentes, frente a 1.697,8 tok/s de Clover-35B-A3B-Preview en la misma configuracion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo tiene 35B parametros totales con 3B activos y el drafter anade 1,35 GiB de memoria GPU en runtime. El tamano del repositorio en Hugging Face es de 0,2 GB, lo que sugiere pesos distribuidos o no incluidos en el snapshot.
- GPU recomendadas segun el autor: H200 (throughput medido de hasta 3.265,6 tok/s con 32 peticiones concurrentes).
- Cabe en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: SGLang (soportado explicitamente segun los tags y la model card) y transformers con `custom_code`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: hasta 3.265,6 tok/s en 1xH200 con 32 peticiones concurrentes en modo `auto`; aceleracion de decodificacion paralela de 2,04x a 2,37x en contexto largo.
- El informe tecnico interactivo incluye guias de despliegue en una sola GPU (enlace en la seccion de enlaces).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Core Intelligence (9 suites) | Throughput pico | Modalidades | Licencia |
|---|---|---|---|---|---|---|
| MetaDlm-35B-A3B | 35B / 3B MoE (+1,35 GiB drafter) | 1.048.576 (1M) | 72,32 | 3.265,6 tok/s (1xH200) | Texto + imagen + video (224K) | Apache-2.0 |
| Clover-35B-A3B-Preview | 35B / 3B MoE | 262.144 (cache 256K) | 70,24 | 1.697,8 tok/s (1xH200) | Solo texto | Apache-2.0 |
| DiffusionGemma 26B-A4B | 25,2B / 3,8B MoE (+0,55B ViT) | 262.144 (256K) | 60,37 | 1.000+ tok/s (H100) | Texto + imagen + video | Open Weights |
| LLaDA2.2-Flash | 100B / 6,1B MoE | 131.072 (128K) | 46,62 | no disponible | Texto / codigo / herramientas | Open Weights |

La comparativa procede de la propia model card del autor; no se ha verificado de forma independiente. Frente a Clover-35B-A3B-Preview, MetaDlm-35B-A3B dobla la ventana de contexto, anade imagen y video y mejora el throughput declarado; frente a DiffusionGemma 26B-A4B, ofrece mayor contexto y puntuacion agregada superior con un numero de parametros activos ligeramente menor.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados en el model-index; deben tratarse como orientativos hasta replicacion independiente.
- Idiomas limitados a ingles y chino; no se declara soporte para castellano ni otros idiomas.
- El modelo base Qwen/Qwen4-35B-A3B se mantiene congelado y el drafter es una capa adicional; cualquier limitacion de sesgo o alucinacion del base se hereda.
- La decodificacion por difusion en bloques con verificacion exacta depende de implementaciones especificas (SGLang y `custom_code` en transformers); la portabilidad a otros runtimes no esta documentada.
- El repositorio ocupa solo 0,2 GB, muy por debajo de lo esperable para 35B parametros, lo que sugiere pesos parciales, referencias externas o cuantizacion no detallada; conviene verificar la integridad de los pesos antes de desplegar.
- El modo `auto` conmuta a verificacion ligera de 4 tokens en lotes grandes, lo que puede alterar el comportamiento respecto a la decodificacion paralela fija de 16 tokens.
- No hay informacion publica sobre datos de entrenamiento, composicion del dataset ni fases de alineacion (RLHF/DPO) del modelo base.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero no exime de las obligaciones de la licencia del modelo base si las hubiera.
- El modelo se publico el 16 de diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta; no existe aun validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/metask-ai/MetaDlm-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe tecnico interactivo (3D, bilingue): https://dlm.vspeak.top
- Informe tecnico en PDF: https://huggingface.co/metask-ai/MetaDlm-35B-A3B/resolve/main/TECHNICAL_REPORT.pdf
- Web de Metask Lab: https://www.metask-ai.com/
- Articulo arXiv referenciado en los tags: arXiv:2611.24636
