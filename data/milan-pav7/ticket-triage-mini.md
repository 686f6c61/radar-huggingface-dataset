# milan-pav7/ticket-triage-mini

## Resumen

ticket-triage-mini es un clasificador de texto pequeno y multilingue desarrollado por el usuario milan-pav7, disenado especificamente para enrutar tickets de soporte hacia una de seis colas o etiquetas predefinidas. Se trata de un fine-tuning de `distilbert-base-multilingual-cased` sobre aproximadamente 18.000 tickets anonimizados, con el objetivo de ejecutarse en CPU dentro de una tarea de Airflow con un presupuesto de latencia de unos 40 ms por ticket.

El modelo resuelve un problema acotado y operativo: asignar una etiqueta de encaminamiento (billing, auth, data-export, integrations, onboarding, other) a tickets entrantes antes de que lleguen al almacen de datos. No esta afinado para analisis de sentimiento ni para priorizacion, y su ambito linguistico se limita a ingles y serbio.

Su relevancia radica en su caracter ligero y su licencia Apache 2.0, que permite integrarlo en pipelines de datos sin coste de GPU. No obstante, al estar entrenado sobre la fraseologia de una unica empresa, su generalizacion fuera de ese dominio es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parametros totales | no disponible (modelo base DistilBERT multilingue, ~135M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, sr |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-multilingual-cased`, un encoder transformer destilado de BERT que reduce el numero de capas y parametros respecto al original manteniendo capacidades de representacion multilingues. Sobre esa base se realizo un fine-tuning supervisado de clasificacion de secuencias con seis etiquetas de enrutamiento.

El entrenamiento utilizo aproximadamente 18.000 tickets anonimizados durante 3 epocas con una tasa de aprendizaje de 3e-5. Las dos colas mas raras se sobremuestrearon para equilibrar las clases. La model card indica que el modelo fue destilado de un profesor mayor, pero no detalla el procedimiento de destilacion ni los datos adicionales empleados.

## Capacidades

- Clasificacion de texto en seis etiquetas de enrutamiento: billing, auth, data-export, integrations, onboarding y other.
- Procesamiento de texto en ingles y serbio.
- Inferencia rapida en CPU, compatible con el presupuesto de latencia de una tarea de Airflow (aproximadamente 40 ms por ticket).
- Integracion directa con la libreria `transformers` mediante el pipeline de `text-classification`.
- No soporta generacion de texto, razonamiento multi-paso, tool calling ni capacidades de vision o audio.

## Casos de uso

- Enrutamiento de tickets en produccion: el modelo asigna una de seis colas a cada ticket entrante antes de que llegue al almacen de datos, reduciendo el trabajo manual de triaje.
- Automatizacion en pipelines de datos con Airflow: al ejecutarse en CPU y con una latencia de unos 40 ms por ticket, puede integrarse como tarea dentro de un DAG sin necesidad de GPU.
- Clasificacion previa en sistemas de soporte: sirve como primera capa de filtrado para dirigir tickets a los equipos de billing, auth, integraciones, etc.
- Monitorizacion de la distribucion de tickets: al etiquetar automaticamente, permite agregar volumen por cola y detectar picos o incidencias recurrentes.
- Prototipado rapido de sistemas de triaje: su tamano reducido y licencia Apache 2.0 facilitan pruebas en entornos de desarrollo antes de escalar a modelos mayores.
- Clasificacion en entornos con recursos limitados: al no requerir GPU, es adecuado para despliegues en contenedores pequenos o servicios edge con CPU.

## Benchmarks y rendimiento

La model card proporciona precision y recall por etiqueta sobre un split de validacion:

| Etiqueta | Precision | Recall |
|---|---|---|
| billing | 0.91 | 0.88 |
| auth | 0.87 | 0.90 |
| data-export | 0.83 | 0.79 |
| integrations | 0.80 | 0.84 |
| onboarding | 0.86 | 0.81 |
| other | 0.74 | 0.77 |

Precision global (accuracy) de 0.85 en el split de validacion. La model card senala que la confusion principal se produce entre `data-export` e `integrations`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta disenado para ejecutarse en CPU.
- GPU recomendadas: no aplica; el caso de uso declarado es inferencia en CPU dentro de una tarea de Airflow.
- Cabe en consumer GPU: si, aunque no es el objetivo; al ser un DistilBERT (~135M de parametros en la base), cabria en cualquier GPU consumer moderna.
- Opciones de despliegue: pipeline de `transformers`, y en general cualquier runtime compatible con modelos encoder de Hugging Face (por ejemplo, ONNX Runtime o llama.cpp no aplican directamente por ser un modelo de clasificacion).
- Latencia y throughput estimados: aproximadamente 40 ms por ticket en CPU segun la model card; no se detalla el hardware exacto de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ticket-triage-mini | no disponible (~135M base DistilBERT) | no disponible | accuracy 0.85 en 6 etiquetas | apache-2.0 | Hugging Face |
| distilbert-base-multilingual-cased | ~135M | 512 tokens | no disponible (modelo base) | apache-2.0 | Hugging Face |
| bert-base-multilingual-cased | ~179M | 512 tokens | no disponible (modelo base) | apache-2.0 | Hugging Face |

La comparativa con otros clasificadores de triaje especificos no esta disponible en la informacion proporcionada. Los modelos base citados son los mas directamente comparables por arquitectura y licencia.

## Limitaciones y advertencias

- Solo soporta ingles y serbio; otros idiomas no estan cubiertos.
- Entrenado sobre la fraseologia de tickets de una unica empresa, por lo que se espera deriva (drift) si se aplica a otros dominios o clientes.
- La salida softmax no esta calibrada; no deben usarse umbrales sobre las puntuaciones brutas sin recalibracion.
- Confusion notable entre las etiquetas `data-export` e `integrations`.
- No esta afinado para sentimiento ni prioridad; usarlo para esas tareas daria resultados pobres.
- La licencia Apache 2.0 permite uso comercial, pero la falta de datos sobre el profesor y el procedimiento de destilacion limita la trazabilidad del entrenamiento.
- No se especifica la longitud de contexto efectiva ni el formato de pesos, lo que puede complicar la integracion en ciertos runtimes.
- Riesgo de alucinacion no aplica directamente por ser un clasificador, pero si existe riesgo de clasificacion erronea en tickets ambiguos.

## Enlaces

- Hugging Face: https://huggingface.co/milan-pav7/ticket-triage-mini
- Modelo base: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
