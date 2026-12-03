# nakas/gpttrace-img-v7

## Resumen

GPTTrace AI-image detector v7 es un clasificador binario de imágenes desarrollado por el usuario nakas. Su tarea es distinguir fotografías e ilustraciones reales de imágenes generadas o editadas por IA, con especial énfasis en generadores de la generación 2025-26 (GPT Image, Nano Banana, FLUX.2, Qwen-Image, Z-Image, Midjourney, Reve, Ideogram) y en imágenes que han pasado por compresión JPEG, redimensionado y recomposición de redes sociales. El modelo parte del backbone Perception Encoder PE-Core-L/14 (336 px nativo) y se afina en su totalidad a 448 px, con 316,6 millones de parámetros.

La relevancia del modelo reside en su enfoque de licencia: v7 se entrena únicamente con imágenes cuyo dataset, generador y procedencia permiten uso comercial, lo que lo hace apto para despliegues de producción que requieran trazabilidad legal. Según la model card, sobre imágenes idénticas detecta el 94,9 % de imágenes IA con una tasa de falsos positivos del 3 % en fotos reales, frente al 76,9 % del mejor detector con licencia abierta comparable (Smaug).

El modelo se distribuye en safetensors (PyTorch) y ONNX fp32, con código de inferencia propio (`detector.py`) y configuración de preprocesado en `config.json`. El repo ocupa 2,5 GB y la licencia es CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (Perception Encoder PE-Core-L/14), clasificador binario con cabeza de un logit |
| Parametros totales | 316.580.871 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 448×448 px, dos vistas promediadas) |
| Tipos de cuantizacion | fp32 (ONNX); safetensors en precisión de entrenamiento; no se proporciona int8 (falló la comprobación de precisión en la generación anterior) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de texto) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX fp32 |
| Resolución de entrada | 448×448 px (vista central con recorte y vista completa con squash) |
| Normalización | media 0,5 y desviación 0,5 por canal, NCHW float32 |
| Offset de calibración | 1,699 (restar del logit; logit 0 equivale a 3 % de FPR en fotos reales) |
| Modelo base | timm/vit_pe_core_large_patch14_336.fb (Apache-2.0) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer basado en Perception Encoder PE-Core-L/14, afinado en su totalidad a 448 px de resolución. La salida es un único logit: valores más altos indican mayor probabilidad de que la imagen sea IA. El preprocesado promedia dos vistas de la misma imagen (recorte central a 448 px y compresión de la imagen completa a 448×448) y promedia sus logits. No se aplica rotación EXIF, ya que ni el entrenamiento ni la evaluación la usaron.

El entrenamiento de v7 se restringe a imágenes cuyo dataset, licencia de generador y procedencia permiten uso comercial. La model card indica que los ajustes completos de entrenamiento y la mezcla de datos están en `training_config.json`, pero no se detalla el número de tokens ni la composición exacta del dataset en la información disponible. El umbral de decisión (logit 0 = 3 % FPR) se fijó antes de puntuar cualquier benchmark público, lo que evita el ajuste del umbral a los resultados. El modelo incluye una segunda salida auxiliar, un mapa de "región editada" usado como señal de entrenamiento, que no ha sido evaluado y no debe usarse en producción.

## Capacidades

- Clasificación binaria de imágenes: real frente a generada o editada por IA.
- Detección de imágenes sintéticas de generadores recientes (GPT Image, Nano Banana, FLUX.2, Qwen-Image, Z-Image, Midjourney, Reve, Ideogram).
- Robustez frente a compresión JPEG, redimensionado y recomposición de redes sociales.
- Detección de imágenes manipuladas o editadas parcialmente (ManipulationBench).
- Salida calibrada: un único logit con offset fijo que permite fijar la tasa de falsos positivos.
- Inferencia en CPU y GPU mediante ONNX Runtime o PyTorch/timm.
- Salida auxiliar de mapa de región editada (no evaluada, no apta para producción).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imagen puro.

## Casos de uso

- Moderación de contenido en plataformas: filtrar imágenes generadas por IA subidas por usuarios antes de su publicación, usando el umbral calibrado a un 3 % de FPR para no penalizar fotos reales.
- Verificación de autenticidad en medios: comprobar si una imagen recibida por un canal de noticias o denuncia ciudadana es sintética, con la ventaja de que el modelo está entrenado contra generadores de 2025-26.
- Detección de deepfakes en verificación de identidad: precribar imágenes de documentos o selfies para detectar manipulación antes de pasarlas a un revisor humano.
- Protección de marcas y marketplaces: detectar imágenes de producto generadas por IA que suplanten catálogos reales, aprovechando la robustez frente a recompresión de redes sociales.
- Análisis forense y peritaje: como primera señal automática en flujos de análisis de evidencia visual, dado que la salida es un logit calibrado con offset documentado.
- Investigación sobre generadores de imagen: medir la detectabilidad de nuevos modelos generativos comparando su tasa de acierto con el umbral fijo del detector.
- Integración en pipelines de datos: clasificar lotes de imágenes en procesos de curación de datasets para separar material real de material sintético antes del entrenamiento de otros modelos.

## Benchmarks y rendimiento

Resultados publicados en la model card (ejecuciones propias del autor, umbral fijo):

