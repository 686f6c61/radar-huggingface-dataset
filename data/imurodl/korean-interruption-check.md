# imurodl/korean-interruption-check

## Resumen

Korean interruption check es un clasificador de texto de pares (text pair classification) desarrollado por el usuario imurodl sobre la base de intfloat/multilingual-e5-base. Su funcion es decidir, en el contexto de un agente de voz en coreano, si lo que dice el interlocutor mientras el agente habla constituye una interrupcion real (barge-in) o solo un sonido de acompanamiento (backchannel), como "네", "예" o "음". El modelo recibe dos entradas: los ultimos 80 caracteres de la respuesta en curso del agente y las palabras transcritas del llamante hasta ese instante, y devuelve una puntuacion entre 0 y 1; a partir de 0,5 se recomienda detener al agente.

El modelo resuelve un problema concreto de los sistemas de turn-taking en telefonia: detener siempre la locucion ante cualquier sonido provoca cortes constantes, mientras que exigir dos o tres palabras antes de reaccionar hace que se pierdan interrupciones breves como "잠깐만요". Con 278 millones de parametros en pesos completos (arquitectura xlm-roberta segun los tags del Hub), es ligero y ejecutable en CPU.

Es relevante porque aporta una alternativa entrenada (frente a reglas heuristicas) a la deteccion de interrupciones en coreano, con versiones en safetensors para Transformers y en ONNX (535 MB), licencia MIT y ejemplos de uso listos para integrar en un pipeline de reconocimiento de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (xlm-roberta segun tags del Hub); base intfloat/multilingual-e5-base |
| Parametros totales | 278.045.186 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ejemplos de uso con truncation y max_length=96; el primer texto se recorta a los ultimos 80 caracteres) |
| Tipos de cuantizacion | No disponible; se ofrece version ONNX de 535 MB (aproximadamente la mitad del tamano de safetensors) |
| Idiomas soportados | Coreano (ko) principalmente; otros idiomas sin probar |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (onnx/model.onnx), config.json y ficheros de tokenizer |

## Arquitectura y entrenamiento

Parte de multilingual-e5-base (licencia MIT) y se ajusta (fine-tuning) como clasificador de pares de texto con dos clases: continuar hablando o detenerse. La entrada se construye como par (texto del agente, texto del llamante) y la salida es una distribucion de probabilidad sobre dos clases. En la version ONNX el modelo ocupa 535 MB, aproximadamente la mitad que los pesos en safetensors.

El entrenamiento uso alrededor de 6.000 ejemplos cortos, la mayoria procedentes de llamadas telefonicas reales en coreano. Dos modelos grandes de lenguaje etiquetaron los ejemplos y solo se usaron aquellos en los que ambos coincidian. Los datos de entrenamiento no se publican porque las llamadas son privadas. La model card no indica si hubo RLHF, DPO u otras tecnicas posteriores al ajuste supervisado, ni detalles del numero de tokens consumidos.

## Capacidades

- Clasificacion binaria de pares de texto (agente y llamante) con puntuacion de 0 a 1; umbral de 0,5 para detener al agente.
- Deteccion de interrupciones por pregunta (20 de 20 aciertos en el conjunto de prueba), correccion (15 de 15), rechazo (15 de 15), peticion (15 de 15) y "espera" (15 de 15).
- Distincion de sonidos de acompanamiento: escucha activa tipo "네, 아 그렇구나" (34 de 36) y muletillas (12 de 12).
- Deteccion de eco (repeticion exacta de las palabras del agente): 20 de 20.
- Funciona solo con texto: depende de la transcripcion que le entregue el sistema de reconocimiento de voz; no procesa audio.
- No soporta tool calling, agentes ni razonamiento multietapa; su tarea es puramente clasificatoria.
- Ejecucion en CPU con ONNX Runtime: unos 11 ms por comprobacion en un Apple M5 Pro con dos hilos.

## Casos de uso

- Agentes de voz para reserva de citas por telefono: en cada transcripcion parcial del llamante, el sistema consulta al modelo con los ultimos 80 caracteres de la locucion del agente y detiene o continua la respuesta, evitando cortes por respuestas de escucha como "네".
- Sistemas de triaje telefonico en clinicas o restaurantes: distingue preguntas intercaladas ("주차는 돼요?") de simples confirmaciones y permite responder antes de terminar la locucion.
- Barge-in en asistentes conversacionales de atencion al cliente: integra una comprobacion de ~11 ms en CPU por turno parcial, viable en servidores sin GPU.
- Filtrado de ruido en dialogo con STT: cuando el reconocimiento transcribe muletillas ("음...", "그...") o el eco exacto del propio agente, el modelo recomienda no detener la respuesta en el 100 % de los casos de eco del conjunto de prueba.
- Gestion de interrupciones de tipo "잠깐만요" o "저기요": identifica interrupciones de una o dos palabras que las reglas de "dos palabras o mas" perderian (ese baseliner detecta 92 de 100 y detiene erroneamente en 46 de 92 sonidos).
- Prototipado y evaluacion con Gradio: el repositorio incluye app.py para probar frases propias en un navegador local, y una demo en Spaces con siete escenas telefonicas de audio que alterna entre este modelo y reglas sencillas.
- Comparacion de estrategias de turn-taking en investigacion: el conjunto test/examples.jsonl (192 ejemplos de diez tipos de linea telefonica) y evaluate.py permiten reproducir la comparativa frente a cuatro heuristicas.

