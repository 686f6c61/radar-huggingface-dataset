# grogumaster/omni-image-2.1-q8_0

## Resumen

Omni Image 2.1 Q8_0 es un espejo completo en formato GGUF del modelo de difusion Qwen-Image-2.1, empaquetado por el usuario grogumaster a partir del fine-tune "Uncensored Omni" (omni_v0.2) de ChatR Labs. El repositorio reune todos los componentes necesarios para generar y editar imagenes en local: el transformer DiT cuantizado en Q8_0 (7,16 GiB), el codificador de texto Qwen3-VL-8B-Instruct en Q8_0 (8,11 GiB), el proyector de vision mmproj en F16 (1,08 GiB), el VAE bf16 (0,63 GiB) y dos LoRA Turbo de 4 y 8 pasos.

El modelo resuelve dos tareas: text-to-image a resolucion 1024x1024 y edicion de imagenes. El fine-tune elimina las restricciones de contenido del modelo base, de modo que el paquete puede describirse como un pipeline de difusion multimodal sin censura. Su relevancia practica radica en que empaqueta todo el stack en GGUF y lo distribuye con checksums SHA-256 verificables, lo que permite ejecutarlo en `stable-diffusion.cpp` y ComfyUI sin dependencias de PyTorch. El modelo deriva de la familia Qwen y se publica bajo licencia de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con codificador de texto multimodal Qwen3-VL-8B-Instruct |
| Parametros totales | no disponible (los recuentos de parametros del repositorio no estan verificados) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 para el transformer y el codificador de texto; F16 para el mmproj; bf16 para el VAE; fp32 para los LoRA Turbo |
| Idiomas soportados | no disponible |
| Licencia | transformer, LoRA y VAE: Qwen Research License Agreement (uso no comercial e investigacion); codificador de texto y mmproj: Apache-2.0 |
| Formato de pesos | GGUF (transformer, text encoder, mmproj), safetensors (VAE y LoRA) |

Tamano de cada componente:

| Componente | Ruta | Tamano | SHA-256 (primeros 32 hex) |
|---|---|---|---|
| Transformer DiT | `qwen-image-2.1-omni-v0.2-Q8_0.gguf` | 7,16 GiB | `c69516ebaacf40eb93c42befd1066e89` |
| Codificador de texto | `text_encoders/Qwen3VL-8B-Instruct-Q8_0.gguf` | 8,11 GiB | no disponible |
| Proyector de vision | `text_encoders/mmproj-Qwen3VL-8B-Instruct-F16.gguf` | 1,08 GiB | no disponible |
| VAE | `vae/qwen_image_2.1_vae_bf16.safetensors` | 0,63 GiB | `bb21f7473051e1ac368515dd3f2e15cd` |
| LoRA Turbo 4 pasos | `loras/chatrlabs-omni-turbo-v0.2-4step-fp32.safetensors` | 0,63 GiB | `e578eab5051599d5231ca11e6695386d` |
| LoRA Turbo 8 pasos | `loras/chatrlabs-omni-turbo-v0.2-8step-fp32.safetensors` | 0,63 GiB | `cc3ede9ea9c73f37c599a1de3f19406c` |

## Arquitectura y entrenamiento

El pipeline sigue el patron de flujo rectificado con backbone DiT: un transformer de difusion recibe los embeddings de un codificador de texto multimodal (Qwen3-VL-8B-Instruct) y genera latentes que el VAE decodifica a imagen. Para edicion, el proyector mmproj aporta representaciones visuales al codificador de texto, de modo que las imagenes de referencia entran en el prompt.

El modelo base Qwen-Image-2.1 ha sido ajustado por ChatR Labs (fine-tune omni_v0.2) para eliminar censura de contenido y añadir dos LoRA Turbo que reducen la inferencia a 4 u 8 pasos con CFG 1.0. Composición del dataset de entrenamiento, numero de tokens, uso de RLHF/DPO y detalles del ajuste no están documentados en la información disponible. El repositorio es un espejo sin modificar: no incluye cambios propios respecto al fine-tune de origen.

