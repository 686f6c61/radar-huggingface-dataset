# haoyu23/MEROS

## Resumen

MEROS es un operador de atención dispersa y sin entrenamiento (training-free) que sustituye la autoatención global de Vision Transformers (ViT) congelados en resoluciones altas, de 2K a 8K en imagen y 4K en vídeo. Lo desarrolla el grupo CV-AC (repo `haoyu23/MEROS` en Hugging Face, código en `github.com/CV-AC/MEROS`) y se publica bajo licencia Apache 2.0. No es un modelo de pesos nuevos: es una capa de aceleración que se aplica in-place sobre backbones preentrenados mediante `meros.apply_meros(model, r=8)`, sin reentrenar, sin modificar pesos y sin descartar tokens de parche.

La innovación clave es que, para cada consulta de parche, MEROS calcula exactamente su mosaico local de 16x16 y los tokens globales (CLS y registros), y estima las claves lejanas mediante pares fijos reflejados respecto al centro (`1/r` claves ponderadas por `r` con un desplazamiento de logit `+log r`) dentro de un único kernel denso de GPU. El resultado es una aceleración de la autoatención global de 4,04x a 1K hasta 24,8x a 8K frente a FlashAttention-2 en DINOv3-B sobre NVIDIA B300, con un error relativo de atención que baja de 0,180 a 1K a 0,027 a 8K.

Es relevante ahora porque permite procesar imágenes nativas de 2K a 8K y vídeo 4K en streaming en una sola GPU sin tiling, sin downsampling y sin OOM, en tareas de profundidad monocular, segmentación semántica, matting alfa, SAM y torres de visión de VLM de 8K (Qwen3-VL, GLM-4.6V, Kimi-VL).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Operador de atención dispersa para Vision Transformers (ViT); no es un modelo con pesos propios |
| Parametros totales | No disponible (depende del ViT base sobre el que se aplique; p. ej. DINOv3-B, DINOv3-L) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica como contexto textual; opera sobre rejillas de hasta 262k tokens de parche (imagen 8192x8192 en DINOv3-L) |
| Tipos de cuantizacion | No disponible (el operador se ejecuta en BF16; no se documentan cuantizaciones del operador) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas propias) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (no publica pesos; se distribuye como paquete Python con kernels Triton y CuTe DSL) |

## Arquitectura y entrenamiento

MEROS no entrena ningún modelo: es un operador de atención denso implementado en PyTorch, Triton y CuTe DSL que reemplaza la autoatención global en ViT congelados. Para cada consulta de parche combina tres componentes: atención exacta sobre su mosaico local de 16x16, atención exacta sobre los tokens globales (CLS y registros) y una estimación de las claves lejanas mediante pares fijos reflejados respecto al centro, con `1/r` claves ponderadas por `r` y un desplazamiento de logit `+log r`. Todo se ejecuta en un único kernel denso de GPU, conservando todos los tokens de parche y siendo compatible con RoPE, sesgos de posición relativa y cabezas de predicción existentes.

Al no haber entrenamiento, no hay dataset ni fases de RLHF/DPO asociadas. La innovación técnica es precisamente esa: un reemplazo drop-in que no requiere reentrenamiento, no cambia pesos y no descarta tokens, con kernels que se compilan automáticamente en el primer uso (validado en Python 3.12, PyTorch 2.10 con CUDA 12.9 y Triton 3.6 sobre Blackwell B200/B300, Hopper H100/H200 y GPUs CUDA `sm_80+`). El error relativo de atención decrece al aumentar la resolución (se reduce a la mitad cada vez que se duplica el lado de la imagen), de modo que el operador es simultáneamente más rápido y más preciso a mayor resolución.

## Capacidades

- Aceleración de autoatención global en ViT congelados en resoluciones de 2K a 8K en imagen y 4K en vídeo, sin tiling ni downsampling.
- Compatibilidad con RoPE, sesgos de posición relativa y cabezas de predicción existentes.
- Integración automática por familia de modelo mediante `meros.registry` (DINOv3, DINOv2, ViTMAE, ViT, CLIPVisionModel, SiglipVisionModel, DeiT III, entre otros).
- Soporte de tareas downstream: estimación de profundidad monocular (Depth Anything V2, MoGe-1/2/3), profundidad de vídeo (Depth Pro 2), segmentación semántica, matting alfa (ViTMatte), Segment Anything (SAM) y torres de visión de VLM de 8K (Qwen3-VL, GLM-4.6V, Kimi-VL).
- Ejecución en streaming de vídeo 4K con caché KV de 16 fotogramas en bloques de Depth Pro 2.
- API directa del operador: `meros.meros_attention(q, k, v, grid=(128, 128), num_special=5, layer=0, r=8)`.
- Restauración exacta de la atención original mediante `handle.remove()`.
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingüismo propias.

## Casos de uso

