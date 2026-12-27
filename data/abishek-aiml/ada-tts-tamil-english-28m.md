# abishek-aiml/ada-tts-tamil-english-28m

## Resumen

ADA-TTS 28M es un modelo de sintesis de voz (text-to-speech) bilingue tamil-ingles desarrollado por el usuario abishek-aiml, disenado especificamente para inferencia en CPU sin necesidad de GPU ni de PyTorch. Se distribuye como dos redes VITS independientes de 28 millones de parametros cada una (un archivo ONNX de 114 MB por voz, una voz femenina por idioma) y genera audio a 22,05 kHz a partir de texto escrito en caracteres, sin conversor a fonemas intermedio.

El modelo resuelve un problema concreto: la sintesis de voz de calidad razonable en idiomas con pocos recursos como el tamil, en dispositivos de gama baja y en entornos donde no hay acelerador hardware disponible. Su relevancia actual radica en que la mayoria de los modelos TTS competitivos (Kokoro 82M, Supertonic, Piper) asumen GPU o un ecosistema Python pesado; ADA-TTS 28M declara hablar unas 6 veces mas rapido que el tiempo real sobre 4 hilos de CPU con un fichero de 114 MB.

El autor publica metricas de inteligibilidad comparativas mediante reconocedores automaticos externos (IndicConformer para tamil, wav2vec2 para ingles), lo que permite situar el modelo frente a Piper, Kuyil y Kokoro con intervalos de confianza del 95 %. El punto debil reconocido por el propio autor es el cambio de idioma dentro de una misma frase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (sintesis end-to-end entrenada sobre caracteres, una red monohablante por idioma) |
| Parametros totales | 28 millones por voz (dos voces, una tamil y una inglesa) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS basado en caracteres, no autoregresivo de contexto largo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tamil (ta) e ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (repo de 0,2 GB; 114 MB por voz) |
| Frecuencia de muestreo | 22,05 kHz |
| Entrada | texto en caracteres (no fonemas); los numeros, importes en rupias, horas y telefonos se leen como palabras |
| Libreria | onnx (`ada-speech[tts]`) |
| Seleccion de voz | automatica a partir del alfabeto del texto |

## Arquitectura y entrenamiento

Cada voz es una red VITS monohablante independiente que opera sobre caracteres, a 22,05 kHz. El punto de partida del modelo ingles deriva de la voz abierta de VITS para LJSpeech publicada por Coqui. No hay un codificador de fonemas: la red aprende directamente la correspondencia entre grafemas y audio, lo que simplifica el pipeline de despliegue a un unico fichero ONNX por voz.

Los datos de entrenamiento difieren por idioma. Para el tamil se utilizo la hablante femenina del corpus Rasa Tamil: una primera ronda con 9.246 clips verificados (15,4 horas) y una segunda ronda sobre los 6.299 de esos clips que no corresponden a conversacion informal; la lista de clips esta publicada en el dataset `abishek-aiml/ada-tts-tamil-english-train`. Para el ingles se usaron 26,7 horas de habla sintetizada por Kokoro-82M (voz `af_sarah`), es decir, la voz inglesa aprendio de una voz artificial y no de una persona; el texto de entrenamiento fueron las frases de LJSpeech mas 9.000 frases cotidianas procedentes de Taskmaster. La seleccion de checkpoints se hizo sobre frases de desarrollo separadas y las frases de test se puntuaron una sola vez al final. No hay informacion disponible sobre tecnicas de RLHF, DPO u optimizacion preferencial, ni sobre decodificacion especulativa.

## Capacidades

- Sintesis de voz en tamil y en ingles con seleccion automatica de voz segun el alfabeto del texto.
- Normalizacion de texto limitada: lectura de numeros, importes en rupias, horas y numeros de telefono como palabras.
- Inferencia en CPU sin GPU y sin PyTorch, mediante ONNX Runtime (unos 6 maravillas/veces mas rapido que el tiempo real sobre 4 hilos).
- Generacion de audio a 22,05 kHz en un unico fichero ONNX de 114 MB por voz.
- Palabras inglesas integradas en frases tamil pronunciadas por la voz tamil (funcional pero con perdida de inteligibilidad en palabras cortas).
- Estilo de habla unico y uniforme, sin control de emociones, velocidad ni prosodia.
- No soporta tool calling, agentes, modo de razonamiento ni vision: es exclusivamente un modelo de sintesis de voz.

## Casos de uso

