# kyaky/DeepSeek-V4.1-Flash-1214-NVFP4

## Resumen

DeepSeek-V4.1-Flash-1214-NVFP4 es una cuantizacion comunitaria calibrada en formato W4A4 NVFP4 del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario kyaky. El objetivo es reducir el peso del checkpoint para permitir su despliegue en vLLM sobre NVIDIA Blackwell (concretamente una unica GB300 con 252 GB de HBM) manteniendo hasta 1.048.576 tokens de contexto. No se trata de un lanzamiento oficial de DeepSeek ni de NVIDIA.

La aproximacion tecnica mas destacable es que los pesos de los expertos enrutados del modelo original ya estaban en MXFP4, por lo que la conversion a NVFP4 copia los codigos E2M1 de forma bit-exacta y solo recalibra las escalas de activacion por experto. Las tablas Engram se mantienen en FP8 sin reempaquetar, y el resto de componentes (atencion, expertos compartidos, torre de vision, embeddings, router, normas) son byte-identicos al checkpoint oficial. El repositorio ocupa 319,1 GB (491,1 GiB en 48 shards de safetensors).

Es relevante porque demuestra una via practica para servir un modelo MoE de gran tamano con cuantizacion FP4 en hardware Blackwell, con verificacion exhaustiva de equivalencia numerica frente al original y una evaluacion pre-registrada de no inferioridad, algo poco habitual en cuantizaciones comunitarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capas MTP/DSpark y torre de vision; layout ModelOpt `dsv4-nvfp4-experts` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (1M) en vLLM 0.35.0 sobre GB300 |
| Tipos de cuantizacion | NVFP4 W4A4 en expertos enrutados (pesos y activaciones 4 bits); FP8 en atencion, expertos compartidos, proyecciones Engram y tablas Engram; MXFP4 en capas MTP/DSpark; BF16/FP32 en vision tower, embeddings, head, router y normas |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (48 shards, 491,1 GiB; repo de 319,1 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 40 capas y 384 expertos enrutados por capa, cada uno con proyecciones w1, w2 y w3 (46.080 proyecciones de experto en total). Incluye expertos compartidos, proyecciones Engram en FP8 (capas 1 y 14), capas MTP/DSpark, torre de vision, embeddings, head, router y normas. La cuantizacion no modifica la arquitectura: solo reexpresa los expertos enrutados de MXFP4 (codigos E2M1 con escala E8M0 por cada 32 elementos) a NVFP4 (mismos codigos E2M1, escala E4M3 por cada 16 elementos y un `weight_scale_2` FP32 por tensor).

La verificacion de equivalencia es exhaustiva: se reconstruyeron todos los pesos de expertos enrutados en FP32 desde ambos formatos y se compararon 543.581.798.400 elementos con 0 discrepancias, ademas de 31.497.816.882 canonicalizaciones de cero con signo (`-0` a `+0`, numericamente iguales). Las escalas de activacion se calibraron con una puerta de cobertura de al menos 256 tokens enrutados por proyeccion: 46.074 de 46.080 proyecciones lo alcanzaron y 6 quedaron bajo una excepcion nombrada con minimo de 64 tokens (minimo global 94, mediana 17.066, 0 fallbacks). Las escalas de w2 se calibraron sobre el tensor sin ponderar por el router, porque los kernels FlashInfer NVFP4 MoE de vLLM 0.35 aplican el peso del router despues de w2. Tambien se verifico por sha256 que 3.925 tensores no cuantizados son identicos al checkpoint oficial.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Procesamiento de imagen y texto combinados, gracias a la torre de vision incluida en el checkpoint.
- Razonamiento y matemáticas: el modelo base es de la familia DeepSeek-V4.1, orientada a tareas de razonamiento, aunque no hay datos especificos en la informacion disponible.
- Generacion de codigo: no hay benchmarks publicados en la ficha, pero la familia base esta orientada a codigo.
- Contexto muy largo: hasta 1.048.576 tokens en vLLM sobre GB300.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo thinking: no disponible.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar hasta 1M tokens de contexto, lo que permite resumir o responder preguntas sobre libros completos, expedientes o bases de codigo enteras en una sola pasada, algo inviable con modelos de contexto reducido.
- Atencion al cliente multi-turno: la ventana de 1M tokens permite mantener historiales de conversacion muy largos sin truncar, util en soporte tecnico con multiples interacciones y documentos adjuntos.
- Procesamiento de imagenes con texto (OCR, descripcion, VQA): la torre de vision integrada permite extraer informacion de capturas, formularios o diagramas y combinarla con el contexto textual.
- Generacion y revision de codigo en pipelines: el modelo base de la familia V4.1 esta orientado a codigo; su despliegue en vLLM permite integrarlo en servicios de revision automatica, aunque no hay datos de tool calling en la ficha.
- Investigacion sobre cuantizacion FP4: este checkpoint sirve como referencia reproducible para estudiar el impacto de W4A4 NVFP4 en modelos MoE, con evaluacion pre-registrada y verificacion bit-exacta de pesos.
- Despliegue en una unica GB300: para equipos con acceso a NVIDIA Blackwell, permite servir un modelo de gran tamano con offload de expertos por UVA en una sola GPU, reduciendo coste frente a configuraciones multi-nodo.
- Evaluacion de robustez numerica: la metodologia de calibracion por experto y la comparacion KL con el original son utiles para validar pipelines de cuantizacion propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones de KL teacher-forced y acuerdo top-1 frente al checkpoint oficial 1214, con tests de no inferioridad pre-registrados y un split sellado, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni similares en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa 491,1 GiB en disco; en inferencia se sirve sobre una GB300 con 252 GB de HBM usando offload de expertos por UVA, por lo que no cabe integro en memoria de GPU.
- Memoria host: las tablas Engram en FP8 requieren 188,8 GiB de memoria host fijada (94,42 GiB por tabla segun el log de carga de vLLM).
- GPU recomendadas: NVIDIA GB300 (Blackwell) con 252 GB de HBM; los kernels FlashInfer NVFP4 W4A4 MoE requieren arquitectura Blackwell.
- GPU consumer: no cabe en GPUs de consumo (RTX 4090, etc.) por el tamano del checkpoint y la necesidad de kernels NVFP4 Blackwell.
- Opciones de despliegue: vLLM 0.35.0 con FlashInfer NVFP4 W4A4 MoE y offload de expertos por UVA. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kyaky/DeepSeek-V4.1-Flash-1214-NVFP4 | no disponible | 1.048.576 | NVFP4 W4A4 en expertos, FP8 en resto | MIT | Hugging Face, comunidad |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MXFP4 en expertos (original) | MIT | Hugging Face, oficial |
| Release NVFP4 de NVIDIA para V4.1 | no disponible | no disponible | NVFP4 con tablas Engram en MXFP4 | no disponible | no disponible |

La diferencia principal frente al base es el formato de los expertos (NVFP4 con escalas calibradas por experto frente a MXFP4) y frente a la release de NVIDIA, que este checkpoint mantiene las tablas Engram en FP8 (mas precisas pero con mayor coste de memoria host: 188,8 GiB frente a 97,3 GiB) y reporta 0 fallbacks en escalas de activacion frente a 18 de 46.080 en la release de NVIDIA.

## Limitaciones y advertencias

- Es una cuantizacion comunitaria, no una release oficial de DeepSeek ni de NVIDIA; no hay garantia de soporte ni de mantenimiento.
- Requiere hardware Blackwell (GB300) y vLLM 0.35.0 con kernels FlashInfer NVFP4; no es desplegable en GPUs anteriores ni en runtimes alternativos sin adaptacion.
- El checkpoint completo no cabe en una GPU: depende de offload de expertos por UVA y de 188,8 GiB de memoria host fijada para las tablas Engram.
- No se han publicado benchmarks estandar; la evaluacion se limita a comparaciones KL y acuerdo top-1 frente al original, sin cifras en la ficha.
- La model card indica explicitamente que el modelo no cumplio todas las condiciones de la comparacion pre-registrada; conviene revisar la seccion de Evaluation del repositorio antes de usarlo en produccion.
- Seis proyecciones de experto (capa 20 experto 346 y capa 36 experto 341, w1/w2/w3) no alcanzaron la cobertura de 256 tokens y se aceptaron bajo una excepcion con minimo de 64 tokens.
- Idiomas soportados no declarados; no hay informacion sobre sesgos, alucinacion ni restricciones adicionales mas alla de la licencia MIT heredada.
- La licencia MIT permite uso comercial, pero al derivar de un modelo base conviene verificar los terminos del checkpoint original.

## Enlaces

- Hugging Face: https://huggingface.co/kyaky/DeepSeek-V4.1-Flash-1214-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio vLLM: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
