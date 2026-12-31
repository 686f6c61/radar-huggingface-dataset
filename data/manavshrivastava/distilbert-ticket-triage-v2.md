# manavshrivastava/distilbert-ticket-triage-v2

## Resumen

`distilbert-ticket-triage-v2` es un clasificador de texto basado en DistilBERT, desarrollado por el usuario de Hugging Face manavshrivastava, que enruta tickets de soporte empresarial a una de cuatro colas: `billing`, `technical`, `account` o `feature_request`. Se trata de un ajuste fino completo de `distilbert/distilbert-base-uncased` con una cabeza de clasificacion de cuatro etiquetas, pensado como segundo escalon de una escalera de experimentos que compara una linea base clasica (TF-IDF mas regresion logistica), un ajuste completo de encoder, adaptadores LoRA y servicio local cuantizado sobre la misma tarea.

El modelo se entrenó sobre un conjunto de datos completamente sintetico de 5500 tickets (4400 de entrenamiento, 600 de validacion y 500 de test), disenado con casos dificiles: ambiguedad multi-etiqueta, trampas de palabras clave adversarias, erratas, Hinglish, tono enfadado y falta de contexto. No se utilizó texto real de clientes, por lo que todas las metricas deben leerse como rendimiento sobre un benchmark sintetico.

Su relevancia actual es metodologica: el autor documenta de forma explicita que la linea base TF-IDF supera a este encoder en exactitud y F1 macro (0,9380 frente a 0,9140), aunque el encoder gana en el subconjunto de tickets ambiguos multi-etiqueta (0,9625 frente a 0,6375). Incluye ademas una exportacion ONNX int8 de 65 MB para inferencia en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado) con cabeza de clasificacion de 4 etiquetas |
| Parametros totales | 66.956.548 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 96 tokens (longitud maxima de entrenamiento); limite nativo de DistilBERT no indicado en la informacion disponible |
| Tipos de cuantizacion | int8 dinamico (exportacion ONNX); pesos completos en safetensors |
| Idiomas soportados | ingles (en); el dataset incluye ejemplos de Hinglish como ruido |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un encoder transformer de 6 capas destilado de BERT, y aplica un ajuste fino completo con una cabeza de clasificacion de cuatro clases. El entrenamiento se realizó sobre una submuestra estratificada de 1600 filas del split de entrenamiento de 4400 filas (400 por cola), decision tomada por limitacion de tiempo de CPU: el entrenamiento completo medía unos 9 segundos por lote de 32 en la maquina del autor. Hiperparametros: 2 epocas, tamano de lote 32, longitud maxima 96, tasa de aprendizaje 2e-5, semilla 42. El hardware fue de 4 CPU y 7 GB de RAM sin GPU, con un tiempo total de 1196 segundos y una perdida final de entrenamiento de 0,9528. La validacion se hizo sobre 600 filas.

El dataset `manavshrivastava/enterprise-ticket-triage-v2` es integramente sintetico e incluye por diseno casos dificiles: ambiguedad multi-etiqueta, trampas de palabras clave adversarias, erratas, Hinglish, tono enfadado y contexto ausente. El split de test tiene exactamente 500 filas, 125 por cola, con formulaciones y ruido reservados fuera del entrenamiento. La evaluacion principal usa la etiqueta primaria, de modo que un ticket multi-etiqueta enrutado a su segunda cola valida cuenta como error en las cifras principales. No se menciona uso de RLHF ni DPO. La exportacion ONNX int8 se generó con cuantizacion dinamica y se verifico localmente con ONNX Runtime en CPU.

## Capacidades

- Clasificacion de texto en cuatro clases: `billing`, `technical`, `account` y `feature_request`.
- Enrutamiento de tickets de soporte empresarial con una unica etiqueta primaria de salida.
- Manejo razonable de ruido textual: erratas (0,9153 de exactitud), Hinglish (0,9107), trampas de palabras clave adversarias (0,9375) y contexto ausente (0,9429).
- Buen rendimiento en tickets ambiguos multi-etiqueta (0,9625), superior a la linea base TF-IDF en ese subconjunto.
- Inferencia en CPU mediante transformers o mediante la exportacion ONNX int8 con ONNX Runtime.
- Compatible con Text Embeddings Inference y endpoints del Hub (etiquetas `text-embeddings-inference` y `endpoints_compatible`).
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto libre.

## Casos de uso

- Enrutamiento de tickets en una mesa de ayuda: el modelo clasifica cada ticket entrante en una de cuatro colas para asignarlo automaticamente al equipo adecuado, con un coste de inferencia bajo en CPU (48,7 ms por ticket con ONNX int8).
- Triaje previo en pipelines de correo de soporte: integrado como paso de clasificacion antes de un sistema de ticketing (Zendesk, Jira Service Management) para reducir el tiempo de asignacion manual.
- Clasificacion de mensajes de chat en vivo: al operar en CPU con latencia de decenas de milisegundos, puede ejecutarse en linea sobre cada mensaje entrante sin necesidad de GPU.
- Filtrado y priorizacion de bandejas de entrada: separar solicitudes de facturacion y de cuenta del resto para aplicar flujos automatizados distintos (por ejemplo, reembolsos o cambios de credenciales).
- Clasificacion de solicitudes de funcionalidad: la clase `feature_request` permite desviar peticiones de producto hacia un backlog especifico en lugar de la cola de soporte tecnico.
- Prototipado y evaluacion de baselines: sirve como referencia encoder frente a clasificadores clasicos en tareas de triaje, util para equipos que quieran medir si un transformer aporta valor frente a TF-IDF antes de invertir en modelos mayores.
- Despliegue en entornos sin GPU: la exportacion ONNX int8 de 65 MB permite servir el modelo en contenedores ligeros o dispositivos con CPU limitada.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de 500 filas (125 por cola) del dataset sintetico `manavshrivastava/enterprise-ticket-triage-v2`. Metricas no verificadas (`verified: false`).

