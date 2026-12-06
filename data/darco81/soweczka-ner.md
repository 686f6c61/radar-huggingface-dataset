# darco81/soweczka-ner

## Resumen

Sóweczka-NER es un modelo de reconocimiento de entidades nombradas (NER) especializado en documentos legales polacos, desarrollado por el usuario darco81. Se trata de un fine-tuning del modelo base `sdadas/polish-roberta-base-v2`, una arquitectura RoBERTa para polaco, y su tarea consiste en identificar fragmentos de texto que contienen datos de personas (PER), empresas y organizaciones (ORG) y direcciones o localidades (LOC). Su proposito declarado es servir como uno de los detectores dentro de una herramienta de pseudonimizacion de documentos juridicos: el modelo propone rangos de texto que un operador humano revisa y aprueba.

El modelo resuelve un problema concreto del procesamiento de documentos legales en polaco: la necesidad de localizar datos personales y comerciales antes de sustituirlos por pseudonimos. No pretende anonimizar por si solo, sino asistir en la pseudonimizacion. Los identificadores de formato fijo (PESEL, NIP, numeros de cuenta, signaturas de expediente) no los detecta este modelo, sino reglas del sistema que lo integra.

Con 123,8 millones de parametros, un contexto maximo de 512 tokens y entrenamiento exclusivamente sobre datos sinteticos, es un modelo ligero y desplegable en CPU. Su relevancia actual radica en que ofrece una alternativa de codigo abierto (Apache-2.0) para una tarea de nicho —NER legal en polaco— con mediciones publicadas frente a un modelo comparable, `lexedit/herbert-polish-legal-ner`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder), `RobertaForTokenClassification` |
| Parametros totales | 123.857.671 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (incluidos tokens especiales; ventana util de 510) |
| Tipos de cuantizacion | fp32 (safetensors y ONNX), int8 dinamica por canal (`quantize_dynamic`, pesos QInt8) |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo RoBERTa derivado de `sdadas/polish-roberta-base-v2`, adaptado a clasificacion de tokens con la cabeza `RobertaForTokenClassification`. La salida sigue el esquema BIO con siete etiquetas: `O`, `B-PER`, `I-PER`, `B-ORG`, `I-ORG`, `B-LOC`, `I-LOC`. El tokenizador es el propio de RoBERTa, con un maximo de 512 tokens; los documentos largos deben dividirse en ventanas solapadas (la herramienta asociada usa ventanas de 510 tokens con paso de 384).

El entrenamiento se realizo exclusivamente sobre datos sinteticos generados por un generador (v11) de pismas legales ficticios con rangos etiquetados, con semilla 20261118. No se usaron datos reales ni datos personales. Se entrenaron 5 epocas y se publico el checkpoint 4016 (epoca 4), seleccionado por mejor F1 en el conjunto de desarrollo. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; se trata de un fine-tuning supervisado convencional de clasificacion de tokens.

## Capacidades

- Reconocimiento de entidades nombradas en texto legal polaco: personas (PER), organizaciones y empresas (ORG) y direcciones o localidades (LOC).
- Etiquetado a nivel de token con esquema BIO y agregacion de entidades (soporta `aggregation_strategy` en el pipeline de transformers).
- Procesamiento de documentos legales completos mediante ventanas solapadas (pensado para pismas, decisiones, sentencias, contratos y escritos procesales).
- Inferencia en CPU con latencia baja (0,79 s para 10 paginas en un Apple M5 Pro en fp32).
- Exportacion ONNX en fp32 e int8 para despliegue en dispositivos con poca memoria.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido; es un modelo puramente extractivo de etiquetado.
- Capacidad multilingue limitada al polaco; no se declaran otros idiomas.

## Casos de uso

- Pseudonimizacion de expedientes administrativos: el modelo propone los rangos de texto con datos de personas, empresas y direcciones en resoluciones y decisiones, que un revisor humano aprueba antes de sustituirlos. Es adecuado porque esta entrenado sobre la estructura y el estilo de estos documentos.
- Preparacion de sentencias judiciales para su publicacion: permite localizar nombres de partes, letrados y domicilios antes de aplicar la pseudonimizacion, reduciendo el trabajo manual sobre textos de cientos de paginas divididos en ventanas de 510 tokens.
- Revision de contratos antes de compartirlos con terceros: detecta denominaciones sociales y direcciones de las partes para sustituirlas por marcadores, con la ventaja de que la forma legal ("sp. z o.o.") y la sede se dejan deliberadamente sin marcar.
- Construccion de pipelines de cumplimiento (RGPD) sobre corpus legales: el modelo actua como primer detector dentro de un sistema que combina reglas para identificadores de formato fijo (PESEL, NIP, cuentas) y este NER para entidades libres.
- Anonimizacion previa a la indexacion o busqueda en archivos juridicos: al ejecutarse en CPU con 0,79 s por 10 paginas, puede procesar lotes grandes sin GPU y con la variante int8 en equipos de poca memoria.
- Etiquetado asistido para construir datasets de entrenamiento: las propuestas del modelo, tras revision humana, pueden servir como preanotacion de corpus legales polacos, acelerando el etiquetado manual.

