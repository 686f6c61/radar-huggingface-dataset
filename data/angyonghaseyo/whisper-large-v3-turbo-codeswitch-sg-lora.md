# angyonghaseyo/whisper-large-v3-turbo-codeswitch-sg-lora

## Resumen

`whisper-large-v3-turbo-codeswitch-sg-lora` es un adaptador LoRA de 3,6 millones de parametros (0,45 % del modelo base) publicado por el usuario angyonghaseyo sobre `openai/whisper-large-v3-turbo` (809M), orientado a reconocimiento automatico del habla con cambio de codigo (code-switching) entre ingles y mandarin en el contexto de Singapur.

El problema que aborda es concreto: Whisper transcribe bien ingles y bien mandarin por separado, pero tiende a comprometerse con un unico idioma por pasada de decodificacion y traduce el resto del enunciado a ese idioma en lugar de transcribir la mezcla. El adaptador se entrena para que el modelo conserve ambos idiomas dentro de la misma frase, con enfasis en habla conversacional singapurense que mezcla ingles, mandarin y particulas Singlish.

Es relevante porque demuestra que un ajuste LoRA muy pequeno (52 modulos objetivo, r=16) puede revertir un comportamiento estructural del decodificador sin reentrenar el modelo completo, y porque publica una evaluacion detallada que separa "no descartar un idioma" (94 %) de "transcribir correctamente ambas mitades" (71 %), una distincion poco habitual en este tipo de adaptadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (transformer encoder-decoder) con adaptador LoRA PEFT |
| Parametros totales | Base: 809M; adaptador entrenable: 3.604.480 (0,45 % del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio propia de Whisper large-v3-turbo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Pipeline | automatic-speech-recognition |
| Modelo base | openai/whisper-large-v3-turbo |
| LoRA | r=16, alpha=32, dropout 0.05, 52 modulos objetivo |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Whisper large-v3-turbo mediante LoRA con rango 16, alpha 32 y dropout 0,05 sobre 52 modulos objetivo. Los modulos adaptados son las cuatro ultimas capas del encoder (28-31, atencion propia y ambas proyecciones FFN), las cuatro capas del decoder (atencion propia y FFN) y la atencion cruzada del decoder. Las capas 0-27 del encoder permanecen congeladas y se ejecutan bajo `no_grad`; las capas 28-31 se mantienen en el grafo de gradientes. El autor justifica este reparto por memoria: entrenar el modelo completo llevaba a una maquina de 16 GB a 7,6 GB de swap, mientras que el reparto cabe en 3,1 GB. Verifico que el forward dividido coincide exactamente con el forward de la libreria (diferencia absoluta maxima 0.000e+00).

El entrenamiento usa MNSC Part 4 Train (IMDA National Speech Corpus): 7.230 clips, 52,0 horas, con un conjunto de desarrollo de 203 clips y 1,5 horas fijado en todos los experimentos. El schedule es batch 2 x acumulacion de gradiente 8, OneCycle hasta 1e-3 y 700 pasos, ejecutado en un MacBook de 16 GB (MPS) en 5,4 horas. La ejecucion mejoro en los 14 controles de dev sin ningun paso no mejorante, terminando en perdida de dev 0,8287 en el paso 700 (ultimo), por lo que el adaptador es el checkpoint final y no uno detenido por early stopping. El autor advierte que las 52,0 horas incluyen 986 clips en tamil (13,6 %, 6,93 horas), porque el script de extraccion filtra por duracion y longitud de transcripcion pero no por sistema de escritura.

## Capacidades

- Transcripcion de audio a texto en ingles, mandarin y mezcla de ambos dentro de la misma frase.
- Conservacion de la mezcla de codigo en lugar de traducir el enunciado completo a un solo idioma.
- Decodificacion con prompt de idioma forzado a `zh`, que es la condicion de entrenamiento que libera al modelo para emitir ambos sistemas de escritura.
- Salida con caracteres chinos simplificados en la evaluacion publicada.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documentan capacidades de vision ni de audio mas alla de ASR.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de conversaciones singapurenses bilingues: el adaptador evita que Whisper traduzca al ingles las partes en mandarin, gracias a que el decodificador emite ambos sistemas de escritura bajo el prompt `zh`.
- Subtitulado de contenido conversacional para medios de Singapur: con una tasa de mezcla conservada del 94 % y un 71 % de clips con ambas mitades correctas, es adecuado para subtitulado con revision humana posterior.
- Procesado de grabaciones de centro de llamadas con clientes que alternan ingles y mandarin: reduce la perdida de informacion frente a Whisper base, que en el 50,4 % de palabras inglesas y el 97,9 % de caracteres chinos salen incorrectos.
- Construccion de corpus anotados: util para generar transcripciones preliminares de audio code-switched que luego se corrigen a mano, dado el bajo coste del adaptador (3,6M de parametros entrenables).
- Investigacion sobre ASR multilingue: sirve como linea base reproducible para estudiar la colapse de idioma en decodificadores tipo Whisper, con una evaluacion separada de "presenta ambos idiomas" y "acierta ambos idiomas".
- Prototipado en hardware limitado: el adaptador se entreno en un portatil de 16 GB y puede combinarse con el modelo base en cuantizacion fp16 para pruebas locales.
- Sistemas de analitica de voz en Singapur: extraccion de terminos en mandarin que de otro modo se traducirian o se perderian en la transcripcion.

## Benchmarks y rendimiento

Evaluacion sobre el split de test oficial de MERaLiON MNSC Part 4 (IMDA National Speech Corpus), 499 clips, mediana de 26,8 s, conversacion multihablante. Se excluyen los clips en tamil por estar fuera de alcance. Las cifras son porcentaje de error contado contra la longitud de referencia (menor es mejor). Chino puntuado por caracter, ingles por palabra, ambos convertidos a simplificado. Decodificacion con beam 5.

| Metrica | Whisper large-v3-turbo | + este adaptador |
|---|---|---|
| Palabras inglesas incorrectas | 50,4 % | 23,8 % |
| Caracteres chinos incorrectos | 97,9 % | 30,5 % |

Bootstrap pareado por clip con 4000 remuestreos: ingles -26,56 puntos [-29,28, -23,94]; chino -67,45 puntos [-75,41, -60,01].

Tasa de colapso de idioma sobre los 263 clips de test donde el hablante usa realmente ambos idiomas (3+ caracteres chinos y 3+ palabras inglesas en la referencia):

| Configuracion | Colapsado a ingles | Colapsado a chino | Conserva ambos |
|---|---|---|---|
| Whisper auto | 74 % | 19 % | 7 % |
| Whisper forzado `<\|zh\|>` | 1 % | 81 % | 18 % |
| + este adaptador | 6 % | 0 % | 94 % |

El 94 % excluye particulas y muletillas Singlish (lah, mah, leh, liao, aiya, mm) y exige tres palabras inglesas de contenido. Contando cualquier token ingles el resultado es el mismo 94 %. La tabla de colapso cuenta como palabra inglesa las de dos o mas letras; un segundo script del repositorio fuente cuenta palabras de cualquier longitud y situa la fila de `<|zh|>` forzado en 17 % en lugar de 18 %, mientras el 94 % del adaptador es identico en ambos.

Evaluacion mas estricta, preguntando si cada mitad es correcta y no solo si esta presente (menos de la mitad de sus tokens incorrectos):

| Configuracion | Mitad inglesa correcta | Mitad china correcta | Ambas mitades correctas |
|---|---|---|---|
| Whisper auto | 45 % | 6 % | 3 % |
| + este adaptador | 86 % | 77 % | 71 % |

El autor recomienda citar 71 % y no 94 % para "transcribio correctamente el code-switching": el 94 % indica que el modelo dejo de descartar un idioma; el 71 % indica que ademas acerto en ambos. La diferencia corresponde a clips donde mezcla pero oye mal, algo que predice un encoder inferior congelado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. El modelo base es de 809M de parametros, por lo que en fp16 ronda los 1,6 GB de pesos mas overhead de activaciones y cache; el adaptador anade 3,6M de parametros.
- Entrenamiento: el adaptador se entreno en un MacBook de 16 GB con backend MPS, con un pico de 3,1 GB usando el encoder dividido (capas 0-27 congeladas). Entrenar el modelo completo provocaba 7,6 GB de swap en esa maquina.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible de forma explicita; el uso del modelo base con fp16 y el adaptador fusionado (`merge_and_unload`) es viable en GPUs consumer de gama media-alta por el tamano de 809M.
- Opciones de despliegue: el ejemplo de la model card usa `transformers` con `WhisperForConditionalGeneration` y `WhisperProcessor`, mas `peft` para cargar y fusionar el adaptador. No se documentan vLLM, llama.cpp, Ollama ni TGI. Se menciona la fusion con `merge_and_unload()` para inferencia.
- Latencia y throughput: no disponible. La decodificacion de referencia usa `num_beams=5`, `max_new_tokens=400`, `repetition_penalty=1.1` y `no_repeat_ngram_size=6`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en code-switching | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-codeswitch-sg-lora (este) | 809M base + 3,6M LoRA | no disponible | 23,8 % error palabras inglesas; 30,5 % caracteres chinos; 94 % conserva ambos idiomas; 71 % ambas mitades correctas | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| openai/whisper-large-v3-turbo | 809M | no disponible | 50,4 % error palabras inglesas; 97,9 % caracteres chinos; 7 % conserva ambos idiomas | apache-2.0 | Hugging Face |
| whisper-large-v3-turbo con prompt `<\|zh\|>` forzado | 809M | no disponible | 18 % conserva ambos idiomas; 81 % colapsa a chino | apache-2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos, pero el entrenamiento se limita a habla conversacional de Singapur (MNSC Part 4), por lo que el dominio y el acento estan acotados a esa poblacion.
- Riesgo de alucinacion y errores: en el 71 % de clips con mezcla real ambas mitades estan correctas; el 29 % restante corresponde a clips donde el modelo mezcla pero oye mal. El encoder inferior congelado (capas 0-27) limita la correccion de errores acusticos.
- Colapso residual: el adaptador aun colapsa a ingles en el 6 % de los clips con mezcla real.
- Datos fuera de alcance: el modelo no cubre tamil, presente en los datos de entrenamiento (986 clips, 13,6 %, 6,93 h) pero excluido de la evaluacion; el adaptador puede contaminarse con esa lengua no anunciada.
- Idioma: la model card declara solo en y zh. Para transcribir code-switching hay que forzar `language="zh"`; no se garantiza el comportamiento con auto-deteccion.
- Licencia: apache-2.0, permisiva para uso comercial, siempre que se respete la atribucion correspondiente.
- Produccion: el repositorio tiene 0 descargas y 0 likes, y el tamano del repo aparece como 0.0 GB en el momento de la ficha; conviene verificar la integridad y la disponibilidad de los pesos antes de desplegar en produccion.
- Dependencia del modelo base: el adaptador solo tiene sentido junto a `openai/whisper-large-v3-turbo`; no es un modelo autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/angyonghaseyo/whisper-large-v3-turbo-codeswitch-sg-lora
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset citado (no enlazado en la informacion proporcionada): MERaLiON MNSC Part 4, IMDA National Speech Corpus
- Otros enlaces (paper, blog, repositorio, demo): no disponible
