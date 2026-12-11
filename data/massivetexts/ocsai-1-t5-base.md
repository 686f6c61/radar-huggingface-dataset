# massivetexts/ocsai-1-t5-base

## Resumen

Ocsai 1 familiar-prompt T5-base es un checkpoint de T5-base afinado para una tarea muy concreta: estimar la originalidad de respuestas alternativas en ingles dentro de un test de pensamiento divergente, puntuando en una escala de 1 a 5. Lo desarrolla el grupo massivetexts (Organisciak, Acar, Dumas y Berthiaume) en el marco de un estudio publicado en *Thinking Skills and Creativity* (2023) sobre evaluacion automatizada del pensamiento divergente mediante modelos de lenguaje. No es un modelo generativo de proposito general: es un evaluador de texto condicionado por pares pregunta-respuesta.

El checkpoint original data de agosto de 2022 y se distribuye ahora como exportacion ONNX para Transformers.js 3.8.1, con variantes fp32 e INT8. La relevancia actual es acotada pero clara para quien investiga evaluacion automatica de creatividad: ofrece una implementacion reproducible en navegador, con hashes SHA-256 documentados y validacion frente a las predicciones Python archivadas.

Arquitectura T5-base (encoder-decoder, aproximadamente 220 millones de parametros), contexto de 512 tokens, licencia Apache 2.0 y soporte exclusivo de ingles. El modelo recibe una pregunta y una respuesta formateadas como `autscore question: … response: …` y emite un valor numerico como texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5-base) |
| Parametros totales | no disponible (T5-base estandar: ~220 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en el scorer interactivo) |
| Tipos de cuantizacion | fp32 y INT8 dinamica por tensor (MatMul y Gather) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), encoder y decoder separados, decoder fusionado en cache |

## Arquitectura y entrenamiento

Se parte de google-t5/t5-base, un transformer encoder-decoder con atencion completa y tokenizador SentencePiece. El checkpoint afinado (`t5-base-gt_main2-08-01-1659378728.ckpt`, SHA-256 `0a25e673bd8d63459b3283dca5cbedd3fc2e4ecc79a5530d3f47b5b197fb4ba6`) se entreno para la tarea "familiar-prompt" de estimacion de originalidad, prediciendo la puntuacion humana en escala 1-5 a partir de un par pregunta-respuesta. La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esos datos deben consultarse en el paper citado.

La exportacion a ONNX usa los pesos afinados originales, el tokenizador de T5-base, opset 17, un decoder fusionado con cache y un encoder independiente. La variante INT8 aplica cuantizacion dinamica, por tensor y con signo, a las operaciones MatMul y Gather. El pipeline de inferencia recorta cada campo, elimina cierta puntuacion, anade un marcador EOS a cada uno, formatea la entrada como `autscore question: … response: …`, trunca a 512 tokens y decodifica de forma greedy con un beam y hasta 12 tokens nuevos, aceptando solo salidas numericas finitas y completas.

## Capacidades

- Puntuacion de originalidad de respuestas alternativas (escala 1-5) ante una pregunta dada.
- Evaluacion de texto condicionada por pares pregunta-respuesta en ingles.
- Inferencia en navegador mediante Transformers.js 3.8.1 con `AutoTokenizer` y `AutoModelForSeq2SeqLM`.
- Seleccion entre variantes fp32 e INT8.
- Reproducibilidad documentada: fp32 replica las 32 predicciones Python archivadas; INT8 reproduce 20 de 32.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue: no, solo ingles.

## Casos de uso

- Investigacion en creatividad: puntuar automaticamente respuestas de participantes en tests de usos alternativos, sustituyendo parte del juicio humano en estudios con muestras grandes.
- Validacion de pipelines de evaluacion: usar las 32 predicciones archivadas como conjunto de regresion al portar el modelo a otros entornos.
- Despliegue en navegador sin backend: integrar el scorer en una web de recogida de datos donde el participante recibe retroalimentacion inmediata sin enviar texto a un servidor.
- Educacion: estimar la originalidad de respuestas de estudiantes en ejercicios de pensamiento divergente y orientar la correccion docente.
- Filtrado y triaje en experimentos: preclasificar respuestas por originalidad estimada para priorizar la revision humana.
- Prototipado de bajo coste: comparar la senal de un T5-base afinado frente a LLM de mayor tamano en tareas de scoring, como referencia en estudios de ablacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la concordancia con las predicciones Python archivadas: fp32 reproduce 32 de 32; INT8 reproduce 20 de 32, con diferencia absoluta media de 0,15 y maxima de 1,2.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para T5-base (~220 M de parametros); aun menos en INT8.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es sobrada; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente todas, incluidas integradas modestas.
- Despliegue: Transformers.js 3.8.1 en navegador (principal), ONNX Runtime en servidor, o conversion a otros runtimes a partir de los pesos T5.
- Latencia y throughput: no disponibles; el scorer procesa un par a la vez sin padding de batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocsai 1 familiar-prompt T5-base | ~220 M (T5-base) | 512 | Scoring de originalidad | Apache 2.0 | HF, ONNX |
| google-t5/t5-base | ~220 M | 512 | Generacion texto2texto general | Apache 2.0 | HF |
| LLM de proposito general (p. ej. GPT-4) | no disponible | no disponible | Scoring de originalidad via prompt | propietaria | API |

La comparacion con LLM generales proviene del propio paper, que reporta que el scoring de pensamiento divergente mejora sustancialmente con modelos de lenguaje grandes; este checkpoint es la alternativa compacta y autoalojada.

## Limitaciones y advertencias

- Entrenado y validado solo para la tarea familiar-prompt en ingles; el rendimiento en otras tareas, idiomas o poblaciones exige evaluacion separada.
- Es un estimador de juicios humanos, no una medida objetiva de creatividad; puede heredar sesgos del corpus de anotacion original.
- Riesgo de alucinacion: el decoder puede emitir valores fuera de rango o no numericos; el pipeline solo acepta salidas numericas finitas y completas, pero conviene validar el rango 1-5.
- La variante INT8 degrada la concordancia (20/32 frente a 32/32); usar fp32 si la fidelidad es critica.
- Truncado fijo a 512 tokens: respuestas largas se recortan.
- Licencia Apache 2.0 permite uso comercial, pero la idoneidad para produccion fuera del ambito de evaluacion de creatividad no esta respaldada por validacion.
- Repositorio con 0 descargas y 0 likes: sin comunidad ni mantenimiento demostrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/massivetexts/ocsai-1-t5-base
- Modelo base: https://huggingface.co/google-t5/t5-base
- Paper: https://doi.org/10.1016/j.tsc.2023.101356
- Materiales del estudio: https://github.com/massivetexts/llm_aut_study
