# EvolMonkey/Sakura-Qwen-Image-2.1-Turbo-Uncensored-mflux-4bit

## Resumen

Sakura-Qwen-Image-2.1-Turbo-Uncensored-mflux-4bit es una distribucion cuantizada a 4 bits del modelo de generacion de imagenes Qwen-Image-2.1-Turbo, empaquetada en el formato de directorios que carga la libreria mflux (basada en MLX) para ejecutarse en Apple Silicon. La publica el usuario EvolMonkey en Hugging Face como trabajo independiente, sin respaldo de Alibaba/Qwen, webmp3 ni Osaurus. Su proposito es ofrecer en macOS y hardware de Apple una version del pipeline Turbo de Qwen-Image con el codificador de texto modificado para reducir rechazos ("uncensored" o "abliterated"), manteniendo el modelo de imagen original.

El repositorio pesa 10,6 GB e incluye un codificador de texto Qwen3-VL-8B cuantizado a 4 bits, junto con el transformer, el VAE, el processor y el scheduler del modelo base Qwen/Qwen-Image-2.1-Turbo tambien a 4 bits. No es un modelo de lenguaje, sino un pipeline de difusion texto-a-imagen y edicion con imagen de referencia. Su relevancia actual radica en que permite inferencia local en un Mac con 16 GB de memoria unificada, segun las mediciones del autor.

Se distribuye bajo licencia Qwen Research Agreement, restringida a investigacion y evaluacion, explicitamente no comercial y marcada como no apta para todas las audiencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion (Qwen-Image-2.1-Turbo) con codificador de texto Qwen3-VL-8B, transformer de imagen, VAE, processor y scheduler |
| Parametros totales | No disponible (el codificador de texto es Qwen3-VL-8B; el resto de componentes no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX/mflux) |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (Qwen Research License Agreement), solo investigacion y evaluacion, no comercial |
| Formato de pesos | safetensors (estructura de directorios mflux: text_encoder, transformer, vae, processor, scheduler, model_index.json) |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado de Qwen/Qwen-Image-2.1-Turbo. La parte de imagen (transformer, VAE, processor, scheduler y model_index.json) se copia sin cambios desde OsaurusAI/Qwen-Image-2.1-Turbo-mflux-4bit, que ya estaba a 4 bits. El codificador de texto es Qwen3-VL-8B, tomado de Sakura-TextEncoder-Qwen3VL-8B-Uncensored-bf16.safetensors (sha256 998df88a…e820d), donde webmp3 aplico ediciones de pesos para reducir rechazos, y despues cuantizado a 4 bits con mflux 0.25.0.

La modificacion del codificador respecto al modelo base afecta a 153 de los 1440 tensores almacenados: las proyecciones de salida de atencion y las proyecciones down del MLP de las capas 4 a 35. No se aportan datos sobre corpus de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO. El modelo base Turbo esta disenado para inferencia en 8 pasos con guia (guidance) de 1.0, lo que reduce coste computacional frente a pipelines de mas pasos.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image).
- Edicion de imagen con una o varias imagenes de referencia (image-to-image y image-editing), gracias a que el repositorio incluye el codificador de vision.
- Inferencia en 8 pasos con guidance 1.0 en el modo Turbo.
- Ejecucion en Apple Silicon mediante mflux y MLX.
- Reduccion de rechazos en el codificador de texto respecto al encoder oficial, segun la edicion de pesos de webmp3.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni audio.
- Multiples idiomas: no disponible.

## Casos de uso

- Generacion de ilustraciones de estilo anime en local en Mac: el pipeline Turbo con 8 pasos permite producir imagenes en menos de tres minutos en un Mac mini M4 de 16 GB, util para artistas y prototipado rapido.
- Edicion de imagenes con referencia: el codificador de vision incluida permite pasar una imagen de referencia y aplicar transformaciones manteniendo coherencia de contenido, segun la prueba de edicion con una referencia del autor.
- Experimentacion de investigacion sobre edicion de pesos y seguridad: al conocerse exactamente que tensores difieren del base (153 de 1440 en capas 4-35), es un objeto de estudio para analizar efectos de ediciones de pesos en modelos multimodales.
- Prototipado de pipelines de generacion en macOS: desarrolladores que quieran validar flujos mflux antes de desplegar en GPUs NVIDIA pueden usar esta build 4-bit como referencia funcional.
- Generacion de composiciones controladas con prompt neutrales: las pruebas del autor cubren layouts con rotulos, multiples personas con ropa especifica, lo que indica capacidad para seguir instrucciones de composicion espacial en pruebas sencillas.
- Evaluacion comparativa de cuantizacion: comparar la salida a 4 bits en MLX con las GGUF de Sakura para stable-diffusion.cpp y ComfyUI, util en estudios de calidad de cuantizacion.
- Docencia y demostraciones sobre difusion local: el requisito de 16 GB permite montar demos en equipos Mac sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni metricas de FID/CLIP para imagen). El autor reporta unicamente tiempos y consumo de memoria:

