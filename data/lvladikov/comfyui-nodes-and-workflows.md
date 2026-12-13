# lvladikov/ComfyUI-Nodes-and-Workflows

## Resumen

ComfyUI Nodes and Workflows es una colección de flujos de trabajo y nodos personalizados para ComfyUI, publicada por el usuario lvladikov bajo licencia Apache 2.0. No se trata de un modelo de lenguaje en sí, sino de un paquete de integración que agrupa aplicaciones para modelos de imagen (Krea 2, Z-Image), música (MiniMax Music 3) y lenguaje (Image2Text, LLM Chat), junto con el pack de nodos propietario LVNodes que comparten todas ellas. El repositorio actúa como capa de orquestación sobre modelos de terceros, no como pesos entrenados por el autor.

La propuesta técnica más relevante es la ejecución de modelos de lenguaje sobre Apple MLX dentro de ComfyUI, reutilizando los nodos nativos Load CLIP y Generate Text sin modificar el grafo. El autor reporta cifras concretas de rendimiento en Apple Silicon, como Qwen3.8 27B en int4 a 24 tokens/s o Gemma 4 E4B a 66 tokens/s frente a 1,6 tokens/s de la ruta nativa de ComfyUI, además de soporte para modelos de mezcla de expertos que ComfyUI no puede ejecutar por sí mismo.

El proyecto tiene un tamaño de repositorio de 0,0 GB, lo que confirma que no aloja pesos de modelos, sino documentación, nodos y flujos. Con 187 descargas y 21 me gusta en el momento de la consulta, es un proyecto de nicho orientado a usuarios de ComfyUI en macOS y a entusiastas de pipelines generativos multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (paquete de nodos y flujos para ComfyUI); integra modelos de difusion, LLM y musica de terceros |
| Parametros totales | No disponible (el repositorio no contiene pesos propios) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo de lenguaje cargado, p. ej. Qwen3.8 27B o Qwen3.6-35B-A3B) |
| Tipos de cuantizacion | bf16, int8, int6 e int4 mediante los ficheros de ComfyUI; carpetas MLX de mlx-vlm y mlx-lm |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica al repositorio; consume safetensors y formatos de ComfyUI, ademas de carpetas MLX |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de red neuronal propia ni incluye un proceso de entrenamiento. Su función es empaquetar nodos personalizados (LVNodes) que extienden ComfyUI para ejecutar modelos externos: Krea 2 en variantes Turbo y Raw, Z-Image en Turbo y Base, MiniMax Music 3 para generación de canciones con voz y letra, Image2Text basado en la plantilla Qwen3-VL de ComfyUI, y LLM Chat para conversación multi-turno. Cada aplicación se ofrece en tres ediciones: Comfy Cloud, ComfyUI local con PyTorch y Apple MLX.

La innovación técnica destacable es la ruta MLX: los nodos Load CLIP y Generate Text de ComfyUI se ejecutan sobre MLX en Mac, incluyendo imágenes y ficheros int8, int6 e int4 que la ruta nativa reconstruiría capa por capa en cada token o no podría ejecutar en GPU de Apple. El nodo Load LLM (MLX) admite carpetas de modelos de mlx-vlm y mlx-lm, incluidos modelos de mezcla de expertos como Qwen3.6-35B-A3B. El repositorio también documenta decodificación con DFlow MLX y su decodificador de imagen dinac3_96 2.0, LoRAs de destilación (DFlow2 4-step, Krea 2 Turbo 2-step) y upscalers nativos sin modelo como ICBI, además de Kandinsky ImageSR en versión int8 de 2,17 GB.

## Capacidades

- Generación de imágenes texto-a-imagen mediante Krea 2 (Turbo y Raw) y Z-Image (Turbo y Base).
- Generación de música texto-a-música con MiniMax Music 3: canciones completas con voz y letra, o instrumentales.
- Descripción de imágenes (image-to-text) con Qwen3-VL y cualquier LLM de visión que ejecuten ComfyUI o mlx-vlm, con prompt de sistema orientado a reutilizar la respuesta como prompt de texto-a-imagen.
- Chat multi-turno dentro de ComfyUI con streaming, Markdown y diagramas Mermaid, imágenes pegadas que persisten en la conversación y expansión de fragmentos de prompt.
- Herramientas web en el chat (noticias, búsqueda, páginas, imágenes, vídeos, meteorología) con confirmación previa antes de salir a internet.
- Ejecución de modelos de lenguaje sobre Apple MLX desde los nodos nativos de ComfyUI, con soporte de modelos de mezcla de expertos.
- Upscaling de imágenes con Kandinsky ImageSR (x2 y x4 por pasada) y upscalers sin modelo como ICBI.
- Soporte de LoRAs de destilación para reducir pasos de inferencia (4 pasos en DFlow2, 2 pasos en Krea 2 Turbo).

## Casos de uso

- Generación de imágenes en local con ComfyUI: los flujos de Krea 2 y Z-Image permiten producir imágenes desde un grafo completo con notas explicativas de cada entrada, adecuado para equipos que necesitan control fino del pipeline.
- Generación de imágenes en Comfy Cloud: las mismas aplicaciones se ofrecen en la edición cloud, útil para usuarios sin GPU local que quieren reproducir los flujos del autor.
- Aceleración de inferencia de LLM en Mac: con Load LLM (MLX) y los ficheros int4 de ComfyUI, un Qwen3.8 27B se ejecuta a 24 tokens/s en Apple Silicon, lo que hace viable el chat interactivo en un portátil.
- Creación de prompts a partir de imágenes: Image2Text describe una imagen con detalle suficiente para reutilizar la respuesta como prompt de texto-a-imagen, un flujo útil para iterar estilos visuales.
- Composición musical asistida: MiniMax Music 3 genera canciones con letra a partir de una descripción en lenguaje natural, aplicable a prototipos de bandas sonoras o maquetas.
- Chat con herramientas web dentro de ComfyUI: LLM Chat permite conversaciones multi-turno con búsqueda y consulta de páginas, con confirmación antes de cada acceso a red, apropiado para investigación asistida en local.
- Restauración y ampliación de imágenes: Kandinsky ImageSR en versión int8 (2,17 GB) permite upscaling x2 y x4 en GPUs con poca VRAM, con streaming del transformer cuando no cabe en memoria.

