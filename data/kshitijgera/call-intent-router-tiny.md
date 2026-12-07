# kshitijgera/call-intent-router-tiny

## Resumen

call-intent-router-tiny es un clasificador de intenciones de texto construido a partir de google/bert_uncased_L-2_H-128_A-2 (BERT-tiny), un transformer encoder de apenas 4,38 millones de parametros. Lo desarrolla el usuario de Hugging Face kshitijgera y esta afinado para enrutar transcripciones de llamadas de un recepcionista de voz hacia seis intenciones: reservar cita, reprogramar cita, cancelar cita, consultar estado, escalar a un humano y fuera de alcance. El modelo resuelve la primera etapa de un pipeline de agente de voz: decidir que hacer con la peticion del usuario antes de invocar logica de negocio o un LLM mayor.

Su relevancia practica esta en el coste: al tener 4,4 millones de parametros, cabe en CPU, en el navegador o en el edge, y el autor lo exporta tambien a ONNX. El entrenamiento completo tarda 31 segundos en CPU segun la model card, lo que lo convierte en una pieza de arranque de pipeline y en un artefacto de demostracion mas que en un clasificador listo para produccion.

La advertencia principal es que el dataset de entrenamiento (kshitijgera/synthetic-call-intents) es completamente sintetico y generado por plantillas. La accuracy de 0,9976 en test mide el ajuste a esas plantillas, no el rendimiento sobre llamadas reales; el propio autor reconoce que cabe esperar una caida grande de precision con habla real. La licencia es Apache 2.0 y solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-tiny (L=2, H=128, A=2), fine-tuned para clasificacion de texto |
| Parametros totales | 4.386.694 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT-tiny admite 512 tokens; la model card no lo especifica) |
| Tipos de cuantizacion | no disponible (se distribuye safetensors y un export ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (onnx_model.onnx, entradas input_ids/attention_mask, salida logits) |
| Etiquetas de salida | book_appointment, reschedule_appointment, cancel_appointment, check_status, escalate_to_human, out_of_scope |
| Tarea | text-classification (intent-classification) |
| Modelo base | google/bert_uncased_L-2_H-128_A-2 |
| Dataset de entrenamiento | kshitijgera/synthetic-call-intents (sintetico, generado por plantillas) |
| Tamano del repo | 0,1 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de BERT-tiny, un encoder transformer reducido a 2 capas, 128 dimensiones ocultas y 2 cabezas de atencion. Sobre la representacion del token [CLS] se anade una cabeza de clasificacion lineal con 6 salidas, una por intencion. El vocabulario y el tokenizador son los del BERT uncased original de Google, por lo que el texto se normaliza a minusculas.

El entrenamiento se realizo sobre el dataset sintetico kshitijgera/synthetic-call-intents, generado a partir de plantillas. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (poco probables en un clasificador de este tamano). El autor publica el script train.py y un metrics.json con el detalle; el entrenamiento completo tarda 31 segundos en CPU. La innovacion tecnica destacable no es arquitectonica sino operativa: el modelo se distribuye tambien en ONNX para inferencia en cliente y como primer estadio barato de un pipeline de voz, dejando las decisiones costosas a etapas posteriores.

## Capacidades

- Clasificacion de intencion en 6 clases cerradas a partir de una frase o transcripcion corta en ingles.
- Enrutamiento de llamadas: distingue entre reservar, reprogramar, cancelar, consultar estado, pedir un humano y peticiones fuera de alcance.
- Inferencia en CPU con latencia muy baja por el tamano del modelo (4,4 M de parametros).
- Export ONNX para ejecucion en navegador o en el edge.
- Integracion directa con la libreria transformers mediante pipeline("text-classification").
- No soporta tool calling ni function calling: es un clasificador, no un generador.
- No soporta agentes multi-paso ni razonamiento encadenado por si mismo; su papel es el de primer eslabon de un agente.
- Multilingue: no; solo ingles declarado.
- Capacidades especiales: no dispone de modo thinking, vision ni audio. Trabaja sobre texto ya transcrito.

## Casos de uso

- Enrutamiento de recepcionista de voz: el modelo recibe la transcripcion de los primeros segundos de la llamada y decide a que flujo derivar (reserva, cancelacion, estado), reduciendo el coste frente a enviar todo el trafico a un LLM mayor.
- Filtro previo a un LLM: descarta peticiones out_of_scope o triviales antes de invocar un modelo generativo, lo que ahorra tokens y latencia en el pipeline.
- Deteccion de escalado a humano: la clase escalate_to_human permite disparar el traspaso a un agente humano cuando el usuario lo pide explicitamente.
- Clasificacion en el navegador: gracias al export ONNX, puede ejecutarse en cliente para demos o para preclasificar texto sin enviar datos al servidor.
- Etiquetado rapido de transcripciones: util para preanotar lotes de conversaciones y acelerar la construccion de un dataset real de intenciones.
- Prototipado y pruebas de integracion: sirve como stub funcional del estadio de enrutamiento mientras se desarrolla el resto del agente de voz, con un coste de entrenamiento de 31 segundos en CPU.
- Clasificacion en dispositivos con recursos limitados: al ocupar 0,1 GB de repo, cabe en entornos edge donde un transformer mayor no es viable.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del split de test sintetico (420 ejemplos, seed 11):

| Metrica | Valor |
|---|---|
| Accuracy en test (sintetico) | 0,9976 |
| Accuracy clase book_appointment | 0,986 |
| Accuracy resto de clases | 1,0 |
| Tiempo de entrenamiento | 31 segundos en CPU |
| Ejemplos de test | 420 |

No se han publicado resultados sobre datasets reales de llamadas ni comparaciones con otros modelos en la informacion disponible. El propio autor advierte que estas cifras reflejan el aprendizaje de plantillas, no el rendimiento en produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (4,4 M de parametros); en la practica cabe en cualquier GPU, CPU o incluso en memoria de navegador.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) lo ejecuta con holgura, pero no es necesario.
- Cabe en GPU consumer: si, en todas, incluida la gama de entrada.
- Opciones de despliegue: transformers (pipeline de text-classification), ONNX Runtime para inferencia en cliente, y text-embeddings-inference segun los tags del repo. Tambien es compatible con endpoints de Hugging Face.
- Latencia y throughput: no disponibles de forma explicita; por el tamano del modelo y el entrenamiento de 31 segundos en CPU, se espera latencia de milisegundos por peticion en CPU, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| call-intent-router-tiny | 4,4 M | no disponible | Clasificacion de intenciones (6 clases) | Apache 2.0 | Hugging Face |
| google/bert_uncased_L-2_H-128_A-2 | 4,4 M | 512 tokens (BERT estandar) | Modelo base sin cabeza de clasificacion | Apache 2.0 | Hugging Face |
| DistilBERT base | 66 M | 512 tokens | Clasificacion de texto generica | Apache 2.0 | Hugging Face |
| BERT base uncased | 110 M | 512 tokens | Clasificacion de texto generica | Apache 2.0 | Hugging Face |