## Capacidades

- Generación de imagenes text-to-image a 1024x1024 con muestreador Euler (35 pasos, CFG 5,0 por defecto).
- Edición de imagenes: soporta imagenes de referencia mediante `--llm_vision` en `stable-diffusion.cpp`.
- Inferencia acelerada mediante LoRA Turbo: 4 pasos o 8 pasos con CFG 1,0 y fuerza 1,0.
- Codificador de texto multimodal con capacidad de visión (Qwen3-VL-8B-Instruct), necesario para las funciones de edición.
- Variante "uncensored": el fine-tune elimina restricciones de contenido, orientada a generación sin filtros editoriales.
- Integración con ComfyUI y `stable-diffusion.cpp` (formato GGUF nativo y LoRA en safetensors).
- Verificación de integridad por SHA-256 de los archivos principales.
- No disponible: soporte de tool calling, capacidades de audio, modos de razonamiento explícito o pipeline multimodal completo tipo LLM; este modelo no es un modelo de lenguaje de propósito general.

## Casos de uso

- Prototipado local de generacion text-to-image sin GPU de datacenter: el paquete GGUF Q8_0 ejecuta el pipeline completo en `stable-diffusion.cpp` con un total de ~18 GiB de pesos, lo que permite correrlo en una RTX 4090 o incluso en GPUs de 24 GB configurando carga por capas.
- Edicion iterativa de imagenes en un flujo de investigación: el proyector mmproj permite pasar una imagen de referencia y un prompt de edicion para refinar composiciones sin reentrenar.
- Generacion rapida en produccion creativa con LoRA Turbo de 4 pasos: reduce el tiempo por imagen frente a los 35 pasos por defecto y permite generar lotes de pruebas en segundos en una GPU consumer.
- Integracion en ComfyUI para equipos de diseño: los grafos de ComfyUI cargan directamente los LoRA safetensors y el VAE; el codificador de texto GGUF se sustituye por el safetensors de Comfy-Org si se usa el nodo `Load CLIP` estándar.
- Benchmarking de cuantizacion Q8_0 frente a fp16/bf16: al incluir checksums verificables, el repositorio sirve como referencia reproducible para medir perdida de calidad entre precisiones.
- Investigacion sobre modelos sin censura y sus riesgos: el fine-tune omni_v0.2 es un caso de estudio de contenido filtrado frente a no filtrado, útil para trabajo de auditoría de seguridad en modelos generativos.
- Archivado de un pipeline completo en un solo repositorio: las organizaciones que necesitan una instantánea reproducible de todos los pesos y su procedencia (con licencias diferenciadas) pueden usar este espejo como fuente única.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No hay datos de FID, CLIP score, LPIPS, MMLU ni métricas de calidad de imagen en la model card. Las unicas cifras operativas documentadas son la configuracion de inferencia (35 pasos, CFG 5,0 para Omni por defecto; 4 u 8 pasos y CFG 1,0 con Turbo LoRA) y los tamanos de los archivos.

## Requisitos de hardware

- VRAM estimada: los pesos suman ~17,6 GiB (7,16 + 8,11 + 1,08 + 0,63). A esta cantidad hay que sumar la memoria de activaciones del DiT, no cuantificable sin datos, por lo que se recomienda un minimo de 24 GB de VRAM para una ejecucion holgada en una sola GPU.
- GPU recomendadas:
  - Alto rendimiento: H100 (80 GB), A100 (40/80 GB) para generacion por lotes.
  - Rango medio: RTX 4090 / RTX 3090 (24 GB) como opcion practica con todos los pesos en memoria.
  - Consumer extremo: tarjetas de 16 GB solo con descarga por capas de componentes (cargar transformer y VAE, descargar el codificador de texto) o cuantizaciones inferiores no incluidas en este repositorio.
