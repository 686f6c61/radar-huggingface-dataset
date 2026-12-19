# infosave/Qwen-Image-Edit-2509-cmf

## Resumen

Qwen-Image-Edit-2509-cmf es una cuantizacion en formato CMF del modelo de edicion de imagenes Qwen-Image-Edit-2509, publicada por el usuario infosave para su uso con cortiq, un runtime nativo en Rust. El paquete incluye en un unico archivo el transformer de difusion cuantizado en Q4TP, el codificador de texto y vision Qwen2.5-VL, el tokenizador, el procesador, el VAE y la configuracion del scheduler.

El modelo resuelve la edicion de imagenes guiada por instrucciones en lenguaje natural (image-to-image), con soporte para CUDA y Vulkan. Su relevancia practica radica en que permite ejecutar el pipeline completo en GPU de consumo: segun la model card, una edicion de 1024x1024 cabe en una tarjeta de 8 GB en CUDA con un pico de 7,4 GB, y en una RTX A5000 de 24 GB completa 8 pasos en 105,8 s con CUDA y 148,1 s con Vulkan.

El repositorio ocupa 30,8 GB y se distribuye bajo licencia Apache-2.0. El autor advierte de que la edicion nativa funciona, pero la validacion de calidad de imagen esta incompleta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (image-to-image) con codificador Qwen2.5-VL y VAE |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4TP (transformer cuantizado); origen Q6_K GGUF |
| Idiomas soportados | en, ru, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | CMF (archivo unico qwen-image-edit-2509-q4tp.cmf y componentes separados) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del transformer de difusion de Qwen-Image-Edit-2509. El archivo unico empaqueta el transformer Q4TP, el codificador de texto y vision Qwen2.5-VL con su tokenizador y procesador, el VAE de Qwen Image y el scheduler. El transformer se convirtio a partir del GGUF Q6_K de QuantStack, mientras que el resto de componentes procede del repositorio original de Qwen.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. En el plano de la inferencia, la version 0.8.80 de cortiq ejecuta todos los bloques del transformer de cada paso en la GPU en una sola llamada, tanto en CUDA como en Vulkan, y tambien mueve a la GPU las convoluciones y la atencion del VAE. La cuantizacion Q4TP reduce el peso del transformer lo suficiente para que el pipeline quepa en tarjetas de 8 GB con CUDA.

## Capacidades

- Edicion de imagenes guiada por prompt (image-to-image) con control de altura, anchura, pasos, CFG, semilla y tamano de referencia.
- Pipeline completo en un solo archivo: transformer, codificador Qwen2.5-VL, tokenizador, procesador, VAE y scheduler.
- Ejecucion nativa en Rust mediante cortiq, con backends CUDA y Vulkan.
- Gestion de memoria configurable con CMF_GPU_VRAM_MB para limitar el uso de VRAM en tarjetas pequenas.
- Uso de componentes separados (transformer.cmf, text_encoder.cmf, vae.cmf, scheduler_config.json) con sobrescritura explicita mediante --text-encoder, --vae y --scheduler.
- Soporte de idiomas en, ru y zh en el prompt.
- No se documentan tool calling, agentes, modo thinking ni capacidades de audio.

## Casos de uso

