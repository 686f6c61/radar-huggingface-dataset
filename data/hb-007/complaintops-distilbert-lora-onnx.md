# hb-007/complaintops-distilbert-lora-onnx

## Resumen

ComplaintOps es un clasificador de texto para el triaje de quejas de consumidores financieros en Estados Unidos. Parte de DistilBERT base uncased, afinado con LoRA sobre el dataset publico de reclamaciones de la CFPB, fusionado, exportado a ONNX y cuantizado a int8. El modelo asigna cada reclamacion a una de 24 clases compuestas `producto | problema` y devuelve una confianza calibrada que permite derivar a una persona los casos dudosos.

El problema que resuelve es operativo: clasificar manualmente cientos de miles de narrativas de quejas es caro y lento, y un clasificador con umbrales de confianza permite automatizar la mayoria del volumen manteniendo una tasa de error controlada. Con un umbral de 0,8 el modelo responde automaticamente al 72,6 % del conjunto de test con un 93,9 % de acierto; el resto se enruta a revision humana con las tres etiquetas mas probables como sugerencia.

Tecnicamente es un modelo pequeno (68,9 M de parametros, 67 MB en int8) pensado para inferencia en CPU sin PyTorch: 91 ms de mediana por queja con 2 hilos. Su relevancia esta en el patron completo de ingenieria que documenta: split temporal por fecha, offsets de clase ajustados con validacion cruzada, fusion de etiquetas ambiguas y una puerta de evaluacion con monitorizacion de deriva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT base uncased), 6 capas, fine-tuning con LoRA |
| Parametros totales | 68,9 M (1,94 M entrenables durante el ajuste, 2,8 %) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud maxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | int8 (cuantizacion dinamica de ONNX Runtime); existe version fp32 de referencia |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (exportado con batch y longitud de secuencia dinamicos), mas `bias.json` y `predict.py` |

## Arquitectura y entrenamiento

DistilBERT base uncased es un encoder transformer de 6 capas y 66 M de parametros destilado de BERT base. Sobre el se aplico LoRA (PEFT) en todas las capas de atencion y feed-forward (`q_lin, k_lin, v_lin, out_lin, lin1, lin2`) con rango 16, alpha 32 y dropout 0,1, mientras la cabeza de clasificacion se entreno por completo. El ajuste uso 3 epocas, batch 32, learning rate 2e-4 con AdamW y warm-up lineal, precision mixta fp16 y pesos de clase balanceados elevados a la potencia 0,5 (el balanceo completo degradaba la precision). Tiempo aproximado: 1,5 horas en una GPU de Colab.

Los datos proceden de la copia publica `sovai/cfpb_complaints` de las reclamaciones de la CFPB: 335.499 narrativas tras limpieza y deduplicacion, divididas por fecha para que el test represente el futuro (entrenamiento hasta febrero de 2023, test hasta mayo de 2024). Tras el ajuste, el adaptador se fusiono en los pesos base, se exporto a ONNX y se cuantizo a int8 con cuantizacion dinamica. La innovacion practica no esta en la red sino en el postprocesado: 26 offsets por clase en `bias.json` ajustados sobre validacion con cross-fitting para maximizar el F1 ponderado, y la fusion de tres problemas de credit reporting indistinguibles por texto en una sola clase, pasando de 26 a 24 etiquetas.

## Capacidades

- Clasificacion de texto multietiqueta en 24 clases `producto | problema` sobre narrativas de quejas financieras.
- Salida de confianza calibrada por clase (softmax tras offsets) y top-k de etiquetas.
- Enrutamiento automatico con umbral configurable: por encima de 0,8 se responde, por debajo se deriva a humano.
- Inferencia sin PyTorch: solo onnxruntime, tokenizers, numpy y huggingface_hub.
- Exportacion ONNX con batch y longitud de secuencia dinamicos, apta para servir lotes de tamano variable.
- Integracion en un agente LangGraph para el traspaso a persona (el proyecto ComplaintOps, no el modelo en si).
- Capacidades multilingues: limitadas al ingles.
- No soporta tool calling, generacion de texto, vision ni razonamiento multi-paso.

## Casos de uso