## Benchmarks y rendimiento

Los resultados publicados miden el modelo junto con las reglas de la herramienta (sin LLM) sobre conjuntos de test sinteticos. "Wycieki" son entidades no cubiertas (fugas) y "nadmiar" son palabras marcadas que deberian haberse dejado sin marcar (exceso). La comparacion es con `lexedit/herbert-polish-legal-ner`.

| Conjunto | v11 fp32 (fugas / exceso) | v11 int8 (fugas / exceso) | lexedit fp32 (fugas / exceso) | lexedit int8 (fugas / exceso) |
|---|---|---|---|---|
| eval300 (12.266 entidades) | 0 / 0 | 0 / 0 | 0 / 0 | 1 / 0 |
| hard140 (346 a cubrir, 210 a dejar) | 6 / 34 | 6 / 34 | 6 / 61 | 7 / 53 |
| hard2 (171 entidades) | 18 / 7 | 18 / 6 | 49 / 11 | 52 / 12 |
| heldout (420 entidades) | 45 | 47 | 60 | 60 |

Tiempo de inferencia medido: 0,79 s para 10 paginas en CPU (Apple M5 Pro) en fp32. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada: el modelo fp32 ocupa aproximadamente 0,5 GB en memoria; la variante int8 reduce el peso de los pesos a cerca de 0,12 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU con al menos 1-2 GB de memoria libre (RTX 3060, RTX 4090, A100, H100) puede ejecutarlo sobradamente.
- Cabe en GPU consumer: si, en practicamente todas, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: pipeline de `transformers`, ONNX Runtime (fp32 o int8), y en general cualquier runtime compatible con safetensors u ONNX. No se mencionan integraciones especificas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 0,79 s por 10 paginas en CPU Apple M5 Pro (fp32); no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Rendimiento (heldout, fugas) |
|---|---|---|---|---|---|
| darco81/soweczka-ner | 123,8 M | 512 | Apache-2.0 | NER legal polaco, datos sinteticos | 45 (fp32) / 47 (int8) |
| lexedit/herbert-polish-legal-ner | no disponible | no disponible | no disponible | NER legal polaco | 60 (fp32) / 60 (int8) |
| sdadas/polish-roberta-base-v2 | no disponible | no disponible | Apache-2.0 | Modelo base (no NER) | no aplica |

En los conjuntos publicados, soweczka-ner muestra menos fugas y menos exceso que lexedit en hard140, hard2 y heldout, con resultados equivalentes en eval300. La comparacion se limita a esos conjuntos sinteticos y al pipeline completo de la herramienta, por lo que no es directamente reproducible solo con el modelo.

## Limitaciones y advertencias

- El modelo propone, la persona decide: los resultados requieren revision humana; omite algunas entidades y marca palabras innecesariamente (ver cifras de fugas y exceso).
- Es pseudonimizacion, no anonimizacion: sustituir los fragmentos marcados no garantiza que una persona no pueda identificarse por el contexto.
- Entrenado solo con datos sinteticos: rinde peor en textos que no son pismas legales (mensajes, notas).
- Puntos debiles conocidos: ciudad en locativo antes de "przy ul." ("we Wrocławiu przy ul. ..."), direcciones extranjeras, direcciones sin "ul." tras el codigo postal, apellidos en minuscula, nombres de empresa con guion; sustantivos comunes que suenan a apellido ("kowal", "wilk") pueden etiquetarse como PER.
- En frases cortas sin contexto se equivoca con mas frecuencia (por ejemplo, "Pełnomocnik Anna Kowalska, ..." etiqueta "Anna" como LOC).
- Los identificadores de formato fijo (PESEL, NIP, numeros de cuenta, signaturas) no los detecta el modelo, sino reglas externas.
- Contexto maximo de 512 tokens: los documentos largos deben dividirse en ventanas, con el riesgo de perder entidades en los limites.
- Solo polaco; no se declaran capacidades multilingues.
- Licencia Apache-2.0: permite uso comercial con atribucion; el modelo es derivado de `sdadas/polish-roberta-base-v2` (Apache-2.0) y requiere mantener el aviso de atribucion y la descripcion de cambios (`NOTICE`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darco81/soweczka-ner
- Modelo base: https://huggingface.co/sdadas/polish-roberta-base-v2
- Modelo comparable: https://huggingface.co/lexedit/herbert-polish-legal-ner
