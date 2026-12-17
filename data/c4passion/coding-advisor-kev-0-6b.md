# c4passion/coding-advisor-kev-0.6b

## Resumen

`coding-advisor-kev-0.6b` es un ajuste fino (fine-tune) del modelo Kev 0.6B, a su vez derivado de Qwen3-0.6B-Base, desarrollado por el usuario c4passion. El modelo responde las 31 preguntas de decision medica (MDM, *medical decision making*) de la aplicacion Coding Advisor sobre una nota clinica, emitiendo respuestas binarias si/no para cada casilla del formulario. Es un modelo de clasificacion de texto de 0.6B parametros con arquitectura de atencion (*attention-only*), disenado para ejecutarse en el navegador mediante WebGPU.

Su relevancia practica radica en el despliegue en cliente: el modelo se exporta a ONNX con pesos de 8 bits, embeddings de 4 bits y cabeza de puntero en fp32, ocupando 559 MB, lo que permite inferencia local en el navegador sin depender de una API externa. El entrenamiento se realizo el 18 de noviembre de 2026 sobre 1.162 notas clinicas sinteticas etiquetadas por Qwen3.6 27B, con un formato de entrada compacto que empaqueta el estado (la nota) y todas las preguntas en una sola secuencia mediante una mascara *block-causal*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer solo atencion (*attention-only*), base Qwen3-0.6B, con mascara block-causal y cabeza de puntero |
| Parametros totales | 0.6B (modelo base Qwen3-0.6B-Base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max_state de entrenamiento: 2048 tokens) |
| Tipos de cuantizacion | fp16 en computo, pesos de 8 bits (RTN), embeddings de 4 bits, cabeza de puntero en fp32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`browser/model.onnx` + `model.onnx.data`), safetensors (adaptador LoRA en `checkpoint/adapter_model.safetensors`), PyTorch (`head.pt`) |

## Arquitectura y entrenamiento

El modelo parte de `jaredpalmer/kev-0.6b`, un fine-tune de Qwen3-0.6B-Base con arquitectura solo de atencion. Sobre esa base se aplico un adaptador LoRA y una cabeza de puntero (`head.pt`) que produce logits por opcion. Todas las preguntas se procesan en una unica pasada: Kev empaqueta el estado y cada pregunta en una secuencia y una mascara *block-causal* permite que cada pregunta vea solo el estado y a si misma. Las posiciones se reinician tras el estado para cada pregunta.

El entrenamiento utilizo 1.162 notas clinicas sinteticas escritas y etiquetadas por Qwen3.6 27B en local (LM Studio), con etiquetas tomadas de la guia completa de codificacion, incluyendo rondas especificas para historiadores independientes, *near-misses* y procedimientos menores. La receta fue `kev.train --init_from jaredpalmer/kev-0.6b --base Qwen/Qwen3-0.6B-Base --max_state 2048 --epochs 2 --lr 5e-5 --batch 1 --accum 8` sobre GPU de Apple Silicon. No se menciona RLHF ni DPO. El formato de entrada ("format B") incluye solo el bloque `DOCUMENTATION TO EVALUATE:` con la nota, sin bloque de guia, y una pregunta `noul` por casilla sin marcar con opciones `no`/`yes`.

## Capacidades

- Clasificacion binaria si/no sobre 31 preguntas de decision medica (MDM) de Coding Advisor a partir de una nota clinica.
- Inferencia en navegador mediante WebGPU (ONNX Runtime Web), con un grafo que expone `input_ids`, `position_ids`, `segments`, `decide_pos` y `option_pos`, y devuelve logits por opcion.
- Procesamiento de multiples preguntas en una sola pasada gracias a la mascara block-causal y al reinicio de posiciones por pregunta.
- Salida calibrada mediante temperatura (`browser/kev.json`, temperatura 1.0) y softmax por pregunta; P(yes) corresponde a la segunda opcion.
- Capacidad de ejecucion local sin API externa, con un paquete de 559 MB.
- No dispone de generacion de texto libre, tool calling, razonamiento multi-paso, vision ni audio; su tarea es exclusivamente de clasificacion.

## Casos de uso

