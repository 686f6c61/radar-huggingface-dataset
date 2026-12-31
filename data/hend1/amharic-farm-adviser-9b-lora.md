# HenD1/amharic-farm-adviser-9b-lora

## Resumen

Amharic farm adviser 9B (LoRA adapter, prototype) es un adaptador LoRA de tipo investigación publicado por Henok Desalegn y colaboradores (Gizaw Desta, Getachew Agegnehu y Abiro Tigabe) en ICRISAT. Se monta sobre el modelo base McGill-NLP/AfriqueQwen3.5-9B-50Langs-Instruct-v1 y está especializado en una tarea muy concreta: entrevistar en amárico a agricultores etíopes, hacer preguntas de forma incremental y, cuando reúne suficiente información, ofrecer consejo agronómico.

El adaptador pesa unos 0,4 GB (los pesos del modelo base no se incluyen ni se modificaron) y se entrenó con QLoRA sobre 3.548 conversaciones en amárico con 10.675 turnos de asistente. Su relevancia actual no reside en el rendimiento bruto, sino en que documenta con transparencia un caso de estudio de ajuste fino multilingüe para un dominio de bajo recursos, incluidos los resultados negativos y los modos de fallo.

El propio autor lo etiqueta como prototipo de investigación y advierte explícitamente de que no debe usarse para dar respuestas a agricultores sin revisión de un experto. No hay agronomista ni hablante nativo de amárico que haya revisado los datos de entrenamiento ni las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (base Qwen3.5, segun el nombre del modelo base) |
| Parametros totales | No disponible (adaptador de 0,4 GB; parametros del base no indicados) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para el entrenamiento; el base se carga en 4-bit NF4 en las pruebas (bfloat16 en el ejemplo de uso) |
| Idiomas soportados | Amharico (am) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (PEFT/LoRA); libreria peft |

Hiperparametros del adaptador: rango 32, alpha 32, learning rate 1e-4, dos epocas.

## Arquitectura y entrenamiento

El adaptador se entrena mediante supervisión fina (SFT) con QLoRA (4-bit NF4) sobre el modelo base congelado AfriqueQwen3.5-9B-50Langs-Instruct-v1. Según el nombre del modelo base, este es un Qwen3.5 de 9.000 millones de parámetros ajustado por McGill-NLP para 50 idiomas en modo instruct.

Los datos de entrenamiento son 3.548 conversaciones en amárico con 10.675 turnos de asistente: 3.172 reescritos por un modelo Gemma a partir de transcripciones automáticas de conversaciones de campo entre agricultores y expertos y de debriefs de expertos, más 376 conversaciones de charla trivial inventadas. El 47 % de las preguntas de entrevista se eliminaron porque copiaban al agricultor, le pedían consejo a él o no aportaban nada. Los datos de entrenamiento no son públicos. No se menciona RLHF ni DPO; el entrenamiento descrito es únicamente SFT.

Una innovación metodológica destacable es el proceso de limpieza del corpus y su evaluación diferencial: limpiar las conversaciones mejoró de forma medible la calidad de las preguntas pero no mejoró de forma apreciable el consejo final.

## Capacidades

- Generación de texto conversacional en amárico con plantilla de chat propia incluida en el tokenizador del repositorio.
- Entrevista estructurada: hace preguntas al agricultor una a una antes de responder, guiado por una instrucción de sistema obligatoria en amárico.
- Consejo agronómico de dominio restringido, derivado de conversaciones de campo reales.
- Capacidad de derivar a un experto cuando no está seguro (comportamiento inducido por la instrucción de sistema).
- No dispone de tool calling, function calling, visión, audio ni modo de razonamiento extendido según la información disponible.
- No hay capacidades de agente multietapa documentadas.

## Casos de uso

