# dgrauet/vecshape-mlx

## Resumen

dgrauet/vecshape-mlx es una conversión al formato MLX del modelo VecShape (wushuang98/VecShape), realizada por el usuario dgrauet mediante la herramienta mlx-forge. VecShape es un modelo generativo de imágenes basado en un Diffusion Transformer (DiT) con un decodificador VAE, orientado a la generación de formas vectoriales (SVG) a partir de imágenes de entrada. La conversión está optimizada para ejecutarse en Apple Silicon.

El repositorio incluye los pesos del DiT en float16 (con vectores de normalización en float32) y el decodificador VAE en float32, con un tamaño total de 9,9 GB en formato safetensors. Los componentes auxiliares del pipeline original, como el codificador de imágenes DINOv2 (facebook/dinov2-large) y el eliminador de fondo BiRefNet (ZhengPeng7/BiRefNet), no están incluidos y deben descargarse por separado.

La relevancia de esta conversión radica en que permite ejecutar un pipeline de generación vectorial en hardware Apple Silicon mediante MLX, sin depender de CUDA ni de infraestructura en la nube. La licencia MIT facilita su uso comercial e integración en herramientas de diseño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) + decodificador VAE |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | float16 (DiT Linear), float32 (vectores de normalización y VAE) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de un Diffusion Transformer (DiT), un transformer utilizado como red de denoising en un proceso de difusión, acoplado a un decodificador VAE que reconstruye la salida. Los pesos del DiT almacenan las capas Linear en float16 y los vectores de normalización en float32, replicando el estado del pipeline original tras la carga; el VAE se mantiene en float32. El repositorio incluye ficheros de configuración específicos (dit_config.json, vae_decoder_config.json, model_index.json y split_model.json) que describen la estructura y la partición del modelo.

El pipeline completo requiere dos componentes externos no incluidos en este repositorio: el codificador de imágenes DINOv2-large (facebook/dinov2-large) y el eliminador de fondo BiRefNet (ZhengPeng7/BiRefNet). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Existe un proyecto relacionado, Direct3D-V3 1.1, que actúa como etapa de refinamiento.

## Capacidades

- Generación de formas vectoriales (SVG) a partir de imágenes de entrada, mediante un pipeline de difusión con DiT y VAE.
- Procesamiento de imágenes de entrada con eliminación de fondo (requiere BiRefNet externo) y codificación visual (requiere DINOv2-large externo).
- Ejecución nativa en Apple Silicon mediante MLX.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Conversión de logotipos e iconos a SVG: el pipeline toma una imagen rasterizada, elimina el fondo con BiRefNet, codifica la imagen con DINOv2 y genera formas vectoriales mediante el DiT, lo que permite obtener activos escalables para diseño web y editorial.
- Vectorización de ilustraciones para impresión: a partir de bocetos o imágenes de referencia se generan trazados vectoriales que pueden editarse en herramientas de diseño, evitando la pérdida de calidad al escalar.
- Automatización de flujos de diseño en macOS: al ejecutarse con MLX en Apple Silicon, el modelo puede integrarse en scripts locales de un equipo de diseño sin depender de servicios en la nube.
- Prototipado rápido de activos gráficos: la generación de SVG permite iterar sobre formas y contornos antes de pasar a producción, con un coste computacional local.
- Refinamiento de geometría vectorial: combinado con la etapa de refinamiento Direct3D-V3 1.1, el modelo puede producir formas más limpias y ajustadas a la referencia de entrada.
- Investigación en generación vectorial: al ser una conversión abierta con licencia MIT, sirve como base para experimentar con variantes del pipeline de difusión para formas vectoriales en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 9,9 GB en disco (DiT 7,01 GB en float16 y VAE 2,22 GB en float32); en inferencia se requiere memoria unificada suficiente para cargar ambos componentes más las activaciones, además de los modelos externos DINOv2-large y BiRefNet.
- GPU recomendadas: hardware Apple Silicon con memoria unificada amplia (por ejemplo, chips de la familia M con 16 GB o más); no está diseñado para GPU NVIDIA, al usar MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPU de consumo NVIDIA.
- Opciones de despliegue: MLX mediante el proyecto VecShape-mlx (https://github.com/dgrauet/VecShape-mlx); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Formato | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| dgrauet/vecshape-mlx | DiT + VAE | safetensors (MLX) | MIT | Apple Silicon (MLX) | Conversión de VecShape; requiere DINOv2 y BiRefNet externos |
| wushuang98/VecShape | DiT + VAE | no disponible | no disponible | no disponible | Modelo base original |
| dgrauet/direct3d-v3-1.1-mlx | no disponible | safetensors (MLX) | no disponible | Apple Silicon (MLX) | Etapa de refinamiento relacionada, no equivalente |

No se dispone de información sobre otros modelos comparables de generación vectorial en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni mantiene conversaciones; su uso está restringido a generación de formas vectoriales a partir de imágenes.
- Dependencias externas obligatorias: el pipeline no funciona de forma aislada sin DINOv2-large y BiRefNet, que deben descargarse por separado.
- Plataforma restringida: los pesos están en formato MLX y requieren Apple Silicon; no son directamente utilizables en CUDA.
- Riesgo de alucinación visual: como modelo generativo, puede producir formas que no correspondan fielmente a la imagen de entrada.
- Licencia MIT: permite uso comercial, pero conviene verificar las licencias de los componentes externos (DINOv2 y BiRefNet) antes de distribuirlos en producción.
- No se dispone de información sobre sesgos, límites de resolución de entrada ni restricciones de idioma.

## Enlaces

- Hugging Face: https://huggingface.co/dgrauet/vecshape-mlx
- Modelo base: https://huggingface.co/wushuang98/VecShape
- Repositorio VecShape-mlx: https://github.com/dgrauet/VecShape-mlx
- Herramienta de conversión mlx-forge: https://github.com/dgrauet/mlx-forge
- Código upstream VecShape: https://github.com/DreamTechAI/VecShape
- Direct3D-V3 1.1 (etapa de refinamiento): https://huggingface.co/dgrauet/direct3d-v3-1.1-mlx
