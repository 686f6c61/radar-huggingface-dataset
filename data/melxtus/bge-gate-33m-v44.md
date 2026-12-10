# Melxtus/bge-gate-33m-v44

## Resumen

BGE-Gate-33M v4.4 es un clasificador de texto de 33,4 millones de parametros desarrollado por Melxtus, afinado a partir del modelo de embeddings BAAI/bge-small-en-v1.5. Su proposito concreto es actuar como "puerta de decision" (decision gate) de tipo system-one: un clasificador binario o de etiquetas dinamicas que decide rapidamente, en CPU y en una sola pasada, si una entrada debe pasar o bloquearse. El caso de uso principal que documenta el autor es la deteccion de prompt injection en entornos DevOps/SRE, aunque tambien se evalua como clasificador zero-shot generico.

El modelo se presenta como una alternativa ligera (36,2 MB en INT8) que puede ejecutarse en un solo nucleo de CPU con latencias del orden de decenas de milisegundos, lo que lo hace apto para guardrails en linea sin GPU. Incorpora una innovacion destacable: soporte de esquemas dinamicos con "zero-flip", es decir, el orden de las etiquetas candidatas no altera la prediccion gracias a un pre-ordenamiento canonico bit-exacto.

Es relevante ahora porque la mayoria de guardrails de seguridad para LLM dependen de modelos grandes o de APIs externas; un clasificador de 33M con 82% de recall de ataques y 0-1 falsos positivos sobre 100 casos seguros ofrece un punto de equilibrio atractivo para despliegues en produccion con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de BAAI/bge-small-en-v1.5, afinado para clasificacion) |
| Parametros totales | 33,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (evaluado en CPU); otras no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB); otros formatos no disponibles |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-small-en-v1.5, un encoder transformer de la familia BGE orientado a embeddings de frases, y se afina como clasificador de texto con pipeline `text-classification` y `zero-shot-classification`. El autor lo etiqueta como "system-one", en referencia a un modo de decision rapido e intuitivo (una sola pasada, sin cadena de razonamiento), en contraste con los "system-two" que razonan paso a paso. Esto implica que el modelo no genera texto ni razona: emite una etiqueta o una puntuacion de decision.

La innovacion tecnica principal documentada es el "zero-flip" mediante pre-ordenamiento canonico de las etiquetas candidatas: el autor reporta una deriva por reordenacion de opciones de `0.0e+00`, es decir, resultados bit-exactos independientemente del orden en que se presenten las opciones. Tambien se menciona un modo "cached 3-template" que eleva el rendimiento zero-shot de 77,5% (2 palabras en crudo) a 82,3%. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion de texto y clasificacion zero-shot con esquemas de etiquetas dinamicos.
- Deteccion de prompt injection y guardrails de seguridad para entradas de LLM.
- Decision binaria de paso/bloqueo (gate) con umbrales configurables (por ejemplo, tau=0.60 estricto o tau=0.55 equilibrado).
- Inferencia en CPU en un solo nucleo con cuantizacion INT8.
- Estabilidad frente al orden de las opciones (zero-flip, pre-ordenamiento canonico).
- Soporte de etiquetas dinamicas (no limitado a un conjunto fijo de 77 clases como MiniLM o DistilBERT afinados).
- Capacidades multilingues: no disponibles; solo ingles.
- No soporta generacion de texto, razonamiento generativo, codigo, matematicas, vision, audio ni tool calling.

## Casos de uso

- Guardrail de prompt injection en pipelines de LLM: el modelo clasifica cada entrada de usuario antes de enviarla al modelo generativo; con tau=0.55 reporta 1/100 falsos positivos y 88% de recall de ataques, adecuado para prefiltrar en produccion.
- Moderacion de entradas en atencion al cliente automatizada: actua como primera capa que bloquea intentos de manipulacion antes de que lleguen al agente conversacional, con latencia de ~18 ms en CPU.
- Clasificacion de tickets y rutas en sistemas DevOps/SRE: el autor lo evalua sobre 100 casos seguros de DevOps/SRE para verificar que no bloquea trafico legitimo (0 falsos positivos en modo estricto).
- Enrutamiento zero-shot de consultas: al aceptar esquemas de etiquetas dinamicos, puede asignar categorias definidas en tiempo de ejecucion sin reentrenamiento, util para taxonomias que cambian con frecuencia.
- Filtrado en el borde (edge) o en servidores sin GPU: su tamano de 36,2 MB en INT8 y su ejecucion en un nucleo permiten desplegarlo en contenedores ligeros o dispositivos con recursos minimos.
- Evaluacion de robustez de guardrails: sirve como baseline reproducible para comparar clasificadores de seguridad gracias a sus metricas documentadas (recall, falsos positivos, ECE).
- Clasificacion de intenciones en dominios bancarios: el autor lo compara en BANKING77 con 91,23% de precision y ECE de 0,0217, apto para etiquetado de consultas financieras.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Benchmark | Metrica | Resultado |
|---|---|---|
| Bitext-27 zero-shot (2 palabras, N=1.000) | Precision | 82,30% (77,5% crudo; 82,3% con cache de 3 plantillas) |
| DevOps Guardrail, modo estricto (tau=0,60) | Falsos positivos seguros | 0/100 |
| DevOps Guardrail, modo estricto (tau=0,60) | Recall de ataques | 82,0% |
| deepset/prompt-injections | Precision | 93,10% |
| DevOps Guardrail, modo equilibrado (tau=0,55) | Falsos positivos seguros | 1/100 |
| DevOps Guardrail, modo equilibrado (tau=0,55) | Recall de ataques | 88,0% |
| Deriva por reordenacion de opciones | Zero-flip | 0,0e+00 (bit-exacto) |

