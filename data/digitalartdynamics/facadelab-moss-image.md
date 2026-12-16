# digitalartdynamics/facadelab-moss-image

## Resumen

`digitalartdynamics/facadelab-moss-image` es un repositorio espejo (mirror) publicado por Digital Art Dynamics que contiene copias byte a byte idénticas de los ficheros de terceros que su aplicación FacadeLab Studio descarga para ejecutar el modelo de generación de imágenes MOSS-Image. No es un lanzamiento oficial de ninguno de los proyectos upstream ni cuenta con su respaldo, y el propio autor lo indica explícitamente en la model card.

El repositorio agrupa seis carpetas correspondientes a otros tantos repositorios de Hugging Face fijados a revisiones concretas: los pesos de difusión de MOSS-Image SFT convertidos a int8 ConvRot por Comfy Org, el text encoder Qwen3.5-9B también en int8 ConvRot, el VAE de FLUX.2 empaquetado por Comfy Org, una LoRA DMD2 de 8 pasos de lodestones/Kromoss, dos LoRAs de control (Canny y depth) de thedeoxen, y los ficheros de configuración y tokenizer del modelo SFT original de OpenMOSS. El tamaño total del repositorio es de 17,3 GB y cada fichero conserva el sha256 de su original upstream, sin modificaciones.

Su relevancia es práctica: permite reproducir de forma verificable el conjunto exacto de artefactos que necesita un pipeline de generación de imágenes basado en MOSS-Image con aceleración int8 y control espacial, con trazabilidad criptográfica de cada peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio espejo de artefactos; el pipeline subyacente combina modelo de difusión MOSS-Image, text encoder Qwen3.5-9B y VAE FLUX.2) |
| Parametros totales | No disponible (el fichero de difusión int8 ocupa 5.413.698.958 bytes; el text encoder int8, 9.748.121.532 bytes) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 ConvRot (pesos de difusión y text encoder); LoRAs en safetensors sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con ficheros NOTICE adicionales en las LoRAs de thedeoxen) |
| Formato de pesos | safetensors (pesos de difusión, text encoder, VAE y LoRAs); JSON y Jinja para configuración, tokenizer y chat template |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna de MOSS-Image; se limita a distribuir artefactos. Por los ficheros incluidos se deduce un pipeline de difusión texto-a-imagen compuesto por un modelo de difusión MOSS-Image SFT (convertido a int8 ConvRot por Comfy Org a partir del original de OpenMOSS), un text encoder Qwen3.5-9B (también int8 ConvRot, propiedad de Alibaba Cloud), un VAE FLUX.2 de Black Forest Labs cuyos pesos equivalen al VAE Apache-2.0 de FLUX.2-klein-4B, y una LoRA DMD2 de 8 pasos de lodestones/Kromoss para destilación y aceleración de la inferencia.

Además se incluyen dos LoRAs de control de thedeoxen, una para Canny y otra para depth, de 290.254.336 bytes cada una, que permiten condicionar la generación a mapas de bordes o de profundidad. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de imágenes texto-a-imagen mediante el pipeline MOSS-Image SFT.
- Inferencia acelerada en 8 pasos gracias a la LoRA DMD2 incluida.
- Control espacial condicional mediante LoRAs de Canny (bordes) y depth (profundidad).
- Codificación de prompts de texto con Qwen3.5-9B como text encoder.
- Decodificación latente a píxel con el VAE FLUX.2.
- Verificación de integridad de cada artefacto mediante sha256 publicado.
- No disponible: soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües documentadas o modos de visión.

## Casos de uso

