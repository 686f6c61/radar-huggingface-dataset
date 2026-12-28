# manavshrivastava/distilbert-ticket-triage-v2

## Resumen

DistilBERT Ticket Triage v2 es un clasificador de texto basado en `distilbert-base-uncased` afinado por Manav Shrivastava para enrutar tickets de soporte empresarial a una de cuatro colas: `billing`, `technical`, `account` o `feature_request`. Forma parte de una escala de experimentos de ajuste fino que compara una línea base clásica (TF-IDF más regresión logística), un ajuste completo de encoder, adaptadores LoRA y servicio local cuantizado sobre la misma tarea.

El modelo tiene 66.956.548 parámetros, un tamaño de repositorio de 0,3 GB y una longitud máxima de entrenamiento de 96 tokens. Se entrenó exclusivamente con datos sintéticos (5.500 tickets generados por plantilla, con casos difíciles diseñados: ambigüedad multi-etiqueta, trampas de palabras clave adversarias, erratas, Hinglish romanizado, tono enfadado y contexto ausente); no se usó texto real de clientes.

Su relevancia es metodológica más que de producto: el autor documenta de forma explícita que la línea base TF-IDF supera a este encoder en accuracy y Macro F1 (0,9380 frente a 0,9140) con 0,21 MB y 1,2 ms por ticket, mientras que el encoder gana en la porción difícil de tickets multi-etiqueta. Es un artefacto reproducible para comparar métodos de enrutamiento y un punto de partida para reajustar con tickets reales etiquetados, no un router listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DistilBERT (destilado de BERT), cabeza de clasificacion de 4 etiquetas |
| Parametros totales | 66.956.548 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 96 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con text-embeddings-inference y endpoints) |
| Idiomas soportados | Ingles y Hinglish romanizado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Encoder DistilBERT (`distilbert/distilbert-base-uncased`) con ajuste completo y una cabeza de clasificacion de cuatro clases. El entrenamiento uso una submuestra estratificada de 1.600 filas del split de entrenamiento de 4.400 filas del dataset `manavshrivastava/enterprise-ticket-triage-v2`, con 400 por cola; la submuestra se eligio por tiempo de CPU. Se emplearon 2 epocas, tamano de lote 32, longitud maxima 96, tasa de aprendizaje 2e-5 y semilla 42. El ajuste se hizo en 4 CPU y 7 GB de RAM sin GPU, con un tiempo total de 1.196 segundos y una perdida final de entrenamiento de 0,9528. La validacion se hizo sobre 600 filas (accuracy 0,9483, Macro F1 0,9481) y el test se toco una sola vez.

El dataset de entrenamiento es totalmente sintetico: 5.500 tickets generados por plantilla con casos dificiles incorporados por diseno (ambiguedad multi-etiqueta, trampas de palabras clave adversarias, erratas, Hinglish, tono enfadado y contexto ausente). No hubo RLHF ni DPO; es un ajuste supervisado estandar de clasificacion. El split de test tiene exactamente 500 filas, 125 por cola, con formulaciones de envoltura y ruido reservadas fuera del entrenamiento. El autor advierte que el vocabulario de escenarios se repite entre splits por diseno, por lo que las puntuaciones estan infladas respecto a datos reales.

## Capacidades

- Clasificacion de texto en cuatro colas de soporte empresarial: `billing`, `technical`, `account` y `feature_request`.
- Salida de etiqueta unica (una cola por ticket), incluso en tickets con dos intenciones.
- Manejo de ruido de entrada: erratas, Hinglish romanizado, tono enfadado, contexto ausente y trampas de palabras clave adversarias (con precision variable segun el tipo de ruido).
- Uso directo con `pipeline("text-classification")` de transformers y compatibilidad con text-embeddings-inference y endpoints.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada a ingles y Hinglish romanizado.

## Casos de uso

- Enrutamiento de tickets de soporte en un piloto de bajo coste: clasificar el ticket entrante en una de las cuatro colas con un encoder de 67 M de parametros que cabe en CPU, como base de comparacion frente a una linea base TF-IDF antes de decidir arquitectura.
- Deteccion de tickets con dos intenciones para revision humana: el modelo acierta el 0,9625 en la porcion de ambiguedad multi-etiqueta (80 filas de test), donde TF-IDF cae al 0,6375; se usaria como segunda senal o para marcar casos que requieren asignacion a dos equipos.
- Etiquetado asistido de tickets reales para construir un dataset supervisado: usar el modelo como preetiquetador y corregir manualmente las salidas de baja confianza antes de reajustar.
- Referencia reproducible de experimentos: el autor documenta tiempos (1.196 s de entrenamiento, 172,2 ms por ticket en 4 CPU), tamano (268,56 MB) y metricas por tipo de ruido, lo que permite replicar la comparativa TF-IDF frente a encoder frente a LoRA en un entorno sin GPU.
- Filtrado preliminar de tickets de facturacion: la cola `billing` tiene recall 0,9920 (124 de 125), por lo que puede usarse para no perder facturaciones duplicadas o reembolsos, con revision humana posterior por su precision de 0,8857.
- Analisis de sensibilidad a ruido de lenguaje: los datos por tipo de ruido (por ejemplo, accuracy 0,6923 en `angry_tone` frente a 0,9481 sin ruido) permiten evaluar que fallos de formulacion afectan mas al enrutamiento y calibrar umbrales de confianza.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el split de test (500 filas, 125 por cola). La metrica principal es de etiqueta primaria: un ticket multi-etiqueta enrutado a su segunda cola valida cuenta como error.