| Benchmark (imágenes puntuadas) | Métrica | v7 | Mejor publicado |
|---|---|---|---|
| Community Forensics eval (51.836) | exactitud media | 0,974 | 0,892 (CommFor) |
| | mAP | 0,985 | 0,987 (CommFor) |
| MIRAGE (12.073) | exactitud media por fuente | 0,861 | 0,728 (Mirage-R1) |
| | exactitud en fotos reales | 0,729 | no disponible |
| NTIRE 2026 robust detection, test público (2.500) | AUC, mitad limpia | 0,9969 | 0,9978 (1.º puesto) |
| | AUC, mitad distorsionada | 0,851 | 0,974 (1.º puesto) |
| WasItAI, split público (2.948) | AUC, imágenes originales | 0,998 | 1,000 (WasItAI V3, split oculto) |
| | detección a 1 % FPR | 0,973 | 0,995 (WasItAI V3, split oculto) |
| AIGIBench (98.000) | exactitud | 0,885 | 0,949 (PE-518, lista de test mayor) |
| | AP, media sobre subconjuntos | 0,963 | 0,902 (DDA) |
| DailyBench (41.274) | exactitud balanceada FakeBench | 0,986 | 0,960 (entrenado en DailyBench) |
| | exactitud balanceada ManipulationBench | 0,923 | 0,708 (PROBE) |
| OpenFake core test (91.397) | F1 | 0,976 | 0,992 (entrenado en OpenFake) |
| | AUC | 0,998 | 1,000 (entrenado en OpenFake) |

Comparativa sobre 5.723 imágenes idénticas del suite propio (1.436 reales), cada detector ajustado a su propio 3 % FPR:

| Detector | Licencia de pesos | Tasa de captura | AUC |
|---|---|---|---|
| GPTTrace v7 | CC BY-SA 4.0 | 0,949 | 0,990 |
| Smaug | Apache-2.0 | 0,769 | 0,955 |
| DDA | Apache-2.0 | 0,437 | 0,815 |
| B-Free | no comercial | 0,423 | 0,761 |
| Community Forensics | MIT | 0,390 | 0,845 |
| SAFE | Apache-2.0 | 0,311 | 0,607 |
| CO-SPY | MIT | 0,242 | 0,780 |
| Effort | CC BY-NC 4.0 | 0,199 | 0,703 |
| AIDE | MIT | 0,164 | 0,680 |
| SPAI | Apache-2.0 | 0,145 | 0,725 |

Nota: una muestra de Community Forensics, MIRAGE, NTIRE y AIGIBench forma parte del suite interno de test usado para elegir entre ejecuciones de entrenamiento. DailyBench no es zero-shot: se entrenó con otras imágenes del mismo release y solo se puntúan imágenes reservadas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,3 GB en fp32 para los pesos (316,6 M de parámetros); con activaciones y dos vistas, menos de 2 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; H100, A100, RTX 4090 o RTX 3090 para máximo throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.).
- Despliegue: ONNX Runtime (CPU o GPU), PyTorch con timm (>=1.0.20) y safetensors, o el código `detector.py` del repo. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen.
- Latencia: aproximadamente 8 s por imagen (dos vistas) en CPU con 8 hilos; en GPU, bastante por debajo de 100 ms por imagen.
- Throughput: no disponible de forma explícita; el ONNX acepta lotes de vistas, lo que permite procesar varias imágenes por llamada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento (3 % FPR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPTTrace v7 | 316,6 M | 448×448 px, dos vistas | 0,949 de captura, AUC 0,990 | CC BY-SA 4.0 | Hugging Face, ONNX y PyTorch |
| Smaug | no disponible | no disponible | 0,769 de captura, AUC 0,955 | Apache-2.0 | Hugging Face |
| DDA | no disponible | no disponible | 0,437 de captura, AUC 0,815 | Apache-2.0 | Hugging Face |
| Community Forensics | no disponible | no disponible | 0,390 de captura, AUC 0,845 | MIT | Hugging Face |

La ventaja de GPTTrace v7 frente a Smaug, DDA y Community Forensics es la tasa de captura a igual FPR, junto con una licencia que permite uso comercial con atribución y compartir-al-igual. La contrapartida es que su licencia CC BY-SA 4.0 es más restrictiva que Apache-2.0 o MIT para derivados.

## Limitaciones y advertencias

- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribución y a compartir las obras derivadas bajo la misma licencia; conviene revisar la compatibilidad con productos propietarios.
- El umbral calibrado (offset 1,699) se fijó sobre la mitad de calibración del suite del autor; en dominios muy distintos (imágenes médicas, satelitales, artísticas) la tasa de falsos positivos puede desviarse.
- Rendimiento notablemente inferior en la mitad distorsionada de NTIRE 2026 (AUC 0,851 frente a 0,974 del primer puesto): la robustez ante distorsiones severas no es líder.
- La exactitud en fotos reales de MIRAGE es 0,729, lo que indica falsos positivos relevantes en ese conjunto.
- La segunda salida (mapa de región editada) no ha sido evaluada y no debe usarse en producción.
- No se proporciona versión int8: la cuantización a int8 falló la comprobación de precisión en la generación anterior, por lo que el despliegue en entornos de muy bajos recursos debe usar fp32.
- Riesgo de sesgo por composición del dataset: al restringirse a imágenes con licencia comercial, la distribución de generadores y dominios puede no cubrir casos de nicho.
- No es un modelo generativo ni multilingüe: no admite texto, tool calling ni razonamiento; su uso fuera de la clasificación de imágenes no está soportado.
- Sin datos publicados sobre sesgos demográficos o de dominio; no se han publicado evaluaciones de equidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nakas/gpttrace-img-v7
- Demo Space: https://huggingface.co/spaces/nakas/gpttrace-ai-image-detector
- Comprobador en la nube: https://gpttrace.com/ai-image-detector/
- Backbone Perception Encoder PE-Core-L/14: https://huggingface.co/timm/vit_pe_core_large_patch14_336.fb
- Detector comparable Smaug: https://huggingface.co/abacusai/Smaug-AI-Image-Detector