| Modelo | Accuracy | Macro F1 | Accuracy multi-etiqueta permisiva | Latencia ms/ticket | Tamano MB |
|---|---:|---:|---:|---:|---:|
| Linea base TF-IDF + regresion logistica | 0,9380 | 0,9378 | 0,9960 | 1,2 | 0,21 |
| DistilBERT v2 (este modelo) | 0,9140 | 0,9144 | 0,9160 | 172,2 | 268,56 |

Validacion (600 filas): accuracy 0,9483, F1 macro 0,9481. Latencia medida en una maquina de 4 CPU sin GPU, un ticket cada vez e incluyendo tokenizacion. Exportacion ONNX int8: accuracy 0,900 sobre las primeras 100 filas de test, 48,7 ms por ticket.

Resultados por clase:

| Cola | Precision | Recall | F1 | Soporte |
|---|---:|---:|---:|---:|
| billing | 0,8857 | 0,9920 | 0,9358 | 125 |
| technical | 0,9908 | 0,8640 | 0,9231 | 125 |
| account | 0,8298 | 0,9360 | 0,8797 | 125 |
| feature_request | 0,9818 | 0,8640 | 0,9191 | 125 |

Matriz de confusion (filas: cola real; columnas: billing, technical, account, feature_request):

| Cola real | billing | technical | account | feature_request |
|---|---:|---:|---:|---:|
| billing | 124 | 0 | 1 | 0 |
| technical | 4 | 108 | 12 | 1 |
| account | 6 | 1 | 117 | 1 |
| feature_request | 6 | 0 | 11 | 108 |

Exactitud por tipo de caso dificil:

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

- Inferencia con pesos completos: unos 268,56 MB en disco; la VRAM necesaria no esta indicada, pero al tratarse de un modelo de 67 millones de parametros cabe con holgura en cualquier GPU consumer (RTX 3060, RTX 4090) y funciona en CPU pura.
- Version ONNX int8: 65 MB en disco, verificada en CPU con ONNX Runtime; latencia de 48,7 ms por ticket con tokenizacion en una maquina de 4 CPU.
- Pesos completos en CPU: 172,2 ms por ticket en una maquina de 4 CPU sin GPU.
- GPU recomendadas: no se requiere GPU; cualquier GPU con al menos 2 GB de VRAM puede servir el modelo en float32.
- Opciones de despliegue: transformers (pipeline `text-classification`), ONNX Runtime con `CPUExecutionProvider`, Text Embeddings Inference y endpoints del Hub.
- Throughput: no disponible; las cifras publicadas son de latencia por ticket en modo individual, sin batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy / F1 en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DistilBERT Ticket Triage v2 (este modelo) | 66,9 M | 96 tokens (entrenamiento) | 0,9140 / 0,9144 | Apache 2.0 | Hugging Face, ONNX incluido |
| Linea base TF-IDF + regresion logistica (autor) | no aplica | no aplica | 0,9380 / 0,9378 | no disponible | descrita en la model card, no publicada como modelo |
| distilbert-base-uncased (modelo base) | 66,9 M | 512 tokens nativos | no disponible para esta tarea | Apache 2.0 | Hugging Face |
| Otros clasificadores multilingues del Hub | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante es interna al propio experimento: el encoder pierde frente a TF-IDF en la metrica principal pero gana en el subconjunto multi-etiqueta (0,9625 frente a 0,6375). No se proporcionan comparaciones con otros encoders ajustados de la misma tarea.

## Limitaciones y advertencias

- El dataset de entrenamiento y evaluacion es completamente sintetico; el propio autor advierte que las cifras son de benchmark sintetico y no exactitud en produccion. La decision de usar o no el modelo en produccion requiere datos reales.
- La linea base TF-IDF supera a este modelo en exactitud, F1 macro, tamano y latencia; el autor recomienda explicitamente no elegir el encoder sobre esa evidencia sola.
- Entrenado con solo 1600 filas (400 por cola) frente a las 4400 usadas por la linea base, por restriccion de tiempo de CPU; un reentrenamiento con el conjunto completo podria cambiar la comparativa.
- Caida notable en tickets con tono enfadado: 0,6923 de exactitud frente a 1,0000 de TF-IDF.
- Confusiones frecuentes entre `technical` y `account` (12 tickets de `technical` predichos como `account`), y precision baja en `account` (0,8298).
- La evaluacion principal usa etiqueta primaria; los tickets multi-etiqueta correctamente enrutados a su segunda cola valida cuentan como error en accuracy y F1 macro.
- Ventana maxima de entrenamiento de 96 tokens; textos mas largos se truncan y pueden perder informacion relevante.
- Idioma ingles unicamente; el Hinglish aparece solo como ruido en el dataset y no debe asumirse capacidades multilingues.
- La accuracy ONNX int8 (0,900) se midio solo sobre 100 filas de test y debe considerarse una comprobacion puntual, no un resultado completo.
- Licencia Apache 2.0 sin restricciones de uso comercial conocidas, aunque la model card no detalla obligaciones adicionales.
- Riesgo de alucinacion no aplicable directamente al ser un clasificador, pero la salida siempre fuerza una de las cuatro colas, incluso ante entradas fuera de dominio, sin mecanismo de rechazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manavshrivastava/distilbert-ticket-triage-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/manavshrivastava/enterprise-ticket-triage-v2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
