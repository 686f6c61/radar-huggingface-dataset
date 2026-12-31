# fastforks/siglip

## Resumen

SigLIP (fine-tuned) empaquetado por fastforks es una implementación de inferencia para la torre de visión SigLIP So400m/14 (Zhai et al. 2023) ajustada finamente sobre ImageNet-1k con una cabeza de attention-pool. El modelo original es un Vision Transformer de aproximadamente 400 millones de parámetros con patch size 14 y resolución de entrada fija de 378x378, entrenado con datos WebLI (texto-imagen de Google) y afinado para clasificación de imágenes en las 1000 clases de ImageNet-1k (ILSVRC 2012).

El repositorio fastforks/siglip no aloja pesos: es una model card que actúa como índice, con enlaces a los pesos originales en `timm/vit_so400m_patch14_siglip_378.webli_ft_in1k` y verificación mediante SHA-256. El valor diferencial está en el runtime: ofrece backends `portable` y `kernels` (CUDA kernels propios) con paridad numérica respecto al código original de Hugging Face `pytorch-image-models`, además de mediciones de latencia, memoria y precisión en GPU consumer (RTX 5060 Ti 16 GB, sm_120).

Es relevante para desarrolladores que necesitan un clasificador ImageNet de alta precisión (90,04 % top-1 en el conjunto de validación) con baja latencia (11,6 ms para 224x224 con el backend `kernels`) y un consumo de memoria contenido (877 MiB asignados en portable/kernels frente a 2495 MiB del código original en fp32).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) SigLIP So400m/14 con cabeza de attention-pool |
| Parametros totales | No disponible de forma explícita; la nomenclatura So400m indica aproximadamente 400 millones |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No aplica (entrada de imagen fija de 378x378, redimensionando lado corto a 378 y recorte central) |
| Tipos de cuantizacion | No disponible (el modelo card mide fp16 y fp32; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (tarea de clasificación de imágenes, sin entrada de texto) |
| Licencia | Apache-2.0 (código y pesos); uso comercial permitido según la tabla de variantes |
| Formato de pesos | safetensors (alojado en el repositorio del autor `timm/vit_so400m_patch14_siglip_378.webli_ft_in1k`) |

## Arquitectura y entrenamiento

La torre de visión SigLIP So400m/14 es un Vision Transformer con patch size de 14 píxeles, preentrenado por Google con el objetivo SigLIP (Sigmoid Loss for Language Image Pre-Training, Zhai et al. 2023) sobre datos WebLI, un corpus web de pares imagen-texto que no se ha liberado públicamente. Posteriormente se afinó sobre ImageNet-1k (ILSVRC 2012) para clasificación de 1000 clases con una cabeza de attention-pool, lo que da lugar a la variante `vit_so400m_patch14_siglip_378.webli_ft_in1k`.

Esta implementación de fastforks reproduce la arquitectura original del código de `huggingface/pytorch-image-models` (commit `0df212b369a5`) y ofrece dos backends de ejecución: `portable` y `kernels`. El backend `kernels` ejecuta kernels CUDA propios (`cudnn_hacc`, `fvm_conv`, `fvm_extra`, `fvm_mb`, `fvm_r3`, `torch_ln`, `flash_hacc`, `dw_conv`, `torch_resize`) descargados de `fastforks/kernel-libs` según la arquitectura de GPU. La paridad numérica se verifica contra las salidas de referencia del código original: en CPU float32 la diferencia máxima absoluta en `logits` es <= 0,002; en GPU float16 (modo por defecto) la media es <= 0,02 y el p99 <= 0,08. No se documenta el número de tokens de preentrenamiento ni el uso de RLHF/DPO, que no aplican a un modelo de visión.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k, con salida de logits y utilidad `top(k)` para obtener las k clases más probables.
- Inferencia sobre una imagen RGB de entrada con preprocesado fijo: redimensionado del lado corto a 378 píxeles y recorte central a 378x378. También se han medido ejecuciones a 224x224 en los benchmarks de velocidad.
- Ejecución en GPU NVIDIA con CUDA y PyTorch, en precisión fp16 por defecto y fp32 opcional.
- Selección automática de backend (`mode="auto"`) o forzado de `portable` o `kernels`.
- No dispone de capacidades de generación de texto, razonamiento, tool calling, agentes ni entrada multilingüe: es un clasificador de imágenes puro.
- No se documentan capacidades de visión más allá de la clasificación (sin detección, segmentación ni captioning).

## Casos de uso

- Moderación de contenido en pipelines de imágenes: clasificar fotografías subidas por usuarios en categorías ImageNet para filtrar contenido y añadir metadatos. El modelo aporta 90,04 % top-1 en la validación, suficiente para triaje con umbral de confianza.
- Etiquetado automático de catálogos de productos: generar etiquetas de 1000 clases para inventarios fotográficos con un coste de 11,6 ms por imagen en GPU consumer, lo que permite procesar decenas de miles de imágenes por hora en una sola tarjeta.
- Extracción de características para búsqueda visual: usar los logits o representaciones intermedias como señal de similitud entre imágenes en un motor de búsqueda por imagen o deduplicación de archivos.
- Control de calidad en líneas de producción: clasificar piezas o defectos en un entorno industrial con latencia por debajo de 15 ms, apto para inspección en tiempo real a varias decenas de fotogramas por segundo.
- Investigación en visión por computador: replicar experimentos de SigLIP con paridad numérica verificada (diferencia máxima 0,002 en fp32) frente al código original de `pytorch-image-models`, facilitando comparaciones reproducibles.
- Servicios de clasificación como API interna: desplegar el modelo con el backend `portable` o `kernels` en un servidor con GPU y exponer un endpoint de clasificación; la carga inicial es de 2,11 s en kernels, mucho menor que los 7,52 s del código original.
- Clasificación en entornos con memoria limitada: los 877 MiB asignados en `portable`/`kernels` frente a los 2495 MiB del original permiten ejecutar el modelo en GPUs de 8-16 GB junto con otros servicios.

## Benchmarks y rendimiento

Precisión en ImageNet-1k (5000 imágenes aleatorias de validación, top-1 / top-5 en %):

| Variante | Backend | top-1 / top-5 |
|---|---|---|
| `vit_so400m_patch14_siglip_378.webli_ft_in1k` | original fp32 | 90,04 / 98,90 |
| `vit_so400m_patch14_siglip_378.webli_ft_in1k` | original fp16 | 90,02 / 98,88 |
| `vit_so400m_patch14_siglip_378.webli_ft_in1k` | portable | 89,98 / 98,94 |
| `vit_so400m_patch14_siglip_378.webli_ft_in1k` | portable fp32 | 90,02 / 98,90 |
| `vit_so400m_patch14_siglip_378.webli_ft_in1k` | kernels | 90,00 / 98,92 |

Velocidad y memoria en clasificación sintética a 224x224 (RTX 5060 Ti 16 GB, sm_120):

| Modelo | Tiempo original fp32 | Original | Portable | Kernels | Aceleración kernels vs original | Memoria pico (MiB, asignada/reservada) original | Portable | Kernels |
|---|---|---|---|---|---|---|---|---|
| `vit_so400m_patch14_siglip_378.webli_ft_in1k` | 76,9 ms | 25,8 ms | 13,4 ms | 11,6 ms | 2,2x | 2495 / 2564 | 877 / 904 | 877 / 904 |

Arranque y primera llamada:

| Modelo | Carga original | Carga portable | Carga kernels | Primera llamada original | Primera llamada portable | Primera llamada kernels |
|---|---|---|---|---|---|---|
| `vit_so400m_patch14_siglip_378.webli_ft_in1k` | 7,52 s | 2,17 s | 2,11 s | 0,35 s | 0,05 s | 0,04 s |

Con `torch.compile` y TensorRT a 224x224: portable 13,4 ms, compile 13,3 ms, TensorRT fp16 11,4 ms, kernels 11,6 ms. Tiempos de preparación: compile 14,2 s (primera llamada en frío) y build ONNX + engine 60,7 s. Memoria pico asignada/reservada: portable 877/904 MiB, compile 909/944 MiB, kernels 877/904 MiB, TensorRT 1701/1752 MiB.

Entrada probada en fp16 con el backend portable en RTX 5060 Ti 16 GB: 378x378 con 0,9 GiB asignados en pico y 1,0 GiB reservados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GiB asignados / 1,0 GiB reservados a 378x378 en fp16 con el backend portable; 877 MiB asignados a 224x224.
- GPU recomendadas: para uso de producción con los kernels probados, NVIDIA RTX 5060 Ti 16 GB (sm_120) es la tarjeta validada en los benchmarks. GPUs profesionales como A100 o H100 no tienen datos publicados, aunque el modelo cabe con holgura en cualquier GPU con más de 2 GB de VRAM. La compatibilidad con arquitecturas anteriores depende de que exista un kernel precompilado en `fastforks/kernel-libs`; los kernels propios requieren drivers NVIDIA recientes.
- Cabe en GPU consumer: sí, en cualquier tarjeta NVIDIA con al menos 2 GB de VRAM para exposición a 224x224 y alrededor de 3 GB para 378x378. No se documenta ejecución en CPU de rendimiento, aunque se menciona verificación de paridad en CPU.
- Opciones de despliegue: framework `fastforks` sobre PyTorch con backends `portable` y `kernels`; exportación y ejecución con TensorRT (11,4 ms a 224x224 en fp16); `torch.compile` (13,3 ms); exportación a ONNX/documentación de engine. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son para modelos de lenguaje y no aplican).
- Latencia y throughput estimados: 11,6 ms por imagen a 224x224 con kernels (equivalente a unos 86 imágenes por segundo en una sola GPU, sin batching documentado); carga del modelo en 2,11 s y primera llamada en 0,04 s con kernels.

