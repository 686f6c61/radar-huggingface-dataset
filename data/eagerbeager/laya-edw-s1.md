# EagerBeager/laya-edw-s1

## Resumen

Laya-EDW-S1 (v0.4.1) es un modelo de decision no autorregresivo de tipo "System-One" con 321.908.998 parametros, desarrollado por InfoLabs y publicado bajo el identificador `EagerBeager/laya-edw-s1`. Se construye sobre `convaiinnovations/laya-multilingual` (encoder `jhu-clsp/mmBERT-base` con una cabeza de decision tipada de 2 capas) y esta especializado en clasificacion zero-shot, enrutado de taxonomias editoriales y triaje de formularios web sin datos personales (zero-PII).

Su propuesta tecnica consiste en evaluar un estado estructurado (JSON/texto) contra cuestionarios dinamicos con preguntas de tipo `choice`, `noul` y `score` en un unico forward pass, sin generacion de texto, sin fallos de parseo de JSON y sin alucinaciones. El modelo esta calibrado explicitamente (ECE de 0.0171 en el benchmark multitarea) y se distribuye en dos formatos: `safetensors` para PyTorch via la libreria `laya`, y ONNX en CPU (fp32 e int8) para despliegue en el worker `edw-publisher-ai-worker` con 0 MB de VRAM.

