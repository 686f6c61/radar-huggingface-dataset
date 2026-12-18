# ImageAutonomy/Z-Image-Turbo-INT8-ConvRot

## Resumen

Z-Image-Turbo-INT8-ConvRot es un espejo (mirror) de un par de ficheros cuantizados en INT8 con la tecnica ConvRot para Z-Image Turbo, un modelo de difusion para generacion de imagenes desarrollado por el equipo Tongyi-MAI, junto con su codificador de texto Qwen3 4B. El repositorio lo mantiene el usuario ImageAutonomy y redistribuye sin modificar conversiones originalmente publicadas por Winnougan, pensadas para su uso en ComfyUI.

No se trata de un modelo nuevo ni de un fine-tune: es un paquete de pesos pre-cuantizados que preserva el modelo de difusion y el text encoder, pero no incluye el VAE ni un workflow de ComfyUI, que deben obtenerse por separado. Su relevancia practica es la reduccion de huella de memoria (INT8) para ejecutar Z-Image Turbo en GPUs de consumo dentro de ComfyUI, con ficheros verificables mediante SHA256SUMS.

El repositorio ocupa 10,8 GB y contiene dos ficheros safetensors: el modelo de difusion (aproximadamente 6,3 GB) y el text encoder Qwen3 4B (aproximadamente 4,5 GB). La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (Z-Image Turbo) + codificador de texto Qwen3 4B; cuantizacion INT8 con tecnica ConvRot |
| Parametros totales | No disponible (tamano de repo 10,8 GB; fichero de difusion 6.299.127.240 bytes; text encoder 4.512.693.241 bytes) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ConvRot) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos ficheros: difusion y text encoder) |

## Arquitectura y entrenamiento

El paquete combina dos componentes: Z-Image Turbo (modelo de difusion de Tongyi-MAI para generacion de imagenes) y Qwen3 4B (modelo de lenguaje de Qwen usado como codificador de texto). Ambos han sido convertidos a INT8 mediante la tecnica ConvRot, una cuantizacion de 8 bits orientada a preservar la calidad numerica de las capas convolucionales y lineales del modelo de difusion.

El repositorio no aporta informacion sobre el entrenamiento original de Z-Image Turbo ni de Qwen3 4B (numero de tokens, composicion del dataset, uso de RLHF o DPO). Tampoco se documenta el procedimiento exacto de ConvRot ni sus hiperparametros. El autor indica que las conversiones se redistribuyen sin cambios respecto a la publicacion original de Winnougan.

## Capacidades

- Generacion de imagenes a partir de prompts de texto mediante Z-Image Turbo en ComfyUI.
- Codificacion de texto de prompts mediante Qwen3 4B (componente CLIP/text encoder del pipeline).
- Ejecucion en ComfyUI colocando el fichero de difusion en `models/diffusion_models/` y el text encoder en `models/clip/`.
- Verificacion de integridad de los pesos mediante el fichero SHA256SUMS incluido.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de imagenes en ComfyUI con VRAM reducida: los pesos INT8 permiten cargar Z-Image Turbo y su text encoder en GPUs de consumo, algo inviable con los pesos en precision completa.
- Prototipado de pipelines de difusion: el par de ficheros permite montar un workflow de ComfyUI para experimentar con prompts y estilos sin depender de los pesos originales en FP16/BF16.
- Despliegue en estaciones de trabajo con una sola GPU: al reducir el peso del modelo de difusion a unos 6,3 GB y el text encoder a unos 4,5 GB, es posible ejecutar ambos componentes en GPUs de 16-24 GB.
- Reproducibilidad de conversiones: el SHA256SUMS permite verificar que los ficheros son exactamente las conversiones de Winnougan, util en entornos donde se audita la procedencia de los pesos.
- Integracion en flujos de trabajo de imagen ya existentes: al ser un mirror compatible con ComfyUI, se puede sustituir el modelo de difusion y el text encoder por estos ficheros INT8 sin cambiar el resto del pipeline (VAE y workflow).
- Archivado y preservacion: el mirror mantiene accesibles unas conversiones cuyo repositorio original puede no estar ya disponible publicamente, lo que facilita la continuidad de proyectos que dependian de ellas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos suman aproximadamente 10,8 GB en INT8 (6,3 GB de difusion + 4,5 GB de text encoder), a lo que hay que anadir el VAE, los buffers de activacion y el overhead de ComfyUI.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano de los pesos, se necesita una GPU con al menos 12-16 GB de VRAM para cargar ambos ficheros, y 16-24 GB para trabajar con margen.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores (por ejemplo, RTX 4080/4090 o equivalentes), siempre que se anada el VAE y el overhead del runtime.
- Opciones de despliegue: ComfyUI (destino declarado del mirror). No se documentan otros runtimes (vLLM, llama.cpp, Ollama, TGI) para este paquete.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo-INT8-ConvRot (este) | Mirror INT8 de difusion + text encoder | No disponible (repo 10,8 GB) | No disponible | Apache 2.0 | Hugging Face (ImageAutonomy) |
| Tongyi-MAI/Z-Image-Turbo | Modelo de difusion original | No disponible | No disponible | Apache 2.0 | Hugging Face (Tongyi-MAI) |
| Winnougan/Z-Image-Base-Turbo-INT8-Convrot | Conversiones INT8 originales | No disponible | No disponible | No disponible | Puede no estar accesible publicamente |
| Qwen/Qwen3-4B | Modelo de lenguaje (text encoder) | 4B | No disponible | Apache 2.0 | Hugging Face (Qwen) |

La comparativa se limita a los componentes citados en la model card; no se dispone de datos de rendimiento para comparar calidad de generacion entre el original y la version INT8.

## Limitaciones y advertencias

- El repositorio no incluye el VAE ni un workflow de ComfyUI; sin ellos el paquete no es funcional por si solo.
- Es un mirror de terceros sin afiliacion ni respaldo de los autores originales (Tongyi-MAI, Qwen, Winnougan).
- Los ficheros con el mismo nombre en otros repositorios pueden diferir; hay que verificar con SHA256SUMS.
- La cuantizacion INT8 con ConvRot puede introducir degradacion de calidad frente a los pesos originales en FP16/BF16; no se documenta la magnitud de esa perdida.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma del pipeline de generacion de imagenes.
- El repositorio original de las conversiones (Winnougan) puede no ser accesible publicamente, lo que dificulta la trazabilidad completa.
- La licencia Apache 2.0 se hereda del repositorio original; conviene revisar las condiciones de los modelos base (Z-Image Turbo y Qwen3 4B) antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ImageAutonomy/Z-Image-Turbo-INT8-ConvRot
- SHA256SUMS: https://huggingface.co/ImageAutonomy/Z-Image-Turbo-INT8-ConvRot/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/ImageAutonomy/Z-Image-Turbo-INT8-ConvRot/blob/main/LICENSE
- Modelo base Z-Image Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Modelo base Qwen3 4B: https://huggingface.co/Qwen/Qwen3-4B
- Conversiones originales de Winnougan: https://huggingface.co/Winnougan/Z-Image-Base-Turbo-INT8-Convrot
- Perfil del conversor: https://huggingface.co/Winnougan
