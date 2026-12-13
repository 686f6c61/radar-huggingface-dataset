# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ2e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ2e-fp16-mtp es una cuantizacion mixta del modelo Qwen4-35B-A3B, publicada por el usuario chimpanzeetaxidriver en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una redistribucion del checkpoint base de Qwen convertido al formato MLX mediante la herramienta oQ (oMLX v0.8.6rc1), pensada para ejecucion eficiente en hardware Apple Silicon. El pipeline declarado es image-text-to-text, lo que confirma que el modelo base conserva capacidades multimodales de vision.

El checkpoint resultante pesa 56.823 millones de parametros logicos distribuidos en 26.230 GiB de almacenamiento, con un promedio efectivo de 3.965 bits por peso para el conjunto completo (3.382 bits/peso excluyendo la tabla de embeddings N-gram). La mayor parte de los pesos del transformer se almacena en affine 2-bit con grupo 64, mientras que la tabla N-gram de 20.480 millones de parametros se mantiene en 4-bit con grupo 32 y el modulo de vision en FP32.

La relevancia de esta ficha radica en que demuestra las estrategias de cuantizacion agresiva (2-bit) aplicadas a modelos MoE con cabecera MTP y vision, un escenario poco comun en el ecosistema abierto. La licencia apache-2.0 heredada del modelo base facilita su uso comercial, aunque la ficha del autor no documenta los detalles de entrenamiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabecera MTP y modulo de vision |
| Parametros totales | 56.823.261.843 (logicos, incluyendo embeddings N-gram y vision) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 2-bit grupo 64, affine 4-bit grupo 64, affine 8-bit grupos 64 y 128, N-gram affine 4-bit grupo 32, FP16, FP32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 26.230 GiB en repo de 46.3 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.038B de parametros en el lenguaje, 20.480B en una tabla de embeddings N-gram, 0.447B en el modulo de vision y 0.859B en la cabecera MTP (multi-token prediction). La presencia de la cabecera MTP sugiere que el modelo base incorpora decodificacion especulativa nativa o prediccion multi-token, una innovacion orientada a reducir la latencia de generacion. El modulo de vision en FP32 indica soporte de entrada de imagenes, coherente con el pipeline image-text-to-text.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La cuantizacion fue realizada con oQ (oMLX v0.8.6rc1) y actualizada el 2026-12-12; el autor recomienda volver a descargar si se tiene una copia anterior. La estrategia de cuantizacion mixta asigna 2-bit a la mayoria de los pesos del transformer (56.688% de los pesos logicos), 4-bit a los embeddings N-gram (36.042%) y mantiene en FP32 el modulo de vision y algunos tensores criticos, buscando un equilibrio entre compresion y calidad.

## Capacidades

- Generacion de texto y razonamiento: el modelo base Qwen4-35B-A3B es un LLM de proposito general; la cuantizacion preserva la funcionalidad aunque puede degradar ligeramente la precision en tareas complejas.
- Procesamiento de imagenes: el pipeline image-text-to-text y el modulo de vision de 0.447B parametros en FP32 permiten tareas de vision-lenguaje (descripcion de imagenes, VQA, OCR).
- Prediccion multi-token (MTP): la cabecera MTP de 0.859B parametros habilita decodificacion especulativa o generacion de varios tokens por paso, reduciendo latencia.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible, aunque es habitual en la familia Qwen.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible; los idiomas no estan declarados en la ficha.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el peso de 26.230 GiB permiten ejecutar el modelo en Macs con memoria unificada de 32 GB o superior, algo inviable con el checkpoint original en FP16.
- Asistentes multimodales en escritorio: un asistente que recibe capturas de pantalla o fotos y responde en lenguaje natural, aprovechando el modulo de vision y la ventana de contexto del modelo base.
- Prototipado rapido de aplicaciones de vision-lenguaje: desarrolladores que necesitan probar pipelines image-text-to-text sin depender de GPUs dedicadas, usando MLX sobre macOS.
- Generacion de texto con baja latencia: la cabecera MTP y la cuantizacion 2-bit reducen el coste computacional por token, adecuado para demos interactivas y chatbots locales.
- Investigacion en cuantizacion: el checkpoint sirve como referencia para estudiar el impacto de la cuantizacion mixta (2-bit en transformer, 4-bit en embeddings N-gram) sobre la calidad de un MoE multimodal.
- Despliegue en entornos con memoria limitada: aplicaciones edge o estaciones de trabajo sin GPU NVIDIA que requieran un modelo de gran tamano con licencia permisiva.
- Evaluacion comparativa de formatos: comparar el rendimiento de MLX frente a GGUF o safetensors estandar en el mismo modelo base para decidir el stack de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 26.230 GiB solo para pesos; con overhead de inferencia (KV cache, buffers) se recomienda al menos 32 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max) con 32 GB o mas. El formato MLX no esta pensado para GPUs NVIDIA o AMD.
- Cabe en GPU consumer: si, en Macs con memoria unificada de 32 GB o superior; no es compatible de forma nativa con RTX 4090 (24 GB) por formato y por tamano.
- Opciones de despliegue: MLX (libreria mlx), mlx-lm, y herramientas compatibles con oMLX. No se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2e-fp16-mtp | 56.823B logicos (35.038B LM) | no disponible | Mixta 2/4/8-bit + FP32 | apache-2.0 | MLX safetensors |
| Qwen4-35B-A3B (base) | 35B LM + componentes | no disponible | FP16/BF16 | apache-2.0 | safetensors |
| Alternativas GGUF del mismo base | no disponible | no disponible | 2-8-bit | apache-2.0 | GGUF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 2-bit en el 56.688% de los pesos del transformer puede degradar la calidad en tareas de razonamiento complejo, matematicas o codigo; no hay evaluacion publicada que lo cuantifique.
- El modelo es una redistribucion no oficial: el autor (chimpanzeetaxidriver) no es el desarrollador original de Qwen4-35B-A3B, por lo que la responsabilidad sobre la calidad del checkpoint recae en el publicador de la cuantizacion.
- Compatibilidad limitada: el formato MLX solo funciona en hardware Apple; no es desplegable en GPUs NVIDIA/AMD ni en la mayoria de entornos cloud estandar sin conversion.
- Idiomas no declarados: se desconoce el soporte multilingue real tras la cuantizacion.
- Riesgo de alucinacion: inherente a los LLM; no hay datos especificos sobre el efecto de la cuantizacion en este aspecto.
- La ficha no documenta sesgos conocidos, restricciones adicionales de licencia ni caveats de produccion mas alla de la licencia apache-2.0.
- El autor actualizo el checkpoint el 2026-12-12; versiones anteriores pueden presentar diferencias de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ2e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
