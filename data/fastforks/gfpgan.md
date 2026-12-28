# fastforks/gfpgan

## Resumen

GFPGAN v1.4 es un modelo de restauracion de rostros (blind face restoration) que combina una red U-Net con un generador facial StyleGAN2 preentrenado como prior generativo. El modelo recibe un recorte facial alineado de 512 x 512 (alineacion FFHQ) y devuelve una version restaurada y reescalada del rostro, con una escala `model.scale` respecto a la entrada. Fue desarrollado por Wang et al. (TencentARC) y presentado en CVPR 2021.

El repositorio `fastforks/gfpgan` en Hugging Face no aloja pesos: es una model card que documenta como descargar los pesos originales de los autores, verificarlos mediante SHA-256 y ejecutarlos a traves de la libreria `fastforks`, con backends `portable` y `kernels`. El modelo esta etiquetado como experimental y su licencia declarada es Apache-2.0.

Es relevante para desarrolladores que necesitan integrar restauracion facial en pipelines de imagen (upscaling, recuperacion de fotos degradadas, preprocesado para reconocimiento facial) con control sobre rendimiento, memoria y paridad numerica frente al codigo original. El modelo no detecta, alinea ni recompone el rostro en la imagen completa: esas tareas quedan fuera de su alcance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net encoder con modulacion por spatial feature transform sobre un generador StyleGAN2 preentrenado (prior facial generativo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible; se documentan ejecuciones en fp16 y fp32 |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | Apache-2.0 (codigo y pesos; el paquete original se describe como research-use) |
| Formato de pesos | `.pth` (checkpoint PyTorch original `GFPGANv1.4.pth`); no se alojan en el repo |
| Entrada | Imagen RGB, cualquier H x W >= 512, relleno a multiplo de 32; recorte facial alineado 512 x 512 |
| Salida | Imagen restaurada RGB en [0, 1], escala `model.scale` x entrada |
| Backends | `portable`, `kernels` |
| Libreria | `fastforks` |

## Arquitectura y entrenamiento

GFPGAN emplea una U-Net encoder cuyas caracteristicas modulan espacialmente (spatial feature transform) un generador facial StyleGAN2 preentrenado, que actua como prior generativo para reconstruir detalles faciales realistas a partir de entradas degradadas. El modelo opera sobre recortes faciales alineados de 512 x 512; la deteccion, alineacion y pegado del rostro en la imagen original no forman parte del modelo.

El entrenamiento utiliza el dataset Flickr-Faces-HQ (FFHQ, 70 000 imagenes de rostros redimensionadas a 512 x 512) con degradaciones sinteticas (desenfoque, reduccion de resolucion, ruido y compresion JPEG). El prior StyleGAN2 tambien se entrena sobre FFHQ. La model card no documenta el numero total de tokens ni detalles de RLHF/DPO (no aplica a un modelo de imagen). Como innovacion tecnica, el repo documenta paridad numerica frente al codigo original: en CPU float32 la diferencia maxima absoluta es <= 6.3e-06, y en GPU float16 el error medio <= 0.00051 con p99 <= 0.0022.

## Capacidades

- Restauracion de rostros degradados (blind face restoration) a partir de recortes alineados de 512 x 512.
- Super-resolucion y upscaling de imagen con factor `model.scale`.
- Procesado de imagenes grandes mediante teselado con solapamiento (`tile=`), similar a ComfyUI.
- Ejecucion en backends `portable` y `kernels`, con seleccion automatica del backend preferido segun mediciones registradas.
- Soporte de `torch.compile` y exportacion a TensorRT/ONNX documentados en benchmarks.
- No incluye deteccion, alineacion ni composicion del rostro en la imagen completa.
- No dispone de capacidades de texto, tool calling, agentes ni multilingues (modelo de imagen).

## Casos de uso

- Restauracion de fotos antiguas o de baja calidad: el modelo reconstruye rasgos faciales a partir de recortes alineados de 512 x 512, adecuado para digitalizacion de archivos fotograficos donde el rostro ya ha sido localizado y alineado.
- Upscaling de retratos para impresion o publicacion: la salida escala la entrada por `model.scale`, util para mejorar retratos de baja resolucion antes de exportarlos.
- Preprocesado en pipelines de reconocimiento facial: mejora la calidad de los recortes antes de pasarlos a un extractor de embeddings, reduciendo el impacto de ruido y compresion JPEG.
- Procesado por lotes en servidores GPU: con 8.87 ms por imagen de 512 x 512 en backend `kernels` sobre RTX 5060 Ti 16 GB, es viable procesar miles de recortes en minutos.
- Integracion en flujos de edicion tipo ComfyUI: el parametro `tile=` permite procesar imagenes grandes en teselas solapadas sin salir de memoria.
- Restauracion en aplicaciones de videollamada o streaming: la latencia de ~9-22 ms por fotograma de 512 x 512 permite procesar recortes faciales en tiempo real en GPU consumer.
- Verificacion de integridad de pesos en despliegues: el repo documenta SHA-256 de los pesos originales, util en entornos con requisitos de trazabilidad.

## Benchmarks y rendimiento

Resultados de precision sobre DAEFR CelebA-Test (3 000 rostros alineados de 512 x 512, PSNR / SSIM en RGB, salida redondeada a 8 bits sin recorte de borde):

| Variante | Dataset | Original fp32 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `gfpgan-v1.4` | DAEFR CelebA-Test | 20.91 / 0.5855 | 20.90 / 0.5854 | 20.91 / 0.5855 | 20.90 / 0.5854 |

Rendimiento y memoria en restauracion sintetica 512 x 512 (RTX 5060 Ti 16 GB, sm_120):

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs original | Memoria pico original (MiB, alloc/reserved) | Portable | Kernels |
|---|---|---|---|---|---|---|---|
| `gfpgan-v1.4` | 21.9 | 20.4 | 8.87 | 2.5x | 563 / 670 | 429 / 466 | 336 / 410 |

Arranque y primera llamada:

| Modelo | Carga original (s) | Portable | Kernels | Primera llamada original (s) | Portable | Kernels |
|---|---|---|---|---|---|---|
| `gfpgan-v1.4` | 0.86 | 0.83 | 0.57 | 0.33 | 0.21 | 0.05 |

`torch.compile` y TensorRT (entrada 512 x 512):

| Modelo | Portable | Compile | TensorRT (fp16) | Kernels | Preparacion compile (s) | ONNX + engine (s) | Memoria pico portable (MiB) | Compile | Kernels | TensorRT |
|---|---|---|---|---|---|---|---|---|---|---|
| `gfpgan-v1.4` | 20.4 ms | 12.5 ms | 15.8 ms | 8.87 ms | 27.3 | 115 | 429 / 466 | 360 / 428 | 336 / 410 | 609 / 644 |

En tamanos fijos superiores (480x640, 720x1280, 1080x1920, 12 MP 3000x4000) el modelo reporta celdas vacias o `input error` en 1080x1920 para ambos backends; no hay datos de tiempo/memoria para esas resoluciones.

## Requisitos de hardware

- VRAM estimada: 0.5 GiB pico asignado (0.6 GiB reservado) en `portable` fp16 para 512 x 512; 336 MiB asignados / 410 MiB reservados en `kernels`; 609 / 644 MiB con TensorRT (engine + torch).
- GPU recomendada segun mediciones: NVIDIA GeForce RTX 5060 Ti 16 GB (sm_120); el repo no publica mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, con menos de 1 GiB de VRAM pico en 512 x 512 fp16.
- Opciones de despliegue: libreria `fastforks` (backends `portable` y `kernels`), `torch.compile`, exportacion ONNX + TensorRT. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen).
- Latencia y throughput: 8.87 ms por imagen 512 x 512 en `kernels` (2.5x frente al original a 21.9 ms); 12.5 ms con `torch.compile`; 15.8 ms con TensorRT fp16. Primera llamada en `kernels`: 0.05 s.
- Entrada minima: cualquier H x W >= 512, con relleno a multiplo de 32; imagenes grandes requieren `tile=`.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas frente a otros modelos de restauracion facial (por ejemplo CodeFormer, RestoreFormer o GPEN). Los unicos datos comparativos disponibles son frente al codigo original de GFPGAN v1.4 en el mismo checkpoint y protocolo:

