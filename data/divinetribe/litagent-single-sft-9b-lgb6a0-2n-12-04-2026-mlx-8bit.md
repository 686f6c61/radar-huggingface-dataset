# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-8bit

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-8bit es una conversion a formato MLX del modelo multimodal allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, publicada por el usuario divinetribe (Matt Macosko). El modelo original lo desarrolla AllenAI y emplea la arquitectura Qwen3_5ForConditionalGeneration con capacidad de vision, de modo que procesa entradas de imagen y texto y genera texto. Esta version concreta esta cuantizada a 8 bits con tamano de grupo 64 y conserva intacta la torre de vision, lo que permite ejecutarla en Macs con Apple Silicon.

La relevancia de esta publicacion es practica: ofrece el modelo en un formato optimizado para el motor MLX de Apple, con un tamano de repositorio de 10,4 GB repartido en dos shards y 1.260 tensores. El autor reporta 58,5 tokens por segundo en generacion de texto y 58,3 tokens por segundo con imagen, con un pico de memoria de 11,4 GB en un MacBook Pro M5 con 128 GB de memoria unificada.

El modelo cuenta con 9.409.813.744 parametros segun los safetensors (la model card cita 9,7B). No se dispone de informacion sobre el dataset de entrenamiento, los idiomas soportados ni la longitud de contexto en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (qwen3_5), transformer multimodal con torre de vision |
| Parametros totales | 9.409.813.744 (9,4B segun safetensors; la model card indica 9,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits con group size 64 (esta version); existe build GGUF del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base de AllenAI) |
| Formato de pesos | safetensors en formato MLX (1260 tensores, 10,4 GB en 2 shards) |

## Arquitectura y entrenamiento

La arquitectura es Qwen3_5ForConditionalGeneration, un transformer multimodal que combina un modelo de lenguaje con una torre de vision para tareas image-text-to-text. La conversion a MLX conserva la torre de vision intacta y cuantiza el resto de pesos a 8 bits con tamano de grupo 64, lo que el autor describe como casi sin perdida y con la mitad del tamano de bf16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas del modelo original. La conversion se realizo con mlx 0.32.5, mlx-vlm 0.8.4, mlx-lm 0.32.3.dev26, transformers 5.24.1 y huggingface_hub 1.33.0. El modelo base es un SFT (supervised fine-tuning) de AllenAI, segun se deduce del nombre, pero no hay detalles publicados en la informacion disponible.

## Capacidades

- Generacion de texto conversacional: responde a preguntas de texto plano, como demuestra la prueba aritmetica incluida en la model card (17 x 23 = 391).
- Comprension de imagenes: describe formas, colores y texto presente en una imagen, segun la prueba de vision reportada por el autor.
- Entrada multimodal image-text-to-text: acepta imagenes junto con prompts de texto mediante el procesador de mlx-vlm.
- Uso sin imagen: funciona en modo solo texto con num_images=0 y sin argumento image.
- Conversacion multi-turno: la etiqueta conversational sugiere soporte de dialogos, aunque no se detalla en la documentacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Procesamiento de documentos escaneados en local: el modelo puede recibir una imagen de un documento y generar una descripcion o extraccion de su contenido textual, ejecutandose integramente en un Mac sin enviar datos a la nube.
- Asistente de accesibilidad: descripcion de imagenes para personas con discapacidad visual, aprovechando la torre de vision y la generacion de texto en un unico paso.
- Prototipado rapido en Apple Silicon: desarrolladores que quieran validar un flujo multimodal en macOS pueden usar mlx-vlm o LM Studio con el motor MLX sin configurar CUDA ni GPUs dedicadas.
- Clasificacion y anotacion de imagenes: generar descripciones cortas y estructuradas de lotes de imagenes para tareas de etiquetado o catalogacion.
- Chat local con contexto visual: integracion en aplicaciones de escritorio para Mac que necesiten conversar sobre capturas de pantalla o fotos, con 11,4 GB de pico de memoria segun el autor.
- Educacion y demostraciones: ejecutar ejemplos de vision-lenguaje en portatiles Apple para docencia o pruebas de concepto, con un throughput reportado de unos 58 tokens por segundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta pruebas cualitativas y metricas de velocidad en un MacBook Pro M5 con 128 GB:

| Metrica | Valor reportado |
|---|---|
| Velocidad en texto | 58,5 tokens/s |
| Velocidad con imagen | 58,3 tokens/s |
| Pico de memoria | 11,4 GB |
| Prueba aritmetica (17 x 23) | 391 (correcto) |
| Prueba de vision (formas y texto) | descripcion correcta con pequena errata ("MX42" en lugar de "MLX 42") |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el autor recomienda un Mac con Apple Silicon (M1 o superior) y 24 GB o mas de memoria unificada; el pico medido es de 11,4 GB.
- GPU recomendadas: no aplica GPU dedicada; requiere Apple Silicon. En Windows, Linux, Nvidia o AMD el autor remite al build GGUF del mismo modelo.
- Cabe en GPU de consumo: si, en Macs de gama consumer con al menos 24 GB de memoria unificada.
- Opciones de despliegue: mlx-vlm (Python) y LM Studio con motor MLX en macOS.
- Latencia y throughput: 58,5 tokens/s en texto y 58,3 tokens/s con imagen, medidos con decodificacion greedy en un M5 de 128 GB.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento de modelos comparables de la misma categoria (multimodales de ~9B en formato MLX) que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia "other": hereda las condiciones del modelo base de AllenAI; es necesario revisar los terminos del modelo original antes de un uso comercial.
- Solo para Apple Silicon: esta version MLX no funciona en Windows, Linux ni GPUs Nvidia o AMD; para esas plataformas existe el build GGUF del mismo autor.
- Requiere 24 GB o mas de memoria unificada; por debajo de ese umbral el modelo puede no cargar.
- Riesgo de alucinacion: la prueba de vision reportada muestra una errata en la transcripcion de texto ("MX42" en lugar de "MLX 42"), lo que indica que la lectura precisa de texto en imagenes puede fallar.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado en castellano u otros idiomas sin evaluacion previa.
- Longitud de contexto no disponible: no se puede planificar el uso con documentos o dialogos largos.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- No hay datos publicados sobre sesgos, seguridad o comportamiento en produccion.

## Enlaces

- Hugging Face (esta version MLX 8-bit): https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-8bit
- Modelo base en Hugging Face: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build GGUF del mismo autor: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
- Repositorio claude-code-local: https://github.com/nicedreamzapp/claude-code-local