- Profundidad de vídeo 4K en streaming: aplicar MEROS a Depth Pro 2 permite procesar vídeo 4096x2304 a 706 ms/fotograma en H200 (frente a 4,60 s con FlashAttention-2, 6,5x más rápido) y a 554 ms/fotograma en B300 (frente a 4,07 s, 7,3x más rápido), con caché KV de 16 fotogramas y pesos oficiales congelados.
- Inferencia de ViT a 8K en una sola GPU: con DINOv3-L sobre una imagen 8192x8192 (262k tokens), MEROS `r=8` termina en 0,96 s frente a 18,43 s de FlashAttention-2 (19,1x más rápido) en B300, con similitud coseno de características de parche superior a 0,995.
- Segmentación semántica de alta resolución: sustituir la atención global de backbones tipo DINOv2/DINOv3 o ViT de timm para segmentar imágenes 2K-8K sin redimensionar, manteniendo los tokens de parche completos y las cabezas de predicción originales.
- Matting alfa y recorte fino: acelerar ViTMatte en imágenes de alta resolución para pipelines de producción de vídeo o fotografía donde el detalle de bordes exige resolución nativa.
- Segment Anything (SAM) a alta resolución: reducir el coste de la atención global del encoder de imagen de SAM en escenas 4K-8K sin aplicar tiling ni perder tokens.
- Torres de visión de VLM de 8K: acelerar las torres de visión de Qwen3-VL, GLM-4.6V y Kimi-VL para que procesen imágenes 8K nativas en una sola GPU, habilitando casos de inspección de documentos, satélite o microscopía.
- Investigación en eficiencia de atención: usar el operador `meros_attention` como referencia para experimentar con atención dispersa densa en Triton/CuTe DSL y medir el compromiso entre error relativo y velocidad a distintas resoluciones.

## Benchmarks y rendimiento

| Benchmark / escenario | Modelo / hardware | MEROS r=8 | FlashAttention-2 | Mejora |
|---|---|---|---|---|
| Autoatención global, 1K | DINOv3-B, B300 | No disponible (4,04x) | Referencia | 4,04x |
| Autoatención global, 8K | DINOv3-B, B300 | No disponible (24,8x) | Referencia | 24,8x |
| Error relativo de atención, 1K | DINOv3-B, B300 | 0,180 | — | — |
| Error relativo de atención, 8K | DINOv3-B, B300 | 0,027 | — | — |
| Backbone completo, 8K (14 ViT) | B300 | — | — | 13,9x a 20,2x |
| DINOv3-L, imagen 8192x8192 (262k tokens) | B300, BF16 | 0,96 s | 18,43 s | 19,1x |
| Depth Pro 2-H+, 4096x2304, vídeo "Plaza" | H200, BF16 | 706 ms/fotograma | 4,60 s/fotograma | 6,5x |
| Depth Pro 2-H+, 4096x2304, vídeo "Subway" | B300, BF16 | 554 ms/fotograma | 4,07 s/fotograma | 7,3x |

Similitud coseno de características de parche en DINOv3-L a 8K: superior a 0,995. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del ViT base y de la resolución. El operador evita el OOM en imágenes 2K-8K y vídeo 4K que sí provoca la atención global densa.
- GPUs recomendadas: Blackwell B200/B300 (con kernels CuTe DSL), Hopper H100/H200, y GPUs CUDA `sm_80+` en general.
- Cabe en GPU consumer: no se documenta; los requisitos de memoria vienen determinados por el ViT base y la resolución, no por MEROS.
- Opciones de despliegue: paquete Python `meros` con kernels Triton y CuTe DSL que se compilan en el primer uso; instalación vía `pip install -e ".[models]"` (Hopper y CUDA general) o `pip install -e ".[blackwell,models]"` (Blackwell). Soporta `CUDAGraphRunner` para captura de grafos CUDA. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 706 ms/fotograma en H200 y 554 ms/fotograma en B300 para Depth Pro 2 a 4096x2304; 0,96 s para DINOv3-L a 8192x8192 en B300.

## Comparativa con modelos similares

| Aspecto | MEROS | FlashAttention-2 | Atención global densa (SDPA) |
|---|---|---|---|
| Tipo | Operador de atención dispersa training-free | Kernel de atención exacta | Atención exacta de referencia |
| Requiere reentrenamiento | No | No | No |
| Descarta tokens | No | No | No |
| Velocidad a 8K (DINOv3-B, B300) | 24,8x sobre FA-2 | Referencia | No disponible |
| Error relativo de atención a 8K | 0,027 | 0 (exacta) | 0 (exacta) |
| Licencia | Apache 2.0 | No disponible en la información | No disponible en la información |
| Disponibilidad | Paquete Python + repo GitHub | Librería CUDA ampliamente disponible | Integrada en PyTorch |

Frente a soluciones de tiling o downsampling de imagen, MEROS mantiene todos los tokens de parche y la resolución nativa, a costa de un error relativo de atención acotado que decrece con la resolución. No se dispone de datos comparativos con otros operadores de atención dispersa en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo con pesos propios: su rendimiento y sus limitaciones heredan las del ViT base sobre el que se aplique.
- Introduce un error relativo de atención no nulo (0,180 a 1K, 0,027 a 8K); aunque decrece con la resolución, puede afectar a tareas que exijan atención exacta a larga distancia.
- Las dimensiones de entrada H y W deben ser múltiplos de 16 * patch_size; para tamaños arbitrarios hay que usar `meros.pad_to_multiple`.
- Requiere GPU CUDA `sm_80+`; no se documenta soporte para CPU, ROCm ni Apple Silicon.
- Los kernels Triton y CuTe DSL se compilan en el primer uso, lo que añade latencia inicial.
- No se documentan sesgos, riesgos de alucinación ni comportamiento multilingüe porque el componente no genera texto.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los modelos base y de los pesos oficiales (por ejemplo, DINOv3 de `facebookresearch`) que se aceleran.
- La información disponible no incluye datos de cuantización ni de despliegue en entornos de servidor de inferencia (vLLM, TGI), por lo que la integración en producción debe validarse por cuenta del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/haoyu23/MEROS
- GitHub: https://github.com/CV-AC/MEROS
- Paper (arXiv:2611.40234): https://arxiv.org/abs/2611.40234
- Página del proyecto: https://cv-ac.github.io/MEROS/
- Tutorial: https://github.com/CV-AC/MEROS/blob/main/docs/TUTORIAL.md
