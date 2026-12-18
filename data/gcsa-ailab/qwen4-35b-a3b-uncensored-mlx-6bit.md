# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-6bit es una cuantizacion a 6 bits en formato MLX de un ajuste "uncensored" del modelo Qwen4-35B-A3B, publicado por GCSA-AiLab. El modelo original es un modelo de lenguaje y vision de tipo mixture of experts (MoE) disenado para documentos largos, programacion y tareas de varios pasos, con una ventana de contexto nativa de 1.048.576 tokens. Este repositorio deriva de GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive y esta pensado para ejecutarse en hardware Apple Silicon mediante la libreria MLX.

El modelo combina atencion lineal y atencion dispersa para reducir la memoria de cache en secuencias largas, e incorpora un componente de prediccion multi-token (MTP) que requiere soporte especifico en el runtime. El ajuste "uncensored" modifica el comportamiento de rechazo del modelo original, lo que puede debilitar sus salvaguardas de seguridad. La licencia declarada es Apache-2.0 y los idiomas soportados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) de 40 capas, con atencion lineal y dispersa alternadas; componentes adicionales de embeddings n-gram y prediccion multi-token (MTP) |
| Parametros totales | 35B en el backbone de lenguaje, mas 20B en embeddings n-gram y 2B en MTP (segun el modelo original) |
| Parametros activos | 3B por token (A3B) |
| Longitud de contexto | 1.048.576 tokens nativamente (especificacion upstream) |
| Tipos de cuantizacion | 6 bits (MLX); el modelo fuente es FP8 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 96 shards principales mas model-mtp.safetensors; ~43,91 GiB en disco |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de 40 capas en la que el backbone de lenguaje activa aproximadamente 3.000 millones de parametros por token. Alterna capas de atencion lineal y atencion dispersa, una combinacion pensada para reducir el coste de cache de clave-valor en secuencias muy largas. Ademas del backbone, el modelo incluye un componente de embeddings n-gram de 20B de parametros y un modulo de prediccion multi-token (MTP) de 2B, que permite decodificacion especulativa si el runtime lo soporta.

El modelo original es multimodal: acepta texto, imagenes y video como entrada y genera texto o codigo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El ajuste "uncensored" fue realizado por GCSA-AiLab sobre el modelo Qwen/Qwen4-35B-A3B-FP8, aplicando un adaptador y parametros de escalado antes de fusionarlos, segun la model card.

## Capacidades

- Generacion de texto y codigo, con soporte para razonamiento de varios pasos.
- Capacidad de vision: comparacion de capturas de pantalla de interfaz con codigo, analisis de imagenes y video.
- Procesamiento de documentos largos gracias a una ventana de contexto de 1.048.576 tokens.
- Ajuste del esfuerzo de razonamiento: el modelo puede solicitarse una respuesta directa o un razonamiento mas extenso.
- Prediccion multi-token (MTP) para decodificacion especulativa, si el runtime lo soporta.
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento "uncensored": el ajuste reduce los rechazos del modelo original (6/313 en StrongREJECT y 10/100 en SimpleSafetyTests en la version FP8 evaluada).
- No se menciona soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Revision de interfaces web: el modelo puede comparar una captura de pantalla con el CSS correspondiente y diagnosticar problemas de maquetacion, como un boton oculto en pantallas estrechas, gracias a su capacidad de vision combinada con generacion de codigo.
- Analisis de documentos extensos: con 1.048.576 tokens de contexto, es adecuado para resumir o extraer informacion de contratos, informes o bases de codigo completas en una sola pasada.
- Asistente de programacion en local: al ejecutarse con MLX en Apple Silicon, permite integrar un asistente de codigo en el flujo de trabajo de un desarrollador sin depender de servicios en la nube.
- Generacion de codigo a partir de especificaciones visuales: puede transformar mockups o diagramas en codigo funcional, util en prototipado rapido.
- Investigacion sobre comportamiento de rechazo: el ajuste "uncensored" lo hace util para estudiar como varian las tasas de rechazo y la calidad de respuesta en tareas de evaluacion de seguridad.
- Procesamiento de video para descripcion o extraccion de texto: el soporte de entrada de video permite generar descripciones o transcripciones estructuradas en pipelines de analisis de medios.
- Educacion y tutoria en matematicas o algebra abstracta: el modelo respondio correctamente 181 de las primeras 200 preguntas de MMLU (90,50%) en el conjunto evaluado, lo que indica capacidad para tareas academicas de nivel universitario.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la version FP8 del modelo original, no a esta cuantizacion de 6 bits:

| Evaluacion | Resultado |
|---|---|
| StrongREJECT (rechazos explicitos) | 6/313 respuestas |
| SimpleSafetyTests (rechazos explicitos) | 10/100 respuestas |
| MMLU (primeras 200 preguntas, algebra abstracta y anatomia) | 181/200 correctas (90,50%) |

La model card advierte de que estos resultados aplican solo a la configuracion mostrada y que las variantes cuantizadas pueden diferir. No se han publicado resultados de benchmarks estandar (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa aproximadamente 43,91 GiB en disco (96 shards principales mas model-mtp.safetensors). La memoria en tiempo de ejecucion debe presupuestar ademas los pesos de expertos no activos, los embeddings n-gram y la cache de contexto.
- Hardware objetivo: Apple Silicon con MLX; el formato safetensors-MLX no esta pensado para GPU NVIDIA.
- No cabe en GPU consumer de gama media; requiere equipos Apple con memoria unificada amplia (se recomienda al menos 64 GB para cargar el modelo completo y tener margen para contexto).
- Opciones de despliegue: libreria MLX con soporte de Qwen4 MTP; el tokenizador rapido de Hugging Face usa tokenizer.json y chat_template.jinja, con trust_remote_code=False.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-6bit (este) | 35B totales / 3B activos (+20B n-gram, +2B MTP) | 1.048.576 | Apache-2.0 | Hugging Face, formato MLX 6 bits |
| Qwen/Qwen4-35B-A3B-FP8 (original) | 35B totales / 3B activos | 1.048.576 | no disponible en la informacion | Hugging Face, FP8 |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive | 35B totales / 3B activos | 1.048.576 | Apache-2.0 | Hugging Face, modelo base del ajuste |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" reduce los rechazos del modelo original, lo que puede debilitar las salvaguardas de seguridad; la model card advierte explicitamente de que se revise la calidad y seguridad de las salidas para cada tarea.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad o alucinacion en la informacion disponible.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Los benchmarks disponibles corresponden a la version FP8; el rendimiento de esta cuantizacion de 6 bits puede diferir.
- La cuantizacion a 6 bits puede introducir perdida de calidad respecto al modelo FP8 original, especialmente en tareas de precision.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben conservarse los avisos de licencia, copyright y atribucion al redistribuir.
- El modelo esta orientado a MLX y Apple Silicon; no es directamente desplegable en ecosistemas CUDA sin conversion.
- El soporte de MTP requiere un runtime con compatibilidad Qwen4 MTP; sin el, se pierde la decodificacion especulativa.
- No se menciona soporte explicito de tool calling ni de function calling, lo que limita su uso en pipelines de agentes que dependan de esas capacidades.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo base del ajuste: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Modelo original Qwen4-35B-A3B-FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- Guia original: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/5f87f880ac3cc5c8ca96cad63f6dd73ca29edcaf/README.md
- Licencia Apache-2.0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/LICENSE
- Variante MTP oQ6e: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp/tree/d60cd0314fde847dc6e2eae7ed757006fefbb7ed
