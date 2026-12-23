# nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-bf16

## Resumen

NVIDIA Nemotron Labs Dory 2.0 4B es un modelo de generacion de texto en ingles de 4.116.202.816 parametros (4,12 mil millones) desarrollado por NVIDIA. Esta ficha corresponde a la conversion a formato MLX realizada por la comunidad nativ-community, pensada para ejecutar el modelo en hardware Apple silicon. El modelo original se distribuye en BF16 y esta orientado a razonamiento, generacion de codigo y respuesta a preguntas.

La arquitectura es destacable por combinar capas recurrentes de tipo Gated DeltaProduct con atencion de query agrupada (grouped-query attention) y activaciones squared ReLU. El modelo reutiliza 24 capas compartidas que pueden ejecutarse entre una y cuatro veces por token; el valor por defecto es cuatro, y reducir el numero de bucles disminuye el coste computacional. NVIDIA especifica una longitud de contexto de hasta 262.144 tokens.

Su relevancia actual radica en que ofrece un modelo de 4B con contexto muy largo y un mecanismo de profundidad recurrente configurable, lo que permite ajustar el equilibrio entre coste y capacidad de razonamiento en inferencia local. La licencia OpenMDW 1.1 del modelo original y la implementacion MLX bajo licencia MIT facilitan su uso y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated DeltaProduct (recurrente) con grouped-query attention y squared ReLU; 24 capas compartidas ejecutadas de 1 a 4 veces por token |
| Parametros totales | 4.116.202.816 (4,12 mil millones) |
| Parametros activos | No aplica (no es MoE); el coste varia segun el numero de bucles recurrentes (1-4) |
| Longitud de contexto | Hasta 262.144 tokens segun NVIDIA |
| Tipos de cuantizacion | BF16 (pesos completos en BF16); no se documentan otras cuantizaciones en esta ficha |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 para el modelo original; implementacion MLX bajo MIT |
| Formato de pesos | safetensors (MLX), 8,233 GB en BF16, 774 tensores |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida con capas recurrentes Gated DeltaProduct, atencion de query agrupada y activaciones squared ReLU. Un rasgo central es la reutilizacion de 24 capas compartidas que se aplican entre una y cuatro veces por token (el valor por defecto es cuatro), lo que introduce un mecanismo de profundidad recurrente configurable en tiempo de inferencia. Reducir el numero de bucles a uno acelera la generacion a costa de menor capacidad de razonamiento.

La conversion a MLX se realizo directamente desde el checkpoint BF16 de NVIDIA. Segun la model card, los 774 tensores conservan sus valores BF16 originales y los pesos de convolucion depthwise usan el orden de canales de MLX. La implementacion mantiene estados de atencion y recurrentes separados para cada bucle; no estan disponibles el last-loop KV sharing ni la decodificacion autoespeculativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles, razonamiento y respuesta a preguntas.
- Generacion de codigo.
- Modo de razonamiento activable mediante la etiqueta think (`enable_thinking=True`), con necesidad de aumentar el limite de tokens.
- Aritmetica basica y tareas de geografia verificadas en pruebas cortas.
- Profundidad recurrente configurable (1 a 4 bucles por token) para ajustar coste y capacidad.
- Formato conversacional con plantilla de chat (`apply_chat_template`).
- No se documenta soporte de tool calling, function calling, agentes ni capacidades de vision o audio en la informacion disponible.

## Casos de uso

- Razonamiento en local sobre Apple silicon: ejecutar el modelo con MLX-VLM en un Mac para tareas de razonamiento y respuesta a preguntas sin depender de la nube, aprovechando el formato BF16 y la implementacion MLX.
- Generacion de codigo asistida en el escritorio: usar el modelo para autocompletar y explicar fragmentos de codigo en ingles mediante la plantilla de chat, ajustando el numero de bucles a uno para respuestas rapidas.
- Procesamiento de documentos largos: con una ventana de hasta 262.144 tokens, el modelo puede analizar documentos extensos en ingles en una sola pasada, aunque la precision en contexto largo no ha sido evaluada en esta conversion.
- Prototipado de investigacion sobre modelos recurrentes: la posibilidad de variar el numero de bucles recurrentes (1-4) permite estudiar el equilibrio entre profundidad efectiva y coste computacional sin cambiar de checkpoint.
- Respuesta a preguntas de dominio general: emplear el modo sin razonamiento (`enable_thinking=False`) para consultas directas con baja latencia.
- Evaluacion comparativa de conversiones MLX: servir como referencia para validar la fidelidad de la conversion frente al checkpoint BF16 original de NVIDIA en tareas cortas de geografia y aritmetica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la precision en contexto largo y el rendimiento en benchmarks no fueron evaluados; solo se realizaron comprobaciones de funcionalidad basica (carga estricta, inferencia con prompt completo y con cache, y prompts cortos de geografia y aritmetica con 1 y 4 bucles).

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el repo ocupa 8,233 GB en BF16, por lo que se requiere al menos esa cantidad de memoria mas el overhead de inferencia (cache KV y estados recurrentes).
- Hardware objetivo: Apple silicon con MLX (la model card menciona ejecucion en Mac); no se documentan GPU NVIDIA para esta conversion concreta.
- Cabe en equipos Apple con memoria unificada de 16 GB o superior, segun el margen disponible para el sistema y la cache.
- Opciones de despliegue: MLX-VLM 0.8.6 con mlx 0.33.0 y transformers 5.27.1, usando `trust_remote_code=True` para importar `dory2.py`.
- Latencia y throughput: no disponibles. La model card solo indica que reducir el numero de bucles a uno acelera la generacion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada para establecer una comparacion cuantitativa con modelos de 4B alternativos. Los datos disponibles de esta ficha son: 4,12 mil millones de parametros, contexto de hasta 262.144 tokens, licencia OpenMDW 1.1 y soporte exclusivo de ingles.

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan capacidades multilingues.
- La precision en contexto largo (hasta 262.144 tokens) no ha sido evaluada en esta conversion.
- No se han publicado resultados de benchmarks; el rendimiento real en tareas complejas es desconocido.
- La implementacion MLX no incluye last-loop KV sharing ni decodificacion autoespeculativa.
- MLX-VLM 0.8.6 puede registrar el aviso `Model type dory2 not supported` al comprobar un procesador de imagen opcional; el modelo de texto carga igualmente.
- Requiere `trust_remote_code=True`, lo que implica revisar `dory2.py` antes de habilitarlo.
- Al cambiar el numero de bucles (`n_recurrent_loops`) debe usarse una cache nueva.
- La licencia OpenMDW 1.1 del modelo original y la licencia MIT de la implementacion MLX deben revisarse antes de uso comercial.
- Riesgo de alucinacion no cuantificado; no hay informacion sobre sesgos conocidos.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-bf16
- Modelo base de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Checkpoint BF16 de NVIDIA (revision concreta): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16/tree/d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be
- Nativ (plataforma de ejecucion): https://runnativ.ai/
