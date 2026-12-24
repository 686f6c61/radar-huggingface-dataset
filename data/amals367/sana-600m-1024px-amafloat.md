# AmaLS367/Sana-600M-1024px-AmaFloat

## Resumen

Sana-600M-1024px-AmaFloat es una version comprimida del transformer de difusion de SANA 600M 1024px (Efficient-Large-Model), distribuida por el usuario AmaLS367 mediante el formato de compresion sin perdidas AmaFloat. El modelo base es un transformer de difusion para generacion de imagenes texto-a-imagen a resolucion 1024x1024, con 600 millones de parametros, y esta ficha publica unicamente el transformer en formato propietario `transformer.amaf.safetensors`; el pipeline completo requiere descargar el resto de componentes (VAE, encoder de texto Gemma 2) del repositorio upstream.

La relevancia de esta publicacion es de infraestructura mas que de modelado: reduce el peso del transformer de 1,184 GB a 0,814 GB (31,2% menos) manteniendo identidad bit a bit con la conversion BF16 del original, y permite mantener los pesos comprimidos en VRAM decodificando cada capa en la GPU justo antes de ejecutarla. Segun las mediciones del autor en una RTX 3050 Laptop de 4 GB, el pico de memoria baja de 1815 MiB a 1535 MiB con un coste de tiempo del 4,3% por imagen a 1024x1024.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (SanaTransformer2DModel, pipeline text-to-image) |
| Parametros totales | 600M (segun denominacion del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | Compresion sin perdidas AmaFloat sobre BF16; el resto de componentes del pipeline en FP16/BF16 |
| Idiomas soportados | no disponible (prompts en texto; el encoder de texto es Gemma 2) |
| Licencia | Apache-2.0 |
| Formato de pesos | `transformer.amaf.safetensors` (formato AmaFloat, carga con `amafloat.load`); no compatible con el loader estandar de diffusers ni con ComfyUI |

## Arquitectura y entrenamiento

El modelo es el transformer de difusion de SANA 600M 1024px, un modelo texto-a-imagen de la familia SANA que opera sobre latentes y se integra en `SanaPipeline` de diffusers. Esta publicacion no reentrena el modelo: toma los pesos FP16 upstream, los convierte a BF16 (equivalente a `torch_dtype=torch.bfloat16` en diffusers) y aplica compresion AmaFloat sin perdidas sobre esa representacion. De los 548 tensores del transformer, 285 estan comprimidos y el resto se almacenan tal cual; todos ellos se verificaron como identicos bit a bit frente a la conversion BF16 del fichero fuente.

La innovacion tecnica reside en el formato de compresion y su runtime: los pesos permanecen comprimidos en VRAM y cada capa se decodifica en la GPU inmediatamente antes de su ejecucion, sin desempaquetado previo del fichero. El sobrecoste de decodificacion es dependiente de la resolucion: +11,6% por paso a 512x512, +2,2% a 1024x1024 y +0,7% a 2048x2048. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024x1024 mediante `SanaPipeline` de diffusers.
- Ejecucion con classifier-free guidance y numero configurable de pasos (el benchmark usa 20 pasos, seed 42).
- Compresion sin perdidas de pesos con decodificacion por capa en GPU, lo que reduce la huella de VRAM del transformer.
- Integracion con el ecosistema diffusers, transformers, accelerate y huggingface_hub.
- No soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento: es un modelo de difusion, no un modelo de lenguaje.
- Capacidades multilingues: no disponibles de forma explicita; el encoder de texto del pipeline es Gemma 2 y no forma parte de este repositorio.

## Casos de uso

- Generacion de imagenes en equipos con GPU de poca VRAM: el ahorro de 289 MiB en el transformer y de unos 280 MiB en el pico de generacion permite ejecutar el pipeline en tarjetas de 4 GB como la RTX 3050 Laptop, siempre que se preencondan los prompts y se libere el encoder de texto (unos 5 GB) antes de generar.
- Prototipado de pipelines texto-a-imagen en portatiles: con 7,50 s por imagen a 1024x1024 y 20 pasos en la configuracion medida, es viable para iteracion creativa y pruebas de prompts en local.
- Evaluacion de tecnicas de compresion de pesos en modelos de difusion: el repositorio incluye `manifest.json` con hashes y revision, y scripts de benchmark (`diffusion_bench.py`), lo que facilita reproducir comparativas BF16 frente a AmaFloat.
- Despliegue en entornos con restricciones de memoria en produccion: mantener los pesos comprimidos en VRAM y decodificar por capa reduce el pico de memoria sin cambiar las imagenes generadas, util en servidores con GPUs compartidas.
- Generacion de imagenes a resoluciones altas (2048x2048): el sobrecoste de decodificacion baja al 0,7% por paso, por lo que la penalizacion de rendimiento es minima en ese regimen.
- Flujos de investigacion sobre cuantizacion y formatos de pesos: sirve como caso de estudio de un formato propietario con verificacion tensor a tensor frente a la referencia BF16.

## Benchmarks y rendimiento

Datos publicados por el autor en RTX 3050 Laptop GPU (4 GB), 1024x1024, 20 pasos, classifier-free guidance, seed 42:

| Metrica | BF16 | AmaFloat |
|---|---:|---:|
| Pesos del transformer en VRAM | 1124 MiB | 835 MiB |
| Memoria asignada tras carga, con VAE | 1735 MiB | 1453 MiB |
| Pico durante la generacion | 1815 MiB | 1535 MiB |
| Tiempo por imagen | 7,19 s | 7,50 s (+4,3%) |
| Latentes finales y PNG | identicos | identicos |

Sobrecoste de decodificacion por paso segun resolucion: +11,6% a 512x512, +2,2% a 1024x1024, +0,7% a 2048x2048. No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 835 MiB para los pesos del transformer en AmaFloat y 1535 MiB de pico durante la generacion a 1024x1024 (medido en RTX 3050 Laptop de 4 GB, incluyendo VAE). El encoder de texto Gemma 2 del pipeline upstream ocupa unos 5 GB adicionales si se carga en GPU.
- GPU recomendadas: cualquier NVIDIA con driver 550 o superior; el autor valida en RTX 3050 Laptop (4 GB). No hay datos para A100, H100 ni RTX 4090 en la informacion proporcionada.
- Cabe en GPU consumer: si, en tarjetas de 4 GB o mas si se preencondan los prompts y se libera el encoder de texto antes de generar.
- Opciones de despliegue: diffusers con `SanaPipeline` y `amafloat.load` (rueda `amafloat_torch` 0.2.0 para Linux x86-64 y Windows amd64, con build CUDA de PyTorch). No es compatible con ComfyUI ni con el loader estandar de diffusers para este fichero.
- Latencia y throughput: 7,50 s por imagen a 1024x1024 y 20 pasos en RTX 3050 Laptop; no se publican cifras para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Contexto | Notas |
|---|---|---|---|---|---|
| Sana-600M-1024px-AmaFloat | 600M | AmaFloat sobre BF16 | Apache-2.0 | no disponible | 0,814 GB; requiere `amafloat.load` |
| Efficient-Large-Model/Sana_600M_1024px_diffusers | 600M | diffusers (FP16) | Apache-2.0 | no disponible | Referencia upstream; 1,184 GB en transformer |
| Otros modelos texto-a-imagen de ~600M | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

La comparativa directa es frente al modelo upstream: mismo numero de parametros, misma licencia y mismas imagenes generadas, con un 31,2% menos de peso y un 4,3% mas de tiempo por imagen a 1024x1024.

## Limitaciones y advertencias

- La "compresion sin perdidas" se refiere a la conversion BF16 del fichero FP16 upstream: los tensores coinciden bit a bit con BF16, pero no con el FP16 original, que sufre redondeo en la conversion.
- El fichero es de formato propietario: no es un checkpoint de ComfyUI y el loader estandar de diffusers no puede leerlo; requiere la rueda `amafloat_torch` y `amafloat.load`.
- Requiere NVIDIA GPU con driver 550 o superior, Linux x86-64 o Windows, y PyTorch con CUDA; no hay soporte documentado para CPU, macOS ni ROCm.
- El encoder de texto (Gemma 2, unos 5 GB) no forma parte del repositorio y tiene sus propios terminos de uso de Google; en GPUs pequenas hay que preencodar prompts y liberarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- No se publican evaluaciones de calidad de imagen (FID, CLIP, etc.) ni datos de sesgos del modelo base; hay que consultar la model card de Efficient-Large-Model para uso previsto y limitaciones.
- Licencia Apache-2.0 heredada del upstream; el uso comercial esta permitido por la licencia del transformer, pero el encoder de texto Gemma 2 queda sujeto a los terminos de Google.

## Enlaces

- Hugging Face: https://huggingface.co/AmaLS367/Sana-600M-1024px-AmaFloat
- Modelo base: https://huggingface.co/Efficient-Large-Model/Sana_600M_1024px_diffusers
- Repositorio AmaFloat: https://github.com/AmaLS367/AmaFloat
- Guia de difusion de AmaFloat: https://github.com/AmaLS367/AmaFloat/blob/master/docs/diffusion.md#sana-600m
- Script de benchmark: https://github.com/AmaLS367/AmaFloat/blob/master/scripts/diffusion_bench.py
- Rueda Linux: https://github.com/AmaLS367/AmaFloat/releases/download/torch-v0.2.0/amafloat_torch-0.2.0-cp39-abi3-manylinux_2_28_x86_64.whl
- Rueda Windows: https://github.com/AmaLS367/AmaFloat/releases/download/torch-v0.2.0/amafloat_torch-0.2.0-cp39-abi3-win_amd64.whl
- Terminos de Gemma: https://ai.google.dev/gemma/terms