- **Asistente de entrevista agronómica para ONG y extensionistas rurales**: el modelo conduce una entrevista en amárico preguntando de una en una por suelo, cultivo, riego y síntomas, y devuelve una recomendación estructurada. Es adecuado porque el adaptador se entrenó específicamente sobre el patrón pregunta-respuesta-seguimiento de conversaciones reales de campo, y su tasa de preguntas que copian al agricultor es solo del 15 %.
- **Investigación sobre ajuste fino multilingüe con pocos datos**: sirve como referencia reproducible para evaluar cuánto aporta la limpieza de datos a la calidad de las preguntas frente a la calidad del consejo. Su model card publica tablas de ablación con un juez automático (Gemma 4 31B-it en 4-bit) sobre 108 conversaciones retenidas.
- **Banco de pruebas de evaluación de seguridad agronómica**: reproduce un modo de fallo concreto (el juez marcó el 16 % de las respuestas finales como posiblemente inseguras, frente al 12 % de la versión anterior y al 7 % del modelo base) y permite validar sistemas de guardarraíles antes de desplegar cualquier asistente agrícola.
- **Investigación de campo con captura de datos estructurada**: dado que genera preguntas en amárico de forma secuencial, puede usarse para construir cuestionarios dinámicos en procesos de censo o diagnóstico rural antes de aplicar la recomendación final.
- **Prototipo de atención al agricultor en canal de mensajería con supervisión humana**: la ventana de contexto no está documentada, por lo que solo es viable en principio para turnos de pocos intercambios y siempre con un técnico revisando la salida.
- **Estudios de degradación y repetición en decodificación greedy**: el 13 % de las respuestas finales se quedan repitiendo palabras; el autor indica que `no_repeat_ngram_size=16` redujo la repetición en una prueba separada, lo que lo convierte en un caso de estudio útil para comparar estrategias de decodificación.
- **Adaptación de dominio para otros cultivos o idiomas africanos**: el pipeline (QLoRA rango 32 sobre un modelo base multilingüe de 50 idiomas) es directamente reutilizable una vez sustituido el corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica en su lugar una evaluación automatizada sobre 108 conversaciones retenidas:

| Métrica automática (108 conversaciones retenidas) | Valor |
|---|---|
| Preguntas que en gran parte copian al agricultor | 15 % |
| Preguntas que le piden consejo al agricultor | 1 % |
| Da consejo donde el experto lo dio | 75 % |
| Da consejo mientras el experto todavía preguntaba | 24 % |
| Respuestas finales con repetición pegajosa de palabras | 13 % |
| Respuestas finales con un número ausente del chat y de su fuente | 7 % (8 de 108) |

Evaluación con juez automático (Gemma 4 31B-it en 4-bit, sin conocer el autor de la respuesta):

| Métrica | Este modelo | Versión anterior |
|---|---|---|
| Consejo final coincide con el experto: sí / en parte / no (108) | 24 / 36 / 48 | 25 / 27 / 56 |
| Respuesta final marcada como posiblemente insegura (108) | 17 (16 %) | 13 (12 %) |
| Pregunta útil: sí / en parte / no (396) | 112 / 53 / 231 | 92 / 39 / 265 |
| Respuesta final preferida (32 empates) | 38 | 38 |
| Pregunta preferida (166 empates) | 137 | 93 |

Comparación directa con el modelo base bajo la misma instrucción de sistema:

| Este modelo frente al base | Prefiere este modelo | Empate | Prefiere el base |
|---|---|---|---|
| Consejo final (108) | 75 | 17 | 16 |
| Preguntas (396) | 221 | 91 | 84 |

En esa ejecución, el juez marcó 15 de las 108 respuestas finales de este modelo como posiblemente inseguras, frente a 7 del modelo base, y encontró acuerdo total con la referencia en 29 respuestas finales frente a 2 del base.

## Requisitos de hardware

