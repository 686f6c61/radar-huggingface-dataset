# Mathieuchal/mmc-b160-m4-shaped

## Resumen

MMC-B-160 (m=4, shaped source) es un generador de imágenes condicional por clase para ImageNet 256×256 que opera en un solo paso y en espacio de píxeles. Lo desarrolla Mathieuchal (Chalvidal) y se deriva del artículo *Generative Couplings via Majorization–Minimization* (Chalvidal y Vanden-Eijnden, 2026). El modelo parte del checkpoint de preentrenamiento Priming-B-160 (Park et al., 2026) y lo post-entrena con la pérdida MMC, que sustituye los planes entrópicos de Sinkhorn por asignaciones exactas sin sesgo, emparejando cada átomo de ruido con m = 4 imágenes reales en cada uno de los 97 mapas de características congelados.

La arquitectura es un transformer de 115 millones de parámetros que genera una imagen en un único forward pass, sin VAE y sin classifier-free guidance. La innovación principal es la "shaped source": una fuente gaussiana fija, ajustada a las imágenes ruidosas que Priming vio durante el preentrenamiento (nivel de ruido s = 0,8), que sustituye al ruido blanco estándar. Esto reduce el FID-50k a 1,224 ± 0,009, frente a 1,384 del Priming-B-160 publicado.

El modelo es relevante porque demuestra que la generación de imágenes en un solo paso en espacio de píxeles puede alcanzar FID cercanos al estado del arte sin VAE ni muestreo iterativo, lo que simplifica enormemente el despliegue en producción. Su licencia Apache 2.0 y su reducido tamaño (0,5 GB) lo hacen accesible para experimentación en hardware modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (pixel-space, one-step, sin VAE) |
| Parámetros totales | 115.063.936 (~115M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (generación de imágenes, no texto) |
| Tipos de cuantización | no disponible (pesos FP32; se recomienda BF16 autocast) |
| Idiomas soportados | no disponible (modelo de imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El modelo es un transformer de 115M de parámetros que genera imágenes de 256×256 en un solo paso directamente en espacio de píxeles, sin codificador VAE ni decodificador. Se inicializa desde el checkpoint de preentrenamiento Priming-B-160 y se post-entrena durante 25.000 actualizaciones con la pérdida MMC (Majorization–Minimization Couplings). Esta pérdida sustituye las divergencias de Sinkhorn del post-entrenamiento original de Priming —que comparaban imágenes generadas y reales en 97 mapas de características congelados— por asignaciones exactas sin sesgo, emparejando cada átomo de ruido con m = 4 imágenes reales por mapa de características. La variante "shaped source" añade una fuente gaussiana fija, calculada una sola vez a partir del conjunto de entrenamiento (5 MB), cuya media es la banda DCT de baja frecuencia de la imagen media de cada clase y cuya covarianza es una covarianza de color 3×3 por frecuencia DCT, ajustada a las entradas de preentrenamiento de Priming en nivel de ruido s = 0,8. No hay RLHF ni DPO; el entrenamiento es puramente de post-entrenamiento generativo supervisado por la pérdida de acoplamiento. El modelo no usa classifier-free guidance (guidance_scale debe permanecer en 1).

## Capacidades

- Generación de imágenes condicional por clase para ImageNet 256×256 en un solo paso (one-step generation).
- Generación en espacio de píxeles sin VAE ni decodificador latente.
- Condicionamiento por etiqueta de clase (ids 0–999 según el orden de ImageNet-1k, más la etiqueta nula 1000).
- Generación sin guidance (no soporta classifier-free guidance).
- Fuente "shaped" integrada que transforma ruido blanco en la distribución de entrada esperada por el modelo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de imágenes).
- No tiene capacidades multilingües ni de texto.
- No dispone de modo thinking, visión, audio ni otras capacidades especiales.

## Casos de uso

- Generación de imágenes sintéticas para aumento de datos en tareas de clasificación de ImageNet: el modelo produce imágenes condicionadas por clase con FID 1,22, útiles para ampliar conjuntos de entrenamiento pequeños con muestras realistas en un solo forward pass.
- Prototipado rápido de generadores de imágenes en investigación: al ser un transformer de 115M con licencia Apache 2.0 y pesos de 0,5 GB, permite iterar sobre arquitecturas y pérdidas sin necesidad de infraestructura de gran escala.
- Evaluación comparativa de pérdidas de post-entrenamiento: sirve como referencia reproducible (misma arquitectura, datos, optimizador y 25.000 actualizaciones) para comparar MMC frente a Sinkhorn en experimentos controlados.
- Despliegue en entornos con recursos limitados: al generar en un solo paso y sin VAE, la latencia y el consumo de memoria son mucho menores que los de modelos de difusión iterativos, lo que facilita su integración en servicios de generación de imágenes bajo demanda.
- Educación y divulgación: el modelo y su código asociado permiten explicar de forma práctica conceptos de transporte óptimo, acoplamientos generativos y generación en un solo paso en espacio de píxeles.
- Investigación en fuentes de ruido: la componente "shaped source" (mapa afín fijo de 5 MB) es un caso de estudio concreto sobre cómo adaptar la distribución de entrada a la observada en preentrenamiento para mejorar la calidad generativa.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index), sobre ImageNet 256×256, un paso, sin guidance, FID-50k media de 3 semillas de muestreo:

| Modelo | Pérdida de post-entrenamiento | FID ↓ | FDr⁵ ↓ |
|---|---|---|---|
| Priming-B-160, publicado | Sinkhorn | 1,384 | 11,229 |
| Priming-B-160, reproducción del autor | Sinkhorn | 1,365 ± 0,023 | 11,218 ± 0,024 |
| MMC-B-160, m = 4 | MMC | 1,257 ± 0,019 | 11,238 ± 0,010 |
| MMC-B-160, m = 4, regiones 4×4 | MMC | 1,232 ± 0,004 | 10,811 ± 0,036 |
| **MMC-B-160, m = 4, shaped source (este modelo)** | MMC | **1,224 ± 0,009** | **10,800 ± 0,004** |

Evaluación en entrenamiento de este modelo (una semilla de 50k imágenes): Inception Score 285,9, precision 0,783, recall 0,641. Las puntuaciones por semilla están en `conversion.json`. El modelo mayor MMC-L-160 alcanza FID 1,03.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 0,5 GB en FP32; con activaciones y pipeline completo, se estima un uso de VRAM moderado (del orden de pocos GB), aunque no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU con soporte CUDA y BF16; el ejemplo oficial usa `.to("cuda")` con autocast BF16. Funciona en CPU (verificación del autor en CPU con FP32 y BF16 autocast).
- Cabe en GPU de consumo: sí, por el reducido tamaño del modelo (115M parámetros, 0,5 GB); tarjetas como RTX 3060, RTX 4070 o RTX 4090 son suficientes.
- Opciones de despliegue: diffusers (DiffusionPipeline con `trust_remote_code=True`), revisión fijada (`702bc190368c8ab3fc03d646ed5c7d2c08489704`); probado con diffusers 0.37.1 y PyTorch 2.6. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles. Al ser generación en un solo paso, la latencia es considerablemente menor que la de modelos de difusión iterativos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FID (ImageNet 256) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MMC-B-160 (m=4, shaped) | 115M | no aplica | 1,224 | Apache 2.0 | Hugging Face (este repo) |
| Priming-B-160 | 115M (aprox.) | no aplica | 1,384 | no disponible en la información | Hugging Face (jaykim1102/priming) |
| MMC-L-160 | no disponible | no aplica | 1,03 | no disponible en la información | Hugging Face (Mathieuchal/mmc-l160-m8-shaped) |

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre ImageNet-1k, hereda los sesgos de representación y etiquetado de ese conjunto de datos.
- Riesgo de alucinación: no aplica en el sentido textual, pero el modelo puede generar imágenes poco fieles a la clase solicitada en casos límite; el FID de 1,22 indica alta fidelidad media, no garantía por muestra.
- Limitaciones de contexto o idioma: no es un modelo de texto; no soporta contexto lingüístico ni instrucciones en lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base (Priming) y los datos de entrenamiento (ImageNet-1k) pueden tener sus propias condiciones que el usuario debe verificar.
- Caveat para producción: requiere `trust_remote_code=True`, lo que ejecuta código Python del repositorio (`pipeline.py`, `transformer/transformer_priming.py`, `scheduler/scheduling_priming.py`, `source/source_shaping.py`); se recomienda leerlo y fijar una revisión. `guidance_scale` debe permanecer en 1 (no hay classifier-free guidance). Cargar con `torch_dtype=torch.bfloat16` castea los pesos y cambia el modo numérico respecto a la evaluación (pesos FP32 bajo autocast BF16). La verificación del autor es de la conversión, no una nueva evaluación de 50k muestras.

## Enlaces

- Hugging Face: https://huggingface.co/Mathieuchal/mmc-b160-m4-shaped
- Paper: https://arxiv.org/abs/2612.10032
- Página del proyecto: https://mathieuchal.github.io/generative-couplings/
- Código: https://github.com/mathieuchal/majorization-minimization-couplings
- Modelo base (Priming): https://huggingface.co/jaykim1102/priming
- Modelo mayor MMC-L-160: https://huggingface.co/Mathieuchal/mmc-l160-m8-shaped
- Paper de Priming (Park et al., 2026): https://huggingface.co/jaykim1102/priming
