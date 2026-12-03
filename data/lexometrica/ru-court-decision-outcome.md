# lexometrica/ru-court-decision-outcome

## Resumen

`lexometrica/ru-court-decision-outcome` es un clasificador de texto compacto desarrollado por Lexometrica, una empresa que construye un pipeline de datos para convertir resoluciones judiciales en datos estructurados orientados a analitica de litigios. El modelo lee la parte dispositiva de una resolucion de un tribunal arbitral comercial ruso (la seccion que sigue a la palabra «РЕШИЛ») y determina si la demanda fue estimada integramente, estimada parcialmente o desestimada. No predice el resultado de un caso: clasifica una resolucion ya emitida.

Tecnicamente es un fine-tuning de `cointegrated/rubert-tiny2`, un transformer BERT de 29,19 millones de parametros con una ventana maxima de 2.048 tokens. Se distribuye bajo licencia MIT y esta pensado como un componente de un pipeline mas amplio en el que cada campo se extrae con un modelo monoproposito rapido, en lugar de recurrir a un LLM generico para toda la tarea.

Su relevancia practica reside en la relacion coste/velocidad: procesa una resolucion en aproximadamente 2 ms en Apple Silicon (MPS, batch de 8), tres ordenes de magnitud mas rapido que un LLM zero-shot, con un macro-F1 de 0,926 en un conjunto de test de 497 resoluciones. Es el primer modelo publicado de la familia Lexometrica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (fine-tuning de `cointegrated/rubert-tiny2`) |
| Parametros totales | 29.194.707 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (truncado desde el final) |
| Tipos de cuantizacion | no disponible (repo en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | ruso (`ru`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `cointegrated/rubert-tiny2`, un encoder BERT compacto de 29M de parametros, y se fine-tunea como clasificador de tres clases sobre la parte dispositiva de resoluciones judiciales. La entrada debe ser exclusivamente el texto posterior a «РЕШИЛ» (incluida la forma con espaciado entre letras «Р Е Ш И Л»); el modelo no fue evaluado sobre el texto completo de la resolucion. La inferencia requiere `truncation=True` y `max_length=2048`, ya que el texto mas largo se recorta por el final.

Los datos proceden del banco de resoluciones de los tribunales arbitrales comerciales rusos (ras.arbitr.ru), restringidos a la categoria de proteccion de la reputacion empresarial en primera instancia. El conjunto total es de 2.483 resoluciones con una de las tres etiquetas: 1.986 para entrenamiento (1.157 desestimadas / 482 estimadas integramente / 347 estimadas parcialmente) y 497 para test. Las etiquetas provienen de la ficha documental del tribunal, fijadas por personal del juzgado, sin anotacion manual adicional. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; se trata de un fine-tuning supervisado convencional de clasificacion.

Un detalle relevante de calidad de datos: de 100 resoluciones de entrenamiento inspeccionadas, 5 estaban etiquetadas como «estimada integramente» cuando el texto indicaba estimacion parcial. Las etiquetas no se corrigieron y el test no se reviso, por lo que el autor senala que las metricas reportadas serian, en su caso, conservadoras. El split train/test es por documento, no por caso.

## Capacidades

- Clasificacion de la parte dispositiva de resoluciones de tribunales arbitrales comerciales rusos en tres clases: `В иске отказать полностью` (desestimada), `Иск удовлетворить полностью` (estimada integramente) e `Иск удовлетворить частично` (estimada parcialmente).
- Etiquetado monoproposito de alta velocidad: apto para procesar un flujo completo de resoluciones en tiempo casi real.
- Manejo de entradas de hasta 2.048 tokens con truncado configurable.
- Salida con etiquetas en ruso tal y como aparecen en la ficha documental del tribunal, con puntuacion de confianza por clase.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.
- Capacidad multilingue limitada al ruso; no se ha medido su comportamiento en otros idiomas.
- No predice resultados judiciales; solo clasifica resoluciones ya emitidas.

## Casos de uso

- Extraccion de campos en pipelines de analitica de litigios: el modelo se inserta como etapa de clasificacion del campo «resultado de la demanda» dentro del pipeline de Lexometrica, alimentando bases de datos estructuradas con el desenlace de cada resolucion a un coste de ~2 ms por documento.
- Procesamiento masivo de fondos documentales judiciales: con un throughput tres ordenes de magnitud superior al de un LLM zero-shot, permite clasificar lotes completos del banco de resoluciones (ras.arbitr.ru) en una sola pasada sin coste de inferencia por token.
- Enrutamiento y triaje documental: al distinguir entre desestimacion, estimacion integra y estimacion parcial, permite dirigir cada resolucion a la cola de revision o al modulo de analisis correspondiente dentro de un sistema de gestion documental legal.
- Construccion de indicadores de litigiosidad: agregando las etiquetas sobre un corpus de resoluciones de proteccion de la reputacion empresarial se pueden calcular tasas de estimacion por tribunal, materia o periodo, con la ventaja de que el modelo aprende las formulaciones decisivas a partir de etiquetas, sin reglas escritas a mano.
- Prototipado rapido de clasificadores legales: sirve como referencia y linea base para nuevos campos (por ejemplo, categoria de disputa) donde no es posible escribir reglas, dado que el enfoque se transfiere a campos no reglamentables.
- Despliegue en infraestructura modesta: con 29M de parametros y un repo de 0,1 GB, puede ejecutarse en CPU o en GPU de consumo dentro de servicios de extraccion de datos legales, sin necesidad de GPUs de datacenter.
- Validacion cruzada frente a heuristicas: util como segundo clasificador independiente que contrasta las salidas de un sistema basado en expresiones regulares en tareas de control de calidad.

## Benchmarks y rendimiento

Conjunto de test retenido: 497 resoluciones (293 desestimadas / 126 estimadas integramente / 78 estimadas parcialmente), abierto una sola vez.

| Metrica | Valor |
|---|---|
| macro-F1 | 0,926 |
| accuracy | 0,952 |

| Clase | precision | recall | F1 | support |
|---|---|---|---|---|
| desestimada | 1,00 | 0,98 | 0,99 | 293 |
| estimada integramente | 0,89 | 0,93 | 0,91 | 126 |
| estimada parcialmente | 0,88 | 0,87 | 0,88 | 78 |

Matriz de confusion (filas: etiqueta real; columnas: salida del modelo):

| | desestimada | integramente | parcialmente |
|---|---|---|---|
| desestimada | 288 | 4 | 1 |
| integramente | 1 | 117 | 8 |
| parcialmente | 0 | 10 | 68 |

Variabilidad entre ejecuciones: dos entrenamientos con ajustes identicos obtuvieron 0,911 y 0,926 sobre el mismo test; la validacion cruzada de 5 pliegues sobre el conjunto de entrenamiento dio 0,928 ± 0,013. El autor recomienda tratar diferencias inferiores a ~0,015 como ruido.

Comparativa de enfoques sobre el mismo conjunto de test:

| Metodo | macro-F1 | accuracy |
|---|---|---|
| Baseline basado en reglas (expresiones regulares sobre la parte dispositiva) | **0,949** | 0,962 |
| LLM zero-shot (`qwen3.5`) | 0,940 | 0,956 |
| **Este modelo** | 0,926 | 0,952 |
| TF-IDF + regresion logistica | 0,872 | 0,918 |
| Embeddings BGE-M3 congelados + regresion logistica | 0,829 | 0,891 |
| Baseline de clase mayoritaria | 0,247 | 0,590 |

El autor reconoce que el baseline de reglas lidera en esta tarea concreta, porque el resultado esta casi enteramente determinado por un conjunto pequeno de formulaciones estandar. El valor del modelo es aprender esas formulaciones solo a partir de etiquetas, sin reglas escritas, quedando a unos dos puntos del baseline.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 29M de parametros en fp32 ocupa del orden de 0,12 GB de pesos, y el repo completo pesa 0,1 GB.
- GPU recomendadas: cualquier GPU moderna sirve; el autor reporta mediciones en Apple Silicon con MPS. No se detallan modelos de GPU concretos en la informacion disponible.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU para lotes moderados.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (el repo incluye el tag `text-embeddings-inference` y `endpoints_compatible`). No se publican variantes GGUF para llama.cpp ni Ollama.
- Latencia y throughput: aproximadamente 2 ms por resolucion en Apple Silicon (MPS, batch de 8), segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | macro-F1 (mismo test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **ru-court-decision-outcome** | 29M | 2.048 | 0,926 | MIT | Hugging Face |
| Baseline de reglas (expresiones regulares) | no aplica | no aplica | 0,949 | no disponible | no disponible |
| LLM zero-shot `qwen3.5` | no disponible | no disponible | 0,940 | no disponible | no disponible |
| TF-IDF + regresion logistica | no aplica | no aplica | 0,872 | no disponible | no disponible |

La comparacion se limita a los enfoques evaluados por el autor sobre el mismo conjunto de test; no se dispone de datos de otros clasificadores legales rusos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito de entrenamiento restringido: resoluciones de tribunales arbitrales comerciales rusos de primera instancia, categoria de proteccion de la reputacion empresarial. La calidad en otras categorias de disputa, tribunales de jurisdiccion general, apelacion y casacion no se ha medido.
- La entrada debe ser solo la parte dispositiva; el modelo no fue evaluado sobre el texto completo de una resolucion.
- No predice resultados judiciales y no sustituye la revision legal por un humano.
- Ruido de etiquetas conocido: en la inspeccion de 100 resoluciones de entrenamiento, 5 estaban mal etiquetadas como «estimada integramente» cuando el texto indicaba estimacion parcial. Las etiquetas no se corrigieron y el test no se reviso, por lo que las metricas podrian estar subestimadas.
- El split train/test es por documento y no por caso, lo que puede inflar ligeramente la evaluacion si un mismo caso aparece en ambos lados.
- Variabilidad entre ejecuciones de hasta ~0,015 en macro-F1; diferencias menores deben tratarse como ruido.
- Rendimiento inferior al de un baseline de reglas y al de un LLM zero-shot en este campo concreto, segun los datos del propio autor.
- Limitacion idiomatica: solo ruso; no se ha medido su comportamiento en otros idiomas.
- Riesgo de alucinacion no aplicable en el sentido generativo (es un clasificador), pero si existe riesgo de clasificacion erronea en formulaciones atipicas o en textos truncados por superar los 2.048 tokens.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero el autor no ofrece garantias sobre el rendimiento en dominios no evaluados.
- Los textos de las resoluciones no se publican; solo se distribuyen los pesos, lo que limita la reproducibilidad del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lexometrica/ru-court-decision-outcome
- Modelo base: https://huggingface.co/cointegrated/rubert-tiny2
- Sitio de Lexometrica: https://lexometrica.com/
- Banco de resoluciones de tribunales arbitrales rusos: https://ras.arbitr.ru/
