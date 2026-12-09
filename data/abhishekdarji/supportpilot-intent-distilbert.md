# AbhishekDarji/supportpilot-intent-distilbert

## Resumen

SupportPilot intent classifier es un modelo de clasificación de texto obtenido mediante fine-tuning de `distilbert-base-uncased` sobre el conjunto de datos Banking77. Lo desarrollan Abhishek Darji y Aniket Anil Naik en el contexto del proyecto de curso CMPE 297, y su función es enrutar mensajes de soporte bancario en inglés hacia una de 77 intenciones predefinidas. Forma parte de SupportPilot, un asistente RAG multiagente donde este modelo actúa como el agente de intención.

El modelo resuelve un problema acotado pero crítico en pipelines de atención al cliente: la clasificación fiable de la intención del usuario antes de derivar la consulta a un recuperador o a otro agente. Con 67 millones de parámetros, una longitud máxima de 64 word-pieces y un tamaño de repositorio de 0,3 GB, está pensado para inferencia de baja latencia y bajo coste computacional, no para generación de texto.

Es relevante por su perfil de rendimiento en un dominio concreto: alcanza un 93,24 % de accuracy y macro-F1 en el conjunto de test de Banking77 (n = 3079), con un top-3 del 98,21 % y un error de calibración esperado de 0,0631. Esa combinación de precisión y calibración razonable permite aplicar umbrales de confianza para escalar casos dudosos, algo que la propia model card documenta (escalado por debajo de 0,40).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT-base) |
| Parámetros totales | 67.012.685 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 word-pieces (longitud máxima de entrenamiento) |
| Tipos de cuantización | no disponible (compatible con cuantización estándar de PyTorch/ONNX, no documentada por el autor) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 0,3 GB) |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer estilo DistilBERT: 6 capas, atención bidireccional y una cabeza de clasificación sobre el token `[CLS]` con 77 salidas, una por intención. DistilBERT se obtuvo originalmente por destilación de BERT-base, lo que reduce el número de capas y parámetros manteniendo la mayor parte de la capacidad representacional; en este caso el resultado son 67 millones de parámetros, un orden de magnitud por debajo de los modelos generativos, lo que abarata el despliegue.

El entrenamiento se realizó sobre el split de entrenamiento de Banking77 (90 %) más aumentación EDA, con un 10 % estratificado para validación. Se usó entropía cruzada con label smoothing de 0,10, optimizador AdamW con learning rate 6,80e-05, weight decay 0,030, batch de 16, warm-up lineal del 10 % y early stopping sobre macro-F1 de validación. La longitud máxima se fijó en 64 word-pieces. La model card documenta la versión de datos (SHA-256 de `train.csv`: `9c36f11beee2`) y la versión de código (git `5ccd8f5`), lo que facilita la reproducibilidad. No se menciona RLHF, DPO ni ninguna innovación de decodificación; es un fine-tuning supervisado convencional de clasificación.

## Capacidades

- Clasificación de intención en inglés para dominio bancario, con 77 clases predefinidas de Banking77.
- Salida de probabilidades por clase, lo que permite ordenar candidatos y aplicar umbrales de confianza.
- Top-k configurable mediante el pipeline de `transformers` (por ejemplo, `top_k=3`).
- Buena calibración relativa: ECE de 0,0631 en test, adecuada para escalado por umbral.
- No soporta generación de texto, tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multimodales (visión, audio) ni modo de pensamiento.
- Multilingüismo limitado al inglés; no se documentan capacidades en otros idiomas.
- Integrable en pipelines de agentes como componente de enrutamiento previo a recuperación o generación.

## Casos de uso

