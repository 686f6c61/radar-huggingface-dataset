# DIOVOLENDO/isom5160-hw3-web-attack-detection

## Resumen

`DIOVOLENDO/isom5160-hw3-web-attack-detection` es un clasificador binario de texto obtenido por fine-tuning de `FacebookAI/roberta-base` sobre el conjunto de datos `YangYang-Research/web-attack-detection`. Su tarea es distinguir entre trafico benigno y cargas maliciosas propias de ataques web (inyeccion SQL, XSS, inyeccion CRLF y payloads HTTP anomalos). Lo firma el usuario DIOVOLENDO como trabajo practico de la asignatura ISOM5160 (Homework 3), por lo que debe entenderse como prototipo docente y no como control de seguridad listo para produccion.

El modelo conserva la arquitectura RoBERTa base, con 124.647.170 parametros y una ventana de contexto de 512 tokens (la entrenada es de 384), y se distribuye en formato safetensors con licencia MIT. El autor reporta una exactitud del 99,72 % sobre un conjunto de validacion equilibrado de 6.000 filas, con solo 17 errores totales (11 falsos positivos y 6 falsos negativos).

Su interes actual es acotado pero claro: sirve como referencia reproducible de clasificacion de payloads HTTP con un transformer encoder pequeno, entrenable en una sola GPU y desplegable con coste minimo en pipelines de deteccion de intrusiones o en investigacion academica sobre seguridad web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa base, 12 capas, 768 dimensiones ocultas, 12 cabezas) |
| Parametros totales | 124.647.170 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (entrenado con `max_length=384`) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantizacion posterior a int8/int4 con herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/roberta-base`, un transformer encoder de 12 capas con 768 dimensiones ocultas y 12 cabezas de atencion, preentrenado por Facebook AI sobre corpus en ingles. Sobre esa base se anade una cabeza de clasificacion binaria (`0` = benign, `1` = payload) y se realiza un fine-tuning supervisado completo, sin modificaciones estructurales.

El entrenamiento usa el split equilibrado de `YangYang-Research/web-attack-detection`: 583.548 filas de entrenamiento (291.774 benignas y 291.774 maliciosas, `seed=42`, disjuntas de validacion) y 6.000 filas de validacion (3.000 y 3.000). Los hiperparametros son 2,0 epocas con evaluacion cada 0,5 epocas (mejor checkpoint en la epoca 2,0), tasa de aprendizaje 2,5e-5 con decaimiento coseno, tamano de lote 64, `max_length=384`, `weight_decay=0.01` y `warmup_ratio=0.06`. No se documenta uso de RLHF, DPO ni aumentacion de datos adicional. La innovacion tecnica es minima: se trata de un fine-tuning estandar de clasificacion con un dataset especifico de seguridad web.

## Capacidades

- Clasificacion binaria de texto: distingue trafico benigno de payload malicioso en peticiones HTTP.
- Deteccion de patrones de ataque web: inyeccion SQL, XSS, inyeccion CRLF y payloads HTTP anomalos.
- Procesamiento de entradas de hasta 384 tokens durante el entrenamiento (hasta 512 en inferencia, aunque fuera de la distribucion entrenada).
- Salida de probabilidad por clase mediante la cabeza de clasificacion, apta para umbral ajustable.
- No soporta tool calling ni function calling: es un clasificador, no un modelo generativo.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Filtrado previo en un WAF: el modelo puntua cada payload HTTP entrante y, con un umbral calibrado, marca las peticiones sospechosas antes de pasarlas al motor de reglas, reduciendo falsos positivos en trafico legitimo con caracteres especiales.
- Analisis de logs historicos: clasificacion por lotes de millones de lineas de access log para etiquetar intentos de ataque y priorizar la revision forense de incidentes.
- Enriquecimiento de alertas SIEM: cada evento se acompaña de una probabilidad de payload malicioso, lo que permite ordenar alertas por riesgo y descartar ruido.
- Investigacion academica en seguridad web: base reproducible para comparar tecnicas de clasificacion de payloads y para experimentar con aumentacion de datos o modelos mayores.
- Deteccion de inyeccion SQL y XSS en formularios: clasificacion de los valores enviados por el usuario antes de la validacion sintactica, como capa complementaria.
- Prototipado rapido en entornos con recursos limitados: al ser un encoder de 125 M de parametros, se puede servir en una sola GPU de consumo o incluso en CPU para pruebas de concepto.
- Etiquetado asistido de datasets: el modelo preetiqueta muestras de trafico para que analistas humanos revisen solo los casos dudosos, acelerando la creacion de corpus de seguridad.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de validacion equilibrado (6.000 filas):

| Metrica | Valor |
|---|---|
| Exactitud | 99,72 % |
| F1 | 99,72 % |
| Precision | 99,63 % |
| Recall | 99,80 % |
| Perdida de validacion | 0,00763 |
| Falsos positivos | 11 |
| Falsos negativos | 6 |
| Brecha train-val | +0,08 pp |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; no aplican a un clasificador de esta naturaleza.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (124,6 M de parametros), menos de 0,3 GB en int8 y en torno a 0,15 GB en int4.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son mas que suficientes y el modelo no las aprovecha por completo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: Hugging Face `transformers` con `AutoModelForSequenceClassification`, `text-classification` pipeline, TorchServe, Triton Inference Server, ONNX Runtime y cuantizacion con Optimum. No se documenta soporte nativo en vLLM, llama.cpp ni Ollama, orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU y moderado en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| isom5160-hw3-web-attack-detection | 124,6 M | 512 | Clasificacion binaria de payloads web | MIT | Hugging Face |
| `FacebookAI/roberta-base` | 124,6 M | 512 | Modelo base de lenguaje (no clasificador) | MIT | Hugging Face |
| `distilbert-base-uncased` afinado para ciberseguridad | ~66 M | 512 | Clasificacion de texto | Apache 2.0 | Hugging Face (multiples variantes) |
| Modelos encoder de seguridad web de terceros | variable | variable | Deteccion de ataques web | variable | Hugging Face |

La comparacion cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; no se han publicado resultados cruzados con otros clasificadores de seguridad web.

## Limitaciones y advertencias

- Prototipo docente: el propio autor advierte que es un trabajo de la asignatura ISOM5160 y no un control de seguridad de produccion.
- Sesgo de dominio: entrenado exclusivamente sobre `YangYang-Research/web-attack-detection`, por lo que puede no generalizar a traficos, frameworks o codificaciones no representados en ese corpus.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea; los 6 falsos negativos sobre 6.000 muestras indican que algunos ataques pasarian el filtro.
- Limitacion de idioma: solo ingles; el trafico con contenido en otros idiomas puede degradar la clasificacion.
- Limitacion de contexto: entrenado con 384 tokens; entradas mas largas se truncan y pueden perder la parte maliciosa del payload.
- Desbalance en produccion: el rendimiento se mide sobre un conjunto equilibrado al 50 %, mientras que el trafico real esta fuertemente sesgado hacia lo benigno, lo que altera la precision efectiva.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantias; el autor no ofrece soporte ni mantenimiento.
- Sin validacion independiente: las metricas proceden del propio autor y no han sido replicadas por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DIOVOLENDO/isom5160-hw3-web-attack-detection
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset de entrenamiento: https://huggingface.co/datasets/YangYang-Research/web-attack-detection
