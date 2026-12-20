# faresmohamed260/fibo-studio-model-mirror-pilot

## Resumen

`fibo-studio-model-mirror-pilot` es un repositorio espejo de checkpoints publicado por el usuario faresmohamed260 para un proyecto no comercial denominado Studio (nombre de trabajo). No es un modelo entrenado por el autor: agrupa en un único repositorio de 18,8 GB los ficheros exactos de varios modelos de terceros orientados a edición de imagen y visión, empaquetados para su uso con ComfyUI y la librería `diffusers`.

El componente principal es el checkpoint de edición de imagen FIBO 2.0 Edit Turbo de BRIA AI en cuantización INT8 con rotación Hadamard y escalas por canal (adaLN en BF16), acompañado de un codificador de texto Qwen3-VL-4B-Instruct repackeado también en INT8 ConvRot, un autoencoder FLUX.2 de Black Forest Labs, BiRefNet para eliminación de fondo, SAM 2.1 de Meta y los pesos de Kandinsky ImageSR 2.0 con su VAE derivado de FLUX.1-schnell.

Su relevancia es logística más que técnica: permite reproducir un pipeline completo de edición de imagen en un solo repositorio con revisiones fijadas, pero arrastra licencias heterogéneas (CC BY-NC 4.0 en los componentes principales) que restringen la redistribución a uso no comercial. El repositorio no incluye código de inferencia ni servicio desplegado, y los metadatos del Hub indican 3.958.950.976 parámetros de pesos totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixta: difusión (FIBO 2.0 Edit Turbo), codificador de texto Qwen3-VL-4B-Instruct, autoencoders FLUX.2 y FLUX.1-schnell, segmentación BiRefNet y SAM 2.1 (Hiera base plus), superresolución Kandinsky ImageSR 2.0 |
| Parametros totales | 3.958.950.976 (metadatos de pesos del Hub, agregado del repositorio) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 con rotación Hadamard y escalas por canal (FIBO Edit Turbo, adaLN en BF16); INT8 ConvRot (codificador Qwen3-VL 4B); BF16 y otros formatos en el resto de componentes; se publican ficheros GGUF |
| Idiomas soportados | no disponible |
| Licencia | Mixta por fichero (`mixed-per-file`, `license: other`): CC BY-NC 4.0 para FIBO 2.0 Edit Turbo y para el repack Qwen3-VL 4B; MIT para BiRefNet y Kandinsky ImageSR 2.0; Apache 2.0 para SAM 2.1, VAE FLUX.1-schnell y VAE FLUX.2 |
| Formato de pesos | safetensors, GGUF y `.pt` (SAM 2.1) |

## Arquitectura y entrenamiento

El repositorio no documenta entrenamiento propio: cada componente procede de un editor distinto y se preservan los bytes originales sin modificación. El bloque de difusión es FIBO 2.0 Edit Turbo de BRIA AI, un modelo de edición de imagen por difusión en su variante Turbo, distribuido por Comfy-Org en INT8 con rotación Hadamard, escalas por canal y modulación adaLN mantenida en BF16. El codificador de texto es Qwen3-VL-4B-Instruct de Qwen Team, convertido a INT8 ConvRot por Comfy-Org; el modelo original es Apache 2.0, pero el checkpoint convertido queda cubierto por CC BY-NC 4.0.

El resto del pipeline lo forman el autoencoder FLUX.2 de Black Forest Labs (repack de Comfy-Org, Apache 2.0), el VAE de FLUX.1-schnell incluido en el paquete de Kandinsky (Apache 2.0), el transformer y las configuraciones de pipeline de Kandinsky ImageSR 2.0 (MIT), BiRefNet para segmentación de primer plano (MIT) y SAM 2.1 Hiera base plus de Meta en formato `.pt` (Apache 2.0). No se detallan volúmenes de datos de entrenamiento, composición de datasets ni etapas de RLHF o DPO, ya que el autor del espejo no ha entrenado ninguno de los modelos.

## Capacidades

- Edición de imagen a partir de instrucciones en lenguaje natural mediante FIBO 2.0 Edit Turbo en cuantización INT8.
- Codificación de prompts de texto e imagen con Qwen3-VL-4B-Instruct, un modelo multimodal de visión y lenguaje.
- Eliminación de fondo y segmentación de primer plano con BiRefNet.
- Segmentación y seguimiento de objetos con SAM 2.1 (Hiera base plus) en formato PyTorch.
- Superresolución de imagen con Kandinsky ImageSR 2.0.
- Decodificación y codificación latente con los autoencoders FLUX.2 y FLUX.1-schnell.
- Integración con ComfyUI mediante ficheros GGUF y safetensors, y con `diffusers` como librería declarada.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento; el repositorio no expone código de inferencia.

## Casos de uso

