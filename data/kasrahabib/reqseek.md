# kasrahabib/ReqSeek

## Resumen

ReqSeek es un modelo de clasificación de texto basado en RoBERTa-base, ajustado por Mohammad Kasra Habib y colaboradores (Umm-e-Habiba, Daniel Graziotin, Stefan Wagner) para la identificación automática de requisitos a nivel de frase en especificaciones de requisitos de software (SRS). Clasifica cada frase en tres categorías: `requirement` (obligación o provisión del sistema al estilo ISO 29148), `system_related_auxiliary` (información técnica sobre algoritmos, arquitectura o diseño) y `contextual_auxiliary` (información de contexto o trasfondo documental).

El modelo aborda un problema concreto de la ingeniería de requisitos: separar automáticamente las frases que constituyen requisitos reales del ruido técnico y contextual presente en documentos heterogéneos. Esto facilita la construcción de grandes corpus de requisitos con formato ISO 29148, una tarea que tradicionalmente requiere anotación manual costosa.

Con 125 millones de parámetros, una ventana de contexto de 512 tokens y un F1 medio de 0,95 en el conjunto de evaluación ARID (480 instancias), ReqSeek es relevante para equipos que necesitan preprocesar SRS a escala con un modelo ligero, desplegable en CPU y con licencia permisiva CC BY 4.0. El trabajo ha sido aceptado en ACM TOSEM (2026).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base) |
| Parámetros totales | 125 millones (heredados de roberta-base) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de roberta-base) |
| Tipos de cuantización | no disponible (compatible con cuantización dinámica de PyTorch y ONNX) |
| Idiomas soportados | no disponible (entrenado sobre SRS en inglés según el dataset ARID) |
| Licencia | CC BY 4.0 (modelo base MIT) |
| Formato de pesos | safetensors / PyTorch (repo de 0,5 GB) |

## Arquitectura y entrenamiento

ReqSeek es un ajuste fino de FacebookAI/roberta-base, un transformer encoder de 12 capas y 125 millones de parámetros con tokenización BPE. La cabeza de clasificación se sustituye por una capa lineal de tres salidas correspondientes a las etiquetas `requirement`, `system_related_auxiliary` y `contextual_auxiliary`. No incorpora mecanismos adicionales como decodificación especulativa ni atención lineal; se trata de un clasificador discriminativo estándar.

El ajuste se realizó sobre el dataset ARID completo: 2.396 instancias anotadas manualmente a nivel de frase, extraídas de 23 SRS y datasets de requisitos heterogéneos (1.050 `requirement`, 746 `system_related_auxiliary`, 600 `contextual_auxiliary`). La configuración de entrenamiento fue de 30 épocas, batch size 16, learning rate inicial de 2 × 10⁻⁵, sin early stopping y sin warm-up. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de aumento de datos.

## Capacidades

- Clasificación de frases en tres clases: requisito, auxiliar relacionado con el sistema y auxiliar contextual.
- Identificación de requisitos al estilo ISO 29148 en documentos SRS heterogéneos.
- Procesamiento de texto a nivel de frase con ventana de hasta 512 tokens.
- Soporte de mapeo de etiquetas personalizado (documentado en el notebook de demostración).
- Integración con la librería transformers y con Text Embeddings Inference / endpoints compatibles.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidades multilingües: no documentadas; el entrenamiento se realizó sobre SRS en inglés.

## Casos de uso

- Construcción de datasets de requisitos: procesar SRS completos frase a frase para extraer únicamente las sentencias clasificadas como `requirement`, generando corpus conformes a ISO 29148 de forma automatizada.
- Preprocesado en pipelines de ingeniería de requisitos: filtrar automáticamente el ruido contextual y técnico de documentos antes de pasarlos a herramientas de trazabilidad o análisis de calidad.
- Auditoría de documentación heredada: clasificar SRS antiguos y heterogéneos para detectar qué porcentaje del documento son requisitos reales frente a texto auxiliar.
- Enriquecimiento de repositorios de requisitos: etiquetar grandes volúmenes de texto en herramientas como Jira o Confluence para separar requisitos de notas de diseño.
- Investigación en ingeniería de requisitos: usar el modelo como baseline reproducible en experimentos de clasificación de requisitos, con pesos abiertos y licencia permisiva.
- Despliegue en entornos con recursos limitados: al ser un encoder de 125 M de parámetros, puede ejecutarse en CPU o en GPUs consumer para clasificar lotes de frases con baja latencia.
- Generación de datasets de entrenamiento para LLMs: producir etiquetas de requisitos a gran escala que sirvan como datos supervisados para modelos generativos posteriores.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de evaluación reservado de ARID (480 instancias):

| Métrica | Valor |
|---|---:|
| Precision (media) | 0,95 |
| Recall (media) | 0,95 |
| F1 (media) | 0,95 |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) ni desglose por clase.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB; en FP16: aproximadamente 0,25 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para lotes moderados.
- GPU recomendadas para alto throughput: A100, H100 o L4 para procesar grandes volúmenes de frases en paralelo.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference, ONNX Runtime, y exportación a GGUF no documentada oficialmente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReqSeek | 125 M | 512 | Clasificación de requisitos (3 clases) | CC BY 4.0 | Hugging Face |
| roberta-base (base) | 125 M | 512 | Modelo de lenguaje enmascarado | MIT | Hugging Face |
| Otros clasificadores de requisitos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de comparativas con otros clasificadores específicos de identificación de requisitos.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre el dataset ARID (2.396 instancias); su generalización a dominios muy distintos no está validada más allá del conjunto de evaluación de 480 instancias.
- Ventana de contexto limitada a 512 tokens, lo que obliga a segmentar documentos largos en frases o párrafos.
- No se documentan sesgos específicos; al ser un ajuste de roberta-base, puede heredar sesgos presentes en los corpus de preentrenamiento (Wikipedia, BookCorpus, etc.).
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en frases ambiguas o con formato atípico.
- Idiomas soportados no documentados; el uso en castellano u otros idiomas no está garantizado.
- Licencia CC BY 4.0 permite uso comercial con atribución; el modelo base roberta-base mantiene su licencia MIT, cuyos avisos deben conservarse.
- Configuración de entrenamiento sin early stopping ni warm-up; no se reporta análisis de robustez ante variaciones de dominio.
- El acceso al dataset ARID puede estar sujeto a restricciones de licencia y liberación documentadas en el paquete de replicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kasrahabib/ReqSeek
- Paper (arXiv): https://arxiv.org/abs/2611.29722
- Preprint ACM: https://dl.acm.org/doi/10.1145/3872101
- DOI Zenodo: https://doi.org/10.5281/zenodo.24418048
- Paquete de replicación y notebook de demostración: https://github.com/kasrahabib/ReqSeek
- Dataset ARID: https://huggingface.co/datasets/kasrahabib/ARID
- Dataset SwaRD: https://huggingface.co/datasets/kasrahabib/SwaRD
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
