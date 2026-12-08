# DIOVOLENDO/isom5160-hw3-web-attack-detection

## Resumen

El modelo `DIOVOLENDO/isom5160-hw3-web-attack-detection` es un clasificador binario de texto basado en un fine-tuning de `FacebookAI/roberta-base` (124,6 millones de parametros) orientado a la deteccion de ataques web en cargas HTTP: inyeccion SQL, XSS, inyeccion CRLF y payloads anomalos frente a trafico benigno. Lo desarrolla el usuario DIOVOLENDO en el contexto de la asignatura ISOM5160 (Homework 3), por lo que se trata de un prototipo docente y no de un control de seguridad listo para produccion, tal y como advierte el propio autor en la model card.

El modelo resuelve una tarea de clasificacion supervisada con dos etiquetas (`0` = benign, `1` = payload) y se entrena sobre el dataset publico `YangYang-Research/web-attack-detection`. La relevancia practica es acotada: sirve como referencia metodologica para construir detectores de payloads con transformers y como base para experimentar con clasificacion de seguridad, pero su entrenamiento limitado (2 epocas sobre 583.548 filas) y su falta de validacion externa impiden tratarlo como un WAF.

Arquitectonicamente es un transformer encoder RoBERTa-base clasico con una cabeza de clasificacion, contexto maximo de 512 tokens (entrenado con `max_length=384`), licencia MIT y pesos en safetensors. El repositorio ocupa 0,5 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base) con cabeza de clasificacion binaria |
| Parametros totales | 124.647.170 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (entrenado con `max_length=384`) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (los pesos safetensors permiten cuantizacion posterior con herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Etiquetas | `0` = benign, `1` = payload |
| Dataset de entrenamiento | `YangYang-Research/web-attack-detection` |
| Modelo base | `FacebookAI/roberta-base` |

## Arquitectura y entrenamiento

Se trata de un fine-tuning estandar de RoBERTa-base, un transformer encoder de 12 capas y 124,6 millones de parametros con tokenizacion BPE y embeddings posicionales aprendidos. Sobre la salida del encoder se anade una cabeza de clasificacion lineal para dos clases. No hay innovaciones arquitectonicas propias: el modelo hereda el preentrenamiento de `FacebookAI/roberta-base` y solo se ajusta la tarea final.

El entrenamiento se realizo sobre 583.548 filas balanceadas (291.774 benignas y 291.774 de payload) con `seed=42` y separacion estricta respecto al conjunto de validacion. Los hiperparametros fueron 2,0 epocas con evaluacion cada 0,5 epoca, learning rate `2.5e-5` con decaimiento coseno, batch size 64, `max_length=384`, `weight_decay=0.01` y `warmup_ratio=0.06`. La model card no especifica si se aplico RLHF, DPO ni tecnicas de aumento de datos, ni detalla la composicion interna del dataset mas alla de su procedencia.

## Capacidades

- Clasificacion binaria de texto: distingue trafico benigno de payloads maliciosos en ingles.
- Deteccion de patrones de inyeccion SQL, XSS y CRLF presentes en cadenas HTTP.
- Identificacion de payloads anomalos frente a trafico normal en el dataset de referencia.
- Salida de probabilidad por clase utilizable para umbralizacion manual.
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Filtrado de peticiones HTTP en un laboratorio de seguridad: el modelo puede puntuar cadenas de query, cuerpo o cabeceras y marcar como sospechosas aquellas con probabilidad alta de payload, como capa de triaje previa a un WAF real.
- Generacion de reglas y firmas: usar las predicciones del modelo sobre un corpus de logs para identificar patrones de ataque que luego se traduzcan en reglas Sigma o ModSecurity.
- Etiquetado asistido de datasets de seguridad: aplicar el clasificador sobre trafico no etiquetado para preanotar ejemplos y reducir el coste de revision manual.
- Docencia y evaluacion de pipelines de NLP: sirve como ejemplo reproducible de fine-tuning de RoBERTa para clasificacion binaria con metricas detalladas (F1, precision, recall).
- Deteccion de anomalias en APIs internas: integrar el modelo como microservicio que recibe payloads y devuelve una probabilidad, con umbral ajustable segun la tolerancia a falsos positivos.
- Investigacion comparativa de clasificadores de seguridad: usar sus resultados de validacion como linea base frente a otros modelos o enfoques (regex, modelos clasicos, LLMs) en el mismo dataset.
- Pruebas de robustez adversarial: evaluar como se degrada el clasificador ante ofuscacion de payloads, codificaciones alternativas o truncamiento a 384 tokens.

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden al conjunto de validacion interno del autor (6.000 filas balanceadas). No se han publicado comparaciones con otros modelos en la informacion disponible.

| Metrica | Valor |
|---|---|
| Accuracy (validacion retenida) | 99,72 % |
| F1 | 99,72 % |
| Precision | 99,63 % |
| Recall | 99,80 % |
| Val loss | 0,00763 |
| Falsos positivos / falsos negativos | 11 FP / 6 FN sobre 6.000 |
| Brecha train-val | +0,08 pp |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a esta tarea.

## Requisitos de hardware

- Inferencia en FP32: aproximadamente 500 MB de VRAM, holgado en cualquier GPU consumer.
- Inferencia en FP16/BF16: alrededor de 250 MB de VRAM.
- Cabe en GPUs consumer muy modestas (GTX 1650, RTX 3050, RTX 4060) e incluso en CPU para cargas de baja concurrencia.
- GPU recomendadas para produccion con concurrencia: T4, L4, A10G o A100 si se necesita throughput alto; no requiere H100.
- Despliegue: compatible con `transformers` (pipeline `text-classification`), vLLM no aplica de forma nativa a clasificadores encoder, pero si `Text Embeddings Inference`, `ONNX Runtime`, `TorchServe` o un servicio FastAPI con `transformers`.
- Cuantizacion: no se publican pesos GGUF ni ONNX; es posible generarlos con herramientas externas.
- Latencia y throughput: no disponibles en la informacion proporcionada; en una T4 se espera del orden de milisegundos por muestra con batch pequeno, pero no hay medicion oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DIOVOLENDO/isom5160-hw3-web-attack-detection | 124,6 M | 512 | Clasificacion binaria de ataques web | MIT | Hugging Face (0 descargas) |
| FacebookAI/roberta-base | 124,6 M | 512 | Modelo base de lenguaje | MIT | Hugging Face (muy usado) |
| distilbert-base-uncased | 66 M | 512 | Modelo base de lenguaje | Apache 2.0 | Hugging Face |
| YangYang-Research/web-attack-detection (dataset) | no aplica | no aplica | Dataset de referencia | no disponible | Hugging Face |

No se dispone de comparaciones publicadas con otros clasificadores de ataques web en la informacion proporcionada.

## Limitaciones y advertencias

- Prototipo docente: el propio autor indica que no es un control de seguridad de produccion.
- Entrenamiento corto (2 epocas) y sin validacion externa; las metricas del 99,72 % proceden de un split interno y pueden no generalizar a trafico real.
- Solo ingles: no cubre payloads en otros idiomas ni codificaciones no contempladas en el dataset.
- Ventana de 384 tokens en entrenamiento: payloads truncados pueden perder la parte maliciosa y generar falsos negativos.
- Riesgo de sobreajuste al dataset `YangYang-Research/web-attack-detection`; patrones de ataque nuevos o tecnicas de evasion (ofuscacion, unicode, doble codificacion) no estan cubiertos.
- Sin informacion sobre sesgos especificos; al ser un clasificador de seguridad, el sesgo relevante es la tasa de falsos positivos sobre trafico legitimo anomalo (por ejemplo, formularios con caracteres especiales).
- Licencia MIT permite uso comercial, pero la ausencia de garantias y de validacion independiente desaconseja su despliegue directo.
- No incluye pesos cuantizados ni artefactos ONNX publicados; requiere conversion manual.
- Cero descargas y cero interacciones: no hay evidencia de uso comunitario ni de replicacion de resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DIOVOLENDO/isom5160-hw3-web-attack-detection
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset de entrenamiento: https://huggingface.co/datasets/YangYang-Research/web-attack-detection
- Paper de RoBERTa: https://arxiv.org/abs/1907.11692
