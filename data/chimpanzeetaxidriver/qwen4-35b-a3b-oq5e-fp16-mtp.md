# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ5e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ5e-fp16-mtp es una cuantizacion mixta del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario independiente chimpanzeetaxidriver en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversion de los pesos originales a precision mixta mediante la herramienta oQ (oMLX v0.8.6rc1), pensada para ejecucion en Apple Silicon a traves de la libreria MLX. El checkpoint combina capas en 5, 6 y 8 bits con componentes residuales en FP16 y FP32, logrando un promedio efectivo de 6,019 bits por peso.

El modelo base es un MoE multimodal (texto e imagen) de la familia Qwen4 con 35B parametros en el language model y aproximadamente 3B activos por token, segun la nomenclatura A3B. El checkpoint cuantizado almacena 56.823 millones de parametros logicos, incluyendo una tabla de embeddings N-gram de 20.480 millones que forma parte del mecanismo de prediccion multi-token (MTP). El repo ocupa 75,4 GB en disco y el checkpoint efectivo pesa unos 39,8 GiB.

Su relevancia es practica: permite ejecutar un MoE multimodal de 35B en hardware de consumo Apple con un footprint de memoria notablemente reducido respecto al modelo en FP16, manteniendo el pipeline image-text-to-text. La licencia Apache 2.0 facilita su uso comercial, aunque al ser una cuantizacion de terceros conviene validar la calidad frente al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con cabeza MTP y embeddings N-gram |
| Parametros totales | 56.823.261.843 (checkpoint cuantizado, incluye N-gram y vision) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 5-bit grupo 64, 6-bit grupo 64, 8-bit grupos 64 y 128, N-gram affine 5-bit grupo 32, FP16, FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), ~6,019 bits/peso efectivos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con capacidades multimodales de entrada imagen-texto. El checkpoint aqui descrito no aporta informacion sobre el entrenamiento original: no se detallan el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo que si documenta la model card es la estructura de la cuantizacion.

La distribucion de bits es mixta y selectiva. El grueso del language model (33,018B parametros, 58,1% del total) se guarda en affine 5-bit con grupo 64 (5,50 bits/peso efectivos). La tabla de embeddings N-gram (20,480B, 36,0%) usa affine 5-bit con grupo 32 (6,00 bits/peso). Las capas mas sensibles se preservan a mayor precision: 2,036B en 8-bit grupo 64, 0,129B en 8-bit grupo 128, 0,023B en FP16 y 0,447B en FP32 (correspondientes al modulo de vision). La cabeza MTP (0,859B) ocupa 0,569 GiB. El resultado es un checkpoint de 42,750 GB en almacenamiento con 6,019 bits/peso efectivos totales.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B parametros.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con modulo de vision de 0,447B parametros.
- Prediccion multi-token (MTP) mediante cabeza dedicada y embeddings N-gram, orientada a acelerar la decodificacion.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y el footprint de ~40 GiB permiten ejecutar un MoE multimodal de 35B en equipos con memoria unificada de 64 GB o superior, sin GPU dedicada.
- Asistencia sobre documentos con imagenes: al aceptar entrada imagen-texto, puede responder preguntas sobre capturas, diagramas o tablas escaneadas en flujos de trabajo locales.
- Prototipado de agentes multimodales: la cabeza MTP y los embeddings N-gram estan disenados para decodificacion especulativa, util en bucles de agente donde la latencia por token importa.
- Desarrollo y pruebas de pipelines MLX: sirve como checkpoint de referencia para validar integraciones con la libreria MLX antes de desplegar el modelo completo.
- Investigacion sobre cuantizacion mixta: la distribucion detallada por capas permite estudiar el impacto de 5/6/8 bits en calidad frente al modelo original.
- Evaluacion comparativa de calidad cuantizada: util para medir la degradacion de un MoE multimodal a ~6 bits/peso frente al checkpoint FP16 de Qwen.
- Uso comercial en producto propio: la licencia Apache 2.0 permite integrarlo en servicios, siempre que se valide la calidad de la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~40 GiB para cargar el checkpoint completo (39,814 GiB de pesos); se recomienda al menos 48-64 GB de memoria unificada para margen de activaciones y contexto.
- Hardware objetivo: Apple Silicon (M-series) con MLX; el formato no es directamente compatible con CUDA sin conversion.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas de forma nativa por este checkpoint MLX; requeriria reconvertir los pesos.
- Cabe en GPU de consumo: no en el formato actual; en consumer Apple, si en equipos con 64 GB o mas de memoria unificada.
- Opciones de despliegue: MLX y oMLX (herramienta de cuantizacion); vLLM, llama.cpp, Ollama y TGI no son compatibles con este formato sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ5e-fp16-mtp (este) | 56,8B logicos (~6,02 bits/peso) | no disponible | MLX safetensors | Apache 2.0 | Hugging Face, 129 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B) | no disponible | safetensors FP16/BF16 | Apache 2.0 (presumible) | Hugging Face oficial |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con otros checkpoints cuantizados del mismo modelo no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de terceros, no oficial de Qwen; la calidad puede diferir del modelo original y no hay benchmarks publicados que la respalden.
- La cuantizacion a 5 bits en el 58% de los pesos del language model puede introducir degradacion en tareas sensibles a precision (matematicas, codigo).
- La model card advierte de una re-cuantizacion el 2026-12-12: copias anteriores deben descargarse de nuevo.
- El formato MLX limita el despliegue a ecosistema Apple; no es portable a CUDA sin conversion.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base en esta ficha.
- Uso comercial permitido por Apache 2.0, pero conviene verificar la licencia del modelo base original antes de produccion.
- El repo ocupa 75,4 GB, lo que exige espacio en disco considerable durante la descarga.
- Sin likes ni validacion de la comunidad (0 likes, 129 descargas); fiabilidad del checkpoint no contrastada.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ5e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
