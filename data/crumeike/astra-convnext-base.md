# crumeike/astra-convnext-base

## Resumen

ASTRA ConvNeXt-Base es un modelo de clasificación de imágenes especializado en la evaluación de daños estructurales en edificios tras el paso de un tornado, a partir de fotografías de vista a nivel de calle. Lo desarrolla un equipo académico encabezado por Robinson Umeike y publicado en la revista *Expert Systems with Applications* (2026) junto con el artículo "ASTRA: Architectural Insights for Post-Tornado Damage Recognition". El modelo parte de la arquitectura ConvNeXt-Base y se afina sobre el conjunto de datos Quad-State Tornado Damage (QSTD), prediciendo una de seis categorías de daño según la taxonomía IN-CORE (DS0 a DS5, desde "sin daños" hasta "escombros").

El problema que resuelve es la evaluación rápida y estandarizada del daño tras un desastre natural: en lugar de inspecciones manuales costosas, el modelo clasifica imágenes de calle en seis estados de daño con una precisión del 78,82 % en el conjunto de test QSTD y un 92,54 % en precisión top-1 ordinal. Es relevante para equipos de respuesta ante emergencias, aseguradoras y agencias de gestión de desastres que necesitan triaje automatizado de daños a gran escala.

Se trata de un modelo de visión puro (no generativo), con 87,57 millones de parámetros, entrada de 224×224 píxeles y licencia MIT, lo que facilita su integración en pipelines de análisis de imágenes sin restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Base (red convolucional pura, sin atención) |
| Parametros totales | 87.572.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224×224) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de PyTorch, no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

El modelo es un ConvNeXt-Base, una red convolucional moderna que adopta elementos de diseño de los transformers (convoluciones depthwise de 7×7, normalización LayerNorm, activación GELU y estructura de bloques invertidos) manteniendo la eficiencia de las CNN. No incorpora mecanismos de atención ni estado recurrente; es un clasificador de imágenes estándar con cabeza de clasificación de seis clases.

El entrenamiento se realizó sobre el conjunto QSTD (Quad-State Tornado Damage) con las siguientes hiperparámetros: tamaño de entrada 224, batch de 64, optimizador Adam con learning rate 0,0001, sin weight decay, sin scheduler, pérdida de entropía cruzada, sin dropout, aumento de datos básico, 100 épocas con paciencia de 10 y semilla 42. La ejecución se identifica como `convnext_base_20250602_035851`. No se documenta el número de tokens ni la composición exacta del dataset (QSTD y TMTD están pendientes de publicación). No se menciona RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de clasificación visual.

## Capacidades

- Clasificación de daños estructurales en edificios a partir de imágenes de calle en seis estados: DS0 (sin daños), DS1 (leve), DS2 (moderado), DS3 (extenso), DS4 (completo) y DS5 (escombros).
- Evaluación ordinal: además de la clase predicha, el modelo reporta precisión top-1 ordinal (92,54 % en QSTD), lo que indica que los errores tienden a ser entre clases adyacentes.
- Generalización zero-shot a otros conjuntos de datos de tornado (TMTD), con precisión del 58,25 % sin reentrenamiento.
- Procesamiento de imágenes RGB redimensionadas a 224×224 y normalizadas con media y desviación estándar de ImageNet.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).
- No dispone de modo "thinking", visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Triaje automatizado de daños tras un tornado: el modelo procesa lotes de fotografías de calle y asigna un estado de daño a cada edificio, lo que permite a los equipos de emergencia priorizar las zonas más afectadas (DS4 y DS5) en las primeras horas.
- Evaluación de siniestros para aseguradoras: integrado en un pipeline de ingesta de imágenes de peritos, clasifica automáticamente el grado de daño y acelera la estimación preliminar de indemnizaciones.
- Cartografía de daños a escala municipal: combinado con metadatos geoespaciales de las imágenes, genera mapas de calor de severidad de daño por barrio para planificación de recursos.
- Validación cruzada de inspecciones manuales: el modelo actúa como segunda opinión sobre las evaluaciones de campo, señalando discrepancias entre la clasificación automática y la inspección humana para revisión.
- Investigación en gestión de desastres: sirve como línea base reproducible (licencia MIT, pesos públicos) para comparar nuevos métodos de evaluación de daños en la taxonomía IN-CORE.
- Análisis post-evento a gran escala: al ser un ConvNeXt-Base de 87,5 M de parámetros, puede ejecutarse en GPU de consumo para procesar miles de imágenes en paralelo, lo que permite estudios retrospectivos de múltiples eventos de tornado.
- Monitorización de la recuperación: comparando clasificaciones de imágenes tomadas en distintos momentos tras el desastre, se puede seguir la evolución de la reconstrucción de edificios.

