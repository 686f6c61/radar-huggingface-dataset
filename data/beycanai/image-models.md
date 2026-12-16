# beycanai/image-models

## Resumen

`beycanai/image-models` no es un modelo de IA generativa en sentido estricto, sino un repositorio agregador de pesos para ComfyUI publicado por el usuario beycanai. Reúne en un único paquete de 175,7 GB un conjunto heterogéneo de modelos de difusión para generación y edición de imagen, codificadores de texto (Qwen2.5-VL, Qwen3, Qwen3-VL), VAEs, LoRAs, ControlNets y módulos de upscaling, organizados en carpetas que replican la estructura `models/` de ComfyUI.

Su relevancia es operativa: permite desplegar un entorno completo de generación de imagen con un solo comando (`hf download beycanai/image-models --local-dir ComfyUI/models`) y da soporte a la extensión ComfyUI-BCNodes del mismo autor. Los pesos proceden de repositorios de terceros (Comfy-Org, supermind, lightx2v, alibaba-pai, InstantX, kandinskylab, entre otros) y se distribuyen sin modificar salvo en los casos marcados como *modified*, conservando cada archivo la licencia de su origen.

El repositorio cubre cinco familias: Qwen-Image (generación y edición), Z-Image Turbo, Krea 2, Kandinsky ImageSR 2.0 y MiniMax H3 Image. No incluye pipeline declarado, idiomas ni métricas de rendimiento propias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (agregado de modelos de difusión, codificadores de texto, VAEs, LoRAs y ControlNets) |
| Parámetros totales | No disponible (depende de cada archivo; el repo completo ocupa 175,7 GB) |
| Parámetros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 ConvRot, FP16, BF16, W4A8 GPTQ (en `qwen3.5_9b_w4a8_gptq.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | `other` a nivel de repo; cada archivo mantiene la licencia de su fuente (Apache-2.0, MIT, Krea 2 Community License, MiniMax-H3-Image Community License, entre otras) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: empaqueta artefactos ya entrenados por terceros. Las familias incluidas son:

- **Qwen-Image y Qwen-Image-Edit**: modelos de difusión de Qwen, en variantes `2512` (generación) y `2511` (edición), con pesos INT8 ConvRot, codificador de texto Qwen2.5-VL-7B en INT8 ConvRot, VAE propio y VAE de Wan 2.1 (incluida una versión 2x modificada a bf16), más LoRAs Lightning de 4 pasos y ControlNets Union de alibaba-pai e InstantX.
- **Z-Image Turbo**: modelo de difusión de Tongyi-MAI en INT8 ConvRot, con codificador Qwen3-4B, VAE propio y un parche ControlNet Union 2.1.
- **Krea 2**: versiones `raw` y `turbo` en INT8 ConvRot, codificador Qwen3-VL-4B, y un conjunto amplio de LoRAs (turbo rank 64, referencia de estilo, depth y pose ControlNet, inpainting, edición de identidad y edición general).
- **Kandinsky ImageSR 2.0**: modelo de superresolución en INT8 ConvRot con VAE basado en FLUX.1-schnell.
- **MiniMax H3 Image**: modelo de difusión podado en INT8 ConvRot, codificadores Qwen3-VL-32B y Qwen3.5-9B (este último en W4A8 GPTQ), VAE FP16 y LoRAs.

La innovación técnica destacable es el uso sistemático de cuantización INT8 ConvRot para modelos de difusión y codificadores, que reduce el peso en disco y VRAM frente a FP16/BF16, y los LoRAs Lightning de 4 pasos que permiten inferencia acelerada con pocas iteraciones de muestreo.

## Capacidades

- Generación de imagen texto-a-imagen con Qwen-Image 2512, Z-Image Turbo y Krea 2.
- Edición de imagen con Qwen-Image-Edit 2511 y LoRAs de edición de Krea 2 (identidad, inpainting, edición general).
- Superresolución de imagen con Kandinsky ImageSR 2.0 y upscaling latente 2x de Wan 2.1.
- Control condicional mediante ControlNets Union (Qwen-Image, Z-Image) y ControlNets de profundidad y pose (Krea 2).
- Codificación de prompts multimodales con Qwen2.5-VL-7B, Qwen3-4B, Qwen3-VL-4B, Qwen3-VL-32B y Qwen3.5-9B.
- Generación acelerada en 4 pasos mediante LoRAs Lightning.
- Integración nativa con ComfyUI y con la extensión ComfyUI-BCNodes del autor.
- No se documentan capacidades de tool calling, agentes, audio ni razonamiento multi-paso.

## Casos de uso

- **Generación de imagen en producción con ComfyUI**: descargar el repo completo en `ComfyUI/models` y usar Qwen-Image 2512 o Z-Image Turbo como modelos de difusión con sus codificadores y VAEs ya emparejados, evitando resolver dependencias entre archivos a mano.
- **Edición de imagen con preservación de identidad**: emplear Qwen-Image-Edit 2511 junto con los LoRAs `krea2_identity_edit_v1_2` y `krea2_identity_edit_v2` de Krea 2 para tareas de edición controlada con referencia facial.
- **Iteración rápida en prototipado**: usar los LoRAs Lightning de 4 pasos (Qwen-Image 2512/2511 y Krea 2 turbo) para obtener borradores en pocas iteraciones antes de un refinado final.
- **Control estructural de composición**: aplicar los ControlNets Union de Qwen-Image o los ControlNets de depth y pose de Krea 2 para condicionar la generación a mapas de profundidad o esqueletos OpenPose.
- **Superresolución de material gráfico**: procesar imágenes de baja resolución con Kandinsky ImageSR 2.0 y el upscaler latente 2x de Wan 2.1 para ampliar sin regenerar contenido.
- **Automatización de flujos con nodos propios**: integrar los pesos en ComfyUI-BCNodes, que descarga y usa automáticamente parte de estos archivos, para pipelines reproducibles de generación y edición.
- **Evaluación comparativa de familias**: disponer en un solo repositorio de Qwen-Image, Z-Image, Krea 2, Kandinsky y MiniMax H3 Image para comparar calidad y coste computacional en las mismas condiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma agregada. El repo completo ocupa 175,7 GB en disco; la VRAM depende del modelo cargado. Los pesos INT8 ConvRot reducen el consumo frente a FP16/BF16, pero no se especifican cifras por familia.
- **GPU recomendadas**: no disponible. Por el tamaño de los componentes (codificador Qwen3-VL-32B, difusión MiniMax H3 Image, Qwen-Image), es razonable esperar GPUs de gama alta con 24 GB o más, pero el autor no publica requisitos.
- **Compatibilidad con GPU de consumo**: no confirmada en la documentación; los pesos INT8 ConvRot y los LoRAs de 4 pasos están orientados a reducir coste, pero no se indica qué tarjetas concretas los soportan.
- **Opciones de despliegue**: ComfyUI (estructura de carpetas `models/`), ComfyUI-BCNodes y ComfyUI-ConvRot-ControlNet para los ControlNets INT8 ConvRot. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al tratarse de modelos de difusión y no de LLM.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio es un agregado de pesos de múltiples familias y no publica métricas propias que permitan compararlo con alternativas equivalentes.

## Limitaciones y advertencias

- **Licencias heterogéneas**: el repo declara `license: other`, pero cada archivo conserva la licencia de su fuente. Conviven Apache-2.0, MIT, Krea 2 Community License, MiniMax-H3-Image Community License y licencias de identidad específicas; es obligatorio revisar `licenses/` antes de cualquier uso comercial.
- **Archivos sin licencia declarada**: varios LoRAs de Qwen-Image (`Qwen-Image-Edit-2511-Lightning-4steps-V1.0-bf16`, `bfs_head_v5_2511_original`, `consistence_edit_v2_2509`, `rolescene_blend_2509`) aparecen con licencia `-`, lo que impide determinar sus condiciones de uso.
- **Dependencias de extensiones**: los ControlNets INT8 ConvRot requieren ComfyUI-ConvRot-ControlNet; sin esa extensión no cargan.
- **Tamaño del repositorio**: 175,7 GB dificultan la descarga y el almacenamiento; conviene descargar solo los archivos necesarios mediante filtros de `hf download`.
- **Sin pipeline ni idiomas declarados**: la ficha de Hugging Face no indica pipeline ni idiomas, por lo que no se puede asumir soporte multilingüe de los codificadores sin verificar el modelo de origen.
- **Riesgo de alucinación y sesgos**: no evaluado por el autor; al ser modelos de difusión, los riesgos se refieren a sesgos visuales y contenido generado, no documentados en el repo.
- **Repositorio de terceros**: el autor no entrena los modelos; la calidad y el mantenimiento dependen de las fuentes originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beycanai/image-models
- ComfyUI-BCNodes: https://github.com/0xBeycan/ComfyUI-BCNodes
- ComfyUI-ConvRot-ControlNet: https://github.com/0xBeycan/ComfyUI-ConvRot-ControlNet
- ComfyUI-VAE-Utils: https://github.com/spacepxl/ComfyUI-VAE-Utils
- RoleScene Blend (Civitai): https://civitai.com/models/2142049