Es relevante ahora porque cubre un nicho concreto de produccion: decisiones deterministas y auditables sobre textos largos (hasta 8.192 tokens) en mas de 100 idiomas, ejecutables enteramente en CPU, con licencia Apache 2.0 y sin puertos de red entrantes en el modo worker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder no autorregresivo (mmBERT-base) con cabeza de decision tipada de 2 capas; paradigma "System-One" (single forward pass) |
| Parametros totales | 321.908.998 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8.192 tokens |
| Tipos de cuantizacion | ONNX fp32 (bundle con `.data`) y ONNX int8 cuantizado (`onnx/laya_s1_quant.onnx`, ~872 MB) |
| Idiomas soportados | Ruso, ingles y multilingue (el modelo base declara mas de 100 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (raiz `model.safetensors`) y ONNX (`onnx/laya_s1_fp32.onnx` + `.data`, `onnx/laya_s1_quant.onnx`) |

Datos adicionales del repositorio: tamano total de 3.5 GB, libreria `transformers`, pipeline `zero-shot-classification`, creado y actualizado el 2026-12-20, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de `convaiinnovations/laya-multilingual`, que combina el encoder `jhu-clsp/mmBERT-base` con una cabeza de decision tipada de dos capas. A diferencia de un modelo generativo, Laya-EDW-S1 no produce texto: recibe un estado (titulo, subtitulo, lead, texto) y un diccionario de `criteria` con nombres de rubrica y descripciones de ontologia, y devuelve directamente etiquetas y puntuaciones. Esto permite generalizar zero-shot a taxonomias arbitrarias sin reentrenar cabezas fijas de clasificacion, y admite logicas compuestas `OR`, `XOR` y `AND` sobre los criterios.

El ajuste fino y la calibracion fueron realizados por InfoLabs para el ecosistema `edw-publisher` y `django-edw`. La model card reporta una mejora sustancial frente al modelo base en rubricacion editorial rusa multi-clase tipo XOR: la precision held-out pasa de 26.48% en `laya-multilingual` vanilla a 95.23% tras el ajuste fino, manteniendo probabilidades bien calibradas (ECE = 0.0171). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; al ser un modelo no generativo de clasificacion, no cabe esperar RLHF en el sentido habitual.

La innovacion destacable es el paradigma "System-One": una unica pasada hacia adelante, sin decodificacion autoregresiva, con salidas calibradas y deterministas. El bundle ONNX fp32 presenta una diferencia maxima de logits de 9e-6 respecto a PyTorch, lo que indica una exportacion essentially exacta.

## Capacidades

- Clasificacion zero-shot y de taxonomia destilada con logica `OR`, `XOR` y `AND`, leyendo nombres y descripciones de criterios desde el prompt en tiempo de inferencia.
- Evaluacion de cuestionarios dinamicos con preguntas de tipo `choice`, `noul` y `score` en un solo forward pass.
- Antispam de formularios web con prediccion conjunta de categoria de spam en 4 clases (`legitimate`, `commercial_promo`, `flood_gibberish`, `toxic_abuse`), intencion del remitente (`project_lead`, `news_tip`, `appeal_support`, `partnership_general`), puntuacion de prioridad y departamento o producto destino.
- Operacion sobre payloads con PII eliminada mediante marcadores (`[EMAIL]`, `[PHONE]`, `[URL:domain]`).
- Cumplimiento editorial: deteccion de copy comercial o promocional que requiere marcado publicitario (`erid` / ORD), puntuacion de densidad factual en escala 0..2 y etiquetado multietiqueta de competencias tecnicas y editoriales en perfiles CV de tipo `Person`.
- Multilingue: ruso, ingles y mas de 100 idiomas heredados del encoder base.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision, audio ni modo de razonamiento explicito; su ambito es la decision clasificatoria.

## Casos de uso

- Triaje de formularios web en portales B2B/B2G: el modelo clasifica cada envio como legitimo, promocional, flood o abusivo y enruta al departamento o producto correcto en una sola pasada, sobre textos ya anonimizados con marcadores `[EMAIL]`, `[PHONE]` y `[URL:domain]`, lo que reduce la exposicion de datos personales en el pipeline.
- Antispam en produccion con falso positivo nulo: la model card reporta F1 = 1.000 en la compuerta binaria con 0.0% de falsos positivos sobre consultas legitimas, un requisito habitual cuando un falso positivo supone perder una oportunidad comercial real.
- Rubricacion editorial y cumplimiento publicitario: deteccion de textos que requieren marcado `erid`/ORD y puntuacion de densidad factual (0..2) para priorizar revision humana en redacciones con volumen alto de contenidos.
- Enrutado de taxonomias personalizadas por portal: al leer los criterios desde el prompt, permite anadir nuevas categorias de portal sin reentrenar, con una precision zero-shot del 74.23% en taxonomias corporativas o de CV no vistas durante el ajuste.
- Etiquetado de competencias en perfiles CV: asignacion multietiqueta de competencias de ingenieria y editoriales a fichas `Person` en el sistema de MDM semantico `django-edw`.
- Clasificacion de pitches y solicitudes de entrada breve: enrutado de propuestas y mensajes cortos con una precision de 92.50% en el conjunto de evaluacion de 1.699 elementos.
- Despliegue en entornos con restricciones de red o GPU: el worker ONNX en CPU funciona con 0 MB de VRAM y 0 puertos de red entrantes, adecuado para instalaciones on-premise de administraciones publicas o redacciones con infraestructura limitada.
- Bucle de Active Learning: el checkpoint `safetensors` sirve como base limpia para seguir ajustando con trazas de decision (`AIDecisionTrace`) sobre dominios concretos.

## Benchmarks y rendimiento

Resultados held-out reportados en la model card (v0.4.1):

| Suite de evaluacion | Elementos held-out | Precision `choice` | Agreement | F1 `noul` | ECE (menor es mejor) |
|---|---:|---:|---:|---:|---:|
| Benchmark multitarea global | 9.652 | 94.85% | 90.80% | 0.8284 | 0.0171 |
| Rubricacion editorial de texto completo y cumplimiento `erid` | 6.891 | 95.23% | 90.89% | 0.8391 | 0.0229 |
| Triaje de formularios web y enrutado departamental | 1.062 | 98.56% | 93.50% | No disponible | 0.0282 |
| Enrutado de intake breve y pitches | 1.699 | 92.50% | 88.76% | 0.8284 | 0.0258 |
| Transferencia zero-shot a taxonomias corporativas/CV no vistas | 502 | 74.23% | 76.29% | 0.5352 | 0.0700 |

Datos adicionales citados:

- Compuerta binaria antispam en formularios web: F1 = 1.000, 100% de recall de spam, 0.0% de falsos positivos sobre consultas legitimas B2B/B2G y 96.67% de precision en intencion de 4 clases.
- Comparacion con el modelo base en rubricacion editorial rusa multi-clase XOR: 26.48% (laya-multilingual vanilla) frente a 95.23% tras el ajuste fino.
- En transferencia zero-shot a taxonomias no vistas, el modelo base registra 48.45% de precision y ECE 0.265, frente a 74.23% y ECE 0.0700 del modelo ajustado.
- Latencia citada: aproximadamente 250-350 ms en CPU para el etiquetado de competencias en perfiles CV.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MB en modo ONNX CPU; en GPU, el checkpoint `safetensors` de 321.9M parametros ocupa aproximadamente 1,3 GB en fp32 (cifra estimada a partir del numero de parametros, no publicada en la model card).
- GPU recomendadas: no se especifican en la informacion disponible; el diseno prioriza ejecucion en CPU.
- Compatibilidad con GPU de consumo: el modelo cabe en cualquier GPU de consumo moderna en fp32 o fp16 por su tamano (321.9M parametros), aunque el caso de uso declarado es CPU.
- Opciones de despliegue: `laya` (PyTorch/safetensors), `transformers`, ONNX Runtime via `edw-publisher-ai-worker` (`pip install "edw-publisher[onnx]"`), con variantes fp32 y int8 (`--hf-onnx-variant int8`).
- Latencia y throughput: 250-350 ms por evaluacion en CPU para el caso de etiquetado de CV; no se publican cifras de throughput agregado ni latencias para el resto de suites.
- Requisitos de red: el worker ONNX opera con 0 puertos de red entrantes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Laya-EDW-S1 | 321.9M | 8.192 tokens | Clasificacion no autorregresiva calibrada (System-One) | Apache 2.0 | Hugging Face (`EagerBeager/laya-edw-s1`) |
| convaiinnovations/laya-multilingual | No disponible | 8.192 tokens | Modelo base (encoder mmBERT + cabeza tipada) | No disponible | Hugging Face |
| jhu-clsp/mmBERT-base | No disponible | No disponible | Encoder multilingue base | No disponible | Hugging Face |

No se dispone en la informacion proporcionada de resultados comparativos con otros modelos de clasificacion zero-shot de proposito general (por ejemplo, clasificadores NLI o modelos encoder de terceros), por lo que la comparativa se limita a la jerarquia de modelos base declarada por el autor.

## Limitaciones y advertencias

- El modelo es exclusivamente clasificatorio: no genera texto, no ejecuta tool calling ni mantiene conversaciones multi-turno; usarlo fuera de ese ambito no es adecuado.
- La transferencia zero-shot a taxonomias no vistas cae al 74.23% de precision con ECE 0.0700, frente al 94.85% en tareas vistas; en dominios muy alejados del entrenamiento la fiabilidad de las probabilidades disminuye.
- El ECE de 0.0171 es global; por suite concreta puede llegar a 0.0282 (triaje de formularios) o 0.0700 (zero-shot), por lo que la calibracion no es uniforme entre tareas.
- Los benchmarks reportados proceden de la propia model card del autor y no se han verificado externamente; no hay resultados de terceros en la informacion disponible.
- La cobertura linguistica declarada es ruso, ingles y multilingue, pero las evaluaciones publicadas se centran en ruso y en formularios B2B/B2G; el rendimiento en otros idiomas no esta cuantificado.
- El modelo asume entradas ya anonimizadas (marcadores `[EMAIL]`, `[PHONE]`, `[URL:domain]`); la responsabilidad de la eliminacion previa de PII recae en el pipeline que lo invoca.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos base (`laya-multilingual` y `mmBERT-base`), cuya licencia no figura en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- La exportacion ONNX int8 reduce el tamano a unos 872 MB, pero la model card no cuantifica la perdida de precision respecto a fp32; solo se reporta la fidelidad del bundle fp32 (diferencia maxima de logits de 9e-6).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EagerBeager/laya-edw-s1
- Modelo base laya-multilingual: https://huggingface.co/convaiinnovations/laya-multilingual
- Encoder base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
- Repositorio edw-publisher: https://github.com/infolabs/edw-publisher
- Repositorio django-edw: https://github.com/infolabs/django-edw
- Sitio de InfoLabs: https://infolabs.ru
