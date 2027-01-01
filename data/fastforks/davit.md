# fastforks/davit

## Resumen

DaViT es una arquitectura de vision transformer jerarquica presentada por Ding et al. en 2022 que alterna atencion de ventana (espacial) y atencion por grupos de canales. Este repositorio, `fastforks/davit`, es una model card sin pesos propios: define como descargar los checkpoints originales publicados por el equipo de `timm` en Hugging Face, verificarlos mediante SHA-256 e integrarlos en la libreria `fastforks` para clasificacion de imagenes.

El repositorio cubre tres variantes: `davit_tiny.msft_in1k`, `davit_small.msft_in1k` y `davit_base.msft_in1k`, todas preentrenadas en ImageNet-1k (ILSVRC 2012). La entrada es una imagen RGB de 224x224 fija y la salida son logits de las 1000 clases de ImageNet-1k. El interes actual esta en los benchmarks publicados por el autor de la integracion: los kernels optimizados alcanzan 0.984-1.83 milisegundos por imagen frente a 9.88-20.0 milisegundos del codigo original, es decir, entre 7.0x y 8.4x mas rapido, con reduccion de memoria pico.

Es una integracion de tier experimental orientada a despliegue en GPU CUDA con PyTorch, con dos backends (`portable` y `kernels`) y soporte para `torch.compile` y TensorRT. La licencia es Apache-2.0 tanto en codigo como en pesos, y el uso comercial esta marcado como permitido en la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer jerarquica DaViT con atencion alternada de ventana (espacial) y por grupos de canales |
| Parametros totales | no disponible (tres variantes: tiny, small, base; el numero exacto de parametros no figura en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada fija de 224x224 RGB |
| Tipos de cuantizacion | no disponible (se evaluan fp16 y fp32) |
| Idiomas soportados | no disponible (tarea de clasificacion de imagenes, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (codigo y pesos; uso comercial permitido segun la model card) |
| Formato de pesos | safetensors (los pesos se alojan en los repositorios `timm/davit_*.msft_in1k` y se verifican con SHA-256) |
| Backends | `portable` y `kernels` (CUDA) |
| Salida | logits de 1000 clases de ImageNet-1k |

## Arquitectura y entrenamiento

DaViT (Ding et al., 2022) es un transformer de vision jerarquico que intercala dos mecanismos de atencion: atencion de ventana sobre el eje espacial y atencion por grupos de canales. Esta combinacion busca capturar tanto dependencias locales como globales manteniendo un coste computacional inferior al de un transformer de vision estandar de tamano equivalente. Los tres checkpoints disponibles (`tiny`, `small`, `base`) provienen de los repositorios oficiales de `timm` bajo el sufijo `msft_in1k`, lo que indica preentrenamiento en ImageNet-1k mediante el pipeline de Microsoft para timm.

El entrenamiento se realizo sobre ImageNet-1k (ILSVRC 2012, tarea de clasificacion). La model card no documenta el numero de tokens ni epochs, la composicion exacta del dataset mas alla de ImageNet-1k, ni si se aplicaron etapas de RLHF o DPO (no aplicables en un clasificador de imagenes). El detalle tecnico relevante de esta integracion es la separacion entre backend `portable` (implementacion en PyTorch) y backend `kernels` (kernels CUDA optimizados alojados en `fastforks/kernel-libs`), verificados frente al codigo original de `huggingface/pytorch-image-models` en el commit `0df212b369a5`.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k, con salida de logits.
- Entrada de imagen RGB a resolucion fija de 224x224 (redimensionado del lado corto a 235 y recorte central).
- Ejecucion en GPU CUDA con PyTorch mediante dos backends: `portable` y `kernels`.
- Aceleracion con `torch.compile` y exportacion a ONNX con motor TensorRT en fp16.
- Verificacion de integridad de pesos: los checkpoints se descargan desde los repositorios de `timm` y se validan contra hashes SHA-256 registrados en la model card.
- No incluye generacion de texto, tool calling, razonamiento multi-paso, agentes ni capacidades multilingues: es un clasificador de imagenes puro.

## Casos de uso

- Modulo de clasificacion en pipelines de vision: integrar `davit_base.msft_in1k` como clasificador de 1000 clases en un servicio de inferencia con CUDA, con latencia de 1.83 ms por imagen en el backend `kernels`, adecuado para procesar lotes grandes en tiempo real.
- Filtrado y etiquetado automatizado de imagenes: usar las variantes `tiny` o `small` para preetiquetar datasets antes de revision humana, con 0.984-1.55 ms por imagen y memoria pico de 92-133 MiB en `kernels`.
- Extraccion de caracteristicas para busqueda visual o clustering: el modelo actua como backbone jerarquico en el que se pueden cortar las salidas intermedias para obtener representaciones de imagen; la arquitectura DaViT esta disenada para este uso en tareas downstream.
- Despliegue en edge o GPU de consumo: `davit_tiny.msft_in1k` ocupa 0.1 GiB de pico en fp16 y se ejecuta en 0.984 ms por imagen, lo que permite clasificacion en linea en tarjetas como la RTX 5060 Ti con margen amplio para batching.
- Benchmarking y comparacion de implementaciones: el repositorio registra tiempos y memoria para el codigo original, `portable`, `kernels`, `torch.compile` y TensorRT, util como referencia para decidir la ruta de despliegue en produccion.
- Prototipado academico con DaViT: la integracion permite reproducir los resultados de los checkpoints `timm` sin reimplementar la arquitectura, manteniendo la correspondencia con el codigo original en el commit indicado.
- Validacion de integridad de artefactos en CI/CD: el mecanismo de hash SHA-256 sobre los pesos permite automatizar comprobaciones de que los checkpoints desplegados son exactamente los autorizados.

## Benchmarks y rendimiento

Precision en ImageNet-1k val (5000 imagenes aleatorias, top-1 / top-5 en %):

| Variante | original fp32 | original fp16 | portable | portable fp32 | kernels |
|---|---|---|---|---|---|
| `davit_tiny.msft_in1k` | 83.94 / 96.50 | 83.92 / 96.50 | 83.94 / 96.56 | 83.92 / 96.60 | 83.92 / 96.58 |
| `davit_small.msft_in1k` | 85.18 / 97.20 | 85.16 / 97.20 | 85.24 / 97.18 | 85.22 / 97.20 | 85.22 / 97.20 |
| `davit_base.msft_in1k` | 85.58 / 97.10 | 85.58 / 97.10 | 85.66 / 97.12 | 85.70 / 97.12 | 85.64 / 97.12 |

Latencia y memoria en clasificacion sintetica (entrada 224x224, RTX 5060 Ti 16 GB, sm_120):

| Variante | original fp32 (ms) | original (ms) | portable (ms) | kernels (ms) | Speed-up kernels vs original | Memoria pico kernels (MiB alloc / reserved) |
|---|---|---|---|---|---|---|
| `davit_base.msft_in1k` | 13.4 | 20.0 | 2.26 | 1.83 | 7.3x | 207 / 242 |
| `davit_small.msft_in1k` | 13.0 | 18.8 | 2.00 | 1.55 | 8.4x | 133 / 172 |
| `davit_tiny.msft_in1k` | 6.93 | 9.88 | 1.28 | 0.984 | 7.0x | 92 / 118 |

Comparativa de rutas de compilacion y exportacion (224x224):

| Variante | portable | torch.compile | TensorRT fp16 | kernels | Preparacion compile | Preparacion ONNX + engine |
|---|---|---|---|---|---|---|
| `davit_base.msft_in1k` | 2.26 ms | 5.48 ms | 2.28 ms | 1.83 ms | 21.8 s | 71.1 s |
| `davit_small.msft_in1k` | 2.00 ms | 5.54 ms | 1.92 ms | 1.55 ms | 21.8 s | 66.4 s |
| `davit_tiny.msft_in1k` | 1.28 ms | 3.10 ms | 1.03 ms | 0.984 ms | 15.5 s | 53.8 s |

## Requisitos de hardware

- VRAM para inferencia: 0.1 GiB de pico asignado en fp16 para `davit_tiny` y `davit_small`, y 0.2 GiB para `davit_base` (medido con el asignador de PyTorch en el backend `portable`).
- Memoria pico con backend `kernels`: 92 MiB asignados / 118 MiB reservados en `tiny`, 133 / 172 MiB en `small` y 207 / 242 MiB en `base` (224x224).
- Cabe con holgura en cualquier GPU de consumo con CUDA: los benchmarks se realizaron en una RTX 5060 Ti de 16 GB (sm_120). Por memoria, tambien cabe en GPUs de 4 GB o menos.
- GPUs recomendadas: RTX 5060 Ti o superiores para reproducir los benchmarks; A100, H100 o L40S para despliegues de servidor con mayor concurrencia. No se proporcionan mediciones en esas GPU.
- Opciones de despliegue: backends `portable` y `kernels` de `fastforks`; exportacion a ONNX con motor TensorRT en fp16; `torch.compile` (resulta mas lento que `portable` en los datos publicados: 5.48 ms frente a 2.26 ms en `base`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de vision.
- Tiempos de arranque (load / primera llamada): `base` 0.99 s / 0.56 s en original, 1.41 s / 0.20 s en `portable` y 2.06 s / 0.04 s en `kernels`; `small` 0.53 s / 0.02 s en original, 1.36 s / 0.22 s en `portable` y 1.98 s / 0.06 s en `kernels`; `tiny` 0.39 s / 0.85 s en original, 1.29 s / 0.22 s en `portable` y 1.64 s / 0.04 s en `kernels`.
- Throughput estimado a partir de la latencia por imagen: aproximadamente 546 imagenes/s en `base` y hasta 1016 imagenes/s en `tiny` con `kernels` (un solo flujo, 224x224, sin batching).
- La preparacion de `torch.compile` cuesta entre 15.5 y 21.8 s en la primera llamada; la exportacion a ONNX y construccion del motor TensorRT entre 53.8 y 71.1 s.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion de entrada | Top-1 ImageNet-1k (%) | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| `davit_tiny.msft_in1k` | no disponible | 224x224 | 83.92-83.94 | Apache-2.0 | safetensors | Hugging Face (`timm`), via `fastforks` |
| `davit_small.msft_in1k` | no disponible | 224x224 | 85.16-85.24 | Apache-2.0 | safetensors | Hugging Face (`timm`), via `fastforks` |
| `davit_base.msft_in1k` | no disponible | 224x224 | 85.58-85.70 | Apache-2.0 | safetensors | Hugging Face (`timm`), via `fastforks` |
| Alternativas de la misma categoria (ViT, Swin, ConvNeXt en `timm`) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de otros modelos comparables aparte de las tres variantes de DaViT; no se dispone de cifras de parametros ni de benchmarks frente a ViT, Swin o ConvNeXt.

## Limitaciones y advertencias

- El repositorio no aloja pesos: es una model card mas una capa de integracion. Sin conexion a los repositorios de `timm` y sin las comprobaciones SHA-256, no es funcional por si solo.
- Tier experimental: la propia model card lo etiqueta como tal, por lo que no debe asumirse la misma madurez que una libreria estable en produccion.
- Entrada rigida de 224x224 con redimensionado del lado corto a 235 y recorte central: las imagenes con aspect ratio extremo o sujetos pequenos pueden perder informacion.
- Clasificacion limitada a las 1000 clases de ImageNet-1k: no reconoce categorias fuera de ese vocabulario ni devuelve cajas o mascaras.
- Preentrenamiento unicamente en ImageNet-1k: los sesgos de ese dataset (predominio de categorias de objetos y escenas occidentales, desbalance de clases) se trasladan al clasificador; no se documentan evaluaciones de sesgo ni de robustez ante dominios desplazados.
- Riesgo de sobreconfianza en logits fuera de distribucion: no hay informacion sobre calibracion ni sobre umbrales de rechazo.
- Precision medida en 5000 imagenes aleatorias de la validacion, no en el conjunto completo; las diferencies entre backends estan en el rango de decimas de punto porcentual.
- `torch.compile` no mejora los tiempos publicados: resulta entre 2x y 3x mas lento que `portable` en estos experimentos.
- Uso comercial: la model card marca la licencia Apache-2.0 y el uso comercial como permitido, pero advierte de que el paquete original es de uso en investigacion y recomienda revisar las condiciones antes de cualquier otro uso.
- Los benchmarks se han medido en una unica GPU (RTX 5060 Ti, sm_120, torch 2.14.1+cu130); el comportamiento en otras arquitecturas CUDA no esta documentado.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/davit
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Definicion de variantes y hashes (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/davit/card.toml
- Codigo original (pytorch-image-models, commit `0df212b369a5`): https://github.com/huggingface/pytorch-image-models
- Pesos `davit_base.msft_in1k`: https://huggingface.co/timm/davit_base.msft_in1k
- Pesos `davit_small.msft_in1k`: https://huggingface.co/timm/davit_small.msft_in1k
- Pesos `davit_tiny.msft_in1k`: https://huggingface.co/timm/davit_tiny.msft_in1k
- Evidencia de licencia (README de `davit_tiny`): https://huggingface.co/timm/davit_tiny.msft_in1k/blob/982f32c73d98f9966df4a7178b32b820bed3c1b1/README.md
