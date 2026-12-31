# jasperan/uno-150m-gym

## Resumen

uno-150m-gym es un modelo de clasificacion de texto de 140,6 millones de parametros desarrollado por jasperan, afinado a partir de jhu-clsp/mmBERT-small. Su funcion no es generar texto, sino devolver en una sola pasada una distribucion de probabilidad sobre un conjunto de opciones definido por el usuario: decisiones tipadas (`noul` de si/no, `choice` de eleccion multiple y `score` sobre una escala), pensadas para las microdecisiones que un agente toma continuamente (guardar o descartar un recuerdo, escalar o continuar, elegir herramienta, estimar riesgo).

Es una variante experimental de uno-150m, el modelo por defecto de la familia, con entrenamiento adicional sobre politicas escritas. El modelo esta disenado para ingles y espanol, con licencia Apache 2.0 y pesos en safetensors y ONNX (fp16 e int8), lo que permite ejecutarlo en CPU o en navegador. Su relevancia practica radica en que sustituye llamadas a un LLM generativo por una inferencia de ~140M de parametros y baja latencia para decisiones cerradas, aunque su rendimiento sobre politicas no vistas es limitado: 37,1% de accuracy en DecideBench v2 frente a un 25,1% de azar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (derivado de jhu-clsp/mmBERT-small) con cabezas de decision tipadas |
| Parametros totales | 140.643.073 (140,6M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No especificada en la model card; el eval en DecideBench uso un tope de entrada de 1.024 tokens |
| Tipos de cuantizacion | PyTorch fp32 (safetensors), ONNX fp16 (282 MB), ONNX int8 con pesos de 8 bits y activaciones float mediante `MatMulNBits` (143 MB) |
| Idiomas soportados | Ingles (en) y espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), ONNX (`model_fp16.onnx`, `model_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder multilingue compacto, y le anade un mecanismo de decision tipada: el usuario pasa una situacion en texto y una pregunta con opciones; el modelo emite, en una unica pasada, una probabilidad por opcion. Los tres tipos de pregunta son `noul` (si/no, con opciones false/true por defecto), `choice` (seleccion entre varias alternativas con id y descripcion) y `score` (valoracion en una escala). La inferencia tipica se realiza mediante los archivos `inference.py` y `uno_model.py`, con dependencias `torch`, `transformers`, `safetensors` y `numpy`; las temperaturas definidas en `config.json` deben aplicarse a los logits tambien en la ruta ONNX.

El entrenamiento se realizo sobre el dataset jasperan/uno-decisions y, en esta variante "gym", con entrenamiento adicional sobre politicas escritas generadas por el mismo generador que los datos de entrenamiento, deteniendose en cuatro reglas. No se documentan en la informacion disponible el numero de tokens, la composicion completa del dataset ni si se emplearon RLHF o DPO. La calibracion es parte central del diseno: el modelo reporta ECE y Brier, con un ECE de 0,0247 en su propio test set. Ademas del bloque `gym`, el autor indica que existe un resultado "specialist" entrenado sobre el split de train de LocalLLaMA/typed-decisions.

## Capacidades

- Clasificacion probabilistica de decisiones cerradas en una sola pasada, devolviendo distribucion de probabilidad por opcion en lugar de texto generado.
- Cuestiones tipadas: `noul` (si/no), `choice` (eleccion multiple con descripciones) y `score` (escala).
- Calibracion de confianza: reporta ECE y Brier, con utilidad para umbrales de automatizacion.
- Soporte de dos idiomas: ingles y espanol, con rendimiento asimetrico documentado en el propio test.
- Salida en formato int8/fp16 ONNX para ejecucion en CPU o navegador.
- No genera texto libre; no tiene tool calling ni function calling en el sentido de un LLM.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Gestion de memoria de agentes: el ejemplo de la model card muestra la decision `memory_action` con opciones store/update/forget/ignore acompanada de `should_store` como pregunta `noul`, adecuada para decidir que informacion persiste en memoria a largo plazo sin llamar a un LLM.
- Enrutamiento de herramientas: como clasificador `choice` entre opciones con descripcion, permite elegir herramienta o accion en pipelines de agentes con baja latencia.
- Escalado o continuacion en atencion al cliente: una pregunta `noul` sobre si la conversacion debe escalarse a un humano o continuar en automatico, aplicable a sistemas en espanol e ingles.
- Filtro de riesgo en flujos automaticos: una pregunta `score` sobre el riesgo de una accion (por ejemplo, una operacion propuesta por el agente) sirve como umbral configurable antes de ejecutarla.
- Moderacion o triaje de entrada: detectar si un mensaje debe ignorarse, archivarse o derivarse a un recurso, con un coste de inferencia de un encoder de 140M.
- Ejecucion en navegador: con `model_int8.onnx` (143 MB, 99,5% de coincidencia con PyTorch en 400 filas de validacion) se pueden ejecutar decisiones en cliente sin servidor.
- Clasificacion multilingue en produccion: con rendimiento documentado de 0,769 accuracy en ingles y 0,741 en espanol en uno-decisions test, es aplicable a clasificacion cerrada bilingue.

## Benchmarks y rendimiento

Datos declarados por el autor (`verified: false` en todos los casos).

| Evaluacion | n | Accuracy | Brier | ECE | Otras metricas |
|---|---:|---:|---:|---:|---|
| uno-decisions test (jasperan/uno-decisions) | 6.976 | 0,759 | 0,332 | 0,025 | - |
| uno-decisions validation | 6.218 | 0,765 | 0,312 | 0,029 | - |
| LocalLLaMA/typed-decisions test (especialista entrenado en train) | 2.000 | 0,751 | 0,067 | 0,105 | KL 0,1255 |
| DecideBench v2, zero-shot (choyiny/decidebench) | 450 | 0,3711 | no disponible | no disponible | pair accuracy 0,08; azar 0,251 |
| Policy gym, sectores held-out, plantillas | 999 | 0,947 | no disponible | no disponible | pair accuracy 0,91 |
| Policy gym, sectores held-out, reformuladas por LLM | 624 | 0,829 | no disponible | no disponible | pair accuracy 0,718 |

Desgloses adicionales reportados por el autor:

| Cortes | Valores |
|---|---|
| uno-decisions test por tipo | choice 0,781; noul 0,794; score 0,694 |
| uno-decisions test por idioma | EN 0,769; ES 0,741 |
| Pair accuracy por numero de reglas (reformuladas) | 85% con una regla; 56% con seis (entrenamiento hasta cuatro) |
| Coincidencia ONNX con PyTorch (400 filas de validacion) | fp16 100,0%; int8 99,5% |
| Comparacion con uno-150m v5 en DecideBench | accuracy 0,371 frente a 0,309 en v5; pair accuracy sin ventaja clara |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB solo para pesos, mas overhead de activaciones; muy por debajo de 1 GB en modelos de clasificacion con entradas de hasta 1.024 tokens.
- ONNX fp16: 282 MB en disco. ONNX int8: 143 MB en disco; el autor lo valida en CPU con ONNX Runtime 1.32.
- Cabe en cualquier GPU de consumo (RTX 4060, RTX 4090), en GPU de datacenter (A100, H100, L4, T4) y tambien en CPU; es un modelo de 140M de parametros.
- Opciones de despliegue documentadas: PyTorch con `transformers`, `safetensors` y el codigo `inference.py`; ONNX Runtime en CPU o navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo de tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uno-150m-gym | 140,6M | Decisiones probabilisticas cerradas (noul/choice/score) | No especificada (eval con tope de 1.024 tokens) | Apache 2.0 | Hugging Face, safetensors y ONNX |
| uno-150m (v5, modelo por defecto de la familia) | 150M (segun nombre; no disponible el conteo exacto) | Decisiones probabilisticas cerradas | No disponible | No disponible en la informacion | Hugging Face (link en la model card) |
| jhu-clsp/mmBERT-small (modelo base) | No disponible | Encoder multilingue de proposito general | No disponible | No disponible en la informacion | Hugging Face |
| Llama de texto generativo de la misma franja no disponible como alternativa directa: el modelo no compite en generacion de texto | - | - | - | - | - |

No se dispone de otros modelos comparables de decision tipada en la informacion proporcionada.

## Limitaciones y advertencias

- Bajo rendimiento sobre politicas no vistas: en DecideBench v2 zero-shot obtiene 37,1% de accuracy frente al 25,1% de azar, y pair accuracy de 8,0%. La propia model card advierte que la confianza del modelo no marca de forma fiable esos errores.
- Recomendacion explicita del autor: probar sobre casos etiquetados propios antes de usarlo en produccion.
- Degradacion por complejidad de politicas: en politicas reformuladas, la pair accuracy cae del 85% con una regla al 56% con seis, y el entrenamiento se detuvo en cuatro reglas.
- Los resultados de "policy gym" proceden del mismo generador que los datos de entrenamiento, por lo que son mas faciles que politicas reales; DecideBench es el test independiente.
- Asimetria por idioma y por tipo: 0,769 en ingles frente a 0,741 en espanol; 0,694 en preguntas `score`, claramente por debajo de `noul` (0,794) y `choice` (0,781).
- No genera texto: cualquier tarea fuera de clasificacion cerrada con opciones definidas no es apta para este modelo.
- Calibracion dependiente del dominio: ECE de 0,0247 en uno-decisions test pero 0,1053 en typed-decisions, lo que limita la interpretacion directa de las probabilidades fuera de dominio.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes documentadas; no se indica ninguna restriccion adicional en la informacion proporcionada.
- Proyecto independiente no afiliado a TypeSafe (Jev) ni a Convai (Laya), segun la model card.
- Los resultados de benchmark están marcados como no verificados (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasperan/uno-150m-gym
- Variante base uno-150m: https://huggingface.co/jasperan/uno-150m
- Demo: https://huggingface.co/spaces/jasperan/uno-150m-demo
- Dataset: https://huggingface.co/datasets/jasperan/uno-decisions
- Coleccion: https://huggingface.co/collections/jasperan/uno-small-models-that-decide-6b35d7b8a75a2e0b80787261
- Perfil del autor: https://huggingface.co/jasperan
