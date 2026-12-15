# lfpoulain/Realtime1-Mini-Thinker-FR-GGUF

## Resumen

Realtime1-Mini-Thinker-FR-GGUF es una cuantizacion en formato GGUF, adaptada al frances y optimizada para ejecucion local con llama.cpp, del modelo multimodal audio-texto Realtime1-Mini-Thinker de Fish Audio. El modelo original recibe audio de voz y produce directamente texto o llamadas a herramientas (tool calling) en una sola etapa, eliminando la cadena clasica de transcripcion (ASR) mas modelo de lenguaje mas sintesis de voz. La version FR ha sido creada por lfpoulain (Les Freres Poulain) para los proyectos Cornelius y Localive, orientados a asistentes de voz locales en frances.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 18.129.449.600 parametros totales segun los metadatos del Hub, y la cuantizacion reduce el peso en disco de los 20,6 GB de la version de referencia a 10,3 GB (variante E192) o 7,5 GB (variante E128), mas un encoder de audio `mmproj` de 0,7 GB. Las modificaciones incluyen cuantizacion calibrada con unos 93.000 tokens de conversaciones de asistente de voz en frances, poda de vocabulario no latino (105.176 tokens eliminados, -42 %) y poda de expertos por capa (de 256 expertos a 192 o 128), inspirada en la metodologia REAP de Cerebras.

