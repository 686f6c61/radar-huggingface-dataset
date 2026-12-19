# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit es una conversion a formato MLX en cuantizacion de 4 bits del modelo multimodal allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, publicada por el usuario divinetribe. Se trata de un modelo de generacion image-text-to-text basado en la arquitectura Qwen3_5ForConditionalGeneration (qwen3_5) con aproximadamente 9,7 mil millones de parametros, pensado para ejecutarse en Macs con Apple Silicon mediante la libreria mlx-vlm. La conversion conserva intacta la torre de vision del modelo original y aplica cuantizacion de 4 bits con tamano de grupo 64, lo que reduce el repositorio a 6,0 GB distribuidos en dos shards y 1260 tensores.

El interes de esta ficha radica en que ofrece una via practica para desplegar un modelo multimodal de casi 10B en memoria unificada de 16 GB o mas en hardware Apple, manteniendo capacidad de entrada de imagen y texto. El autor reporta pruebas de generacion de texto y descripcion de imagenes con decodificacion greedy, con velocidades en torno a 102 tokens por segundo y un pico de memoria de 6,9 GB en un MacBook Pro con chip M5 y 128 GB de memoria unificada.

No se dispone de informacion sobre el dataset de entrenamiento, el proceso de ajuste fino, los idiomas soportados ni resultados de benchmarks publicados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (qwen3_5), multimodal con torre de vision |
| Parametros totales | 9,7B (segun model card; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 64 (formato MLX) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base de allenai) |
| Formato de pesos | safetensors (MLX), 1260 tensores en 2 shards, 6,0 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que combina un modelo de lenguaje con una torre de vision para tareas image-text-to-text. La conversion a MLX mantiene la torre de vision sin modificar y cuantiza el resto de pesos a 4 bits con tamano de grupo 64, lo que permite reducir el espacio en disco y en memoria respecto al modelo original en precision completa.

Esta publicacion es una cuantizacion derivada (base_model_relation: quantized) de allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales del modelo base en la informacion proporcionada. La conversion se realizo con mlx 0.32.5, mlx-vlm 0.8.4, mlx-lm 0.32.3.dev26+g3c5fda5c2, transformers 5.24.1 y huggingface_hub 1.33.0.

## Capacidades

- Generacion de texto conversacional en modo solo texto (con `num_images=0` y sin argumento `image`).
- Comprension de imagenes y generacion de descripciones en tareas image-text-to-text (pipeline declarado: image-text-to-text).
- Razonamiento aritmetico basico: el autor reporta acierto en una multiplicacion de dos cifras (17 x 23 = 391) con decodificacion greedy.
- Descripcion de elementos visuales: formas, colores y texto presente en la imagen, segun la prueba publicada por el autor.
- Capacidad multimodal con torre de vision intacta tras la cuantizacion.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking ni capacidades de audio en la informacion disponible.
- Soporte multilingue: no disponible.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el modelo puede ejecutarse mediante mlx-vlm o LM Studio (motor MLX) en equipos con 16 GB o mas de memoria unificada, lo que permite disponer de un asistente multimodal sin conexion a servicios en la nube.
- Descripcion automatica de imagenes en flujos personales: dado un fichero de imagen, el modelo genera descripciones en una o dos frases indicando formas, colores y texto visible, util para catalogar capturas o fotos en un entorno local.
- Prototipado de aplicaciones image-text-to-text en Python: la API de mlx-vlm (`load`, `generate`, `apply_chat_template`) permite integrar el modelo en scripts y notebooks para experimentar con entradas multimodales sin infraestructura GPU.
- Automatizacion de tareas de vision sencillas en escritorio: lectura de texto en imagenes (como el ejemplo "MLX 42" reportado) y verificacion de contenido visual en documentos o capturas dentro de un flujo local.
- Evaluacion de modelos multimodales en hardware consumer Apple: con 6,9 GB de pico de memoria y unos 102 tokens por segundo reportados, sirve como banco de pruebas para comparar cuantizaciones de 4 bits frente a precision completa.
- Integracion en herramientas de desarrollo local: el autor mantiene el proyecto claude-code-local en GitHub, lo que sugiere su uso como componente en flujos de asistencia a la programacion ejecutados en local; no obstante, no se documentan capacidades especificas de codigo en la model card.
- Despliegue en entornos sin GPU Nvidia: al estar en formato MLX, cubre el nicho de equipos Apple Silicon donde las alternativas GGUF o CUDA no son la opcion nativa; para Windows, Linux, Nvidia o AMD el autor remite a la build GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor unicamente reporta dos pruebas cualitativas con decodificacion greedy en un MacBook Pro con chip M5 y 128 GB de memoria unificada:

| Prueba | Entrada | Resultado reportado | Estado |
|---|---|---|---|
| Texto | "What is 17 times 23? Reply with just the number." | 391 | pass |
| Vision | Imagen con circulo rojo, cuadrado azul y texto "MLX 42" | Descripcion de formas, colores y texto (el modelo transcribio "MX42") | pass |

Rendimiento medido por el autor: 102,5 tokens/s en texto, 101,6 tokens/s con imagen, pico de memoria de 6,9 GB.

## Requisitos de hardware

- Memoria unificada: 16 GB o mas en un Mac con Apple Silicon (M1 o posterior), segun la model card.
- VRAM estimada: no disponible como dato oficial; el autor reporta un pico de 6,9 GB de memoria durante la inferencia con imagen en un M5 de 128 GB.
- GPU recomendadas: Apple Silicon (M1 o superior). No esta pensado para GPU Nvidia, AMD ni entornos CUDA; para esos casos el autor remite a la build GGUF.
- Cabe en GPU consumer: si, en equipos Apple Silicon con 16 GB o mas de memoria unificada; no aplica a GPU dedicadas convencionales por el formato MLX.
- Opciones de despliegue: mlx-vlm (Python) y LM Studio con motor MLX en Mac. Para Windows, Linux, Nvidia o AMD, usar la variante GGUF del mismo autor.
- Latencia y throughput: 102,5 tokens/s en texto y 101,6 tokens/s con imagen, medidos en un MacBook Pro M5 con 128 GB de memoria unificada y decodificacion greedy.
- Tamano en disco: 6,0 GB en 2 shards (1260 tensores).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit | 9,7B (sin verificar) | no disponible | MLX 4-bit (safetensors) | other | Hugging Face, 241 descargas, 1 like |
| allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 | 9,7B (segun model card) | no disponible | safetensors (precision original) | other | Hugging Face (modelo base) |
| divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF | 9,7B (segun model card) | no disponible | GGUF | other | Hugging Face (variante del mismo autor) |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros modelos multimodales de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es "other", heredada del modelo base de allenai; no se detallan en la informacion disponible las restricciones concretas para uso comercial, por lo que debe revisarse la licencia del modelo base antes de un despliegue en produccion.
- El recuento de parametros (9,7B) figura como no verificado en la informacion de Hugging Face; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La cuantizacion a 4 bits con group size 64 puede degradar la precision respecto al modelo original en tareas de razonamiento o vision mas exigentes; no hay benchmarks que cuantifiquen esta perdida.
- En la prueba de vision reportada, el modelo transcribio el texto "MLX 42" como "MX42", lo que indica riesgo de errores en lectura de texto en imagenes (OCR).
- No se documentan idiomas soportados; no puede asumirse un buen rendimiento multilingue.
- No se documenta longitud de contexto; no es posible planificar tareas que requieran ventanas largas sin verificarlo.
- El formato MLX limita el despliegue a hardware Apple Silicon; en otros entornos debe usarse la variante GGUF.
- No hay informacion sobre sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad.
- El modelo esta orientado a un unico turno de agente ("Single" en el nombre) y a ajuste fino supervisado (SFT); no se documenta soporte de agentes multi-paso ni tool calling.
- El repositorio tiene un volumen de descargas bajo (241) y un solo like, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Variante GGUF del mismo autor: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio GitHub del autor (claude-code-local): https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub del autor: https://github.com/nicedreamzapp
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