| Prueba | Configuracion | Resultado |
|---|---|---|
| Nueva imagen 1 | Mac mini M4 16 GB, 1152x768, 8 pasos | 143 s |
| Nueva imagen 2 | misma configuracion | 151 s |
| Edicion con una referencia | misma configuracion | 199 s |
| Memoria pico | misma configuracion | 7,9 a 9,1 GiB |
| Tensores modificados del text encoder | frente al encoder 4-bit stock | 153 de 1440 (capas 4 a 35) |

No se testeo el efecto del encoder editado en prompt restringidos; el autor aclara que las cifras de rechazo de la tarjeta de Sakura se refieren al encoder usado como modelo de chat.

## Requisitos de hardware

- Peso del repositorio: 10,6 GB en disco; el codificador de texto representado aparte es de 9,9 GB.
- Memoria pico medida: 7,9-9,1 GiB en Mac mini M4 de 16 GB con pesos cargados por peticion y liberando el encoder tras el prompt.
- GPU recomendadas: hardware Apple Silicon con MLX (series M1-M4). No se documentan pruebas en A100, H100 ni RTX 4090.
- Compatibilidad con consumer GPU NVIDIA: no disponible (esta build es MLX/mflux y no lee GGUF).
- Despliegue: solo con mflux (probarado con 0.25.0) mediante el comando `mflux-generate-qwen-2.1-edit`; para ComfyUI o stable-diffusion.cpp habria que usar las GGUF del repo de Sakura, no esta build.
- Latencia y throughput: 143-151 s por imagen nueva y 199 s por edicion en M4 de 16 GB, con carga de pesos por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| EvolMonkey/Sakura-Qwen-Image-2.1-Turbo-Uncensored-mflux-4bit | no disponible (encoder 8B + transformer) | no disponible | 143-199 s en M4 16 GB | qwen-research, solo investigacion | safetensors/mflux 4-bit |
| webmp3/Sakura-Qwen-Image-2.1-Turbo-Uncensored-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF |
| OsaurusAI/Qwen-Image-2.1-Turbo-mflux-4bit | no disponible | no disponible | no disponible | no disponible | safetensors/mflux 4-bit |
| Qwen/Qwen-Image-2.1-Turbo | no disponible | no disponible | no disponible | no disponible | no disponible |

Comparativa parcial por falta de datos: esta build coincide con Osaurus en la parte de imagen y difiere en el text encoder editado; frente a Sakura GGUF, cambia el formato y el metodo de carga (MLX frente a stable-diffusion.cpp/ComfyUI).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el modelo tiene ediciones de pesos no auditadas en el codificador de texto, con efectos desconocidos fuera de los prompt neutrales probados.
- La modificacion uncensored afecta al encoder, pero el autor no ha evaluado si cambia la generacion de imagenes con prompt restringidos.
- Riesgo de alucinacion: no disponible (no es un modelo de lenguaje; la calidad de seguimiento de prompt solo se probo con tres casos).
- Contexto e idiomas: sin datos sobre longitud de contexto, idiomas soportados ni comportamiento multilingue.
- Licencia: qwen-research, restringida a investigacion y evaluacion; no se permite uso comercial. Cualquier uso desigual derivado de las pesos editadas puede incumplirla.
- Contenido: etiquetado not-for-all-audiences y solo para adultos; el usuario es responsable del contenido generado y de la legislacion aplicable.
- Caveat de produccion: mono-plataforma (Apple Silicon con mflux 0.25.0 o superior); no sirve como build oficial de ComfyUI ni de runtimes CUDA.
- No es un proyecto oficial de Alibaba/Qwen ni colaborado por webmp3 u Osaurus, lo que implica menor soporte y trazabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/EvolMonkey/Sakura-Qwen-Image-2.1-Turbo-Uncensored-mflux-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Sakura GGUF de referencia: https://huggingface.co/webmp3/Sakura-Qwen-Image-2.1-Turbo-Uncensored-GGUF
- Build 4-bit de Osaurus: https://huggingface.co/OsaurusAI/Qwen-Image-2.1-Turbo-mflux-4bit
- Repositorio mflux: https://github.com/filipstrand/mflux
