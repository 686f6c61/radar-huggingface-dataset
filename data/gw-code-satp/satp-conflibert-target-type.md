# gw-code-satp/satp-conflibert-target-type

## Resumen

El modelo `satp-conflibert-target-type`, publicado por el usuario `gw-code-satp`, es un clasificador de texto de tipo BERT afinado para la codificación de eventos de conflicto, concretamente para identificar el tipo de objetivo (target type) en incidentes de violencia política. Se construye sobre el modelo base `snowood1/ConfliBERT-scr-cased` y se ha entrenado con resúmenes de incidentes codificados manualmente provenientes del South Asia Terrorism Portal (SATP) sobre la insurgencia maoísta en India.

La tarea es de clasificación multietiqueta: el modelo predice, para cada incidente, quién o qué fue atacado entre un conjunto de categorías (civiles, maoístas, funcionarios de gobierno, fuerzas de seguridad, propiedad privada, empresa minera, infraestructura gubernamental, grupo armado no maoísta, o sin objetivo). Es un modelo pequeño (aproximadamente 109 millones de parámetros, BERT encased) con una ventana de contexto de 512 tokens, pensado para asistir a codificadores humanos en flujos de monitorización de conflictos, no para sustituirlos.

Su relevancia radica en que forma parte de la infraestructura de producción del proyecto Maoist Conflict Monitor y acompaña a un artículo académico sobre los límites y promesas de la codificación automatizada de eventos. La licencia GPL-3.0 y su naturaleza especializada lo hacen útil en proyectos de investigación y en pipelines de análisis de datos de conflicto, aunque con limitaciones claras de dominio y fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, cased) sobre ConfliBERT-scr-cased |
| Parametros totales | 109.088.265 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización aplicable vía herramientas estándar, no documentada por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification (multietiqueta) |
| Modelo base | snowood1/ConfliBERT-scr-cased |
| Tamaño del repositorio | 0,4 GB |
| Descargas | 20 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un BERT encoder afinado (fine-tuning) sobre ConfliBERT-scr-cased, un BERT especializado en texto de conflicto político. La tarea es de clasificación multietiqueta con una capa de salida sigmoidea por etiqueta. La decisión de inferencia aplica la regla `sigmoid(logit / T) >= threshold` por etiqueta, con temperatura T = 1,151 y un umbral global de 0,40, ambos elegidos para maximizar micro F1 sobre el conjunto de validación.

El entrenamiento se realizó con 2 épocas, semilla 42 y longitud máxima de 512 tokens, usando muestreo ponderado para sobremuestrear los incidentes con etiquetas raras, seguido de calibración sobre validación. El conjunto de datos se divide en 7.943 incidentes de entrenamiento, 996 de validación y 982 de prueba, compartiendo el conjunto de prueba con el artículo de referencia. La mejor época se seleccionó según `pr_auc_macro` en validación. El código de entrenamiento está disponible en el repositorio `satp-classification` del proyecto.

## Capacidades

- Clasificación multietiqueta de tipo de objetivo en resúmenes de incidentes de violencia política.
- Categorías de salida: civiles, maoístas, funcionarios de gobierno, fuerzas de seguridad, propiedad privada, empresa minera, infraestructura gubernamental, grupo armado no maoísta y sin objetivo.
- Procesamiento de texto en inglés con ventana de 512 tokens.
- Calibración de probabilidades mediante temperatura y umbral configurable (`inference_config.json`).
- Integración directa con la librería `transformers` mediante `pipeline("text-classification")`.
- No dispone de tool calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento: es un clasificador encoder discriminativo.

## Casos de uso