- Narracion de contenido tamil en servidores sin GPU: el modelo sintetiza articulos o boletines en 4 hilos de CPU a unas 6 veces el tiempo real, lo que permite generar horas de audio en minutos con una maquina de bajo coste.
- Asistentes de voz embebidos en Raspberry Pi o mini-PC: el fichero ONNX de 114 MB cabe en memoria y se ejecuta sin PyTorch ni CUDA, reduciendo la huella de dependencias en dispositivos de campo.
- Lectura de notificaciones y recordatorios en aplicaciones moviles o de escritorio: la normalizacion de horas, numeros de telefono e importes permite leer al usuario directamente mensajes operativos sin preprocesado adicional.
- Locucion de la senalizacion o anuncios en comercios y transporte en Tamil Nadu o en zonas bilingues: voces fijas y consistentes con latencia baja en hardware barato.
- Accesibilidad para personas con discapacidad visual en entornos Linux sin aceleracion: el despliegue se reduce a `pip install ada-speech[tts]`, sin kernel CUDA ni versiones especificas de PyTorch.
- Generacion de datos de audio para prototipos de ASR en tamil e ingles: 26,7 horas de datos ingleses ya se generaron con este enfoque, lo que demuestra su uso como fuente sintetica para aumentar corpus.
- Locucion de contenidos educativos bilingues: frases en tamil con terminos tecnicos en ingles, aunque el autor advierte que el cambio de idioma dentro de la frase es el punto debil y requiere revision.

## Benchmarks y rendimiento

Las metricas publicadas miden inteligibilidad (errores de caracter para tamil, errores de palabra para ingles) mediante dos reconocedores automaticos: uno propio del autor y otro externo (IndicConformer para tamil, wav2vec2 para ingles). En cada celda se muestra primero la cifra del reconocedor propio y despues la del externo; menor es mejor. Las frases en las que una voz fue entrenada se excluyen para todas las voces.

Tamil (errores de caracter, %):

| Voz | Tamano | Rasa reservado | FLORES |
|---|---|---|---|
| ADA-TTS 28M | 114 MB | 5,8 / 2,9 | 9,4 / 8,2 |
| Kuyil 5M | 16 MB | 3,5 / 2,8 | 8,6 / 7,7 |
| Kuyil 20M | 87 MB | 3,3 / 2,4 | 8,4 / 7,7 |
| Piper Rasa, masculina | 63 MB | 6,1 / 3,2 | 10,0 / 8,4 |
| Piper Rasa, femenina | 63 MB | 7,6 / 3,4 | 9,7 / 8,3 |
| Grabaciones reales | - | 5,8 / 2,7 | no grabado |

Ingles (errores de palabra, %):

| Voz | Tamano | LJSpeech reservado | FLORES |
|---|---|---|---|
| ADA-TTS 28M | 114 MB | 4,8 / 3,2 | 8,6 / 13,5 |
| Kokoro 82M (su profesor) | 327 MB | 4,4 / 2,6 | 6,5 / 11,6 |
| Kitten TTS mini 0.8 | 78 MB | 4,5 / 2,9 | 6,5 / 11,1 |
| Supertonic 3 | 398 MB | 4,5 / 3,0 | 6,3 / 11,0 |
| Pocket TTS | 219 MB | 4,7 / 3,0 | 6,8 / 11,3 |
| Piper, lessac | 63 MB | 5,8 / 3,6 | 8,4 / 13,8 |

Conclusiones del autor: en tamil supera a Piper femenina en 2 de 4 comprobaciones, a Piper masculina en 1 de 4, sin diferencias claras con las grabaciones reales en ninguna de las 2 comprobaciones; Kuyil 5M es mas claro en 3 de 4 y Kuyil 20M en 4 de 4. En ingles supera a Piper en 2 de 4 comprobaciones; Kitten, Supertonic y Pocket TTS son mas claros en 2 de 4; Kokoro es mas claro en 4 de 4. El autor senala ademas que para ingles solo existe ADA-TTS 4.5M (21 MB), mas claro que este modelo en FLORES.

En mezcla tamil-ingles, el autor declara explicitamente que es un punto debil: en 57 de 100 frases cotidianas cortas todos los terminos ingleses comprobados se reconocieron correctamente, frente a 75 de 100 en Kuyil 5M; palabras cortas como "charge", "late" o "file" se degradan.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo TTS.

## Requisitos de hardware