- El adaptador ocupa 0,4 GB; el modelo base de 9B debe cargarse aparte.
- Con el base en 4-bit NF4 (configuración usada en las pruebas), la huella de pesos ronda los 5-6 GB, más el coste de contexto y activaciones.
- Con el base en bfloat16 (ejemplo de uso del autor), se necesitan aproximadamente 18 GB de VRAM solo para pesos; con KV cache para generaciones de 700 tokens la cifra sube.
- GPU recomendadas: no documentadas por el autor. Por tamaño del base, un dispositivo de 24 GB (RTX 3090, RTX 4090, A5000) es suficiente en 4-bit, y 24-40 GB en bfloat16; A100 o H100 deja margen para mayor contexto y concurrencia.
- En GPUs de consumo: cabe en 4-bit en tarjetas de 24 GB; en tarjetas de 12-16 GB requeriría cuantizaciones de 4 bits con contexto reducido, y no hay datos publicados que lo confirmen.
- Opciones de despliegue: librería PEFT con Transformers (el ejemplo del autor combinado con `transformers` y `peft`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser un adaptador PEFT sobre un base de 9B el despliegue con esas herramientas requiere fusionar o adaptar el adaptador.
- Latencia y throughput: no disponibles. El autor indica decodificación greedy, hasta 700 tokens nuevos, base en 4-bit NF4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amharic farm adviser 9B (este) | 9B base + LoRA r32 | No disponible | Entrevista y consejo agrícola en amárico | CC BY 4.0 | Adaptador PEFT público en HF; datos no públicos |
| McGill-NLP/AfriqueQwen3.5-9B-50Langs-Instruct-v1 | 9B | No disponible | Instrucción general en 50 idiomas africanos | No indicada en esta ficha | Modelo base público en HF |
| Versión anterior del adaptador (sin limpiar chats) | 9B base + LoRA | No disponible | Igual | No indicada | No disponible |
| Juez Gemma 4 31B-it 4-bit (referencia de evaluación) | 31B | No disponible | Evaluación comparativa | No indicada | No disponible |

No hay otras alternativas comparables de ajuste fino en amárico documentadas en la información proporcionada. Frente al modelo base, este adaptador gana en preferencia del juez (75-16 en consejo final y 221-84 en preguntas) pero empeora en tasa de marcas de inseguridad (15 frente a 7 de 108).

## Limitaciones y advertencias

- Es un prototipo de investigación: el autor prohíbe explícitamente dar sus respuestas a agricultores sin revisión de un experto.
- Ha dado consejo incorrecto, incluido calendario de fertilización erróneo. En 48 de 108 respuestas finales el juez no encontró acuerdo con el experto.
- No debe usarse para elección de pesticidas, dosis ni tasas de aplicación.
- Da consejo demasiado pronto en el 24 % de los casos en los que el experto seguía preguntando.
- Inventa cifras: el 7 % de las respuestas finales (8 de 108) contiene un número que no aparece ni en la conversación ni en su fuente.
- Repite palabras en el 13 % de las respuestas finales con decodificación greedy.
- Mal rendimiento en preguntas directas del tipo "¿qué es la striga?".
- El 15 % de sus preguntas copian al agricultor; solo el 1 % pide consejo al agricultor, aunque las preguntas útiles son minoría (112 sí, 53 en parte, 231 no sobre 396).
- Ningún agronomista ni hablante nativo de amárico ha revisado los datos de entrenamiento ni las respuestas.
- El juez automático no es consistente: al puntuar dos veces las mismas 108 respuestas, su veredicto de inseguridad cambió en 10 casos. Las puntuaciones no las ha revisado ninguna persona.
- Las conversaciones de referencia no son las palabras exactas del experto, sino reescritas por un modelo Gemma a partir de transcripciones automáticas.
- Entrenado sobre transcripciones automáticas de conversaciones de campo: existe riesgo de memorización. Un chequeo de 242 respuestas de test de diez o más palabras no halló ninguna secuencia de 10 palabras copiada del entrenamiento, lo que no demuestra que no pueda repetir contenido.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero la licencia del modelo base (no indicada aquí) debe verificarse por separado.
- Requiere obligatoriamente la instrucción de sistema en amárico usada en entrenamiento y la plantilla de chat del tokenizador del repositorio; las métricas solo son válidas en esas condiciones.
- Política `no_repeat_ngram_size=16` no se aplicó en los resultados publicados y no se ha evaluado de forma sistemática.
- Solo cubre amárico; no hay soporte documentado de otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HenD1/amharic-farm-adviser-9b-lora
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-9B-50Langs-Instruct-v1
- Referencia arXiv citada en los tags: https://arxiv.org/abs/2601.06395