- Codificación asistida de incidentes de conflicto: el modelo etiqueta automáticamente resúmenes del SATP para acelerar el trabajo de codificadores humanos, que revisan y corrigen las predicciones antes de incorporarlas a bases de datos de eventos.
- Monitorización de la insurgencia maoísta en India: integrado en el proyecto Maoist Conflict Monitor para procesar de forma continua nuevos resúmenes de incidentes y actualizar series temporales de violencia política.
- Investigación cuantitativa en ciencias políticas: permite construir datasets a gran escala de eventos codificados por tipo de objetivo para estudios sobre patrones de violencia, sin necesidad de codificación manual completa.
- Filtrado y priorización de alertas: en un pipeline de vigilancia, el modelo puede marcar incidentes con objetivos sensibles (civiles, funcionarios) para revisión prioritaria por analistas.
- Análisis comparativo de fuentes: al ser un clasificador ligero, puede aplicarse a resúmenes de otras fuentes en inglés para contrastar codificaciones, aunque con la advertencia de posible pérdida de precisión fuera del dominio SATP.
- Componente en pipelines de extracción de eventos: combinado con otros clasificadores del proyecto (tipo de evento, actor, etc.) para construir registros estructurados de incidentes a partir de texto no estructurado.
- Docencia y reproducción de investigación: sirve como ejemplo reproducible de fine-tuning de ConfliBERT con calibración de umbrales y muestreo ponderado para etiquetas raras.

## Benchmarks y rendimiento

| Modelo | Micro F1 | Macro F1 | Subset accuracy |
|---|---|---|---|
| Este modelo (test) | 0,853 | 0,787 | 0,790 |
| Artículo de referencia (test) | 0,859 | 0,786 | No disponible |

Los resultados se obtuvieron sobre el mismo conjunto de prueba de 982 incidentes que el artículo. El modelo iguala prácticamente el macro F1 del artículo y queda ligeramente por debajo en micro F1.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos más overhead; en fp16 alrededor de 0,22 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para volúmenes moderados.
- GPU recomendadas: no requiere GPU dedicada; una GPU consumer básica o CPU multinúcleo es suficiente para procesar miles de textos por minuto.
- Opciones de despliegue: `transformers` (pipeline), TorchScript/ONNX, y servidores de inferencia estándar (TGI, FastAPI con `transformers`). No hay GGUF publicado por el autor, aunque puede convertirse con herramientas estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (109 M parámetros, contexto 512) se espera un throughput alto en GPU consumer y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| satp-conflibert-target-type | 109 M | 512 | Clasificación multietiqueta de tipo de objetivo (conflicto) | GPL-3.0 | Hugging Face |
| snowood1/ConfliBERT-scr-cased (base) | ~109 M | 512 | Modelo base de lenguaje de conflicto (no clasificador específico) | No disponible en la información | Hugging Face |
| BERT-base-uncased | ~110 M | 512 | Clasificación genérica de texto | Apache 2.0 | Hugging Face |

No se han identificado en la información proporcionada otros clasificadores especializados comparables en la misma tarea concreta (target type en incidentes SATP). La comparación con BERT-base es solo referencial por tamaño y arquitectura, no por dominio.

## Limitaciones y advertencias

- Entrenado exclusivamente con resúmenes en inglés del SATP sobre una única insurgencia (maoísta en India); se espera una precisión menor en otras fuentes, regiones o conflictos.
- Las categorías raras son las menos fiables, pese al muestreo ponderado y la calibración.
- Las predicciones están pensadas para asistir a codificadores humanos, no para reemplazarlos; en producción conviene mantener revisión humana.
- Riesgo de alucinación bajo en sentido generativo (es un clasificador), pero sí existe riesgo de falsos positivos y falsos negativos en etiquetas poco representadas.
- Licencia GPL-3.0: impone obligaciones de copyleft para obras derivadas distribuidas; conviene revisar implicaciones antes de uso comercial o integración en productos propietarios.
- Ventana de contexto limitada a 512 tokens: los resúmenes más largos deben truncarse o dividirse, lo que puede perder información relevante.
- Solo inglés; no hay soporte multilingüe documentado.
- El modelo tiene pocas descargas y ningún like en el momento de la ficha, lo que sugiere validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gw-code-satp/satp-conflibert-target-type
- Modelo base ConfliBERT: https://huggingface.co/snowood1/ConfliBERT-scr-cased
- Proyecto Maoist Conflict Monitor: https://github.com/gw-code-satp/maoist-conflict-monitor
- Código de entrenamiento: https://github.com/gw-code-satp/satp-classification/blob/main/models/classification-models/train_production.py
- Repositorio del proyecto de investigación: https://github.com/gw-code-satp/satp-classification
