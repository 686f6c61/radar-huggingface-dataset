# Altriaqe/cxr-convnext-896-ensemble

## Resumen

El modelo `cxr-convnext-896-ensemble`, publicado por el usuario Altriaqe en Hugging Face, es un conjunto de pesos para clasificación multi-etiqueta de radiografías de tórax en 10 clases (9 hallazgos patológicos más la clase "No Finding"). No se trata de un modelo de lenguaje, sino de un clasificador de imagen médica construido sobre dos variantes de la familia ConvNeXt (Small y Tiny) inicializadas con pesos de ImageNet-12k de `timm` y ajustadas sobre un conjunto de datos privado de 30.344 imágenes y 18.513 estudios.

El sistema combina las salidas de ambos miembros mediante el promedio de logits a nivel de estudio, con una etapa opcional de suavizado por paciente (λ=0.15). El resultado reportado es una AUC macro de 0.8139 para el ensemble y 0.8167 con el suavizado, sobre un presupuesto de latencia de aproximadamente 62 ms por estudio en hardware T4 con precisión FP16.

Su relevancia radica en que ofrece un pipeline completo y reproducible (pesos, script de inferencia y repositorio de código) para una tarea clínica concreta, con decisiones de diseño explícitas: resolución alta de 896×896, agregación a nivel de estudio y post-procesado por paciente. Es un recurso útil para investigadores que necesiten una línea base sólida en clasificación de tórax, aunque con limitaciones claras de generalización y de licencia de los datos subyacentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN pura con bloques ConvNeXt), ensemble de ConvNeXt-Small y ConvNeXt-Tiny |
| Parametros totales | no disponible (el tamaño del repo es de 0,3 GB; los checkpoints pesan 188,8 MB y 106,2 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de 896×896 píxeles en escala de grises replicada a 3 canales) |
| Tipos de cuantizacion | no disponible (inferencia en FP16 según la model card) |
| Idiomas soportados | no disponible (modelo de imagen, no procesa texto) |
| Licencia | MIT (código); pesos preentrenados subyacentes Apache-2.0; datos de ajuste con licencia a confirmar por el usuario |
| Formato de pesos | PyTorch checkpoint (`.pth`) con claves `arch` y `model_state_dict`; no se ofrecen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un ensemble de dos redes convolucionales ConvNeXt. El miembro A es un ConvNeXt-Small inicializado desde `timm/convnext_small.in12k_ft_in1k` y ajustado durante 24 épocas; el miembro B es un ConvNeXt-Tiny inicializado desde `timm/convnext_tiny.in12k_ft_in1k` y ajustado durante 12 épocas. Ambos operan sobre imágenes de 896×896 en escala de grises replicadas a tres canales con normalización ImageNet. La agregación se realiza en tres pasos: promedio de logits entre las imágenes de un mismo estudio, promedio equitativo entre los dos miembros y aplicación de sigmoid. Opcionalmente se aplica un suavizado por paciente que mezcla la predicción con la media de los demás estudios del mismo paciente (λ=0.15).

El entrenamiento se realizó exclusivamente sobre el conjunto de entrenamiento oficial del reto (30.344 imágenes, 18.513 estudios), sin usar datasets médicos externos, sin pesos preentrenados médicos y sin etiquetas de test. No se mencionan en la información disponible técnicas de aumento de datos, funciones de pérdida específicas, calibración, RLHF ni estrategias de regularización más allá de las épocas indicadas. La innovación principal es de ingeniería: la resolución alta (896 frente a los 224 o 384 habituales) y la agregación a nivel de estudio con suavizado por paciente.

## Capacidades

- Clasificación multi-etiqueta de radiografías de tórax en 10 clases: Enlarged Cardiomediastinum, Pneumothorax, Consolidation, Pneumonia, Edema, Cardiomegaly, Atelectasis, Lung Opacity, Pleural Effusion y No Finding.
- Agregación a nivel de estudio: promedia los logits de todas las imágenes de un mismo estudio antes de decidir.
- Suavizado opcional por paciente para explotar la coherencia entre estudios del mismo individuo.
- Inferencia en FP16 con soporte de tensor cores en GPU T4.
- Integración con `timm` mediante `timm.create_model(arch, pretrained=False, num_classes=10)`.
- Script de inferencia por lotes (`tools/make_submission.py`) que genera un CSV de predicciones a partir de un directorio de imágenes.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni visión general; es un clasificador de imagen médica específico.

## Casos de uso