| Modelo | Accuracy | Macro F1 | Accuracy permisiva multi-etiqueta | Latencia (ms/ticket) | Tamano (MB) |
|---|---:|---:|---:|---:|---:|
| TF-IDF mas regresion logistica (baseline) | 0,9380 | 0,9378 | 0,9960 | 1,2 | 0,21 |
| DistilBERT v2 (este modelo) | 0,9140 | 0,9144 | 0,9160 | 172,2 | 268,56 |

Latencia medida en una maquina de 4 CPU sin GPU, un ticket a la vez e incluyendo tokenizacion. Validacion: accuracy 0,9483 y Macro F1 0,9481 sobre 600 filas.

Resultados por clase:

| Cola | Precision | Recall | F1 | Soporte |
|---|---:|---:|---:|---:|
| billing | 0,8857 | 0,9920 | 0,9358 | 125 |
| technical | 0,9908 | 0,8640 | 0,9231 | 125 |
| account | 0,8298 | 0,9360 | 0,8797 | 125 |
| feature_request | 0,9818 | 0,8640 | 0,9191 | 125 |

Matriz de confusion (filas: cola verdadera; columnas: billing, technical, account, feature_request):

| Cola verdadera | billing | technical | account | feature_request |
|---|---:|---:|---:|---:|
| billing | 124 | 0 | 1 | 0 |
| technical | 4 | 108 | 12 | 1 |
| account | 6 | 1 | 117 | 1 |
| feature_request | 6 | 0 | 11 | 108 |

Accuracy por tipo de caso dificil:

| Tipo de ruido | Filas de test | DistilBERT | TF-IDF |
|---|---:|---:|---:|
| none | 154 | 0,9481 | 0,9935 |
| typo | 59 | 0,9153 | 1,0000 |
| hinglish | 56 | 0,9107 | 1,0000 |
| angry_tone | 52 | 0,6923 | 1,0000 |
| missing_context | 35 | 0,9429 | 0,9714 |
| adversarial_keyword_trap | 64 | 0,9375 | 1,0000 |
| ambiguous_multi_label | 80 | 0,9625 | 0,6375 |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; con 66,96 M de parametros en fp32 son unos 0,27 GB de pesos, y en fp16 unos 0,13 GB, cifras derivadas del tamano del repositorio (0,3 GB) y no medidas por el autor.
- GPU recomendadas: no disponibles; el autor solo documenta ejecucion en 4 CPU y 7 GB de RAM sin GPU, con 172,2 ms por ticket en ese entorno.
- Cabe en cualquier GPU de consumo por tamano de pesos; no se han publicado mediciones en GPU concretas (RTX 4090, A100, H100, etc.).
- Opciones de despliegue: `pipeline` de transformers, text-embeddings-inference y endpoints compatibles (etiquetas del Hub); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 172,2 ms por ticket en 4 CPU sin GPU, un ticket a la vez e incluyendo tokenizacion; no se informa de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy test | Macro F1 | Latencia (ms/ticket) | Tamano | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| DistilBERT Ticket Triage v2 (este) | 66,96 M | 96 tokens | 0,9140 | 0,9144 | 172,2 (4 CPU) | 268,56 MB | Apache 2.0 |
| TF-IDF mas regresion logistica (misma tarea, mismo autor) | no aplica | no aplica | 0,9380 | 0,9378 | 1,2 (4 CPU) | 0,21 MB | no disponible |
| Otros encoders o clasificadores comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica alternativa con datos en la informacion disponible es la linea base TF-IDF del mismo autor, que supera al modelo en accuracy y Macro F1 globales y en todos los tipos de ruido salvo la ambiguedad multi-etiqueta (0,6375 frente a 0,9625) y es 143 veces mas rapida por ticket. No se han publicado comparativas con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Entrenado solo con tickets sinteticos generados por plantilla; los tickets reales son mas largos, desordenados y variados.
- Las puntuaciones estan infladas respecto a datos reales porque el vocabulario de escenarios se repite entre splits por diseno, aunque las formulaciones de envoltura se hayan reservado.
- Cuatro colas gruesas y etiquetas de entrenamiento balanceadas; las colas reales son desbalanceadas y de mayor granularidad.
- Salida de etiqueta unica: los tickets multi-intencion reciben una sola cola aunque dos equipos deban verlos.
- Idiomas limitados a ingles y Hinglish romanizado; cualquier otro idioma queda fuera de su dominio.
- Riesgo de alucinacion no aplica como tal al ser un clasificador, pero si hay riesgo de clasificacion erronea: la confusion principal es `technical`, `account` y `feature_request` hacia `account` (11 y 12 casos en la matriz) y la precision de `account` baja a 0,8298.
- El peor rendimiento por ruido es en tono enfadado (`angry_tone`): accuracy 0,6923 frente a 1,0000 de TF-IDF.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios; no se han documentado restricciones adicionales.
- El propio autor declara que no es un router de produccion y recomienda, antes de cualquier despliegue real, reentrenar con tickets reales etiquetados sin datos personales, medir por cola sobre un holdout temporal y anadir umbrales de confianza con revision humana.
- El modelo se entreno con una submuestra de 1.600 filas, mientras que el baseline TF-IDF uso las 4.400 filas completas; la comparativa no es de igualdad de datos y el baseline partia con ventaja de volumen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manavshrivastava/distilbert-ticket-triage-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/manavshrivastava/enterprise-ticket-triage-v2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Citacion (BibTeX en la model card): Shrivastava, Manav (2026), DistilBERT Ticket Triage v2, publisher Hugging Face; sin URL adicional en la informacion disponible.
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
