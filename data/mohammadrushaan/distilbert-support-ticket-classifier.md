# MohammadRushaan/distilbert-support-ticket-classifier

## Resumen

`distilbert-support-ticket-classifier` es un modelo de clasificación de texto en inglés obtenido mediante ajuste fino de `distilbert-base-uncased` sobre el conjunto de datos `Tobi-Bueck/customer-support-tickets`. Lo publica Mohammad Rushaan (ZHCET, Aligarh Muslim University) como parte de la cohorte Altrion Academy Winter Cohort 01 (ML Track), y su objetivo concreto es enrutar tickets de soporte al cliente hacia 5 colas departamentales: Billing and Payments, Customer Service, IT Support, Product Support y Technical Support.

El modelo procesa el asunto y el cuerpo del ticket con una ventana de 256 tokens y devuelve una distribución de probabilidad sobre las 5 clases. Se publica con licencia Apache 2.0, en formato `safetensors` y compatible con `transformers` y Text Embeddings Inference. Sobre un conjunto de test retenido de 3.017 tickets alcanza un 56,84 % de accuracy y un macro-F1 de 0,5831 según los datos declarados por el autor.

Su relevancia actual es acotada pero clara: es un clasificador pequeño (67 millones de parámetros, 0,3 GB de repo) que puede desplegarse en CPU o en una única GPU de consumo para triaje de tickets en tiempo real, y sirve como referencia reproducible para comparar contra líneas base clásicas como TF-IDF con regresión logística.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder con destilación de BERT-base, 6 capas) para clasificación de secuencias |
| Parametros totales | 66.957.317 (head de clasificación de 5 clases incluida) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud de truncamiento usada en la inferencia documentada); máximo teórico del backbone: 512 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en `safetensors`; no se documentan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (repo de 0,3 GB) |
| Tarea | `text-classification` (5 clases) |
| Clases | `Billing and Payments`, `Customer Service`, `IT Support`, `Product Support`, `Technical Support` |
| Dataset de entrenamiento | `Tobi-Bueck/customer-support-tickets` |
| Librería | `transformers` (PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un encoder tipo transformer de 6 capas obtenido por destilación de BERT-base, al que se añade una cabeza de clasificación lineal sobre la representación del token `[CLS]` con 5 salidas. Todo el entrenamiento se realizó sobre el subconjunto en inglés del dataset `Tobi-Bueck/customer-support-tickets`, en concreto sobre las 5 colas más frecuentes, con un split de test retenido de 3.017 tickets.

La model card documenta cinco iteraciones de ajuste fino con técnicas concretas de estabilización: balanceo de clases mediante `WeightedTrainer`, `label_smoothing=0.1`, `weight_decay` ajustado (valores probados de 0,01, 0,02, 0,03 y 0,05), limpieza de saludos mediante una expresión regular aplicada al texto de entrada, y variaciones de `batch_size` (16 y 32) y número de épocas (3, 4 y 5). La configuración publicada ("Week 3 Run #5") combina limpieza de saludos, `batch_size=16`, 5 épocas y `wd=0.02`, y es la que obtiene el mejor resultado. La limpieza de saludos forma parte del preprocesado de inferencia: el modelo espera texto al que se ha eliminado previamente encabezados del tipo "Dear Customer Support," mediante una expresión regular documentada. No se documenta destilación posterior, RLHF, DPO ni decodificación especulativa; no aplica al tratarse de clasificación.

## Capacidades

- Clasificación de tickets de soporte en inglés en 5 colas departamentales a partir de asunto y cuerpo.
- Devuelve logits y, tras `softmax`, una distribución de probabilidad por clase, útil para enrutamiento con umbral de confianza.
- Inferencia en una sola pasada de encoder, sin generación autoregresiva, por lo que la latencia es baja y predecible.
- Compatible con `transformers` (`AutoTokenizer`, `AutoModelForSequenceClassification`) y con el pipeline `text-classification`.
- Compatible con Text Embeddings Inference y con los endpoints de Hugging Face (etiquetas `text-embeddings-inference` y `endpoints_compatible`).
- Soporte de `truncation` y `max_length=256` documentado en el ejemplo oficial de inferencia.
- No incluye tool calling, capacidad de agentes, razonamiento multi-step, visión, audio ni modo de pensamiento (etiquetas think).
- Multilingüe: no; únicamente inglés.

## Casos de uso

- Triaje automático de bandejas de entrada de soporte: el modelo clasifica cada ticket entrante y lo asigna a la cola departamental correspondiente antes de que un agente lo abra, reduciendo el tiempo de primera asignación. Su tamaño (67 M de parámetros) permite ejecutarlo en CPU a razón de decenas de tickets por segundo en lotes.
- Priorización de tickets de facturación: la clase `Billing and Payments` es la mejor resuelta (F1 0,8102 en el test), por lo que tiene sentido usarla con umbral de confianza alto para escalar automáticamente asuntos de cobros, facturas o reembolsos.
- Enrutamiento asistido con revisión humana: cuando la probabilidad máxima por debajo de un umbral configurable, el ticket se deriva a una cola de revisión manual; dado el macro-F1 de 0,58, este diseño híbrido es más realista que la automatización total.
- Clasificación por lotes de tickets históricos: aplicar el modelo sobre el histórico almacenado para reetiquetar o auditar la asignación departamental existente y detectar tickets mal enrutados.
- Filtro previo a sistemas de mayor coste: usar el clasificador como primera etapa que descarta o deriva tickets evidentes antes de invocar un modelo generativo o un sistema basado en documentación.
- Línea base en experimentos internos: sirve como referencia reproducible (con código público en GitHub) para comparar futuros modelos de enrutamiento de tickets sobre el mismo split de test de 3.017 ejemplos.
- Integración en formularios de contacto web: puntuar el ticket en el momento de envío para mostrar un aviso o redirigir al usuario al canal adecuado antes de crear el ticket.
- Etiquetado débil para entrenar otros modelos: usar las predicciones del clasificador como pseudoetiquetas sobre volúmenes grandes de tickets no anotados, filtrando por confianza.

## Benchmarks y rendimiento

Resultados declarados por el autor (`verified: false`) sobre el split de test retenido de 3.017 tickets en inglés de `Tobi-Bueck/customer-support-tickets`, 5 colas principales:

| Metrica | Valor |
|---|---|
| Accuracy | 0,5684 |
| Macro-F1 | 0,5831 |
| Weighted-F1 | 0,5677 |

Evolución comparada en el mismo split según la model card:

| Modelo / Run | Accuracy | Macro-F1 | Weighted-F1 |
|---|---|---|---|
| Semana 1: TF-IDF + LogisticRegression balanceada | 53,96 % | 55,37 % | 54,19 % |
| Semana 2 Run #1: DistilBERT sin ponderar, 3 épocas | 52,07 % | 49,99 % | 50,33 % |
| Semana 2 Run #2: DistilBERT `WeightedTrainer`, 4 épocas, `wd=0.01` | 53,03 % | 54,72 % | 52,77 % |
| Semana 3 Run #3: ponderado + `label_smoothing=0.1` + `wd=0.05` | 50,71 % | 52,28 % | 50,51 % |
| Semana 3 Run #4: limpieza de saludos + `batch_size=32`, 4 épocas, `wd=0.03` | 51,51 % | 52,78 % | 51,26 % |
| Semana 3 Run #5: limpieza de saludos + `batch_size=16`, 5 épocas, `wd=0.02` (publicado) | 56,84 % | 58,31 % | 56,77 % |

F1 por clase del modelo publicado:

| Clase | Soporte en test | F1 |
|---|---|---|
| Billing and Payments | 363 | 0,8102 |
| Customer Service | 536 | 0,5033 |
| IT Support | 425 | 0,5373 |
| Product Support | 664 | 0,4794 |
| Technical Support | 1.029 | 0,5851 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible; el modelo de 67 M de parámetros está entrenado para clasificación de tickets y esos benchmarks no son aplicables a su tarea.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión de 32 bits: aproximadamente 0,25 GB solo para los pesos (67 M de parámetros), más el espacio de activaciones, que es despreciable con `max_length=256` y lotes pequeños; holgado en cualquier GPU con 1 GB o más.
- Precisión de 16 bits: pesos en torno a 0,13 GB, con un pico de memoria inferior a 0,5 GB en lotes reducidos.
- GPU recomendadas: cualquier GPU moderna con memoria suficiente, como RTX 4090, RTX 3060, L4, T4, A100 u H100; el modelo no requiere GPUs de datacenter.
- Cabe en GPU de consumo y en CPU sin problema; es un candidato apto para Raspberry Pi y servidores sin acelerador si se ejecuta en lotes.
- Opciones de despliegue: `transformers` en PyTorch, Text Embeddings Inference (etiqueta declarada), endpoints gestionados de Hugging Face (etiqueta `endpoints_compatible`). No se documentan pesos GGUF, por lo que llama.cpp, Ollama o LM Studio no son utilizables sin convertir y cuantizar el modelo por cuenta del usuario.
- Latencia y throughput: no se han publicado mediciones en la información disponible. Con un encoder de 6 capas y 256 tokens, la inferencia por ticket será del orden de milisegundos en GPU y de decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Datos de rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `distilbert-support-ticket-classifier` (este) | 66,96 M | 256 tokens usados (512 máx. del backbone) | Accuracy 56,84 %, macro-F1 0,5831 (3.017 tickets de test) | Apache 2.0 | Hugging Face, repo de 0,3 GB |
| TF-IDF + LogisticRegression balanceada (línea base del autor) | No aplica (modelo lineal sobre n-gramas) | No aplica | Accuracy 53,96 %, macro-F1 55,37 % en el mismo split | No disponible | No disponible como checkpoint; documentado en la model card |
| `distilbert-base-uncased` sin ajustar | 66,96 M | 512 tokens | No aplica a esta tarea sin cabeza de clasificación ajustada | Apache 2.0 | Hugging Face |
| Modelos comparables para enrutamiento de tickets | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con cifras reales disponible es la que el propio autor documenta contra una línea base lineal TF-IDF, con una mejora de aproximadamente 2,9 puntos porcentuales en accuracy y 2,9 puntos en macro-F1 a favor del DistilBERT ajustado. No se han encontrado en la información proporcionada otros clasificadores de tickets publicados con resultados en el mismo split.

## Limitaciones y advertencias

- Rendimiento moderado: un accuracy del 56,84 % en 5 clases, con una línea base aleatoria del 20 %, indica que casi la mitad de las predicciones en el split de test son incorrectas; no es apto para enrutamiento totalmente automático sin revisión humana o umbral de confianza.
- Fuerte desequilibrio por clase: `Billing and Payments` alcanza F1 0,8102 mientras `Product Support` se queda en 0,4794 y `Customer Service` en 0,5033. Las predicciones para esas clases son poco fiables.
- Resultados no verificados: las métricas del model card figuran con `verified: false`; conviene reproducirlas antes de tomar decisiones de producción.
- Sesgos: no se documentan análisis de sesgo demográfico ni de fairness en la model card; el dataset de origen puede contener sesgos propios no auditados. Los tickets en inglés de hablantes no nativos o con ruido de texto podrían degradar el rendimiento.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea confiada; el modelo no emite señal de incertidumbre más allá de la propia distribución `softmax`.
- Idioma: solo inglés (`en`); el dataset de origen contiene otros idiomas que no están cubiertos por este ajuste.
- Longitud: truncamiento a 256 tokens documentado en la inferencia. Tickets con descripciones extensas o conversaciones de seguimiento dentro del cuerpo pierden información.
- Preprocesado obligatorio: el ejemplo oficial asume que se ha eliminado el saludo con la expresión regular documentada; una entrada sin limpiar puede desplazar el resultado respecto a las métricas publicadas.
- Licencia Apache 2.0: permite uso comercial y modificación con obligación de conservar avisos de copyright y licencia; no hay restricciones adicionales documentadas más allá de las del propio `distilbert-base-uncased`, también Apache 2.0.
- Ausencia de cuantizaciones publicadas: si se necesita desplegar en entornos sin `transformers`, habrá que convertir y cuantizar el modelo manualmente y validar el impacto en los resultados.
- Reputación del repositorio: 0 descargas y 1 like en el momento de la consulta, creado y actualizado el 28 de diciembre de 2026; es un artefacto académico reciente sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MohammadRushaan/distilbert-support-ticket-classifier
- Repositorio con código, EDA, curvas de pérdida y análisis de errores: https://github.com/MohammadRushaan/Text-Classifier
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset de entrenamiento: https://huggingface.co/datasets/Tobi-Bueck/customer-support-tickets
