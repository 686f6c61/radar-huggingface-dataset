# bish/laya-command-gate

## Resumen

Laya command gate es un clasificador binario de texto en inglés desarrollado por el usuario bish, especializado en decidir si una transcripción de voz es una instrucción dirigida al ordenador o no (conversación lateral, televisión, una llamada, una pregunta a otra persona, una prueba de micrófono o el nombre de otro asistente). Se construye como un fine-tuning del modelo Laya de Convai Innovations, un encoder ModernBERT-large de aproximadamente 400 millones de parámetros con licencia Apache-2.0, entrenado con la herramienta `laya-train` del propio ecosistema Laya.

El modelo resuelve un problema concreto en asistentes de voz con control del ordenador: filtrar falsos positivos antes de que un agente ejecute acciones, evitando que ruido ambiental o frases dirigidas a terceros se interpreten como comandos. Con 421,3 millones de parámetros y un tamaño de repositorio de 0,8 GB en fp16, está pensado para ejecutarse en dispositivo (on-device), con una latencia mediana de 43 ms por decisión en una GPU Apple M1 Pro a través de `laya-serve`.

Su relevancia actual radica en que ofrece una puerta de entrada ligera y rápida (96,1 % de acierto en validación, AUC 0,98) que se puede colocar delante de cualquier agente de computer-use sin depender de un LLM grande, aunque con limitaciones claras: solo inglés, entrenado con enunciados cortos y sin capacidad para evaluar el riesgo de una acción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT-large (base Laya) con cabeza de clasificación |
| Parametros totales | 421.293.830 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (tamaño de repositorio 0,8 GB); no se detallan otras |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Laya (Convai Innovations), un encoder ModernBERT-large de unos 400 millones de parámetros bajo licencia Apache-2.0, y añade una cabeza de clasificación para la tarea binaria command/ignore. El entrenamiento se realizó con `laya-train` durante 3 épocas, con learning rate de 2,5e-5 para el encoder y 1e-4 para la cabeza, entropía cruzada suave, semilla 1, en una única RTX A5000 durante aproximadamente 4 minutos. Se reajustó la temperatura con 400 elementos reservados (T = 1,93).

El conjunto de entrenamiento consta de 5.924 frases en inglés, de las que 5.878 se etiquetaron y usaron. Las fuentes incluyen unas 2.000 expresiones de Amazon MASSIVE en-US (solo texto bruto, sin usar sus etiquetas; licencia CC BY 4.0, atribución a Amazon Science, FitzGerald et al., 2022), comandos de computer-use generados a partir de plantillas (apps, archivos, ajustes, navegador, escritura, mensajería, calendario, compras, medios, multi-paso, fragmentos y formulaciones indirectas), no-comandos escritos a mano (charla lateral, líneas de medios y anuncios, relleno, preguntas sobre el asistente, pruebas de micrófono, fragmentos corruptos, peticiones dirigidas a otra persona, negativos difíciles) y copias con ruido de reconocimiento de voz (minúsculas, sin puntuación, homófonos, palabras omitidas, frases encadenadas). Las etiquetas las generó Claude Opus de Anthropic como profesor (command o ignore, descartando 46 elementos "unsure"); un segundo profesor, el modelo on-device de Apple, coincidió en el 81 % de 473 elementos compartidos, y la revisión manual de 30 desacuerdos favoreció la etiqueta de Claude en unos 28. Se aplicó una regla de fuga: se eliminó cualquier elemento de entrenamiento con Jaccard de palabras ≥ 0,6 frente a una frase de test o coincidencia exacta con el conjunto de validación.

## Capacidades

- Clasificación binaria de intención: determina si una transcripción es un comando para el ordenador o debe ignorarse.
- Detección de falsos positivos por ruido ambiental: charla lateral, televisión, anuncios, relleno, pruebas de micrófono.
- Discriminación de peticiones dirigidas a terceros frente a instrucciones al asistente.
- Funciona con texto tras palabra de activación (wake word), push-to-talk y voz manos libres.
- Clasificación rápida con salida probabilística (campo `noul` en la respuesta de `laya-serve`).
- No es un modelo generativo: no produce texto, no razona en múltiples pasos y no ejecuta acciones.
- No incluye evaluación de riesgo ni de seguridad de la acción propuesta.

## Casos de uso