## Comparativa con modelos similares

No se han publicado comparativas frente a modelos equivalentes en la información disponible. Como referencia interna, esta implementación de SigLIP So400m/14 afinado en ImageNet-1k alcanza 90,04 % top-1, con código y pesos Apache-2.0 y uso comercial permitido, frente al propio código original de `pytorch-image-models`, que obtiene la misma precisión pero 25,8 ms y 2495 MiB a 224x224 frente a 11,6 ms y 877 MiB. Alternativas como ViT-Large/16, EVA-02 o ConvNeXt se entrenan con protocolos y datasets distintos, pero no hay datos de comparación en la información suministrada.

## Limitaciones y advertencias

- Sesgos conocidos: el preentrenamiento utiliza WebLI, un corpus web no publicado, que puede introducir sesgos de representación geográfica y cultural, además de correlaciones entre texto e imagen; la model card no documenta análisis de sesgos.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede producir etiquetas erróneas con alta confianza en clases fuera de su dominio; los logits de ImageNet-1k se limitan a 1000 categorías.
- Limitaciones de entrada: un único RGB por inferencia con redimensionado a lado corto 378 y recorte central 378x378; se pierde información en los bordes de la imagen original. La resolución de entrenamiento y la ventana de contexto son fijas.
- Restricciones de licencia: código y pesos Apache-2.0 con uso comercial permitido según la tabla de variantes. La model card indica que los datos de entrenamiento incluyen WebLI (no liberado) e ImageNet-1k; conviene verificar las condiciones de ImageNet-1k para usos comerciales, y el texto original se registró como investigación.
- Caveats para producción: el backend `kernels` requiere un kernel precompilado para la arquitectura de la GPU y falla con `BackendUnavailableError` si no existe; depende de un driver NVIDIA reciente y descarga kernels desde `fastforks/kernel-libs` en el primer uso. El uso de TensorRT añade 1701 Mb de pico de memoria y 60,7 s de construcción del engine. Este repositorio no contiene los pesos, por lo que el despliegue depende de la disponibilidad del repositorio de `timm` y de la integridad verificada por SHA-256.
- No soporta entrada de texto ni capacidades multilingües: el nombre SigLIP puede confundirse con modelos multimodal texto-imagen, pero esta ficha es solo la torre de visión para clasificación.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/siglip
- Repositorio de pesos original: https://huggingface.co/timm/vit_so400m_patch14_siglip_378.webli_ft_in1k
- Evidencia de licencia: https://huggingface.co/timm/vit_so400m_patch14_siglip_378.webli_ft_in1k/blob/efb07b5711bda4e3eb24630db9879e0832615ad4/README.md
- Descarga de pesos (safetensors): https://huggingface.co/timm/vit_so400m_patch14_siglip_378.webli_ft_in1k/resolve/efb07b5711bda4e3eb24630db9879e0832615ad4/model.safetensors
- Código fastforks: https://github.com/kleinicke/fastforks
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Definición de variante (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/siglip/card.toml
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original de timm: https://github.com/huggingface/pytorch-image-models (commit `0df212b369a5`)