## Benchmarks y rendimiento

| Escenario | Modelo | Rendimiento reportado |
|---|---|---|
| Apple MLX, int4 | Qwen3.8 27B | 24 tokens/s |
| Apple MLX | Gemma 4 E4B | 66 tokens/s (frente a 1,6 tokens/s de la ruta nativa de ComfyUI) |
| Apple MLX, MoE | Qwen3.6-35B-A3B | 82 tokens/s |
| Upscaling Kandinsky ImageSR int8 | Transformer de 2,7B | Hasta el doble de rápido en ComfyUI v0.16 o posterior |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El repositorio no requiere VRAM propia; el consumo depende de cada modelo integrado.
- Krea 2, Z-Image y MiniMax Music 3 se ejecutan en ComfyUI local con PyTorch sobre GPU NVIDIA, y en Apple Silicon mediante MLX.
- Kandinsky ImageSR dispone de una versión int8 de 2,17 GB que reduce el uso de VRAM en aproximadamente 2 GB y funciona con los kernels int8 de ComfyUI v0.27 o posterior.
- Los modelos de lenguaje en MLX están pensados para Apple Silicon; el autor cita Qwen3.8 27B int4 y Qwen3.6-35B-A3B como ejemplos ejecutables.
- Opciones de despliegue: ComfyUI local (PyTorch), Comfy Cloud, Apple MLX mediante mlx-vlm y mlx-lm, y nodos propios LVNodes.
- No se dispone de estimaciones de latencia o throughput para los modelos de imagen y música en la información proporcionada.

## Comparativa con modelos similares

| Proyecto | Tipo | Modelos incluidos | Licencia | Disponibilidad |
|---|---|---|---|---|
| lvladikov/ComfyUI-Nodes-and-Workflows | Paquete de nodos y flujos para ComfyUI | Krea 2, Z-Image, MiniMax Music 3, Qwen3-VL, LLM Chat | Apache 2.0 | Hugging Face, Comfy Cloud, ComfyUI local, Apple MLX |
| ComfyUI (nodo nativo) | Interfaz de grafos para modelos generativos | Cualquiera compatible con sus plantillas | GPL-3.0 (no confirmado en la información disponible) | Local y cloud |
| mlx-vlm / mlx-lm | Librerías de inferencia para Apple Silicon | Amplia gama de LLM y VLM | No disponible | Local en macOS |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: no debe evaluarse como un LLM con parámetros y benchmarks propios, sino como software de integración.
- La edición LLM Chat es solo local; Comfy Cloud no puede cargar su vista de chat ni conservar una conversación entre ejecuciones.
- El rendimiento en MLX depende del hardware Apple Silicon y de la cuantización elegida; las cifras de tokens/s son del autor y no han sido verificadas de forma independiente.
- Algunos nodos dependen de versiones concretas de ComfyUI (por ejemplo, v0.27 o posterior para los kernels int8 de Kandinsky ImageSR), lo que puede romper flujos en instalaciones antiguas.
- El proyecto integra modelos de terceros con licencias propias; la licencia Apache 2.0 del repositorio no cubre necesariamente los pesos de Krea 2, Z-Image, MiniMax Music 3 o Qwen3-VL.
- No hay información sobre sesgos, alucinación o cobertura idiomática, ya que el repositorio no documenta esos aspectos.
- El tamaño del repositorio es de 0,0 GB, por lo que los pesos deben descargarse por separado desde sus repositorios originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lvladikov/ComfyUI-Nodes-and-Workflows
- DFlow 2B: https://huggingface.co/data-archetype/dflow_2b
- LoRA DFlow2 4-step: https://huggingface.co/lvladikov/DFlow2-Distill-4steps-eDMD-LADD-LoRA
- LoRA Krea 2 Turbo 2-step: https://huggingface.co/lvladikov/Krea2-Turbo-Distill-2step-LoRA
- Kandinsky ImageSR 2.0 Prune 2.7B: https://huggingface.co/lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B
- SeedVR2 1.4B: https://huggingface.co/lvladikov/SeedVR2-1.4B
- Documentación de nodos DFlow MLX: LVNodes/ComfyUI-DFlow-MLX/README.md
- Documentación de nodos DFlow LoRA: LVNodes/ComfyUI-DFlow-LoRA/README.md
- Documentación de nodos Kandinsky ImageSR: LVNodes/ComfyUI-Kandinsky-ImageSR/README.md
- Documentación de nodos Kandinsky ImageSR MLX: LVNodes/ComfyUI-Kandinsky-ImageSR-MLX/README.md
- Documentación de upscalers nativos: LVNodes/ComfyUI-Native-Upscalers/README.md
- Documentación de Krea 2: Krea-2/README.md
- Documentación de Z-Image: Z-Image/README.md
- Documentación de MiniMax Music 3: Minimax-Music3/README.md
- Documentación de Image2Text: Image2Text/README.md
- Documentación de LLM Chat: LLMChat/README.md