- Inferencia en CPU: disenado para CPU, sin GPU y sin PyTorch; unos 6 veces mas rapido que el tiempo real sobre 4 hilos.
- VRAM estimada en GPU: no disponible; en su lugar, huella en memoria equivalente al fichero ONNX de 114 MB por voz mas los buffers de runtime de ONNX.
- GPU recomendadas: no aplica; el modelo no requiere acelerador. Cualquier CPU moderna de 4 hilos es suficiente.
- Compatibilidad con GPU de consumo: irrelevante, el modelo esta orientado a ejecucion en CPU.
- Opciones de despliegue: `ada-speech[tts]` (Python, con la API `ada.tts.Speaker`), ONNX Runtime y la CLI `ada-tts`; el fichero ONNX puede integrarse en runtimes ONNX de otros lenguajes.
- Latencia y throughput estimados: aproximadamente 6 veces el tiempo real en 4 hilos de CPU (segun el autor); no se publica RTF ni latencia por frase en milisegundos.
- Almacenamiento: repo de 0,2 GB; 114 MB por voz.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Licencia | Ejecucion | Inteligibilidad tamil (FLORES) | Inteligibilidad ingles (FLORES) |
|---|---|---|---|---|---|---|
| ADA-TTS 28M | 114 MB/voz | ta, en | CC BY 4.0 | CPU y ONNX | 9,4 / 8,2 | 8,6 / 13,5 |
| Piper Rasa | 63 MB | ta | no disponible | CPU | 9,7-10,0 / 8,3-8,4 | - |
| Piper lessac | 63 MB | en | no disponible | CPU | - | 8,4 / 13,8 |
| Kuyil 5M / 20M | 16 / 87 MB | ta | no disponible | no disponible | 8,6 / 7,7 (5M); 8,4 / 7,7 (20M) | - |
| Kokoro 82M | 327 MB | en | no disponible | GPU/CPU | - | 6,5 / 11,6 |
| Kitten TTS mini 0.8 | 78 MB | en | no disponible | no disponible | - | 6,5 / 11,1 |
| Supertonic 3 | 398 MB | en | no disponible | no disponible | - | 6,3 / 11,0 |
| Pocket TTS | 219 MB | en | no disponible | no disponible | - | 6,8 / 11,3 |
| ADA-TTS 4.5M | 21 MB | en | CC BY 4.0 | CPU y ONNX | - | mas claro que 28M en FLORES (cifra no disponible) |

Las licencias de los modelos comparados no se detallan en la informacion disponible. Ventaja diferencial de ADA-TTS 28M: es el unico de la tabla que cubre tamil e ingles a la vez con un unico paquete y licencia CC BY 4.0 explicita.

## Limitaciones y advertencias

- Cambio de idioma dentro de la frase: punto debil reconocido; solo 57 de 100 frases cotidianas mixtas conservaron todos los terminos ingleses evaluados, y palabras cortas se deforman.
- Voz inglesa entrenada sobre habla sintetica de Kokoro-82M: hereda los sesgos y artefactos de la voz profesor `af_sarah`, no de un hablante humano.
- Una sola voz por idioma, estilo uniforme y sin control de emociones, velocidad ni prosodia.
- La voz tamil y las voces Piper Tamil se entrenaron sobre la misma coleccion Rasa que las frases de test tamil, de modo que la columna FLORES es la comparacion mas justa.
- Las metricas miden inteligibilidad mediante reconocedores automaticos, no naturalidad perceptiva; el propio autor advierte y muestra los errores propios de los reconocedores a partir de grabaciones reales.
- Numeros largos, nombres raros y abreviaturas poco habituales pueden leerse de forma incorrecta.
- La model card incluye una advertencia que se corta en la informacion disponible ("Do not use it to pass off generated..."); el uso previsto excluye presentar el audio generado como grabacion de una persona real, y se recomienda consultar el texto completo de la model card antes de publicarlo o usarlo comercialmente.
- Licencia CC BY 4.0: permite uso comercial con atribucion; no es de dominio publico y requiere citar adecuadamente.
- No hay informacion disponible sobre sesgos demograficos, cobertura dialectal del tamil ni comportamiento fuera de los dominios de entrenamiento (Rasa, LJSpeech, Taskmaster).
- Riesgo de alucinacion en el sentido de pronunciation erronea o lectura deformada de texto mal normalizado; el modelo no verifica la salida.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no existe validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abishek-aiml/ada-tts-tamil-english-28m
- Perfil del autor: https://huggingface.co/abishek-aiml
- Paquete PyPI: https://pypi.org/project/ada-speech/
- Licencia: https://creativecommons.org/licenses/by/4.0/
- Dataset de entrenamiento tamil: https://huggingface.co/datasets/abishek-aiml/ada-tts-tamil-english-train
- Dataset de benchmarks: https://huggingface.co/datasets/abishek-aiml/ada-tts-tamil-english-bench
- Dataset Rasa (ai4bharat): https://huggingface.co/datasets/ai4bharat/Rasa
- Modelo hermano (solo ingles): https://huggingface.co/abishek-aiml/ada-tts-english-4.5m
- Muestras de audio: https://huggingface.co/abishek-aiml/ada-tts-tamil-english-28m/resolve/main/samples/tamil.wav y https://huggingface.co/abishek-aiml/ada-tts-tamil-english-28m/resolve/main/samples/english.wav