- Triaje masivo de reclamaciones regulatorias: procesar lotes diarios de narrativas de la CFPB y asignar producto y problema antes de que un analista las abra, usando el umbral de 0,8 para decidir que se automatiza y que se revisa.
- Enrutamiento a equipos especializados: la clase `producto | problema` determina directamente la cola de trabajo (debt collection, mortgage, credit card), reduciendo el tiempo de primera asignacion.
- Deteccion de fraude o estafa en transferencias: la clase `Money transfer, virtual currency, or money service | Fraud or scam` permite priorizar estos casos en la cola de cumplimiento.
- Sugerencia asistida en back office: mostrar las tres etiquetas mas probables al agente humano cuando la confianza es baja, acelerando la clasificacion manual sin sustituirla.
- Monitorizacion de deriva en produccion: al ser un modelo pequeno y rapido, se puede reejecutar sobre muestras periodicas y comparar la distribucion de etiquetas con la de referencia para detectar cambios en el tipo de quejas.
- Despliegue en infraestructura modesta: 67 MB en int8 y 91 ms por queja en 2 hilos de CPU permiten servirlo en contenedores sin GPU, por ejemplo en una funcion serverless o en un servicio interno de bajo coste.
- Puerta de evaluacion en CI/CD: el proyecto incluye un gate de evaluacion; el modelo sirve como referencia para bloquear despliegues que degraden el F1 ponderado por debajo del umbral definido.

## Benchmarks y rendimiento

Resultados sobre las 24 clases, segun la model card:

| Modelo | F1 ponderado validacion | F1 ponderado test |
|---|---|---|
| TF-IDF + regresion logistica (baseline) | 0,812 | 0,776 |
| DistilBERT + LoRA | 0,842 | 0,809 |
| DistilBERT + LoRA + offsets de clase (este modelo) | 0,854 | 0,817 [0,814, 0,821] |

- Precision (accuracy) en test: 0,829; macro-F1: 0,533.
- Mejora sobre el baseline en test: +0,041 (intervalo del 95 %: +0,038 a +0,044).
- Con enrutamiento a 0,8 de confianza: 72,6 % de las quejas de test respondidas automaticamente con 93,9 % de acierto.
- int8 frente a fp32 sobre 3.000 quejas de validacion: F1 ponderado 0,856 frente a 0,860.
- Todos los modelos bajan de validacion a test porque el test es temporalmente posterior: es deriva, no sobreajuste.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo corre en CPU. En GPU, menos de 1 GB en int8 y aproximadamente 0,3 GB en fp32.
- GPU recomendadas: cualquiera con al menos 1 GB de memoria; no es un modelo pensado para GPU.
- CPU: 91 ms de mediana por queja con 2 hilos (frente a 167 ms en PyTorch); el rendimiento escala con el numero de hilos y el batch.
- Cabe en cualquier GPU de consumo e incluso en dispositivos de borde.
- Despliegue: onnxruntime (runtime oficial), con soporte para batch dinamico; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Throughput estimado: del orden de decenas de inferencias por segundo por nucleo en CPU, segun la latencia mediana indicada; no se publica una cifra agregada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 ponderado test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ComplaintOps (este modelo) | 68,9 M | 256 tokens | 0,817 | Apache 2.0 | ONNX en HF |
| TF-IDF + regresion logistica (baseline del proyecto) | no aplica | no aplica | 0,776 | no disponible | no disponible |
| DistilBERT + LoRA sin offsets | 68,9 M | 256 tokens | 0,809 | Apache 2.0 | variante del mismo proyecto |

No se han publicado comparaciones con otros clasificadores de quejas de la CFPB en la informacion disponible; los unicos puntos de referencia son los del propio proyecto.

## Limitaciones y advertencias

- Solo ingles: las narrativas en otros idiomas no estan soportadas.
- Ventana de 256 tokens: las narrativas mas largas se truncan y pueden perder informacion relevante para la clase.
- Macro-F1 de 0,533: el rendimiento en clases minoritarias es bajo aunque el F1 ponderado sea alto; conviene revisar el rendimiento por clase antes de usarlo en produccion.
- Deriva temporal documentada: el F1 cae de validacion a test porque el periodo de test es posterior; requiere monitorizacion y reentrenamiento periodico.
- Las confianzas pueden variar ligeramente entre CPUs en int8; no son deterministas al bit.
- Las tres etiquetas de credit reporting se fusionan porque el texto no las distingue; si el negocio necesita separarlas, el modelo no sirve para ello.
- Riesgo de alucinacion no aplica (no genera texto), pero si de clasificacion erronea con alta confianza en clases poco representadas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye sin garantias y el autor no ofrece soporte.
- El modelo depende de un `predict.py` y un `bias.json` externos al grafo ONNX; un despliegue que solo cargue el ONNX omitira los offsets y la fusion de clases y producira resultados distintos a los reportados.
- El proyecto asociado (agente LangGraph, monitorizacion de deriva) es codigo separado en GitHub y no forma parte del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hb-007/complaintops-distilbert-lora-onnx
- Demo con ejecuciones grabadas del agente: https://huggingface.co/spaces/hb-007/complaintops
- Codigo del proyecto ComplaintOps: https://github.com/hardikbahri/complaintops
- Dataset de reclamaciones: https://huggingface.co/datasets/sovai/cfpb_complaints
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
