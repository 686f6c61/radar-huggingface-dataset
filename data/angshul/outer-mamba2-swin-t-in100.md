# Angshul/outer-mamba2-swin-t-in100

## Resumen

SwinOuterMamba2 es un backbone de visión para clasificación de imágenes que reemplaza la atención de ventana desplazada (shifted-window self-attention) de Swin Transformer por mezcladores Mamba-2 separables en 2D mediante producto exterior (outer-product) y escaneo SSD. Lo desarrolla el usuario Angshul y se publica bajo licencia MIT como checkpoint experimental alineado con Swin-T, con 29,78 millones de parámetros y entrada estándar de 224x224 píxeles.

El modelo se ha entrenado específicamente sobre el subconjunto `clane9/imagenet-100` (100 clases, 126.689 imágenes de entrenamiento y 5.000 de validación) durante 10 épocas en una única NVIDIA L4, con una primera fase de alineación de mezcladores con el backbone Swin-T congelado y una segunda fase de ajuste completo. Es relevante como prueba de concepto de la sustitución de self-attention por modelos de espacio de estados (SSM) en arquitecturas jerárquicas tipo Swin, manteniendo las operaciones de PatchEmbed y PatchMerging de `timm`.

El interés técnico reside en la doble implementación del escaneo (`dual` para resoluciones bajas y `triton` para resoluciones altas), que permite escalar la memoria de forma lineal en píxeles a partir de 512x512 y evita la materialización de matrices densas de decaimiento. No obstante, a 224x224 con batch 32 el modo `dual` consume 6,22 veces más VRAM que Swin-T, por lo que su despliegue en producción resulta menos eficiente que el modelo de referencia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida jerárquica tipo Swin-T con mezcladores Mamba-2 SSD 2D separables por producto exterior (`SwinOuterMamba2`) |
| Parametros totales | 29.779.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (visión; entrada de referencia 224x224, probado hasta 1024x1024 en modo `features_only`) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; no se documentan cuantizaciones GGUF, INT8 ni INT4) |
| Idiomas soportados | No disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (113,62 MiB) |

## Arquitectura y entrenamiento

La arquitectura replica la disposición de etapas de Swin-T (canales 96/192/384/768 con reducciones H/4, H/8, H/16 y H/32) pero sustituye la atención de ventana desplazada por mezcladores Mamba-2 con `d_state=32`, convolución depthwise 3x3 y `mlp_ratio=4.0`. El escaneo permite dos modos: `dual`, que materializa matrices densas de decaimiento de tamaño L x L cuando H*W <= 3600, y `triton`, que implementa un escaneo de memoria lineal en BF16 para resoluciones superiores. Las capas `PatchEmbed` y `PatchMerging` coinciden exactamente con las de `timm==1.0.32` (diferencia 0,00e+00), y el 92,6 % del backbone (27,50M de 29,70M parámetros) se inicializa desde `timm/swin_tiny_patch4_window7_224.ms_in1k`.

El entrenamiento consta de dos fases sobre `clane9/imagenet-100` con batch efectivo 128. En la fase 1 (épocas 1-2) se congelan los pesos no mezcladores, dejando 10,93M parámetros entrenables con `align_lr=2e-3`, alcanzando 92,64 % Top-1 y 99,10 % Top-5. En la fase 2 (épocas 3-10) se ajustan los 29,78M parámetros con `ft_lr=5e-4` (0,2x en el backbone copiado), rampa de DropPath de 0,0 a 0,1 y una pérdida combinada `CE(100-cls) + 0.5 * KL(1000-cls, T=2.0) + 1.0 * (1 - cos)`. El modelo recupera de forma monótona tras la caída de la época 3 (89,42 %) hasta su mejor resultado en la época 10. La verificación de paridad reporta 3,81e-06 de diferencia en forward entre `dual` y `triton` en FP32, y 0,00e+00 entre el checkpoint exportado y `ckpt_best.pt`.

## Capacidades