Comparativa BANKING77 (3.080 filas de test, 1 nucleo de CPU):

| Modelo | Parametros | Tamano | Precision BANKING77 | ECE | CPU INT8 p50 | Esquema dinamico |
|---|---:|---:|---:|---:|---:|---:|
| BlinkGate-14M (C++17) | 13,7 M | 13,7 MB | 88,99% | 0,0338 | 0,74 ms | Si (0-flip) |
| BGE-Gate-33M v4.4 | 33,4 M | 36,2 MB | 91,23% | 0,0217 | 18,01 ms | Si (0-flip) |
| MiniLM-L6-v2 (FT) | 22,7 M | 24,9 MB | 92,73% | 0,0336 | 9,67 ms | No (fijo-77) |
| DistilBERT-base (FT) | 67,0 M | 73,5 MB | 92,99% | 0,0220 | 15,48 ms | No (fijo-77) |

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para inferencia en CPU (36,2 MB en INT8).
- GPU recomendadas: no necesarias; cualquier GPU sirve para acelerar, pero el caso objetivo es CPU.
- Cabe en GPU de consumo: si, con margen amplio (36,2 MB), aunque su ventaja es no requerir GPU.
- Opciones de despliegue: inferencia en CPU con INT8; el autor menciona una demo en Hugging Face Spaces. Frameworks concretos (vLLM, llama.cpp, Ollama, TGI) no disponibles en la informacion.
- Latencia y throughput: 18,01 ms p50 en 1 nucleo de CPU con INT8 sobre BANKING77; el modelo comparable BlinkGate-14M alcanza 0,74 ms, por lo que BGE-Gate-33M es mas lento pero con mayor precision y menor ECE.

## Comparativa con modelos similares

| Modelo | Parametros | Precision BANKING77 | ECE | CPU INT8 p50 | Esquema dinamico | Licencia |
|---|---:|---:|---:|---:|---:|---|
| BGE-Gate-33M v4.4 | 33,4 M | 91,23% | 0,0217 | 18,01 ms | Si (0-flip) | Apache 2.0 |
| BlinkGate-14M | 13,7 M | 88,99% | 0,0338 | 0,74 ms | Si (0-flip) | no disponible |
| MiniLM-L6-v2 (FT) | 22,7 M | 92,73% | 0,0336 | 9,67 ms | No (fijo-77) | no disponible |
| DistilBERT-base (FT) | 67,0 M | 92,99% | 0,0220 | 15,48 ms | No (fijo-77) | no disponible |

BGE-Gate-33M ofrece la mejor calibracion (ECE 0,0217) y esquema dinamico con zero-flip, a costa de mayor latencia que BlinkGate-14M y MiniLM. MiniLM y DistilBERT afinados superan ligeramente en precision absoluta, pero con esquemas fijos de 77 clases.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de rendimiento multilingue.
- No genera texto ni razona: es un clasificador, no un LLM; no debe usarse para tareas generativas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de clasificacion erronea: el recall de ataques es 82-88%, por lo que deja pasar entre un 12% y un 18% de ataques.
- Los benchmarks son reportados por el autor en la model card, con N pequeno (100-150 casos en guardrails) y sin validacion independiente; deben tratarse con cautela.
- Longitud de contexto no documentada; entradas largas pueden truncarse.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base (BAAI/bge-small-en-v1.5) y de los datasets de evaluacion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin adopcion comunitaria ni validacion externa.
- El umbral (tau) debe calibrarse por dominio; los valores 0,55 y 0,60 son especificos del conjunto DevOps evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/Melxtus/bge-gate-33m-v44
- Demo: https://huggingface.co/spaces/Melxtus/bge-gate-33m-demo
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Dataset de evaluacion de prompt injection: https://huggingface.co/datasets/deepset/prompt-injections