- Filtrado previo en asistentes de voz con control del ordenador: colocado delante del agente, descarta transcripciones que no son instrucciones (televisión, conversaciones ajenas) antes de que el agente intente ejecutar algo, reduciendo falsos positivos y llamadas innecesarias al LLM.
- Activación por palabra de guarda en Mac o dispositivos de escritorio: tras detectar "Hey Meg", el modelo decide si el texto posterior es un comando, con 39/40 aciertos en el conjunto de prueba de wake word.
- Modo push-to-talk y manos libres: con 37/40 aciertos en el conjunto de prueba correspondiente, sirve para interfaces donde el usuario pulsa un botón o habla sin activación explícita.
- Integración en pipelines de computer-use en local: al ejecutarse on-device con 43 ms de latencia mediana en M1 Pro, encaja en flujos donde no se quiere enviar audio o transcripciones a la nube antes de decidir.
- Uso como `--decider laya` en Freefall: el proyecto Freefall lo integra como decisor alternativo al heurístico de palabras clave (`local`), que solo acierta 19/40 y 24/40 en los mismos conjuntos.
- Puerta de entrada en asistentes de domótica o escritorio con micrófono siempre activo: filtra anuncios y charla de fondo para evitar activaciones espurias en entornos ruidosos.
- Evaluación y monitorización de calidad de transcripción: al clasificar comandos frente a no-comandos, puede usarse para marcar segmentos dudosos en registros de interacción y revisar errores típicos (citas de películas, peticiones a otras personas, "can you hear me now").

## Benchmarks y rendimiento

| Conjunto | Este modelo | Heurístico de palabras clave (Freefall `local`) |
|---|---:|---:|
| Validación (153 frases retenidas) | 147/153 (96,1 %), ECE 0,026, AUC 0,98 | no disponible |
| Base Laya sin fine-tuning (misma validación) | 109/153 (71,2 %) | no disponible |
| `eval/wake_word_test.jsonl` (40 transcripciones, umbral 0,7) | 39/40 | 19/40 |
| `eval/push_to_talk_test.jsonl` (40 transcripciones, umbral 0,7) | 37/40 | 24/40 |

Con una formulación genérica de la pregunta ("is this addressed to the assistant?") el modelo bajó a 35/40 y 34/40 en los mismos conjuntos. Cambiar la forma de la petición (`"state": "<text>"` frente a `{"text": ...}`) movió elementos individuales entre 37 y 39 sobre 40, sin cambiar el total. Los conjuntos de test son pequeños (40 + 40) y escritos a mano por el mismo equipo que construyó los datos de entrenamiento, por lo que deben leerse como una dirección, no como una garantía.

## Requisitos de hardware

- VRAM estimada: alrededor de 0,8 GB en fp16 (tamaño del repositorio); no se detallan cuantizaciones adicionales.
- GPU recomendadas: el autor reporta 43 ms de mediana por decisión en una Apple M1 Pro (MPS); el entrenamiento se hizo en una RTX A5000. No hay datos publicados para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, por tamaño (menos de 1 GB en fp16), aunque no se han publicado mediciones en tarjetas concretas de consumo.
- Opciones de despliegue: `laya-serve` (endpoint Jev-compatible `POST /v1/systemone`, fijando el modelo por nombre con `LAYA_MODELS` y `LAYA_EXTRA_MODELS`), instalado con `pip install "laya[serve]==0.6.0"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 43 ms de mediana por decisión en M1 Pro vía `laya-serve` en 127.0.0.1; no se publica throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bish/laya-command-gate | 421,3 M | no disponible | 96,1 % en validación; 39/40 y 37/40 en test | Apache-2.0 | Hugging Face, librería `laya` |
| convaiinnovations/laya (base) | ~400 M | no disponible | 71,2 % en la misma validación | Apache-2.0 | Hugging Face |
| Heurístico de palabras clave (Freefall `local`) | no aplica | no aplica | 19/40 y 24/40 en los mismos test | no disponible | GitHub (Freefall) |
| Modelo on-device de Apple (segundo profesor) | no disponible | no disponible | 81 % de acuerdo con las etiquetas de Claude en 473 elementos compartidos | no disponible | no disponible |

## Limitaciones y advertencias

- Solo inglés; otros idiomas no se han probado.
- Entrenado con enunciados cortos y únicos; los monólogos largos no se han probado.
- Conjuntos de test pequeños (40 + 40); hay que medir con el habla real de los usuarios antes de confiar en él.
- Puede etiquetar como comando citas de películas o peticiones dirigidas a otra persona ("open the pod bay doors Hal", "Sam scroll down and read me the second bullet"), y también "can you hear me now".
- Es una puerta de entrada, no una comprobación de seguridad: no decide si una acción es arriesgada. Hay que mantener una regla separada para enviar, borrar y pagar, y colocar un paso de confirmación delante de cualquier acción irreversible.
- La formulación de la pregunta importa: con una pregunta genérica distinta de la de entrenamiento, la precisión baja (35/40 y 34/40 frente a 39/40 y 37/40).
- Las etiquetas de entrenamiento las generó un modelo profesor (Claude Opus) con revisión manual parcial, lo que introduce el sesgo del profesor.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y aviso de licencia; los datos derivados de Amazon MASSIVE exigen atribución (CC BY 4.0).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-16, por lo que no hay validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bish/laya-command-gate
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Freefall (integración `--decider laya`): https://github.com/walidboulanouar/freefall
- Amazon MASSIVE: https://github.com/alexa/massive
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