- Asistencia a la codificacion medica en consulta: la aplicacion Coding Advisor envia la nota clinica y recibe respuestas si/no para cada casilla del formulario MDM, ayudando al codificador a completar la documentacion exigida.
- Verificacion previa al envio de reclamaciones: el modelo comprueba si la nota justifica cada elemento MDM antes de facturar, reduciendo rechazos por documentacion insuficiente.
- Despliegue en navegador sin infraestructura: al ejecutarse en WebGPU con 559 MB, permite usar el modelo en equipos de escritorio con Apple Silicon o GPU consumer sin servidor ni coste de API.
- Revision de notas en entornos con requisitos de privacidad: la inferencia local evita enviar datos clinicos a servicios en la nube, siempre que las notas esten debidamente desidentificadas.
- Auditoria de calidad documental: procesar lotes de notas para detectar casillas MDM no sustentadas y priorizar revisiones humanas.
- Prototipado de flujos de decision clinica: servir como componente de clasificacion en pipelines de investigacion sobre documentacion medica sintetica.
- Comparacion de variantes de guia: el formato de entrada permite evaluar criterios alternativos reetiquetando las preguntas sin reentrenar el modelo.

## Benchmarks y rendimiento

Resultados publicados por el autor (F1 con umbral 0.5; etiquetas de Qwen3.6 27B salvo las 12 notas de evaluacion, etiquetadas a mano):

| Conjunto de prueba | F1 |
|---|---|
| 76 notas retenidas de entrenamiento | 0.85 |
| 30 notas gold | 0.81 |
| 12 notas de evaluacion | 0.91 (build de navegador: 0.92) |
| 63 notas retenidas especificas | 0.82 |

Referencia del autor: Kev 4B en OpenRouter obtiene 0.86 en las mismas 12 notas de evaluacion. Latencia aproximada de 0.3 s por nota en WebGPU con Chrome sobre un Mac con Apple Silicon.

## Requisitos de hardware

- VRAM estimada: el build de navegador ocupa 559 MB en disco (fp16 en computo, pesos de 8 bits, embeddings de 4 bits, cabeza fp32); el checkpoint LoRA requiere cargar Qwen3-0.6B-Base en fp16 (aproximadamente 1,2 GB).
- GPU recomendadas: Apple Silicon (M-series) con WebGPU en Chrome; GPU consumer con soporte WebGPU para el build de navegador.
- Cabe en GPU consumer: si, incluido el build de navegador en equipos con WebGPU; el checkpoint completo en fp16 cabe en cualquier GPU con 2 GB o mas de VRAM.
- Opciones de despliegue: ONNX Runtime Web (WebGPU) para el navegador; el checkpoint se carga con el codigo de Kev (https://github.com/jaredpalmer/kev) sobre Qwen3-0.6B-Base.
- Latencia y throughput: aproximadamente 0.3 s por nota en WebGPU (Chrome, Apple Silicon); no se han publicado datos de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coding-advisor-kev-0.6b | 0.6B | no disponible (max_state 2048) | F1 0.91 en 12 notas de evaluacion | Apache-2.0 | Hugging Face, ONNX para navegador |
| Kev 0.6B (base) | 0.6B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Kev 4B (via OpenRouter) | 4B | no disponible | F1 0.86 en las mismas 12 notas | no disponible | OpenRouter |
| Qwen3-0.6B-Base | 0.6B | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Todos los datos de entrenamiento y evaluacion son sinteticos; el autor recomienda validar sobre notas reales desidentificadas antes de confiar en el modelo.
- Es un modelo especializado en una unica tarea (31 preguntas MDM de Coding Advisor); no generaliza a otras tareas de clasificacion o generacion.
- Riesgo de alucinacion y falsos positivos/negativos en la clasificacion: el F1 ronda 0.81-0.92 segun el conjunto, insuficiente para uso clinico sin supervision humana.
- La calidad de las etiquetas de entrenamiento depende de Qwen3.6 27B, con posibles sesgos heredados del etiquetador.
- El formato de entrada es estricto ("format B"): requiere el bloque `DOCUMENTATION TO EVALUATE:` y preguntas `noul` con opciones `no`/`yes`; desviarse de este formato degrada el rendimiento.
- El build de navegador exige que `model.onnx` y `model.onnx.data` conserven exactamente esos nombres.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia de Qwen3-0.6B-Base y de Kev.
- No se han documentado sesgos de idioma ni de genero/etnia; los idiomas soportados no estan disponibles.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/c4passion/coding-advisor-kev-0.6b
- Modelo base Kev 0.6B: https://huggingface.co/jaredpalmer/kev-0.6b
- Modelo base Qwen3-0.6B-Base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Repositorio de codigo de Kev: https://github.com/jaredpalmer/kev
