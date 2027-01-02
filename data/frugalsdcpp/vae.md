# FrugalSDCPP/VAE

## Resumen

VAE es un repositorio de pesos de autoencoders variacionales (VAE) para modelos de generación de imágenes, publicado por el proyecto FrugalSDCPP y alojado en Hugging Face. No se trata de un modelo entrenado por este autor: son copias exactas de los VAE originales de terceros, recolectadas en un único lugar para que el programa stable-diffusion.cpp del proyecto FrugalSDCPP funcione con todos sus modelos de imagen sin tener que descargar los archivos por separado.

El repositorio contiene tres archivos safetensors que suman unos 0,84 GB: `ae.safetensors` (0,34 GB, procedente de FLUX.1 schnell de Black Forest Labs), `qwen_image_vae.safetensors` (0,25 GB, procedente de Comfy-Org/Qwen-Image) y `full_encoder_small_decoder.safetensors` (0,25 GB, procedente de FLUX.2 small decoder de Black Forest Labs). Cada archivo sirve para un conjunto distinto de modelos de imagen del ecosistema FrugalSDCPP.

Es relevante ahora porque centraliza la distribución de los componentes de decodificación necesarios para pipelines de difusión en C++, con licencia Apache 2.0 idéntica a la de los originales y verificación mediante `SHA256SUMS`. No es un modelo de lenguaje: es un componente de infraestructura de inferencia de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE (autoencoder variacional) para decodificacion latente de modelos de difusion de imagen |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Detalle de los archivos incluidos:

| Archivo | Tamano | Modelos de destino | Origen |
|---|---|---|---|
| `ae.safetensors` | 0,34 GB | Z-Image Turbo, Boogu Image Turbo, Boogu Edit Turbo | FLUX.1 schnell (Black Forest Labs) |
| `qwen_image_vae.safetensors` | 0,25 GB | Anima Turbo, Krea 2 Turbo, Qwen-Image-Edit 2511 | Comfy-Org/Qwen-Image (Qwen) |
| `full_encoder_small_decoder.safetensors` | 0,25 GB | FLUX.3 Image klein, FLUX.2 klein 9B, Ideogram 4.6 | FLUX.2 Small Decoder (Black Forest Labs) |

## Arquitectura y entrenamiento

Los tres archivos son autoencoders variacionales que codifican y decodifican representaciones latentes de modelos de difusión de imagen. El tercer archivo, `full_encoder_small_decoder.safetensors`, corresponde a una variante con encoder completo y decoder reducido ("small decoder"), según indica su nombre de origen (FLUX.2 Small Decoder). No se dispone de información sobre número de capas, dimensión del espacio latente, factor de compresión temporal ni otros hiperparámetros en la información proporcionada.

El autor declara explícitamente que no ha entrenado ni modificado estos archivos: son copias exactas de los pesos publicados por Black Forest Labs y Qwen/Comfy-Org. Por tanto, no hay datos de entrenamiento, número de tokens, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas nuevas atribuibles a este repositorio. La única aportación del proyecto es la agregación, el empaquetado con licencia y el archivo de checksums `SHA256SUMS`.

## Capacidades

- Decodificación de latentes en imágenes finales para los modelos de imagen listados.
- Codificación de imágenes a latentes cuando el VAE seleccionado lo permite (no se detalla por archivo).
- Selección automática del archivo correcto: el programa elige el VAE adecuado al colocarlo en `models/vae`.
- Integración con el flujo de trabajo de FrugalSDCPP / stable-diffusion.cpp.
- Verificación de integridad mediante `SHA256SUMS`.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües.
- No incluye los VAE de los upscalers SeedVR2 y RelayVSR, que se distribuyen aparte en la página "Upscalers" de FrugalSDCPP.

## Casos de uso