Es relevante porque demuestra una via practica para llevar un modelo MoE multimodal de 18.000 millones de parametros a un mini-PC con GPU integrada de 16 GB, manteniendo latencias de 0,16 s de mediana hasta el primer token o llamada a herramienta, con soporte de 21 herramientas de domotica y asistencia en un caso de uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (audio-texto), con encoder de audio separado (`mmproj`) |
| Parametros totales | 18.129.449.600 (metadatos del Hub) |
| Parametros activos | no disponible (el modelo consulta 8 expertos de 256 por token en el original; tras poda, 192 o 128 expertos por capa) |
| Longitud de contexto | 16.384 tokens (configuracion de referencia usada en las mediciones) |
| Tipos de cuantizacion | IQ2_S para expertos (aprox. 2,5 bits por peso), IQ3_XXS para `ffn_down_exps`, Q8_0 para atencion, experto compartido y salida; encoder de audio en Q8_0 |
| Idiomas soportados | Frances (fr); el vocabulario conserva los 256 bytes base y tokens especiales, pero se eliminan escrituras no latinas |
| Licencia | fish-audio-community-license-1.1 (licencia "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Realtime1-Mini-Thinker de Fish Audio es un modelo multimodal de entrada de audio y salida de texto o llamadas a herramientas, construido sobre una arquitectura de mezcla de expertos con 256 expertos por capa y 8 expertos activos por token. La version FR no reentrena el modelo: parte de la version BF16 publicada por ggml-org y aplica tres transformaciones con las herramientas de llama.cpp. Primero, una cuantizacion con matriz de importancia (imatrix) calibrada sobre aproximadamente 93.000 tokens de conversaciones de asistente de voz en frances, incluyendo las 21 herramientas de Cornelius (luces, termostatos, alarmas, recordatorios, meteorologia, autobuses, memoria, busqueda web, camara, imagenes, reproductor de audio), correcciones, seguimientos, calculos y prosa francesa. Segundo, una poda del vocabulario que elimina 105.176 tokens de chino, japones, coreano, cirilico, arabe, griego y thai (-42 %), conservando los tokens especiales y los 256 bytes base para que cualquier texto siga siendo legible y la tokenizacion del frances no cambie. Tercero, una poda de expertos por capa en las 40 capas: se retiran los expertos con menor actividad medida sobre el corpus frances, quedando 192 expertos en la variante E192 (que concentran el 97 % de la actividad) y 128 en la E128 (88 %), aplicando la idea de la metodologia REAP de Cerebras directamente sobre el fichero GGUF.

El detalle exacto de las transformaciones se documenta en el fichero `NOTICE` del repositorio. No se dispone de informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

## Capacidades

- Entrada directa de audio de voz en frances y salida de texto o llamadas a herramientas en una sola etapa, sin ASR intermedio.
- Tool calling / function calling: en las pruebas del autor, 24 de 24 llamadas correctas con E192 y 32 de 32 con E128 sobre peticiones de luz, recordatorio, meteorologia y hora.
- Razonamiento aritmetico basico: "siete por seis" resuelto como 42 en 4 de 6 intentos (E192) y 8 de 8 (E128); "diecisiete por veintitres" resuelto como 391 en 0 de 6 (E192) y 2 de 8 (E128).
- Deteccion de cuando no se debe llamar a herramienta en preguntas de cultura general (E128 muestra ocasionalmente una tarjeta).
- Capacidades multilingues limitadas al frances tras la poda de vocabulario no latino.
- Integracion con el motor de voz Localive: deteccion de fin de frase, interrupcion del usuario y respuesta con voz francesa.
- No se declaran capacidades de vision, generacion de audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente de voz domestico local: el modelo recibe audio en frances y emite llamadas a herramientas para luces, termostatos, alarmas, recordatorios y meteorologia, con una latencia mediana de 0,16 s hasta el primer token o llamada. Es adecuado porque elimina la cadena ASR-LLM-TTS y reduce el retardo de extremo a extremo a 1,3-2,1 s en Localive.
- Control de domotica por voz con 21 herramientas: los datos del autor muestran 24/24 y 32/32 aciertos en la seleccion de herramienta, lo que permite mapear directamente la salida del modelo a APIs de dispositivos.
- Consulta de informacion en tiempo real (autobuses, meteorologia, busqueda web): el modelo puede encadenar una llamada a herramienta y una respuesta hablada en una sola pasada, sin transcripcion intermedia.
- Memoria y recordatorios conversacionales: la herramienta de memoria de Cornelius permite almacenar y recuperar informacion dicha por el usuario; el modelo gestiona seguimientos y correcciones en conversaciones multi-turno dentro de la ventana de 16.384 tokens.
- Despliegue en mini-PC con GPU integrada de 16 GB: la variante E192 (10,3 GB, unos 12,8 GB de VRAM con contexto de 16.384 y encoder de audio) y la E128 (7,5 GB, unos 9,6 GB de VRAM) caben en hardware de consumo, lo que habilita asistentes sin nube.
- Prototipado de agentes de voz para investigacion en IA local: al estar en GGUF y ser compatible con llama.cpp (build b13298 o posterior), se integra en pipelines existentes de `llama-server` sin dependencias propietarias.
- Evaluacion de tecnicas de poda de expertos y vocabulario: el repositorio sirve como caso reproducible de aplicacion de REAP e imatrix sobre un MoE multimodal, con cifras de perplejidad (5,68 en E192 y 6,28 en E128 frente a 5,29 en Q8) para comparar.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, con frases de audio en frances enviadas en tiempo real, las consignas y las 21 herramientas de Cornelius, creatividad 0,6, sobre una RTX 4090:

| Metrica | E192 | E128 |
|---|---|---|
| Herramienta correcta cuando procede | 24 de 24 | 32 de 32 |
| Sin herramienta innecesaria en cultura general | Si | Si (a veces muestra una tarjeta) |
| "Siete por seis" = 42 | 4 de 6 | 8 de 8 |
| "Diecisiete por veintitres" = 391 | 0 de 6 | 2 de 8 |
| Latencia mediana hasta primer token o herramienta | 0,16 s | 0,16 s |
| Perplejidad en frances (referencia Q8: 5,29) | 5,68 | 6,28 |

En Localive, de extremo a extremo (deteccion de fin de frase, escucha directa con E192, voz francesa), el primer sonido llega entre 1,3 y 2,1 s despues de terminar la frase, con las herramientas correctas en todos los casos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 12,8 GB para E192 y unos 9,6 GB para E128, con contexto de 16.384 tokens y el encoder de audio cargado (0,7 GB adicionales incluidos).
- GPU recomendadas: RTX 4090 para las mediciones publicadas; cualquier GPU con 16 GB o mas de VRAM puede ejecutar E192, y con 10-12 GB es viable E128. El caso de uso declarado es un mini-PC con GPU integrada de 16 GB.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores para E192 y de 10-12 GB para E128.
- Opciones de despliegue: llama.cpp (`llama-server`) con build b13298 o posterior, cargando el fichero GGUF principal y el `mmproj-Realtime1-Mini-Thinker-Q8_0.gguf` como encoder de audio. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 0,16 s de mediana hasta el primer token o llamada a herramienta en RTX 4090; 1,3-2,1 s de extremo a extremo en Localive incluyendo deteccion de fin de frase y sintesis de voz. No se proporciona throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Realtime1-Mini-Thinker-FR-GGUF (E192/E128) | 18.129.449.600 totales (poda de expertos y vocabulario) | 16.384 tokens | Audio-texto con tool calling, frances, local | fish-audio-community-license-1.1 | GGUF en Hugging Face |
| fishaudio/realtime1-mini-thinker (original) | 18.129.449.600 totales, 256 expertos por capa | no disponible | Audio-texto con tool calling, multilingue | fish-audio-community-license-1.1 | BF16 y cuantizaciones de referencia (20,6 GB) |
| Modelos ASR + LLM + TTS en cadena (p. ej. Whisper + LLM + sintesis) | Variable | Variable | Pipeline de tres etapas | Variable | Amplia |

La comparativa con alternativas concretas de la misma categoria (modelos audio-texto con tool calling de tamano similar) no esta disponible en la informacion proporcionada. La ventaja declarada frente al modelo original es el menor consumo de memoria (10,3 GB o 7,5 GB frente a 20,6 GB) a costa de una perplejidad ligeramente superior y de perder cobertura de idiomas no latinos.

## Limitaciones y advertencias

- La poda de vocabulario elimina 105.176 tokens no latinos: el modelo no es adecuado para chino, japones, coreano, cirilico, arabe, griego ni thai, aunque el texto siga siendo legible byte a byte.
- La poda de expertos reduce la capacidad de calculo y de cultura general, especialmente en la variante E128; el autor lo advierte explicitamente.
- Riesgo de alucinacion en aritmetica de dos cifras: 0 de 6 aciertos en "diecisiete por veintitres" con E192 y 2 de 8 con E128.
- La variante E128 puede invocar herramientas innecesarias en preguntas de cultura general (muestra ocasionalmente una tarjeta).
- Licencia fish-audio-community-license-1.1: es una licencia comunitaria con condiciones especificas; debe revisarse el fichero LICENSE antes de cualquier uso comercial.
- El modelo no esta patrocinado, respaldado ni publicado por Fish Audio; es una adaptacion de terceros.
- Requiere una build de llama.cpp b13298 o posterior; versiones anteriores no cargaran el modelo correctamente.
- Las mediciones de rendimiento provienen de un unico entorno (RTX 4090, 21 herramientas de Cornelius, creatividad 0,6) y no se han validado en otros hardware o dominios.
- No se dispone de informacion sobre sesgos, datos de entrenamiento originales ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lfpoulain/Realtime1-Mini-Thinker-FR-GGUF
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker
- Proyecto Cornelius: https://github.com/lfpoulain/Cornelius
- Proyecto Localive: https://github.com/lfpoulain/localive
- Canal de Les Freres Poulain: https://www.youtube.com/@LesFreresPoulain
