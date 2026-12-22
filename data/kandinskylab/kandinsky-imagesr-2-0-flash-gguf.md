# kandinskylab/Kandinsky-ImageSR-2.0-Flash-GGUF

## Resumen

Kandinsky-ImageSR-2.0-Flash-GGUF es la version cuantizada en formato GGUF (Q8_0) del transformer del modelo de superresolucion de imagen Kandinsky-ImageSR-2.0-Flash, desarrollado por kandinskylab. Se trata de un modelo de difusion de tipo DiT (Diffusion Transformer) especializado en tareas de image-to-image, concretamente en reescalado de imagen con factores x1, x2 y x4, con un total de aproximadamente 2.030 millones de parametros.

El modelo resuelve el problema de la superresolucion de imagen de alta calidad manteniendo coherencia estructural y detalle fino, y resulta relevante porque ofrece una alternativa ligera (2B) frente a la version original de 4B, con pesos cuantizados a 8 bits que reducen el uso de memoria (5,66 GiB de pico frente a 7,42 GiB en BF16) manteniendo una latencia practicamente identica (0,216 s frente a 0,204 s en una H100 a 256² → 1024²).

La ficha se centra en la variante GGUF, pensada para su uso en ComfyUI y en entornos con PyTorch y CUDA, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con atencion de vecindad (neighborhood attention, NATTEN) |
| Parametros totales | 2.030.654.528 (~2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | GGUF Q8_0 (esta variante); el modelo base ofrece BF16, INT8 ConvRot y W4A8 ConvRot |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | GGUF (transformer); el bundle BF16 aporta configuracion y VAE |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT) especializado en superresolucion de imagen, con soporte para factores de reescalado x1, x2 y x4. Emplea atencion de vecindad (neighborhood attention) acelerada mediante NATTEN; sin NATTEN, el runtime recurre a una implementacion de PyTorch mas lenta. La variante Flash corresponde a una version destilada de 2B del modelo original de 4B (Kandinsky-ImageSR-2.0), orientada a reducir coste computacional y latencia.

La cuantizacion GGUF Q8_0 reduce principalmente la memoria de pesos; la latencia depende de los kernels disponibles. El modelo opera en un unico dispositivo, con la compilacion de DiT desactivada y la atencion configurada en modo nativo. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO (no aplicable en un modelo de difusion de imagen).

## Capacidades

- Superresolucion de imagen con factores x1, x2 y x4.
- Generacion image-to-image con control de "creativity" (parametro de creatividad, p. ej. valor 4).
- Integracion con ComfyUI mediante el nodo Kandinsky ImageSR 2.0 (registry 0.2.0 o superior).
- Modo de previsualizacion rapida mediante el autoencoder opcional TAEF1 (menor detalle a cambio de mayor velocidad).
- Uso mediante la libreria `kandinsky-image-sr` con `load_quantized_pipeline`.
- No dispone de capacidades de texto, codigo, tool calling, agentes ni multilingues al ser un modelo de imagen.

## Casos de uso

- Restauracion y ampliacion de fotografias: ampliar imagenes de baja resolucion (p. ej. 256² a 1024²) con un factor x4 en menos de 0,25 s en H100, adecuado para pipelines de restauracion de archivo o impresion.
- Escalado en produccion de contenido visual: integrar el transformer GGUF en un flujo de ComfyUI para generar versiones de alta resolucion de miniaturas o assets de forma automatizada.
- Previsualizacion rapida en interfaces creativas: activar TAEF1 para obtener vistas previas de baja latencia antes de ejecutar el paso final con el VAE completo (FLUX VAE).
- Superresolucion de frames de video: combinado con el modelo Video SR de kandinskylab, aplicar el transformer Flash a fotogramas individuales para tareas de reescalado de video.
- Despliegue en entornos con VRAM limitada: la cuantizacion Q8_0 reduce el pico de memoria a 5,66 GiB, permitiendo ejecutar el modelo en GPUs de gama alta consumer o en nodos con menos memoria que la version BF16.
- Flujos de trabajo en ComfyUI para artistas y disenadores: cargar el grafo de ejemplo `Flash.json`, seleccionar el transformer GGUF local y aplicar reescalado x2/x4 dentro de una interfaz visual sin escribir codigo.
- Investigacion en modelos de difusion: usar la variante GGUF como referencia cuantizada para estudiar el impacto de la cuantizacion en calidad visual y latencia frente a BF16.