- Edicion de producto en comercio electronico: anadir o sustituir elementos (por ejemplo, "Add a blue knitted scarf") sobre fotos de catalogo con 1024x1024 de resolucion, usando el archivo unico y un prompt en ingles, ruso o chino.
- Prototipado de retoque fotografico en escritorio: con una GPU de 8 GB en CUDA y CMF_GPU_VRAM_MB=8000 se pueden generar variantes de una imagen en unos 115 s por edicion de 8 pasos.
- Integracion en pipelines de CI o herramientas internas en Rust: cortiq-cli se instala con cargo y se invoca por linea de comandos, lo que facilita automatizar ediciones por lotes con semilla fija.
- Despliegue en entornos sin CUDA: el backend Vulkan permite ejecutar el pipeline en GPUs no NVIDIA, con un coste de 148,1 s por edicion de 8 pasos en una RTX A5000.
- Experimentacion con cuantizacion de modelos de difusion: al derivar de un GGUF Q6_K y ofrecer componentes separados, sirve para comparar calidad y velocidad entre Q4TP y otras variantes.
- Edicion multilingue de imagenes para mercados de habla rusa o china: el codificador Qwen2.5-VL acepta prompts en en, ru y zh sin traduccion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la informacion disponible. La model card solo incluye mediciones de velocidad en una NVIDIA RTX A5000 (24 GB), edicion de 1024x1024, 8 pasos, CFG 4, semilla 7, build de release:

| Backend | Tiempo (8 pasos) | Antes de 0.8.80 |
|---|---|---|
| CUDA (CMF_GPU=cuda) | 105,8 s | 464 s |
| Vulkan (CMF_GPU=1) | 148,1 s | 442,5 s |
| CUDA con CMF_GPU_VRAM_MB=8000 | 115,1 s (pico 7,4 GB) | no disponible |
| CUDA, receta de 40 pasos | 371,6 s | no disponible |

## Requisitos de hardware

- VRAM: el pipeline completo cabe en 8 GB en CUDA con CMF_GPU_VRAM_MB=8000 (pico medido de 7,4 GB); en Vulkan no se indica el minimo.
- GPU recomendadas: NVIDIA RTX A5000 (24 GB) es la referencia medida; cualquier GPU con soporte CUDA 12.x o Vulkan es candidata.
- GPU de consumo: si, en tarjetas de 8 GB o mas con CUDA; el backend CUDA es una feature de compilacion (cargo install cortiq-cli --features cuda) y no viene en los binarios precompilados.
- Despliegue: cortiq 0.8.80 o superior, mediante el comando cortiq imagine con el archivo unico o la carpeta de componentes. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 105,8 s por edicion de 8 pasos en CUDA y 148,1 s en Vulkan sobre RTX A5000; 371,6 s para la receta de 40 pasos en CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-Edit-2509-cmf (esta ficha) | no disponible | no disponible | 105,8 s (8 pasos, CUDA, RTX A5000) | Apache-2.0 | Hugging Face, runtime cortiq |
| Qwen/Qwen-Image-Edit-2509 (base) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| QuantStack/Qwen-Image-Edit-2509-GGUF (Q6_K) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card indica explicitamente que la validacion de calidad de imagen esta incompleta; no hay evaluaciones publicadas de fidelidad o coherencia de las ediciones.
- El backend CUDA requiere compilar con la feature cuda y disponer del driver y las librerias CUDA 12.x; los binarios precompilados no lo incluyen.
- El modelo solo esta disponible para el runtime cortiq; no hay pesos en safetensors, GGUF ni otros formatos estandar en este repositorio.
- Los idiomas documentados para el prompt son en, ru y zh; no se garantiza el comportamiento en castellano.
- El transformer se cuantizo a Q4TP desde un GGUF Q6_K, por lo que puede haber perdida de calidad frente al modelo original; no se cuantifica esa perdida.
- El repositorio tiene 103 descargas y 1 like, por lo que el ecosistema de usuarios y el soporte comunitario son muy reducidos.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de la licencia del modelo base Qwen-Image-Edit-2509.
- No hay informacion sobre sesgos, riesgo de alucinacion visual ni limites de resolucion distintos de los 1024x1024 usados en las pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/Qwen-Image-Edit-2509-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2509
- GGUF de origen: https://huggingface.co/QuantStack/Qwen-Image-Edit-2509-GGUF
- Repositorio cortiq: https://github.com/infosave2007/cmf
- Release de cortiq 0.8.80: https://github.com/infosave2007/cmf/releases/tag/v0.8.80
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