La comparacion con DistilBERT y BERT base es orientativa: son alternativas genericas de clasificacion de texto, no clasificadores de intenciones de llamada preentrenados. No se dispone de datos de rendimiento comparables entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- El dataset es completamente sintetico y generado por plantillas; la accuracy de 0,9976 no es extrapolable a llamadas reales y el autor anticipa una caida grande de precision con habla real.
- No se ha validado sobre transcripciones reales; es imprescindible evaluarlo con datos propios antes de cualquier uso en produccion.
- Solo soporta ingles; no se declara cobertura multilingue.
- Las clases son cerradas (6 intenciones); cualquier intencion nueva requiere reentrenamiento.
- Riesgo de alucinacion no aplica como tal (es un clasificador), pero si de clasificacion erronea silenciosa cuando el texto se aleja de las plantillas.
- No se documentan sesgos conocidos, pero al entrenarse con plantillas sinteticas puede heredar los sesgos de esas plantillas y no reflejar la variabilidad del habla real (acentos, ruido, lenguaje coloquial).
- Licencia Apache 2.0: permite uso comercial, pero al derivar de BERT-tiny conviene revisar las condiciones del modelo base.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.
- No dispone de tool calling ni de generacion de texto; no debe emplearse como sustituto de un LLM en tareas que requieran razonamiento o respuesta libre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kshitijgera/call-intent-router-tiny
- Modelo base: https://huggingface.co/google/bert_uncased_L-2_H-128_A-2
- Dataset de entrenamiento: https://huggingface.co/datasets/kshitijgera/synthetic-call-intents
- Demo Space: https://huggingface.co/spaces/kshitijgera/call-intent-router-demo