- Uso con LoRA Turbo: 4 o 8 pasos con CFG 1,0 reduce la VRAM de activaciones al no requerir doble pasada de CFG.
- Opciones de despliegue: `stable-diffusion.cpp` (`sd-cli`) con flags `--diffusion-model`, `--llm`, `--llm_vision` y `--vae`; ComfyUI (usando el codificador safetensors de Comfy-Org para nodos `Load CLIP`); servidor de inferencia tipo `stable-diffusion.cpp` server para API local.
- Latencia y throughput: no disponibles; dependen de la GPU y del numero de pasos (35 por defecto frente a 4 u 8 con Turbo LoRA, reduccion teorica de ~4-8x en coste de difusion).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omni Image 2.1 Q8_0 (este repo) | DiT + Qwen3-VL-8B + VAE, fine-tune uncensored | ~17,6 GiB totales | GGUF + safetensors | Qwen Research (transformer/VAE/LoRA), Apache-2.0 (encoder) | Hugging Face, 0 descargas, 0 likes |
| chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized (omni_v0.2) | Mismo modelo original | no disponible | no disponible | Qwen Research | Repositorio de origen del fine-tune |
| Qwen/Qwen-Image-2.1 (base) | DiT + encoder oficial, sin fine-tune | no disponible | no disponible | Qwen Research | Repositorio oficial Qwen |
| Comfy-Org/Qwen-Image-2.1 | Empaquetado para ComfyUI (VAE y encoder safetensors) | no disponible | safetensors | Qwen Research | Repositorio Comfy-Org |

No se dispone de datos comparativos de calidad (benchmarks de imagen) para ninguna de las alternativas en la informacion proporcionada. Las diferencias verificables son de empaquetado y licencia: este repositorio es el único que distribuye todos los componentes en GGUF con checksum SHA-256, mientras que los demás ofrecen los pesos en otros formatos o como origen del fine-tune.

## Limitaciones y advertencias

- Licencia: el transformer, los LoRA Turbo y el VAE estan bajo Qwen Research License Agreement, que restringe el uso comercial y lo limita a investigacion. El codificador de texto y el mmproj son Apache-2.0, lo que crea una licencia mixta que hay que respetar por componente.
- Variante uncensored: el fine-tune omni_v0.2 elimina filtros editoriales; es responsabilidad del usuario aplicar moderacion, controles de contenido y cumplimiento legal antes de publicar o servir las imagenes.
- Calidad y sesgos: no hay evaluación de sesgos ni de fidelidad al prompt documentada; el fine-tune no tiene benchmarks publicados.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la ficha, publicado y actualizado el mismo dia; conviene validar los checksums SHA-256 antes de confiar en los pesos.
- Componentes desconocidos: no se documenta la longitud de contexto del codificador de texto ni los idiomas soportados.
- Riesgo de alucinacion visual: como cualquier modelo de difusion text-to-image, puede generar detalles plausibles pero falsos (texto legible dentro de la imagen, anatomia, logotipos); requiere revisión humana en usos concretos.
- ComfyUI: el codificador GGUF no es compatible con el nodo `Load CLIP` estándar; la documentación indica usar el safetensors de Comfy-Org en su lugar, lo que introduce un segundo archivo y una segunda procedencia.
- Resolucion: los valores documentados son 1024x1024; no se indican soportes para resoluciones superiores.
- Parametros no verificados: el recuento de parametros del repositorio no esta verificado y no debe usarse para inferir VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/grogumaster/omni-image-2.1-q8_0
- Modelo base oficial: https://huggingface.co/Qwen/Qwen-Image-2.1
- Codificador de texto (GGUF oficial): https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct-GGUF
- Fine-tune Omni v0.2 de ChatR Labs: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/tree/main/omni_v0.2
- Paquete para ComfyUI: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- Repositorio intermedio (VAE y Turbo Quantized): https://huggingface.co/abenzerps/Qwen-Image-2.1-Turbo-Quantized
- Licencia Qwen Research: https://huggingface.co/grogumaster/omni-image-2.1-q8_0/blob/main/LICENSE
- Aviso de atribucion: https://huggingface.co/grogumaster/omni-image-2.1-q8_0/blob/main/Notice
