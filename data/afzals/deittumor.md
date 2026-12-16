# AFZALS/DeiTTumor

## Resumen

DeiTTumor es un modelo de clasificación de imágenes basado en la arquitectura DeiT (Data-efficient Image Transformer) y afinado a partir del checkpoint AFZAL0008/DeiTLesion. Lo publica el usuario AFZALS en Hugging Face bajo licencia Apache 2.0 y está orientado a la clasificación de imágenes relacionadas con tumores, aunque la model card no especifica las clases ni el dominio exacto del dataset de entrenamiento.

El modelo cuenta con 85.801.730 parámetros y un tamaño de repositorio de 0,3 GB, lo que corresponde a un transformer de visión de escala media (compatible con la familia DeiT-Base). Se ha entrenado durante 10 épocas con un learning rate de 5e-05, batch size de 16 y el optimizador AdamW con betas (0,9; 0,999), alcanzando una pérdida de validación final de 0,0199.

Es relevante como ejemplo de fine-tuning ligero de un backbone DeiT para tareas médicas de clasificación de imágenes, aunque la documentación es mínima (la model card indica "More information needed" en varias secciones) y no se han publicado resultados de benchmarks formales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeiT (Data-efficient Image Transformer) |
| Parametros totales | 85.801.730 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DeiTTumor emplea la arquitectura DeiT, un transformer de visión que procesa imágenes divididas en parches y aplica autoatención sobre ellos. Con 85,8 millones de parámetros, el tamaño es consistente con DeiT-Base. El modelo parte del checkpoint AFZAL0008/DeiTLesion y se ha afinado sobre un dataset de tipo `imagefolder` (clasificación de imágenes por carpetas), aunque no se detalla la composición ni el número de imágenes.

El entrenamiento se realizó con el Trainer de Transformers durante 10 épocas, con learning rate lineal de 5e-05, batch size de 16 (tanto en entrenamiento como en evaluación), semilla 42 y AdamW con betas (0,9; 0,999) y epsilon 1e-08. La pérdida de entrenamiento descendió de 0,2450 en la época 1 a 0,0246 en la época 10, y la pérdida de validación pasó de 0,0937 a 0,0199, con mínimos intermedios de 0,0077 en la época 6. No se documenta el uso de RLHF, DPO ni técnicas de aumento de datos.

## Capacidades

- Clasificación de imágenes (pipeline `image-classification`).
- Inferencia mediante la librería Transformers.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No dispone de generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües no aplicables (modelo de visión).
- No se documentan capacidades especiales como modo thinking, visión multimodal o audio.

## Casos de uso

- Clasificación automatizada de imágenes médicas: el modelo puede etiquetar imágenes en categorías relacionadas con tumores, integrándose en un pipeline de Transformers con `AutoModelForImageClassification` y `AutoImageProcessor`.
- Triaje preliminar en investigación oncológica: como clasificador auxiliar para priorizar imágenes en estudios retrospectivos, siempre con validación humana.
- Prototipado de sistemas de diagnóstico asistido: base para experimentos académicos sobre fine-tuning de DeiT en dominios médicos.
- Etiquetado masivo de datasets: uso como preetiquetador para acelerar la anotación manual de imágenes en proyectos de imagen médica.
- Integración en aplicaciones web de demostración: gracias a su tamaño reducido (0,3 GB), puede desplegarse en endpoints de Hugging Face o en servidores modestos.
- Benchmark interno de modelos de visión: como referencia para comparar el rendimiento de otros backbones DeiT afinados en la misma tarea.

## Benchmarks y rendimiento

La model card declara un `model-index` sin resultados (`results: []`). El único dato cuantitativo disponible es la pérdida de evaluación final:

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,0199 |
| Loss (entrenamiento, epoca 10) | 0,0246 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, ImageNet top-1, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,35 GB para los pesos (85,8 M de parámetros), más overhead de activaciones; en FP16/BF16 se reduce a unos 0,17 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en GPUs consumer como RTX 3060, RTX 4090 o incluso en CPU para inferencia puntual.
- Cabe holgadamente en GPUs consumer y en entornos de CPU.
- Opciones de despliegue: Transformers (Python), Hugging Face Inference Endpoints, y exportación a ONNX o TorchScript no documentada pero viable.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeiTTumor | 85,8 M | no disponible | Loss eval 0,0199 | Apache 2.0 | Hugging Face |
| AFZAL0008/DeiTLesion (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| DeiT-Base (original) | ~86 M | no disponible | ImageNet top-1 ~83,4 % (referencia general) | Apache 2.0 | Hugging Face / repos oficiales |

No se dispone de datos comparativos específicos de rendimiento entre DeiTTumor y alternativas en la misma tarea, ya que no se han publicado métricas de precisión, F1 ni AUC.

## Limitaciones y advertencias

- La model card está mayoritariamente sin completar ("More information needed" en descripción, usos previstos, datos de entrenamiento y limitaciones).
- No se especifican las clases del dataset ni el dominio exacto, lo que impide evaluar su idoneidad clínica.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí riesgo de clasificaciones erróneas sin métricas de precisión publicadas.
- No se documentan sesgos conocidos ni la distribución demográfica de las imágenes de entrenamiento.
- Uso comercial permitido por la licencia Apache 2.0, pero no debe emplearse en decisiones clínicas sin validación externa.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validación comunitaria.
- No se recomienda su uso en producción médica sin una evaluación rigurosa y supervisión profesional.

## Enlaces

- Hugging Face: https://huggingface.co/AFZALS/DeiTTumor
- Modelo base: https://huggingface.co/AFZAL0008/DeiTLesion