- Enrutamiento de tickets de soporte bancario: el modelo clasifica cada mensaje entrante en una de las 77 intenciones y lo deriva al equipo o al flujo automatizado correspondiente; su accuracy del 93,24 % y su bajo coste lo hacen adecuado para volumen alto.
- Triaje previo en asistentes RAG: dentro de SupportPilot, la intención detectada selecciona el índice de recuperación o el subagente adecuado, reduciendo el espacio de búsqueda antes de la generación.
- Escalado a humano por baja confianza: usando la probabilidad máxima como señal y el umbral de 0,40 documentado, los casos ambiguos se derivan a un agente humano, lo que aprovecha la calibración medida (ECE 0,0631).
- Análisis de motivos de contacto: agregar las intenciones predichas sobre lotes de conversaciones permite construir informes de volumen por tipo de consulta sin etiquetado manual.
- Preetiquetado para anotación: el modelo puede proponer la intención de nuevos mensajes y un revisor humano corregir solo los casos de baja confianza, acelerando la creación de datasets propios.
- Filtro de dominio en pipelines de producción: al ser un clasificador ligero (0,3 GB), puede ejecutarse en CPU o en GPU pequeña como primera etapa que descarta o redirige consultas fuera del ámbito bancario antes de invocar modelos generativos más caros.
- Enrutamiento en sistemas de chat multi-turno: clasificar cada turno para decidir si se mantiene el contexto del agente actual o se cambia de flujo, con la ventaja de una latencia muy baja al tener solo 64 tokens de entrada.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de test de Banking77 (n = 3079):

| Métrica | Valor |
|---|---|
| Accuracy | 0,9324 |
| Macro-F1 | 0,9324 |
| Top-3 accuracy | 0,9821 |
| Expected calibration error (ECE) | 0,0631 |

No se han publicado resultados de benchmarks en la información disponible más allá de estas métricas del conjunto de test de Banking77.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,27 GB solo de pesos (67 M de parámetros × 4 bytes), más activaciones mínimas; en la práctica cabe holgadamente en cualquier GPU.
- En fp16 o bf16, los pesos ocupan aproximadamente 0,13 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4090 o incluso una GTX 1650 son suficientes. Para lotes grandes, una T4 o A10 es más que suficiente; A100/H100 no aportan ventaja relevante por el tamaño del modelo.
- Cabe en GPU consumer y también en CPU: con 64 tokens de entrada y 6 capas, la inferencia en CPU es viable para volúmenes moderados.
- Opciones de despliegue: pipeline de `transformers`, TorchServe, ONNX Runtime, Triton, o exportación a TensorFlow/ONNX; el tag `text-embeddings-inference` y `endpoints_compatible` indica compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño y la longitud de secuencia, se espera latencia de milisegundos en GPU y de decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SupportPilot intent-distilbert (este) | 67 M | 64 word-pieces | Clasificación de 77 intenciones bancarias | Apache 2.0 | Hugging Face |
| distilbert-base-uncased (base) | 66 M | 512 word-pieces | Modelo base sin fine-tuning | Apache 2.0 | Hugging Face |
| BERT-base-uncased fine-tuned en Banking77 | ~110 M | 512 word-pieces | Clasificación de 77 intenciones bancarias | Apache 2.0 | Existen múltiples variantes en Hugging Face; no se dispone de métricas comparables verificadas |
| Modelos generativos pequeños (p. ej. familia de 1-3 B) usados como clasificadores por prompting | 1-3 B | miles de tokens | Clasificación vía generación | variable | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; no se han publicado métricas de modelos comparables en la documentación consultada.

## Limitaciones y advertencias

- Dominio restringido: solo intenciones bancarias de Banking77; las consultas fuera de dominio se asignan igualmente a una de las 77 clases, por lo que es imprescindible aplicar un umbral de confianza (el autor documenta 0,40) para evitar enrutamientos erróneos.
- Solo inglés: no se documenta soporte para otros idiomas, y el tokenizador `uncased` está entrenado sobre texto en inglés.
- Clasificación de intención única: no maneja mensajes con varias intenciones simultáneas.
- Longitud máxima de 64 word-pieces: los mensajes largos se truncan, lo que puede perder la parte relevante de la consulta.
- Riesgo de sesgo: el modelo hereda los sesgos de DistilBERT y de Banking77; no se documenta ningún análisis de sesgo por parte del autor.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de sobreconfianza en clases fuera de distribución; la ECE de 0,0631 indica calibración razonable pero no perfecta.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de Banking77 y de los datos aumentados con EDA si se redistribuye un modelo derivado.
- Modelo de proyecto académico (CMPE 297) con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni mantenimiento continuado.
- No se documentan versiones cuantizadas ni artefactos ONNX publicados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbhishekDarji/supportpilot-intent-distilbert
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Paper de Banking77: https://arxiv.org/abs/2003.04807
- Paper de BERT: https://arxiv.org/abs/1810.04805