## Benchmarks y rendimiento

Resultados del conjunto de prueba de 192 ejemplos sinteticos (100 interrupciones y 92 sonidos no interruptivos):

| Metodo | Interrupciones detenidas (de 100) | Continua pese a otros sonidos (de 92) |
|---|---|---|
| Detener ante cualquier palabra | 100 | 0 |
| Detener con 2 palabras o mas | 92 | 46 |
| Detener con 3 palabras o mas | 59 | 70 |
| Ignorar una lista de palabras de escucha | 98 | 27 |
| Este modelo | 96 | 71 |

Desglose de aciertos del modelo:

| Interrupciones | Aciertos | Otros sonidos | Aciertos |
|---|---|---|---|
| Pregunta | 20 de 20 | Escucha activa (네, 아 그렇구나) | 34 de 36 |
| Correccion | 15 de 15 | Muletilla (음..., 그...) | 12 de 12 |
| Rechazo | 15 de 15 | Eco exacto de las palabras del agente | 20 de 20 |
| Peticion | 15 de 15 | Sonidos escritos como palabras (콜록콜록, 띵동) | 5 de 14 |
| "Wait" (잠깐만요, 저기요) | 15 de 15 | Hablar con otra persona en la sala | 0 de 10 |
| Respuesta a una pregunta | 16 de 20 | | |

Advertencia del autor: el conjunto se genero con un asistente de IA y dos modelos lo etiquetaron sin ver las respuestas previstas; ocho de los 200 originales se descartaron por discrepancia o coreano deficiente. Ningun hablante nativo lo etiqueto a mano, por lo que los numeros deben leerse como comparacion entre metodos y no como precision en llamadas reales.

## Requisitos de hardware

- Inferencia en CPU: el autor reporta aproximadamente 11 ms por comprobacion en un Apple M5 Pro con dos hilos, usando ONNX Runtime.
- VRAM estimada para GPU: no disponible de forma explicita; con 278 millones de parametros, los pesos en float16 rondarian unos 550 MB y en float32 unos 1,1 GB, mas memoria de activaciones para secuencias cortas (max_length=96 en el ejemplo).
- GPU recomendadas: no disponibles; al ser un modelo pequeno, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia poder ejecutarlo en memoria, aunque no hay cifras publicadas.
- Cabe en GPU consumer: si, por el tamano de parametros, aunque no hay mediciones oficiales de VRAM pico.
- Opciones de despliegue: ONNX Runtime (check.py incluido), Transformers con AutoModelForSequenceClassification, y text-embeddings-inference segun los tags del Hub; tambien Gradio para pruebas locales (app.py).
- Latencia y throughput: 11 ms por comprobacion en CPU (M5 Pro, dos hilos) con ONNX; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Korean interruption check (este modelo) | 278.045.186 | No disponible (truncado a 96 tokens en el ejemplo) | 96 de 100 interrupciones detenidas; 71 de 92 sonidos no interruptivos | MIT | Hugging Face, ONNX incluido |
| Regla de detener con 2 palabras o mas | No aplica | No aplica | 92 de 100; 46 de 92 | No aplica | Heuristica simple |
| Regla de ignorar lista de palabras de escucha | No aplica | No aplica | 98 de 100; 27 de 92 | No aplica | Heuristica simple |
| intfloat/multilingual-e5-base | 278 millones (base) | No disponible | No entrenado para esta tarea | MIT | Hugging Face |

No se identifican en la informacion disponible otros modelos especializados de deteccion de interrupciones en coreano para comparar.

## Limitaciones y advertencias

- No distingue a quien habla el llamante: frases dirigidas a otra persona en la sala ("엄마, 물 좀 줘") detienen al agente en todos los casos (0 de 10 en el conjunto de prueba).
- Los sonidos que el reconocimiento escribe como palabras (tos, timbre) suelen detener al agente: 5 de 14 aciertos.
- Puede perder respuestas breves a preguntas que el agente ya paso por alto ("네." tras "바꾸고 싶으신 건가요? 바꾸시면 다음 달부터").
- Los ejemplos de eco del conjunto repiten exactamente las palabras del agente; el eco reconocido de forma erronea es mas dificil de filtrar.
- Solo lee texto: no percibe tono ni audio y depende de la calidad del STT; no es un detector de fin de turno (no indica si el llamante ha terminado de hablar).
- Entrenado solo en coreano, mayoritariamente llamadas de citas; otros idiomas sin probar.
- El conjunto de evaluacion es pequeno (192 ejemplos), sintetico y etiquetado por modelos, sin revision de hablantes nativos; las cifras no equivalen a precision en produccion.
- Licencia MIT, la misma que el modelo base, sin restricciones conocidas para uso comercial; aun asi, conviene revisar las condiciones del modelo base.
- Dependencias de ejecucion: ONNX Runtime, tokenizers<1, huggingface_hub y numpy para la ruta ONNX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/imurodl/korean-interruption-check
- Demo interactiva en Spaces: https://huggingface.co/spaces/imurodl/korean-interruption-check
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