- Inferencia de imagen con stable-diffusion.cpp: descargar el VAE en `models/vae` y dejar que el programa seleccione automáticamente el archivo correspondiente al modelo de difusión, como `ae.safetensors` para Z-Image Turbo.
- Despliegue local de pipelines FLUX en C++: usar `ae.safetensors` para convertir los latentes producidos por FLUX.1 schnell en imágenes PNG finales sin depender de Python ni de frameworks como Diffusers.
- Edición de imágenes con Qwen-Image-Edit 2511: emplear `qwen_image_vae.safetensors` para codificar la imagen de entrada y decodificar el resultado editado.
- Pipeline de generación con FLUX.2 klein 9B o Ideogram 4.6: usar `full_encoder_small_decoder.safetensors` para mantener una huella de memoria menor gracias al decoder reducido.
- Reproducibilidad y auditoría de dependencias: los pesos son copias exactas de los originales con licencia Apache 2.0 y checksums, lo que facilita verificar qué VAE se ha usado en un pipeline de producción.
- Empaquetado de distribución para entornos offline: el repositorio reúne los tres VAE que necesita FrugalSDCPP, simplificando la sincronización de artefactos en despliegues sin acceso a múltiples fuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el mayor archivo ocupa 0,34 GB en almacenamiento, aunque los requisitos de memoria en ejecución dependen de la resolución de imagen y del modelo de difusión asociado.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: los archivos pesan entre 0,25 y 0,34 GB, por lo que caben en memoria en la mayoría de GPU de consumo; no se detalla latencia ni requisito mínimo.
- Opciones de despliegue: stable-diffusion.cpp (mediante FrugalSDCPP), con el VAE colocado en `models/vae`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este componente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Repositorio | Contenido | Tamano total | Licencia | Disponibilidad |
|---|---|---|---|---|
| FrugalSDCPP/VAE | VAE de FLUX.1 schnell, Qwen-Image y FLUX.2 small decoder | 0,84 GB (3 archivos) | Apache 2.0 | Hugging Face |
| [black-forest-labs/FLUX.1-schnell](https://huggingface.co/black-forest-labs/FLUX.1-schnell) | Modelo completo FLUX.1 schnell, incluye su VAE original | no disponible | no disponible en la información | Hugging Face |
| [Comfy-Org/Qwen-Image](https://huggingface.co/Comfy-Org/Qwen-Image/tree/main/split_files/vae) | VAE de Qwen-Image en formato split_files | no disponible | no disponible en la información | Hugging Face |
| [black-forest-labs/FLUX.2-small-decoder](https://huggingface.co/black-forest-labs/FLUX.2-small-decoder) | Decoder reducido de FLUX.2 | no disponible | no disponible en la información | Hugging Face |

La diferencia esencial es que FrugalSDCPP/VAE es un agregador de componentes, mientras que los repositorios originales contienen los modelos completos o los archivos individuales. No se dispone de comparativa de rendimiento entre los VAE.

## Limitaciones y advertencias

- El repositorio no es una versión oficial de los autores originales y no cuenta con su respaldo; el autor lo indica expresamente en la model card.
- Los pesos no han sido modificados ni reentrenados; cualquier comportamiento, sesgo o riesgo de artefactos visuales proviene de los modelos originales de Black Forest Labs y Qwen.
- Licencia Apache 2.0 heredada de los originales; los autores originales aparecen en `NOTICE`. Es necesario revisar las condiciones de uso de cada modelo de imagen al que se asocia el VAE.
- No apto para tareas de lenguaje, código, razonamiento, agentes ni tool calling: es un componente de decodificación visual.
- No incluye los VAE de los upscalers SeedVR2 y RelayVSR, que se distribuyen por separado.
- La información proporcionada no detalla el número exacto de parámetros, cuantizaciones admitidas, requisitos de VRAM ni rendimiento medido.
- Al ser un repositorio de agregación, su utilidad depende de la compatibilidad de cada archivo con el modelo de imagen específico; usar el VAE incorrecto produce resultados incorrectos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FrugalSDCPP/VAE
- Proyecto FrugalSDCPP en GitHub: https://github.com/Rogala/FrugalSDCPP
- FLUX.1 schnell (Black Forest Labs): https://huggingface.co/black-forest-labs/FLUX.1-schnell
- Comfy-Org/Qwen-Image (split_files/vae): https://huggingface.co/Comfy-Org/Qwen-Image/tree/main/split_files/vae
- FLUX.2 small decoder (Black Forest Labs): https://huggingface.co/black-forest-labs/FLUX.2-small-decoder
- Upscalers de FrugalSDCPP (VAE de SeedVR2 y RelayVSR): https://huggingface.co/FrugalSDCPP/Upscalers