- Triaje asistido en radiología: el modelo puede priorizar estudios con alta probabilidad de hallazgos críticos (Pneumothorax, Consolidation, Pleural Effusion) para revisión temprana, dado su coste de unos 62 ms por estudio en T4.
- Segunda lectura automatizada: generar una lista de hallazgos candidatos que el radiólogo confirme o descarte, aprovechando la salida multi-etiqueta y la AUC macro reportada de 0.8167 con suavizado.
- Etiquetado preliminar de grandes archivos de radiografías: el script `make_submission.py` permite procesar lotes de imágenes y producir un CSV con probabilidades por clase, útil para preanotar datasets internos.
- Investigación en clasificación multi-etiqueta: sirve como línea base reproducible con pesos públicos, código y métricas declaradas para comparar nuevas propuestas sobre el mismo conjunto de datos.
- Control de calidad y auditoría de modelos: al ser un ensemble de dos arquitecturas con historiales de entrenamiento distintos, permite estudiar la variabilidad entre miembros y el efecto del suavizado por paciente.
- Docencia y formación: permite ilustrar el impacto de la resolución de entrada (896 frente a resoluciones menores) y de la agregación a nivel de estudio en una tarea clínica real.
- Integración en pipelines de investigación clínica: el formato de checkpoint PyTorch y la compatibilidad con `timm` facilitan su incorporación en flujos existentes basados en PyTorch.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las AUC macro de validación sobre 9 clases (excluyendo No Finding):

| Configuracion | AUC macro (9 clases) |
|---|---:|
| Miembro A (ConvNeXt-Small, 24 epocas) | 0.8130 |
| Miembro B (ConvNeXt-Tiny, 12 epocas) | 0.8111 |
| Ensemble de dos miembros | 0.8139 |
| Ensemble + suavizado por paciente (λ=0.15) | 0.8167 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo. Tampoco se ofrecen métricas por clase, matrices de confusión ni comparación con otros sistemas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: no disponible de forma explícita; por el tamaño de los checkpoints (188,8 MB y 106,2 MB) y la resolución de 896×896, se requiere una GPU con al menos varios GB de memoria, aunque la cifra exacta no se publica.
- GPU recomendadas: el autor reporta latencia de aproximadamente 62 ms por estudio en una T4 con FP16 y tensor cores; GPUs de gama alta como A100, H100 o RTX 4090 deberían reducir esa latencia, aunque no se aportan mediciones.
- Cabe en GPU de consumo: no confirmado en la información disponible; el tamaño de los pesos es reducido, pero la resolución de 896 y el procesamiento por lotes pueden condicionar la memoria.
- Opciones de despliegue: PyTorch nativo con `timm`, más el script `tools/make_submission.py` del repositorio. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen.
- Latencia y throughput: aproximadamente 62 ms por estudio en T4 con FP16 según el autor; no se publica throughput agregado ni latencia en otras GPUs.

## Comparativa con modelos similares

No se dispone de datos de comparación con otros modelos en la información proporcionada. La model card no incluye referencias a alternativas como TorchXRayVision, CheXNet, MedViT ni otros clasificadores de tórax, ni ofrece métricas comparables sobre el mismo conjunto de validación. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- Modelo especializado en radiografías de tórax; no es un modelo de propósito general ni procesa texto, audio u otras modalidades.
- Los pesos se ajustaron sobre un conjunto de datos del que no se detalla la procedencia ni la licencia; el propio autor advierte que, para uso comercial o redistribución, debe verificarse la licencia del dataset original.
- El rendimiento reportado (AUC macro de 0.8167) corresponde a un conjunto de validación del mismo reto; no hay evidencia de generalización a otras poblaciones, equipos o protocolos de adquisición.
- No se publican métricas por clase, calibración ni análisis de sesgos demográficos; el riesgo de falsos positivos y falsos negativos en clases poco prevalentes es desconocido.
- La clase "No Finding" se incluye en el entrenamiento pero queda excluida de la métrica principal, lo que puede enmascarar un mal comportamiento en estudios sanos.
- El suavizado por paciente asume que los estudios de un mismo individuo están correlacionados; en flujos donde no se dispone de identificador de paciente, esta etapa no puede aplicarse.
- No debe usarse como dispositivo médico ni para decisiones clínicas sin validación regulatoria y supervisión profesional.
- No se ofrecen pesos en safetensors ni GGUF, lo que limita su uso en ecosistemas distintos de PyTorch/timm.
- La fecha de creación del repositorio (2026) y el escaso número de descargas (0) y likes (1) indican que no existe validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Altriaqe/cxr-convnext-896-ensemble
- Repositorio de código y reporte técnico: https://github.com/Altriaqe/cxr-multilabel
- Arquitectura ConvNeXt original: https://github.com/facebookresearch/ConvNeXt
- Pesos preentrenados de referencia en timm: `timm/convnext_small.in12k_ft_in1k` y `timm/convnext_tiny.in12k_ft_in1k` (disponibles a través de la librería `timm`)