## Benchmarks y rendimiento

| Escenario | Modelo | Tiempo (256² → 1024², H100 80 GB) | Pico de memoria PyTorch |
|---|---|---|---|
| Inferencia | GGUF Q8_0 (esta variante) | 0,216 s | 5,66 GiB |
| Inferencia | Flash BF16 | 0,204 s | 7,42 GiB |

Condiciones de la medicion: FLUX VAE, Creativity 4, PyTorch 2.10 + CUDA 12.8, mediana de tres ejecuciones en caliente sin E/S de fichero. No se han publicado resultados de benchmarks de calidad de imagen (PSNR, SSIM, LPIPS) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,66 GiB de pico de asignacion PyTorch con GGUF Q8_0 en el escenario 256² → 1024²; el bundle BF16 requiere 7,42 GiB en el mismo escenario.
- GPU recomendadas: H100 80 GB para las mediciones publicadas; por el consumo de memoria, cabe en GPUs consumer de gama alta con 8 GB o mas de VRAM.
- Cabe en GPU consumer: si, siempre que se disponga de al menos ~6 GiB de VRAM libres para la variante Q8_0.
- Opciones de despliegue: `kandinsky-image-sr` con extra `[gguf]` (PyTorch con CUDA y BF16), ComfyUI mediante el nodo Kandinsky ImageSR 2.0, y ejecucion en un unico dispositivo. Se recomienda instalar NATTEN para atencion de vecindad rapida.
- Latencia y throughput: 0,216 s por imagen 256² → 1024² en H100 80 GB con GGUF Q8_0 (mediana de tres ejecuciones en caliente). No se dispone de datos de throughput para otras GPUs.
- Requisitos adicionales: compilacion de DiT desactivada y atencion en modo nativo; no mezclar pesos de 4B y Flash.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Memoria pico (256²→1024²) | Latencia (H100) |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-Flash-GGUF (Q8_0) | ~2B | GGUF Q8_0 | MIT | 5,66 GiB | 0,216 s |
| Kandinsky-ImageSR-2.0-Flash (BF16) | ~2B | BF16 | MIT | 7,42 GiB | 0,204 s |
| Kandinsky-ImageSR-2.0 (original) | ~4B | no disponible | MIT | no disponible | no disponible |

La comparativa con otros modelos de superresolucion de imagen de terceros no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion Q8_0 reduce la memoria de pesos, pero la latencia final depende de los kernels disponibles; sin NATTEN, la atencion de vecindad es mas lenta.
- No mezclar pesos del modelo de 4B con los de Flash; son incompatibles.
- La variante GGUF solo contiene el transformer; es necesario descargar el bundle BF16 de Flash para obtener la configuracion y el VAE.
- El modo de previsualizacion TAEF1 reduce el detalle de la imagen a cambio de velocidad.
- El modelo opera en un unico dispositivo y requiere compilacion de DiT desactivada y atencion nativa; no se ha validado en configuraciones multi-GPU segun la informacion disponible.
- La licencia MIT del modelo no cubre el VAE FLUX.1-schnell (Apache 2.0) ni TAEF1 (descarga separada con su propia licencia).
- No se dispone de informacion sobre sesgos, riesgo de alucinacion visual ni limitaciones de idioma (no aplicables o no documentadas).
- No hay datos publicados de calidad de imagen (PSNR/SSIM/LPIPS) en la informacion disponible.

## Enlaces

- Repositorio Hugging Face (esta variante): https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-GGUF
- Modelo base Flash BF16: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash
- Variante INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-INT8-ConvRot
- Variante W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-W4A8-ConvRot
- Modelo original 4B: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Codigo: https://github.com/kandinskylab/kandinsky-image-sr
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Nodo ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Video SR: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Video de presentacion de Flash 2B: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash/blob/main/assets/flash.mp4
- Resultados de benchmark: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash/blob/main/assets/benchmark.json
- VAE FLUX.1-schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- TAEF1: https://huggingface.co/madebyollin/taef1
- NATTEN: https://natten.org/
- Registro de nodos ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