| Modelo | Parametros | Contexto | PSNR / SSIM (DAEFR CelebA-Test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GFPGAN v1.4 (fastforks, portable) | no disponible | no aplica | 20.90 / 0.5854 | Apache-2.0 | pesos en GitHub TencentARC; card en HF |
| GFPGAN v1.4 (fastforks, kernels) | no disponible | no aplica | 20.90 / 0.5854 | Apache-2.0 | idem |
| GFPGAN v1.4 (codigo original, fp32) | no disponible | no aplica | 20.91 / 0.5855 | Apache-2.0 | GitHub TencentARC |
| CodeFormer, RestoreFormer, GPEN | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo procesa recortes faciales alineados de 512 x 512; no detecta, alinea ni recompone el rostro en la imagen completa.
- La metrica de precision reportada (PSNR/SSIM) se limita a los recortes emparejados de DAEFR CelebA-Test; no hay evaluacion en otros dominios.
- En tamanos fijos documentados (480x640, 720x1280, 1080x1920, 12 MP) el modelo reporta celdas vacias o `input error` en 1080x1920; para imagenes grandes debe usarse `tile=`.
- El paquete original se describe como research-use package; aunque la licencia declarada es Apache-2.0, conviene revisar los ficheros `LICENSE` del repositorio TencentARC antes de uso comercial.
- El repo `fastforks/gfpgan` no aloja pesos: la descarga y verificacion SHA-256 de los pesos originales corre a cargo del usuario.
- Tier experimental: no hay garantias de estabilidad de API ni de soporte a largo plazo.
- No hay datos sobre sesgos, riesgo de alucinacion visual ni comportamiento en dominios fuera de rostros humanos.
- No se documentan requisitos de idioma (no aplica) ni restricciones de contexto (no aplica).

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/gfpgan
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernel-libs
- Codigo original GFPGAN (TencentARC): https://github.com/TencentARC/GFPGAN (commit `7552a7791caa`)
- Pesos GFPGANv1.4: https://github.com/TencentARC/GFPGAN/releases/download/v1.3.0/GFPGANv1.4.pth
- Release v1.3.0: https://github.com/TencentARC/GFPGAN/releases/tag/v1.3.0
- Licencia original: https://github.com/TencentARC/GFPGAN/blob/7552a7791caad982045a7bbe5634bbf1cd5c8679/LICENSE
- README original: https://github.com/TencentARC/GFPGAN/blob/7552a7791caad982045a7bbe5634bbf1cd5c8679/README.md
- Card TOML con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/restoration/models/gfpgan/card.toml
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