- Edición de imagen en flujos de ComfyUI: cargar `diffusion_models/fibo2_edit_turbo_int8_convrot.safetensors` junto con el codificador Qwen3-VL y el VAE FLUX.2 para aplicar ediciones guiadas por texto sobre imágenes existentes, aprovechando la cuantización INT8 para reducir huella de memoria.
- Prototipado de pipelines de edición no comercial: el repositorio fija revisiones exactas de cada componente, lo que facilita reproducir un entorno de investigación sin depender de descargas dispersas.
- Eliminación de fondo automatizada en lotes: usar `background_removal/birefnet.safetensors` (MIT) para generar máscaras de primer plano en catálogos de producto o material gráfico.
- Segmentación y anotación de datasets: emplear SAM 2.1 Hiera base plus para generar máscaras de objetos y acelerar el etiquetado en proyectos de visión por computador.
- Reescalado de imágenes de baja resolución: aplicar Kandinsky ImageSR 2.0 con su VAE para aumentar resolución antes de alimentar el modelo de edición.
- Experimentación académica con cuantización INT8: comparar la calidad de FIBO Edit Turbo en INT8 con rotación Hadamard frente a versiones en BF16 en tareas de edición controlada.
- Evaluación de licencias en entornos corporativos: el repositorio sirve como caso de estudio de gestión de licencias mixtas por fichero antes de integrar modelos de terceros en un producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repo ocupa 18,8 GB en disco; el checkpoint de difusión en INT8 y el codificador Qwen3-VL 4B en INT8 permiten inferencia en GPUs de gama alta de consumo, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible. Por el tamaño de los componentes (difusión INT8 más codificador de 4B), se requiere al menos una GPU con 16-24 GB de VRAM para cargar el pipeline completo; no hay confirmación del autor.
- Cabe en GPU de consumo: probable en tarjetas de 24 GB (por ejemplo, RTX 3090 o RTX 4090) si se cargan los componentes de forma secuencial; no confirmado.
- Opciones de despliegue: ComfyUI (etiqueta `comfyui`), `diffusers` (librería declarada) y ficheros GGUF para backends compatibles. No se documenta soporte de vLLM, TGI, llama.cpp ni Ollama, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fibo-studio-model-mirror-pilot (este repo) | Espejo multi-componente de edición de imagen | 3.958.950.976 (agregado) | no disponible | Mixta por fichero (CC BY-NC 4.0, MIT, Apache 2.0) | Hugging Face, 0 descargas |
| briaai/Fibo-2.0-edit-turbo | Edición de imagen por difusión | no disponible | no disponible | CC BY-NC 4.0 | Hugging Face (original) |
| Comfy-Org/Fibo-2.0 | Repack INT8 de FIBO 2.0 | no disponible | no disponible | CC BY-NC 4.0 | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct | Modelo multimodal visión-lenguaje | 4B (aprox.) | no disponible | Apache 2.0 | Hugging Face |

El repositorio espejo no aporta mejoras técnicas frente a los originales: su única diferencia es la agregación de componentes y la fijación de revisiones. Para uso comercial, los originales con licencia Apache 2.0 (Qwen3-VL-4B-Instruct, SAM 2.1, VAE FLUX) son preferibles a los repacks CC BY-NC 4.0 incluidos aquí.

## Limitaciones y advertencias

- Licencia mixta por fichero: FIBO 2.0 Edit Turbo y el repack Qwen3-VL 4B están bajo CC BY-NC 4.0, lo que prohíbe el uso comercial y la redistribución comercial de esos ficheros concretos.
- El repositorio no incluye código de inferencia ni servicio; el usuario debe montar el pipeline por su cuenta en ComfyUI o `diffusers`.
- No es un modelo entrenado por el autor: cualquier sesgo o alucinación proviene de los modelos originales (BRIA AI, Qwen, Meta, Black Forest Labs), no documentados aquí.
- Los ficheros se distribuyen "as-is" sin garantía; la model card remite a la sección 5 de la licencia de BRIA AI.
- No se declaran idiomas soportados ni longitud de contexto; el comportamiento multilingüe del codificador Qwen3-VL no está verificado en este repositorio.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (20 de diciembre de 2026): no hay evidencia de uso comunitario ni de validación del pipeline.
- Los ficheros de soporte de Qwen no están incluidos, por lo que el codificador puede requerir descargas adicionales para funcionar.
- No se publican benchmarks ni requisitos de hardware, lo que impide estimar calidad y coste de despliegue con datos del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/faresmohamed260/fibo-studio-model-mirror-pilot
- Model card original de FIBO 2.0 Edit Turbo (BRIA AI): https://huggingface.co/briaai/Fibo-2.0-edit-turbo
- Repack de Comfy-Org de FIBO 2.0: https://huggingface.co/Comfy-Org/Fibo-2.0/blob/4742d4bec410034142c8e65559e5f00c6f29eccb/README.md
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/legalcode
- Qwen3-VL-4B-Instruct (Qwen Team): https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/tree/ebb281ec70b05090aa6165b016eac8ec08e71b17
- Checkpoint convertido de Qwen3-VL para FIBO 2.0 (Comfy-Org): https://huggingface.co/Comfy-Org/Fibo-2.0/blob/4742d4bec410034142c8e65559e5f00c6f29eccb/text_encoders/qwen3vl_4b_int8_convrot.safetensors
