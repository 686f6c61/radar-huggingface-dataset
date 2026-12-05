# goodmai/Qwen3.5-9B-8bit

## Resumen

Qwen3.5-9B-8bit es una cuantizacion en 8 bits del modelo Qwen3.5-9B, desarrollado originalmente por el equipo Qwen de Alibaba. El repositorio publicado por el usuario goodmai contiene una conversion al formato MLX (orientado a Apple Silicon) del modelo multimodal de 9.400 millones de parametros, derivada a su vez de la version de mlx-community. Se trata de un modelo image-text-to-text, es decir, capaz de procesar imagenes y texto de forma conjunta, con pesos en safetensors y licencia Apache 2.0.

El modelo resuelve tareas de comprension y generacion multimodal: descripcion de imagenes, respuesta a preguntas sobre contenido visual y conversacion multi-turno con soporte de imagenes. Su relevancia practica radica en que permite ejecutar un modelo multimodal de casi 10.000 millones de parametros en hardware Apple Silicon mediante el framework MLX, sin necesidad de GPU dedicada ni de Python en el caso del ecosistema Basalt que promociona el autor.

La ficha se basa en los metadatos del repositorio y en la model card disponible. No se han publicado datos de contexto, idiomas soportados ni resultados de benchmarks en la informacion proporcionada, por lo que esos campos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 |
| Parametros totales | 9.409.813.744 (9,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (unica variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-9B-Base, un transformer de la familia Qwen3.5 con capacidad multimodal (entrada de imagen y texto). El repositorio goodmai/Qwen3.5-9B-8bit es una conversion a MLX realizada con mlx-vlm version 0.3.12 a partir de mlx-community/Qwen3.5-9B-8bit, que a su vez deriva de Qwen/Qwen3.5-9B. La cuantizacion a 8 bits reduce el peso del repositorio a 10,4 GB, lo que facilita su carga en memoria unificada de equipos Apple Silicon.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se detallan innovaciones tecnicas especificas de la arquitectura (atencion, decodificacion especulativa, etc.) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y respuesta a preguntas sobre contenido visual (pipeline image-text-to-text).
- Descripcion de imagenes, tal como ilustra el ejemplo de la model card.
- Integracion con el ecosistema MLX para inferencia en Apple Silicon.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion automatica de imagenes: el modelo puede recibir una imagen y generar una descripcion textual, tal como muestra el ejemplo oficial con `mlx_vlm.generate` y el prompt "Describe this image.".
- Asistentes conversacionales con soporte visual en macOS: mediante Basalt v0.11.0 o `basalt serve --model goodmai/Qwen3.5-9B-8bit --rest` se puede desplegar un chat local que acepte imagenes y texto en equipos Apple Silicon.
- Prototipado de aplicaciones multimodales en local: al estar en formato MLX y pesar 10,4 GB, permite iterar en un Mac sin depender de servicios en la nube.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, diagramas o fotografias en flujos de trabajo de investigacion, siempre que el contexto lo permita (longitud no publicada).
- Educacion y demostraciones: ejecucion de un modelo multimodal de ~9,4 mil millones de parametros en portatiles Apple para talleres y pruebas de concepto.
- Evaluacion comparativa de cuantizaciones: sirve como referencia de 8 bits frente a otras variantes del mismo modelo base para medir perdida de calidad y consumo de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 10,4 GB en pesos de 8 bits; se recomienda al menos 12-16 GB de memoria unificada para cargar el modelo con margen para el contexto y las imagenes.
- GPU recomendadas: el formato es MLX, orientado a Apple Silicon (chips M1, M2, M3, M4 y superiores). No se indica soporte nativo para GPU NVIDIA en este repositorio.
- Cabe en consumer hardware: si, en equipos Apple Silicon con memoria unificada suficiente (preferiblemente 16 GB o mas).
- Opciones de despliegue: mlx-vlm (Python) y Basalt v0.11.0 (macOS, Swift, sin Python). vLLM, llama.cpp, Ollama o TGI no se mencionan como soportados para este repositorio concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| goodmai/Qwen3.5-9B-8bit | 9,4 mil millones | no disponible | MLX safetensors 8 bits | Apache 2.0 | Conversion MLX para Apple Silicon |
| mlx-community/Qwen3.5-9B-8bit | 9,4 mil millones | no disponible | MLX 8 bits | Apache 2.0 | Origen upstream de esta conversion |
| Qwen/Qwen3.5-9B | 9,4 mil millones | no disponible | safetensors | Apache 2.0 | Modelo original multimodal |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion a 8 bits: puede presentar una ligera perdida de calidad frente al modelo original en tareas sensibles.
- Formato MLX: no es directamente compatible con stacks de inferencia para GPU NVIDIA (vLLM, TGI) sin conversion adicional.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- Longitud de contexto e idiomas soportados no documentados: riesgo de comportamiento inesperado en conversaciones largas o en idiomas distintos del ingles.
- El repositorio tiene muy pocas descargas (121) y cero likes, lo que sugiere escasa validacion por parte de la comunidad.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar la licencia del modelo base Qwen3.5-9B enlazada en la model card antes de un despliegue en produccion.
- La model card esta mayoritariamente en ruso e ingles y remite al modelo original para detalles; la documentacion propia es minima.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goodmai/Qwen3.5-9B-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Modelo original referenciado: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Origen upstream MLX: https://huggingface.co/mlx-community/Qwen3.5-9B-8bit
- Basalt (repositorio): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Basalt (web): https://bas-alt.vercel.app
- Demo de ejecucion: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3.5-9B-8bit&role=chat
