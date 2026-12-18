# kandinskylab/Kandinsky-ImageSR-2.0-Flash-INT8-ConvRot

## Resumen

Kandinsky-ImageSR-2.0-Flash-INT8-ConvRot es la variante cuantizada a INT8 del transformer de superresolucion de imagenes Kandinsky-ImageSR-2.0-Flash, desarrollado por kandinskylab. El modelo resuelve el problema de reescalado de imagenes con factores ×1, ×2 y ×4 mediante un pipeline image-to-image de difusion, y se distribuye como un unico archivo safetensors de pesos cuantizados que debe combinarse con el bundle BF16 de Flash (configuracion y VAE) para su ejecucion.

La relevancia de esta version radica en la reduccion de memoria de pesos: en una prueba medida por el autor a 256² → 1024² sobre una H100 de 80 GB, la variante INT8 ConvRot alcanzo 5,52 GiB de asignacion pico de PyTorch frente a 7,42 GiB de la version BF16, a costa de una latencia mayor (0,402 s frente a 0,204 s). El modelo base pertenece a la familia Kandinsky ImageSR 2.0, que incluye un modelo original de 4B parametros y variantes Flash mas ligeras; no se deben mezclar pesos de 4B y Flash.

La ficha se centra en el transformer cuantizado, que requiere CUDA, soporte BF16 y, opcionalmente, NATTEN para atencion de vecindad rapida. La licencia es MIT y el repositorio ocupa 2,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para superresolucion (DiT) con atencion de vecindad (neighborhood attention), cuantizado INT8 ConvRot |
| Parametros totales | no disponible (el modelo base Flash no declara el recuento; la familia incluye un modelo original de 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; no se especifica resolucion maxima de entrada) |
| Tipos de cuantizacion | INT8 ConvRot (esta variante); el autor publica ademas BF16, GGUF Q8_0 y W4A8 ConvRot |
| Idiomas soportados | no disponible (modelo de imagen, sin idiomas declarados) |
| Licencia | MIT (el VAE FLUX.1-schnell es Apache 2.0; TAEF1 es una descarga opcional separada) |
| Formato de pesos | safetensors (archivo `Kandinsky-ImageSR-2.0-Flash-INT8-ConvRot.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion (DiT) especializado en superresolucion de imagenes, con soporte de factores de escala ×1, ×2 y ×4. Emplea atencion de vecindad (neighborhood attention), que puede acelerarse mediante la libreria NATTEN; sin ella, el runtime recurre a una implementacion de PyTorch mas lenta. La cuantizacion INT8 ConvRot actua sobre los pesos del transformer y reduce principalmente la memoria de pesos, mientras que la latencia depende de los kernels disponibles.

El paquete de inferencia se distribuye como `kandinsky-image-sr` con el extra `convrot`, y el pipeline se carga con `load_quantized_pipeline` apuntando al bundle BF16 de Flash para la configuracion y el VAE. El autor indica que Flash usa un unico dispositivo, que la compilacion del DiT debe permanecer desactivada y que la atencion debe configurarse en modo nativo. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Superresolucion de imagenes con factores ×1, ×2 y ×4 mediante pipeline image-to-image.
- Control de nivel de detalle mediante el parametro `creativity` (el ejemplo del autor usa `creativity=4`).
- Modo de previsualizacion opcional con un autoencoder mas pequeno (`use_taef1()`), que acelera la generacion a costa de detalle.
- Integracion con ComfyUI mediante el nodo Kandinsky ImageSR 2.0 (Git o Registry 0.2.0 o posterior).
- Ejecucion en un unico dispositivo CUDA con soporte BF16.
- No se declaran capacidades de generacion de texto, codigo, tool calling, agentes ni multilingues; es un modelo exclusivamente de imagen.

## Casos de uso

- Restauracion y ampliacion de fotografias de baja resolucion: el modelo permite reescalar de 256² a 1024² (×4) en una sola pasada, adecuado para digitalizar archivos o material de archivo con un pipeline image-to-image.
- Mejora de miniaturas y assets web: generar versiones de alta resolucion a partir de originales pequenos antes de servirlas en distintos tamanos, ajustando `creativity` para controlar el nivel de detalle sintetizado.
- Postprocesado en flujos de generacion de imagen: integrar el modelo como etapa final de un pipeline de difusion para ampliar salidas de baja resolucion sin regenerar la imagen completa.
- Nodos en ComfyUI para artistas y disenadores: el grafo de ejemplo `Flash.json` permite usar el transformer cuantizado dentro de un flujo visual, con previsualizacion rapida mediante TAEF1.
- Procesado por lotes en servidores con VRAM limitada: la reduccion a 5,52 GiB de pico frente a 7,42 GiB en BF16 facilita ejecutar el modelo en GPUs de 8-16 GB junto con el resto del pipeline.
- Restauracion de fotogramas en pipelines de video: el autor publica un modelo hermano de superresolucion de video (Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers), y esta variante puede emplearse para fotogramas individuales en flujos de postproduccion.

## Benchmarks y rendimiento

El autor publica una medicion de latencia y memoria en una H100 de 80 GB, a 256² → 1024², con FLUX VAE, Creativity 4, PyTorch 2.10 + CUDA 12.8, mediana de tres ejecuciones en caliente sin E/S de archivos:

| Metrica | INT8 ConvRot | Flash BF16 |
|---|---|---|
| Tiempo de inferencia | 0,402 s | 0,204 s |
| Asignacion pico de PyTorch | 5,52 GiB | 7,42 GiB |

No se han publicado resultados de benchmarks de calidad (PSNR, SSIM, LPIPS) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,52 GiB de asignacion pico de PyTorch medidos en H100 a 256² → 1024² con la variante INT8 ConvRot; el modelo BF16 requiere 7,42 GiB en las mismas condiciones.
- GPU recomendadas: H100 80 GB es la GPU de referencia de las mediciones; cualquier GPU CUDA con soporte BF16 y al menos 8 GB de VRAM es candidata para el transformer cuantizado.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM, siempre que el pipeline completo (VAE, configuracion y transformer) quepa en memoria.
- Opciones de despliegue: libreria `diffusers` mediante el paquete `kandinsky-image-sr` con extra `convrot`; ComfyUI con el nodo Kandinsky ImageSR 2.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Latencia y throughput: 0,402 s por imagen 256² → 1024² en H100 80 GB con INT8 ConvRot (mediana de tres ejecuciones en caliente); el rendimiento en otras GPU no esta disponible.
- Requisitos adicionales: PyTorch con CUDA y soporte BF16; NATTEN opcional para atencion de vecindad rapida; compilacion del DiT desactivada y atencion en modo nativo; un unico dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / escala | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-Flash-INT8-ConvRot | no disponible | ×1, ×2, ×4 | 0,402 s y 5,52 GiB pico (H100, 256² → 1024²) | MIT | Hugging Face, ComfyUI |
| Kandinsky-ImageSR-2.0-Flash (BF16) | no disponible | ×1, ×2, ×4 | 0,204 s y 7,42 GiB pico (mismas condiciones) | MIT | Hugging Face, ComfyUI |
| Kandinsky-ImageSR-2.0-Flash-W4A8-ConvRot | no disponible | ×1, ×2, ×4 | no disponible | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0 (original) | 4B | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de otros modelos de superresolucion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No se deben mezclar pesos del modelo de 4B con los de Flash; el transformer cuantizado debe usarse con el bundle BF16 de Flash para configuracion y VAE.
- La cuantizacion INT8 ConvRot reduce la memoria de pesos pero aumenta la latencia en las condiciones medidas (0,402 s frente a 0,204 s en BF16); el rendimiento depende de los kernels disponibles.
- Sin NATTEN, la atencion de vecindad usa una implementacion de PyTorch mas lenta.
- El modo de previsualizacion con TAEF1 acelera la generacion pero reduce el detalle de la salida.
- Requiere CUDA y soporte BF16; no se documenta ejecucion en CPU.
- La compilacion del DiT debe permanecer desactivada y la atencion en modo nativo; Flash usa un unico dispositivo.
- El VAE FLUX.1-schnell tiene licencia Apache 2.0 y TAEF1 es una descarga opcional separada con su propia licencia; revisar ambas antes de uso comercial.
- No hay datos publicados sobre sesgos, riesgo de alucinacion visual (artefactos o detalles inventados en la superresolucion) ni limites de resolucion de entrada.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-INT8-ConvRot
- Bundle BF16 de Flash: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash
- Variante GGUF Q8_0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-GGUF
- Variante W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-W4A8-ConvRot
- Modelo original 4B: https://huggingface.co/kandinsky-ImageSR-2.0 (enlace de la model card: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0)
- Codigo: https://github.com/kandinskylab/kandinsky-image-sr
- Demo (Space): https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Nodo ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Registro ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Superresolucion de video: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Resultados de benchmark: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash/blob/main/assets/benchmark.json
- VAE FLUX.1-schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- TAEF1: https://huggingface.co/madebyollin/taef1
- NATTEN: https://natten.org/