## Benchmarks y rendimiento

| Evaluación | Accuracy | Macro-F1 | Weighted-F1 | Ordinal Top-1 Acc. |
|---|---|---|---|---|
| QSTD test | 78,82 | 68,00 | 78,04 | 92,54 |
| TMTD (zero-shot) | 58,25 | 46,42 | 56,82 | 85,46 |

Los resultados de TMTD son zero-shot: el modelo no se entrenó con imágenes de TMTD. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,7 GB en FP32 (87,5 M de parámetros × 4 bytes ≈ 350 MB, más activaciones y buffers), y alrededor de 0,2 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en tarjetas de consumo como RTX 3060, RTX 4060, RTX 4090, así como en A100/H100 para despliegues de alto throughput.
- Cabe en GPU de consumo sin problema; también puede ejecutarse en CPU para lotes pequeños (latencia mayor).
- Opciones de despliegue: PyTorch nativo, TorchServe, ONNX Runtime, TensorRT, o integración con el código ASTRA (`main.py`). No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un ConvNeXt-Base a 224×224, se espera un throughput alto en GPU moderna, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASTRA ConvNeXt-Base | 87,57 M | Imagen 224×224 | Clasificación de daño post-tornado (6 clases) | MIT | Hugging Face |
| ConvNeXt-Base (ImageNet) | 88,6 M | Imagen 224×224 | Clasificación genérica ImageNet (1000 clases) | MIT | Hugging Face / torchvision |
| ResNet-50 | 25,6 M | Imagen 224×224 | Clasificación genérica ImageNet | BSD-3 | Hugging Face / torchvision |
| ViT-Base/16 | 86 M | Imagen 224×224 | Clasificación genérica ImageNet | Apache 2.0 | Hugging Face |

No se dispone de comparaciones directas con otros modelos especializados en evaluación de daños post-desastre en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo clasifica daño estructural en edificios a partir de imágenes de calle; no detecta daños en infraestructuras, vehículos o vegetación.
- Rendimiento zero-shot en TMTD notablemente inferior (58,25 % de accuracy), lo que indica sensibilidad al dominio y a la distribución de las imágenes; se recomienda validar en el conjunto objetivo antes de producción.
- Riesgo de error entre clases adyacentes (DS2/DS3, DS3/DS4), aunque la precisión ordinal top-1 (92,54 %) sugiere que los errores graves son menos frecuentes.
- No se documentan sesgos demográficos, geográficos ni de iluminación; al entrenarse con QSTD (probablemente imágenes de EE. UU.), puede degradarse en otros contextos urbanos o arquitectónicos.
- No hay información sobre el número de imágenes de entrenamiento ni la composición del dataset (QSTD y TMTD pendientes de publicación), lo que limita la reproducibilidad.
- Licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantías sobre el rendimiento en producción.
- No es un modelo generativo ni conversacional; no debe usarse para tareas de texto, razonamiento o agentes.
- La fecha de creación del repositorio (2026-12-14) es futura respecto a la publicación del artículo; conviene verificar la vigencia de los enlaces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crumeike/astra-convnext-base
- Código ASTRA: https://github.com/crumeike/ASTRA
- Artículo (DOI): https://doi.org/10.1016/j.eswa.2026.133915