- Clasificación de imágenes en 100 clases (cabeza entrenada sobre ImageNet-100), con salida logits de forma (B, 100).
- Extracción de características multimodales intermedias mediante `features_only=True`, devolviendo mapas de (B,96,H/4,W/4), (B,192,H/8,W/8), (B,384,H/16,W/16) y (B,768,H/32,W/32), aptos como backbone para detección, segmentación o clasificación aguas abajo.
- Clasificación zero-shot con cabeza de 1.000 clases congelada de Swin-T: 93,56 % Top-1 y 99,24 % Top-5 en el subconjunto de 100 clases.
- Escalado a resoluciones superiores a 224x224 en modo `triton` con coste de memoria lineal (probado a 512x512 y 1024x1024 en extracción de características).
- Compatibilidad con BF16 y con dos órdenes de escaneo (`rc` y `cr`).
- No dispone de capacidades de texto, tool calling, generación, agentes ni multimodalidad texto-imagen.

## Casos de uso

- Clasificación de imágenes en dominios con 100 categorías cerradas: el modelo ofrece 93,22 % Top-1 con su cabeza nativa, suficiente para tareas de filtrado o etiquetado de catálogo en entornos de investigación con 100 clases predefinidas.
- Backbone para modelos aguas abajo: gracias a `features_only=True` y a la alineación de canales con Swin-T (96/192/384/768), se puede insertar en arquitecturas de detección o segmentación existentes sin rediseñar las conexiones.
- Investigación en sustituciones de atención por SSM: su paridad exacta con Swin-T en PatchEmbed y PatchMerging y sus métricas de similitud coseno (0,9063) permiten aislar el efecto del mezclador Mamba-2 frente a la atención de ventana.
- Procesamiento de imágenes de alta resolución en extracción de características: el modo `triton` procesa 1024x1024 con 1.266,3 MiB de VRAM pico y 92,01 ms por imagen en una L4, viable para pipelines de análisis de imágenes satelitales o médicas por lotes pequeños.
- Estudio comparativo de eficiencia de arquitecturas híbridas: permite medir en una misma GPU (L4) el balance latencia/memoria de `dual` frente a `triton` y frente a Swin-T usando los benchmarks publicados.
- Educación y reproducción de experimentos: el repositorio, el procedimiento de dos fases y las métricas de alineación facultan la replicación del entrenamiento en una sola GPU de 24 GB (L4) en torno a 5 horas.

## Benchmarks y rendimiento

| Modelo / cabeza de evaluación | Top-1 (100 clases) | Top-5 (100 clases) | CE (ls=0) | Coseno etapa 4 vs Swin-T | KL(1k, T=2.0) |
|---|---|---|---|---|---|
| SwinOuterMamba2 (cabeza 100-cls, época 10) | 93,22 % | 99,16 % | 0,3324 | 0,9063 | 0,1101 |
| SwinOuterMamba2 + cabeza 1k congelada de Swin-T (zero-shot) | 93,56 % | 99,24 % | n/a | 0,9063 | 0,1101 |
| Swin-T (`timm`, cabeza 1k sin ajustar, referencia zero-shot) | 92,84 % | 99,22 % | n/a | 1,0000 | 0,0000 |

Evaluación sobre las 5.000 imágenes de validación de `clane9/imagenet-100` en BF16.

| Modelo | Backend | Batch / entrada | Latencia mediana | Throughput | VRAM pico |
|---|---|---|---|---|---|
| Swin-T (`timm`) | window attn | bs=32, 224x224 | 34,48 ms | 928,0 img/s | 688,4 MiB |
| SwinOuterMamba2 | `dual` | bs=32, 224x224 | 131,27 ms | 243,8 img/s | 4.283,0 MiB |
| Swin-T (`timm`) | window attn | bs=1, 224x224 | 14,20 ms | 70,4 img/s | 304,0 MiB |
| SwinOuterMamba2 | `dual` | bs=1, 224x224 | 19,31 ms | 51,8 img/s | 473,7 MiB |
| SwinOuterMamba2 (`features_only`) | `triton` | bs=1, 512x512 | 20,60 ms | 48,5 img/s | 537,3 MiB |
| SwinOuterMamba2 (`features_only`) | `triton` | bs=1, 1024x1024 | 92,01 ms | 10,9 img/s | 1.266,3 MiB |

El autor advierte que, sobre la cabeza completa de 1.000 clases, el Top-1 crudo de 83,56 % (Top-5 95,98 %) frente al 77,62 % (Top-5 94,10 %) de Swin-T se debe principalmente al sesgo de clase derivado del entrenamiento con 100 clases (al menos un 10,00 % de las imágenes de validación caen en las otras 900 clases, frente al 15,22 % de Swin-T), y no constituye evidencia de superioridad en ImageNet-1K.

## Requisitos de hardware

