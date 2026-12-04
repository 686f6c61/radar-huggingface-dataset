# maherjaballi/qasqoosa-image

## Resumen

`maherjaballi/qasqoosa-image` no es un modelo entrenado por su autor, sino un repositorio de empaquetado que reorganiza los pesos publicos de Qwen-Image-Edit-2511 (modelo de edicion de imagen de Qwen/Alibaba) en la estructura de carpetas que espera ComfyUI. El autor declara explicitamente que los ficheros son copias sin modificar de pesos publicados por terceros y que todo el credito corresponde a sus autores originales. El repositorio ocupa 31,0 GB e incluye el UNet de difusion en int8, el codificador de texto Qwen2.5-VL-7B en fp8, el VAE y un LoRA de aceleracion (Lightning, 4 pasos).

Su relevancia es practica: permite a usuarios de ComfyUI desplegar el pipeline completo de edicion de imagen de Qwen-Image-Edit-2511 descargando un unico repositorio, con checksums sha256 verificables y licencia Apache-2.0 en todos los componentes. No aporta pesos nuevos, fine-tuning ni cambios de arquitectura; es un artefacto de distribucion.

Dado que el modelo subyacente es de difusion texto-a-imagen/edicion, esta ficha describe el contenido efectivo del repositorio (pipeline de edicion de imagen) y no un LLM generativo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion (UNet) para edicion de imagen, con codificador de texto Qwen2.5-VL-7B y VAE; empaquetado para ComfyUI |
| Parametros totales | No disponible (el repositorio no declara el numero de parametros del UNet; el codificador de texto es Qwen2.5-VL-7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (UNet, con convrot), fp8 escalado (codificador de texto), bf16 (LoRA), safetensors estandar (VAE) |
| Idiomas soportados | No disponible (el codificador Qwen2.5-VL-7B es multilingue, pero el repositorio no declara idiomas) |
| Licencia | Apache-2.0 (todos los componentes) |
| Formato de pesos | safetensors |

Desglose de ficheros:

| Fichero | Tamano | Origen |
|---|---|---|
| `unet/qwen_image_edit_2511_int8_convrot.safetensors` | 20,499 GB | Comfy-Org/Qwen-Image-Edit_ComfyUI |
| `clip/qwen_2.5_vl_7b_fp8_scaled.safetensors` | 9,385 GB | Comfy-Org/Qwen-Image_ComfyUI |
| `vae/qwen_image_vae.safetensors` | 0,254 GB | Comfy-Org/Qwen-Image_ComfyUI |
| `loras/Qwen-Image-Edit-2511-Lightning-4steps-V1.0-bf16.safetensors` | 0,850 GB | lightx2v/Qwen-Image-Edit-2511-Lightning |

## Arquitectura y entrenamiento

El componente principal es un UNet de difusion correspondiente a Qwen-Image-Edit-2511, la variante de edicion de imagen del modelo Qwen-Image. La edicion se guia mediante un codificador de texto Qwen2.5-VL-7B, lo que aporta comprension conjunta de imagen y texto (vision-language) para interpretar instrucciones sobre la imagen de entrada. El VAE (`qwen_image_vae.safetensors`) se encarga de la codificacion y decodificacion latente. El LoRA Lightning de lightx2v reduce el muestreo a 4 pasos, lo que acelera la inferencia frente al muestreo estandar.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF/DPO o tecnicas de alineacion: el repositorio es un empaquetado y no incluye esos detalles. Tampoco se documentan innovaciones de decodificacion especulativa ni atencion lineal. La unica optimizacion observable es la cuantizacion int8 del UNet (con `convrot`) y fp8 del codificador de texto, orientadas a reducir VRAM en ComfyUI.

## Capacidades

- Edicion de imagen guiada por texto: modifica imagenes de entrada segun instrucciones en lenguaje natural (modelo base Qwen-Image-Edit-2511).
- Comprension vision-lenguaje mediante el codificador Qwen2.5-VL-7B, que permite instrucciones que referencian contenido visual.
- Generacion/acondicionamiento latente mediante VAE para reconstruccion de imagen.
- Muestreo acelerado a 4 pasos gracias al LoRA Lightning.
- Integracion nativa con ComfyUI (estructura de carpetas `unet/`, `clip/`, `vae/`, `loras/`).
- Verificacion de integridad mediante checksums sha256 publicados.
- Soporte de tool calling / function calling: no disponible (no es un LLM de texto).
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponibles como dato declarado; depende del codificador Qwen2.5-VL-7B.
- Modo thinking, vision o audio como LLM: no aplica; la "vision" aqui es comprension de imagen para edicion.

## Casos de uso

- Edicion fotografica asistida por prompt en ComfyUI: cargar una imagen y aplicar instrucciones de edicion (cambio de estilo, sustitucion de objetos) usando el UNet int8 y el VAE incluidos, sin descargar componentes por separado.
- Prototipado rapido de pipelines de edicion de imagen: el repositorio ya trae la estructura de carpetas que ComfyUI espera, lo que reduce el tiempo de configuracion inicial.
- Despliegue en entornos con VRAM limitada: la cuantizacion int8 del UNet y fp8 del codificador reducen el consumo frente a pesos en bf16, adecuado para GPUs de gama alta consumer.
- Generacion acelerada con pocos pasos: el LoRA Lightning a 4 pasos permite iterar rapido en tareas de edicion donde la latencia importa (por ejemplo, previsualizacion interactiva).
- Reproducibilidad y auditoria: los sha256 publicados permiten verificar que los pesos no han sido alterados, util en entornos de investigacion que exigen trazabilidad.
- Base para fine-tuning o experimentacion con LoRA: al ser pesos estandar en safetensors, sirven como punto de partida para entrenar adaptadores propios sobre Qwen-Image-Edit-2511.
- Educacion y demostraciones: permite mostrar un pipeline completo de edicion de imagen multimodal con licencia Apache-2.0 sin dependencias propietarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el UNet int8 ocupa 20,499 GB en disco; el codificador fp8 9,385 GB; el VAE 0,254 GB; el LoRA 0,850 GB. En inferencia, la VRAM necesaria es al menos la suma de los componentes cargados simultaneamente (orientativamente por encima de 24 GB en configuracion completa), aunque ComfyUI puede descargar y recargar modulos segun la politica de offload.
- GPU recomendadas: no disponible como dato oficial; por tamano de pesos, se requieren GPUs con 24 GB o mas (RTX 4090, A100, H100) para cargar el pipeline completo sin offload agresivo.
- Cabe en consumer GPU: previsiblemente en RTX 4090 (24 GB) con gestion de memoria de ComfyUI; en GPUs de 16 GB o menos requeriria offload a RAM/CPU, con impacto en latencia.
- Opciones de despliegue: ComfyUI (destino declarado del empaquetado). Otros runners (Diffusers, vLLM, llama.cpp, Ollama, TGI) no estan documentados para este repositorio.
- Latencia y throughput: no disponibles; el LoRA Lightning a 4 pasos reduce el numero de pasos de muestreo, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `maherjaballi/qasqoosa-image` (empaquetado) | Pipeline de edicion de imagen (Qwen-Image-Edit-2511) | No disponible | No disponible | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen-Image-Edit-2511 (original) | Modelo de edicion de imagen | No disponible en esta informacion | No disponible | Apache-2.0 | Hugging Face (oficial) |
| Comfy-Org/Qwen-Image-Edit_ComfyUI | Empaquetado oficial para ComfyUI | No disponible | No disponible | Apache-2.0 | Hugging Face (oficial) |
| lightx2v/Qwen-Image-Edit-2511-Lightning | LoRA de aceleracion | No disponible | No disponible | Apache-2.0 | Hugging Face |

La diferencia clave frente a los originales es que este repositorio agrega en un solo lugar UNet, codificador, VAE y LoRA con estructura ComfyUI y checksums, mientras que los originales estan separados por componente. No aporta mejoras de rendimiento ni cambios de pesos.

## Limitaciones y advertencias

- No es un modelo original: es un empaquetado de pesos de terceros; cualquier mejora o correccion debe buscarse en los repositorios de origen (Qwen, Comfy-Org, lightx2v).
- Sin benchmarks ni datos de entrenamiento publicados en el repositorio: no se puede evaluar calidad objetiva a partir de esta ficha.
- Sin pipeline declarado en Hugging Face y con 0 descargas y 0 likes: escasa validacion comunitaria.
- Sesgos: no documentados; heredados del modelo base Qwen-Image-Edit-2511, no evaluados aqui.
- Riesgo de alucinacion visual (ediciones no fieles al prompt o artefactos) no cuantificado en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache-2.0 en todos los componentes, lo que permite uso comercial, pero conviene verificar las condiciones de los repositorios originales y de las dependencias de ComfyUI.
- El tamano del repositorio (31,0 GB) exige espacio en disco y ancho de banda considerables; la cuantizacion int8/fp8 puede introducir perdida de calidad frente a bf16.
- Fecha de creacion/actualizacion indicada como 2026-12-01, posterior a la fecha habitual de publicacion; conviene verificar la disponibilidad real de los ficheros antes de integrarlos en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/maherjaballi/qasqoosa-image
- Origen del UNet: https://huggingface.co/Comfy-Org/Qwen-Image-Edit_ComfyUI/blob/f68ace85e60b4a02a323e394253731947657b7d2/split_files/diffusion_models/qwen_image_edit_2511_int8_convrot.safetensors
- Origen del codificador de texto: https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/blob/1f12b17be14c89b026c51a91d67c32f84bb047bc/split_files/text_encoders/qwen_2.5_vl_7b_fp8_scaled.safetensors
- Origen del VAE: https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/blob/1f12b17be14c89b026c51a91d67c32f84bb047bc/split_files/vae/qwen_image_vae.safetensors
- Origen del LoRA Lightning: https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning/blob/107d238d68b8387e32843d0b4a2e24ceb0d3ad86/Qwen-Image-Edit-2511-Lightning-4steps-V1.0-bf16.safetensors
- Modelo original Qwen-Image-Edit-2511: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Modelo original Qwen2.5-VL-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Modelo original Qwen-Image: https://huggingface.co/Qwen/Qwen-Image
