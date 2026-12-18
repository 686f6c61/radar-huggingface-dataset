# kandinskylab/Kandinsky-ImageSR-2.0-Flash-GGUF

## Resumen

Kandinsky-ImageSR-2.0-Flash-GGUF es la version cuantizada en formato GGUF (Q8_0) del transformer de Kandinsky-ImageSR-2.0-Flash, un modelo de super-resolucion de imagen desarrollado por kandinskylab. El modelo base es un modelo de difusion de tipo DiT (Diffusion Transformer) de aproximadamente 2.030 millones de parametros entrenado para tareas de image-to-image, en concreto reescalado de imagenes con factores x1, x2 y x4.

El repositorio contiene unicamente el transformer cuantizado a Q8_0; la configuracion y el VAE deben obtenerse del bundle BF16 de Flash. La cuantizacion reduce principalmente la memoria de pesos (5,66 GiB de pico frente a 7,42 GiB en BF16 en las pruebas del autor), con una latencia practicamente identica en H100 (0,216 s frente a 0,204 s para 256² a 1024²). Es relevante para desarrolladores que quieran ejecutar super-resolucion de alta calidad en entornos con VRAM limitada o integrarla en ComfyUI mediante el nodo oficial de Kandinsky ImageSR 2.0.

El modelo se distribuye bajo licencia MIT y soporta despliegue local con la libreria `kandinsky_image_sr` (extra `gguf`), con soporte opcional de NATTEN para atencion de vecindad acelerada y un modo de previsualizacion rapida con el autoencoder TAEF1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con atencion de vecindad (neighborhood attention) |
| Parametros totales | 2.030.654.528 (~2,03 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | GGUF Q8_0 (este repo); el modelo base ofrece BF16, INT8 ConvRot y W4A8 ConvRot |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT (VAE FLUX.1-schnell bajo Apache 2.0; TAEF1 como descarga opcional) |
| Formato de pesos | GGUF (transformer); configuracion y VAE en safetensors en el bundle BF16 |
| Factores de reescalado | x1, x2, x4 |
| Tamano del repo | 2,2 GB |
| Pipeline | image-to-image (super-resolution) |

## Arquitectura y entrenamiento

Kandinsky-ImageSR-2.0-Flash emplea una arquitectura de difusion basada en transformer (DiT) con atencion de vecindad, disenada especificamente para super-resolucion de imagen. El transformer procesa la imagen de entrada junto con el VAE (FLUX VAE en las pruebas del autor, o TAEF1 como autoencoder opcional mas ligero para previsualizacion) y genera la imagen reescalada con factores x1, x2 o x4. El parametro `creativity` controla el grado de detalle generado durante el reescalado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. La model card indica que la cuantizacion Q8_0 reduce principalmente la memoria de pesos y que la latencia depende de los kernels disponibles; recomienda no mezclar pesos del modelo 4B original con los de Flash. Para un rendimiento optimo se requiere NATTEN (atencion de vecindad acelerada) emparejado con la version de PyTorch y CUDA; sin NATTEN se usa una implementacion de PyTorch mas lenta. Flash opera en un solo dispositivo, con compilacion de DiT desactivada y atencion en modo nativo.

## Capacidades

- Super-resolucion de imagen con factores de reescalado x1, x2 y x4.
- Generacion de detalle controlable mediante el parametro `creativity` (valor 4 en los ejemplos del autor).
- Modo de previsualizacion rapida con el autoencoder TAEF1 (`pipe.use_taef1()`), a costa de menor detalle.
- Integracion con ComfyUI mediante el nodo oficial Kandinsky ImageSR 2.0 (registry 0.2.0 o superior).
- Ejecucion local en CUDA con PyTorch BF16 y soporte opcional de NATTEN para acelerar la atencion de vecindad.
- Compatibilidad con el ecosistema `diffusers` y la libreria `kandinsky_image_sr`.
- No dispone de capacidades de texto, codigo, tool calling, agentes ni multilingues, al ser un modelo exclusivamente de imagen.

## Casos de uso

- Restauracion y mejora de fotografias antiguas o de baja resolucion: el modelo reescala imagenes x2 o x4 generando detalle plausible, adecuado para digitalizacion de archivos fotograficos donde se necesita calidad visual sin intervencion manual.
- Ampliacion de assets para produccion grafica: reescalado de ilustraciones, texturas o renders a resoluciones de impresion o de alta densidad de pixeles, ajustando `creativity` para controlar cuanto detalle nuevo se anade.
- Integracion en pipelines de ComfyUI: el nodo oficial permite insertar la super-resolucion como paso dentro de un grafo de generacion de imagen, por ejemplo tras un modelo de texto-a-imagen para aumentar la resolucion final.
- Previsualizacion rapida en flujos interactivos: con TAEF1 activado se obtienen resultados mas rapidos para iterar sobre parametros antes de lanzar la inferencia final con el VAE completo.
- Despliegue en entornos con VRAM limitada: la version Q8_0 reduce el pico de memoria a 5,66 GiB (frente a 7,42 GiB en BF16) manteniendo latencia casi identica, lo que facilita ejecutarlo en GPUs de gama alta con menos memoria disponible.
- Mejora de frames en pipelines de video: el ecosistema incluye un modelo hermano de video SR (Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers), y la misma tecnica de reescalado por frame puede aplicarse en postproduccion de video de baja resolucion.
- Servicio de API de reescalado bajo demanda: el modelo puede envolverse en un servicio que reciba una imagen y devuelva la version x4, con tiempos de ~0,2 s por imagen 256²→1024² en H100, adecuado para procesamiento por lotes.

## Benchmarks y rendimiento

El autor publica mediciones de latencia y memoria para 256² → 1024² en una H100 80 GB (FLUX VAE, Creativity 4, PyTorch 2.10 + CUDA 12.8, mediana de tres ejecuciones en caliente sin E/S de ficheros):

| Metrica | GGUF Q8_0 | Flash BF16 |
|---|---|---|
| Latencia (256² → 1024², H100 80 GB) | 0,216 s | 0,204 s |
| Pico de asignacion PyTorch | 5,66 GiB | 7,42 GiB |

No se han publicado resultados de benchmarks de calidad de imagen (PSNR, SSIM, LPIPS, FID) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: pico de 5,66 GiB medido en H100 80 GB con GGUF Q8_0 para 256² → 1024²; el BF16 requiere 7,42 GiB en las mismas condiciones.
- GPU recomendadas: H100 80 GB (medicion oficial); el consumo de memoria permite GPUs con al menos ~6-8 GiB libres para el transformer, aunque no se han publicado pruebas en GPUs consumer.
- Cabe en GPU consumer: no hay datos oficiales; por el pico de memoria (5,66 GiB en Q8_0) es plausible en GPUs de 8-12 GiB, pero no esta verificado en la informacion disponible.
- Opciones de despliegue: libreria `kandinsky_image_sr` con extra `gguf` (`pip install "kandinsky-image-sr[gguf] @ git+https://github.com/kandinskylab/kandinsky-image-sr.git"`), ComfyUI con el nodo Kandinsky ImageSR 2.0, y ejecucion directa con PyTorch + CUDA. Requiere build de PyTorch con CUDA y soporte BF16; NATTEN opcional para atencion acelerada.
- Latencia y throughput: 0,216 s por imagen 256²→1024² en H100 80 GB con Q8_0 (0,204 s en BF16); no se han publicado cifras para otras GPUs ni para otros tamanos de entrada.
- Restricciones de ejecucion: un solo dispositivo, compilacion de DiT desactivada y atencion en modo nativo.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-Flash-GGUF (Q8_0) | ~2,03 B | GGUF | MIT | Transformer cuantizado; requiere config y VAE del bundle BF16 |
| Kandinsky-ImageSR-2.0-Flash (BF16) | ~2,03 B | safetensors | MIT | Version de referencia; 7,42 GiB de pico, 0,204 s en H100 |
| Kandinsky-ImageSR-2.0-Flash-INT8-ConvRot | ~2,03 B | safetensors | MIT | Cuantizacion INT8 con rotacion de canales |
| Kandinsky-ImageSR-2.0-Flash-W4A8-ConvRot | ~2,03 B | safetensors | MIT | Cuantizacion de pesos 4 bits / activaciones 8 bits |
| Kandinsky-ImageSR-2.0 (original 4B) | ~4 B | safetensors | MIT | Modelo original de mayor tamano; no mezclar pesos con Flash |

No se dispone de datos de benchmarks de calidad ni de comparativas con modelos de super-resolucion de otros autores (por ejemplo, modelos basados en GAN o en difusion de otros laboratorios) en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo el transformer GGUF; es imprescindible descargar la configuracion y el VAE del bundle BF16 de Flash para ejecutarlo.
- No se deben mezclar pesos del modelo 4B original con los de Flash.
- La cuantizacion Q8_0 reduce la memoria de pesos, pero la latencia depende de los kernels disponibles; sin NATTEN el rendimiento cae al usar la atencion de vecindad de PyTorch.
- El modo de previsualizacion con TAEF1 es mas rapido pero pierde detalle; no es adecuado para la salida final.
- No hay datos publicados sobre sesgos, tasas de alucinacion visual (artefactos o detalle inventado) ni evaluaciones de calidad objetivas (PSNR/SSIM/LPIPS/FID) en la informacion disponible.
- Al ser un modelo generativo de super-resolucion, puede inventar detalle plausible que no existe en la imagen original; en contextos forenses o medicos esto es un riesgo relevante.
- La licencia MIT del modelo no cubre el VAE FLUX.1-schnell, que se distribuye bajo Apache 2.0, ni TAEF1, que es una descarga opcional separada con su propia licencia.
- No hay informacion sobre el dataset de entrenamiento, por lo que no se pueden evaluar sesgos de dominio (por ejemplo, en rostros o texto en imagen).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-GGUF
- Modelo base BF16: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash
- Variante INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-INT8-ConvRot
- Variante W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash-W4A8-ConvRot
- Modelo original 4B: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Codigo: https://github.com/kandinskylab/kandinsky-image-sr
- Demo (Space): https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Nodo ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Video SR: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- NATTEN: https://natten.org/
- VAE FLUX.1-schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- TAEF1: https://huggingface.co/madebyollin/taef1
- Benchmarks en bruto: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash/blob/main/assets/benchmark.json