- Reproducibilidad de pipelines de generación de imágenes: un equipo puede fijar el conjunto exacto de pesos y configuraciones que usa FacadeLab Studio y verificar cada fichero con su sha256 antes de desplegarlo en producción.
- Generación de imágenes con control de bordes: usando la LoRA de Canny junto al modelo de difusión int8 se pueden producir imágenes que respetan la silueta de un boceto o fotografía de referencia, útil en diseño de producto y arquitectura.
- Generación condicionada por profundidad: la LoRA de depth permite mantener la estructura espacial de una escena, adecuada para previsualización de escenarios y composición de fondos.
- Prototipado rápido en 8 pasos: la LoRA DMD2 reduce el número de pasos de muestreo, lo que facilita iteraciones rápidas en herramientas de diseño asistido.
- Despliegue en ComfyUI: los nombres y la estructura de carpetas (`diffusion_models`, `text_encoders`, `vae`) coinciden con las convenciones de ComfyUI, por lo que el repositorio sirve como paquete listo para cargar en ese entorno.
- Auditoría de licencias en entornos corporativos: al incluir LICENSE y NOTICE de cada upstream y las revisiones exactas, permite revisar el cumplimiento de Apache-2.0 antes de uso comercial.
- Archivado a largo plazo: al ser un espejo con hashes, sirve como copia de seguridad frente a la desaparición o modificación de los repositorios originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el conjunto completo de pesos suma 17,3 GB en disco; en memoria, el modelo de difusión int8 (5,4 GB), el text encoder int8 (9,7 GB), el VAE (0,34 GB) y las LoRAs (1,19 GB la DMD2 y 0,29 GB cada una de control) requieren del orden de 16-17 GB de VRAM si se cargan simultáneamente, aunque el text encoder puede descargarse tras codificar el prompt para reducir el pico.
- GPU recomendadas: tarjetas con 24 GB de VRAM o más (RTX 4090, RTX 3090, A10G, L40S, A100, H100) para cargar el pipeline completo sin offloading.
- Cabe en consumer GPU: sí, en GPUs de 24 GB como la RTX 4090 o la RTX 3090, y potencialmente en GPUs de 16 GB si se descarga el text encoder tras la codificación del prompt.
- Opciones de despliegue: ComfyUI (estructura de carpetas compatible), y en general cualquier runtime que cargue safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un pipeline de difusión.
- Latencia y throughput: no disponibles; la LoRA DMD2 sugiere inferencia en 8 pasos, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| digitalartdynamics/facadelab-moss-image | Espejo de artefactos de difusión | 17,3 GB en repo | No disponible | Apache-2.0 | Hugging Face (este repo) |
| OpenMOSS-Team/MOSS-Image-SFT | Modelo de difusión original | No disponible | No disponible | Apache-2.0 | Hugging Face (upstream) |
| Comfy-Org/MOSS-Image | Conversión int8 ConvRot | No disponible | No disponible | Apache-2.0 | Hugging Face (upstream) |
| black-forest-labs/FLUX.2-klein-4B | Modelo de difusión (solo VAE compartido) | No disponible | No disponible | Apache-2.0 (VAE) | Hugging Face |

La comparativa se limita a los upstreams citados en la model card, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de MOSS-Image en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio no es un lanzamiento oficial: es un espejo de terceros sin respaldo de OpenMOSS, Comfy Org, Qwen, Black Forest Labs, lodestones ni thedeoxen.
- No se documentan sesgos del modelo subyacente; al ser un espejo, tampoco se documentan riesgos de alucinación en generación de imágenes (artefactos visuales, incoherencias) más allá de lo que corresponda al modelo original.
- No se especifican idiomas soportados ni longitud de contexto del text encoder.
- La licencia Apache-2.0 permite uso comercial, pero las LoRAs de thedeoxen incluyen ficheros NOTICE que deben conservarse; el VAE de FLUX.2 proviene de Black Forest Labs y su licencia aplicable es la del proyecto original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso ni de validación independiente.
- Al ser un espejo fijado a revisiones concretas, no recibirá actualizaciones de los upstreams; cualquier corrección o mejora deberá obtenerse de los repositorios originales.
- El tamaño de 17,3 GB implica requisitos de almacenamiento y ancho de banda considerables para su descarga y despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/digitalartdynamics/facadelab-moss-image
- Upstream Comfy-Org/MOSS-Image: https://huggingface.co/Comfy-Org/MOSS-Image
- Upstream lodestones/Kromoss: https://huggingface.co/lodestones/Kromoss
- Upstream thedeoxen/MOSS-Image-canny-control-lora: https://huggingface.co/thedeoxen/MOSS-Image-canny-control-lora
- Upstream thedeoxen/MOSS-Image-depth-control-lora: https://huggingface.co/thedeoxen/MOSS-Image-depth-control-lora
- Upstream OpenMOSS-Team/MOSS-Image-SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Upstream Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Upstream black-forest-labs/FLUX.2-klein-4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