- VRAM en inferencia: 473,7 MiB pico con bs=1 a 224x224 en modo `dual`; 4.283,0 MiB pico con bs=32 a 224x224 en modo `dual`; 537,3 MiB pico a 512x512 y 1.266,3 MiB a 1024x1024 en modo `triton` (`features_only`).
- GPU recomendadas: NVIDIA L4 (referencia de todos los benchmarks y del entrenamiento). Cualquier GPU con al menos 5 GB de VRAM en BF16 puede ejecutar inferencia con bs=32 a 224x224.
- Cabe en GPU de consumo: sí; con bs=1 a 224x224 (474 MiB) entra en GPU de 8 GB como RTX 3060, RTX 4060 o RTX 3070, y con bs=32 (4,3 GB) entra en RTX 4090, RTX 4080 o RTX 3090.
- Opciones de despliegue: la librería específica `outer_mamba2` (no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI). El modo `triton` requiere Triton; el modo `dual` funciona con PyTorch estándar.
- Latencia y throughput: en L4 con BF16, 131,27 ms y 243,8 img/s con bs=32 en modo `dual`; 19,31 ms y 51,8 img/s con bs=1. Frente a Swin-T, el modo `dual` supone 3,81x más latencia y 6,22x más VRAM con bs=32, y 1,36x / 1,56x con bs=1. El modo `triton` añade 1,29 ms y 63,6 MiB al pasar de 224x224 a 512x512.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SwinOuterMamba2 (Swin-T-aligned) | 29,78M | 224x224 estándar; `triton` hasta 1024x1024 | 93,22 % Top-1 en ImageNet-100 (100 clases) | MIT | Hugging Face, librería `outer_mamba2` |
| Swin-T (`timm/swin_tiny_patch4_window7_224.ms_in1k`) | 28,29M (backbone de referencia) | 224x224 | 92,84 % Top-1 y 99,22 % Top-5 como referencia zero-shot en el subconjunto de 100 clases | MIT | Disponible en `timm` |
| Alternativas SSM de visión (VMamba, MambaVision) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No evaluadas en la información disponible |

El modelo solo es directamente comparable con Swin-T, del que hereda la geometría y el 92,6 % de los pesos; los datos publicados no incluyen comparativas con otras arquitecturas SSM de visión.

## Limitaciones y advertencias

- Sesgo de clase: entrenado exclusivamente con 100 clases de ImageNet-100; al usar la cabeza de 1.000 clases, al menos un 10,00 % de las imágenes de validación pertenecen a las 900 clases no vistas. El aparente 83,56 % Top-1 en 1k no debe interpretarse como rendimiento en ImageNet-1K.
- Riesgo de sobreajuste al dominio: 10 épocas sobre 126.689 imágenes de un subconjunto depurado de ImageNet; no se documenta evaluación fuera de distribución ni sesgos demográficos o de dominio.
- Coste en inferencia: el modo `dual` a 224x224 con bs=32 consume 6,22x la VRAM de Swin-T y 3,81x la latencia, lo que puede inhabilitar despliegues con memoria o SLA estrictos.
- Limitación de resolución en `dual`: con `H * W > 3600` debe usarse `triton`; en el modo denso, solo la matriz `G` de la etapa 1 a 1024x1024 en BF16 ocuparía 24,0 GiB.
- Restricciones de datos: aunque la licencia del modelo es MIT, las imágenes de ImageNet subyacentes en `clane9/imagenet-100` están sujetas a los términos no comerciales de investigación y educación de ImageNet, lo que limita el uso comercial de derivados entrenados con esos datos.
- Biblioteca no estándar: depende de `outer-mamba2`, sin integración documentada en runtimes habituales de producción como vLLM, TGI o llama.cpp, y el repositorio de pesos ocupa solo 0,1 GB.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes y no admite entradas multimodales fuera de imagen.
- Madurez: el checkpoint tiene 0 descargas y 0 likes en el momento de la consulta y se publicó el mismo día, sin revisión comunitaria ni evaluación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Angshul/outer-mamba2-swin-t-in100
- Dataset: clane9/imagenet-100 (referenciado en la model card; no se proporciona URL directa)
- Modelo base de inicialización: `timm/swin_tiny_patch4_window7_224.ms_in1k` (referenciado en la model card; no se proporciona URL directa)
- Artículos, demos y repositorios adicionales: no disponibles en la información proporcionada.
