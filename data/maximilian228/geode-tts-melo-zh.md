# Maximilian228/Geode-TTS-Melo-zh

## Resumen

Geode-TTS-Melo-zh es un paquete de voz sintetica para texto a voz (TTS) en chino y ingles, empaquetado para el runtime sherpa-onnx y utilizado como una de las voces de la aplicacion Geode. El modelo subyacente es MeloTTS (variante zh_en) de MyShell.ai, convertido a ONNX por el proyecto k2-fsa/sherpa-onnx y re-alojado sin cambios por el autor Maximilian228. La arquitectura es VITS, un modelo end-to-end de sintesis neuronal con un unico hablante femenino y salida a 44,1 kHz.

Su relevancia practica radica en que esta disenado para inferencia en dispositivo (on-device), sin conexion a red: el paquete pesa 0,2 GB e incluye el grafo `model.onnx` en fp32 (170 MB), el vocabulario de tokens, un lexico, diccionarios de cppjieba y FSTs de reglas para normalizacion de fechas, numeros y heteronimos. El autor publica mediciones de ida y vuelta con Whisper large-v3-turbo sobre 30 frases de FLEURS cmn, y un consumo de memoria de 418 MB (VmHWM) con RTF 1,29 en un Redmi Note 9 Pro con dos hilos, lo que permite calibrar expectativas de rendimiento real en movil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (texto a voz neuronal end-to-end) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS) |
| Tipos de cuantizacion | fp32 en `model.onnx` (170 MB); el fichero int8 de la release upstream es un puntero LFS vacio y no se incluye |
| Idiomas soportados | chino (zh-Hans y zh-Hant) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`), con `tokens.txt`, `lexicon.txt`, `dict/` (cppjieba) y FSTs de reglas (`date.fst`, `phone.fst`, `number.fst`, `new_heteronym.fst`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un esquema end-to-end que combina un codificador de texto, un prior variacional y un decodificador neuronal que genera la forma de onda, sin necesidad de un vocoder separado en tiempo de inferencia. El paquete corresponde a la variante MeloTTS zh_en de MyShell.ai, con un unico hablante femenino y frecuencia de muestreo de 44,1 kHz. La conversion a ONNX la realiza el proyecto k2-fsa/sherpa-onnx (release `tts-models`, archivo `vits-melo-tts-zh_en.tar.bz2`) y el autor lo re-aloja sin modificaciones.

Para el procesamiento de texto, el paquete incluye diccionarios de cppjieba (MIT) y cuatro FST de reglas que normalizan fechas, numeros y heteronimos. Los caracteres tradicionales se leen a traves del mismo lexico que los simplificados, lo que permite atender interfaces en zh-Hans y zh-Hant con un unico conjunto de pesos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Sintesis de voz en chino simplificado, chino tradicional e ingles con un unico hablante femenino a 44,1 kHz.
- Lectura de texto mixto chino-ingles dentro de una misma frase mediante el lexico compartido.
- Normalizacion de texto con FST de reglas para fechas, telefonos, numeros y heteronimos.
- Inferencia completamente offline en dispositivo mediante sherpa-onnx; tambien compatible con el motor int8 propio de Geode a partir de la version 0.10.12.
- Soporte de ejecucion en GPU en los ajustes de voz de Geode (opcion "Runs on").
- No se documentan capacidades de clonacion de voz, control de emocion, tool calling ni razonamiento multi-paso; es un modelo puramente de texto a voz.

## Casos de uso

- Lectura en voz alta de respuestas en asistentes conversacionales: Geode lo emplea como una de sus voces para leer respuestas del chat en modo manos libres y offline, con el paquete descargado y residente en memoria solo mientras se usa.
- Aplicaciones moviles sin conexion: el paquete de 0,2 GB y el consumo medido de 418 MB (VmHWM) en un Redmi Note 9 Pro lo hacen viable para lectura de noticias, articulos o mensajes en dispositivos de gama media.
- Accesibilidad para personas con discapacidad visual: lectura de pantalla en chino simplificado y tradicional con un unico recurso, sin depender de servicios en la nube.
- Aprendizaje de idiomas: reproduccion de frases en chino e ingles con pronunciacion consistente para ejercicios de escucha y repeticion.
- Kioscos y terminales de atencion: anuncios de turnos, numeros y fechas en entornos con conectividad limitada, aprovechando las FST de normalizacion de numeros y fechas.
- Integracion en pipelines de sherpa-onnx: uso del paquete como voz adicional en aplicaciones de escritorio o embebidas que ya utilicen el runtime de k2-fsa, sin conversiones adicionales.

## Benchmarks y rendimiento

El autor publica una evaluacion de ida y vuelta (sintesis transcrita con Whisper large-v3-turbo) sobre 30 frases de FLEURS cmn, reportando el error de caracteres (CER) de la sintesis frente al de las grabaciones reales:

| Prueba | CER sintesis | CER grabaciones reales |
|---|---|---|
| Texto en chino simplificado | 12,2 | 7,7 |
| El mismo texto en caracteres tradicionales | 14,5 | 7,7 |

Rendimiento en dispositivo medido por el autor:

| Dispositivo | Hilos | RTF | Memoria (VmHWM) |
|---|---|---|---|
| Redmi Note 9 Pro (Snapdragon 720G) | 2 | 1,29 | 418 MB |

No se han publicado resultados de benchmarks estandar (como MMLU, HumanEval o GSM8K) porque no aplican a un modelo de texto a voz. No hay datos de MOS ni de comparativas subjetivas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el grafo `model.onnx` en fp32 ocupa 170 MB, por lo que la huella de memoria en GPU deberia ser del orden de unos cientos de megabytes, coherente con los 418 MB de memoria de proceso medidos en CPU movil.
- GPU recomendadas: no se especifican modelos concretos; Geode ofrece la opcion de ejecutar en GPU en sus ajustes de voz. Cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser mas que suficiente para un modelo de este tamano.
- Cabe en GPU consumer: si, con amplio margen, dado el tamano del grafo (170 MB en fp32).
- Opciones de despliegue: sherpa-onnx (runtime principal, con configuracion VITS y los ficheros `tokens.txt`, `lexicon.txt`, `dict/` y FST), motor int8 propio de Geode (0.10.12 o superior) y, en general, cualquier runtime capaz de ejecutar ONNX con la arquitectura VITS.
- Latencia y throughput: RTF 1,29 con 2 hilos en Snapdragon 720G, lo que indica sintesis ligeramente mas lenta que tiempo real en ese movil de gama media; el autor senala que el motor int8 de Geode es mas rapido y consume menos memoria que sherpa-onnx, aunque no publica cifras concretas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Muestreo | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Geode-TTS-Melo-zh (este) | VITS | zh (Hans/Hant), en | 44,1 kHz | MIT | ONNX + lexico + FST | Un hablante femenino; empaquetado para sherpa-onnx |
| MeloTTS zh_en (upstream, MyShell.ai) | VITS | zh, en | 44,1 kHz | MIT | PyTorch / ONNX | Origen del que deriva este paquete; incluye int8 en la release original |
| Piper (rhasspy) | VITS | multiples | variable (16-22,05 kHz habitual) | MIT | ONNX | Ecosistema amplio de voces; muestreo tipicamente menor |
| Coqui XTTS v2 | GPT condicionado + vocoder | multiples | 24 kHz | Coqui Public Model License (no comercial) | PyTorch | Clonacion de voz; licencia restrictiva para uso comercial |

No se dispone de comparativas de calidad (MOS) entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Un unico hablante femenino: no hay control de genero, edad, emocion ni clonacion de voz.
- El CER de sintesis en chino simplificado (12,2) es notablemente superior al de las grabaciones reales (7,7), y empeora en caracteres tradicionales (14,5); conviene validar la inteligibilidad en el dominio concreto de uso.
- El fichero int8 de la release upstream es un puntero LFS vacio, por lo que el paquete solo incluye fp32; quien necesite int8 debera cuantizar por su cuenta o usar el motor propio de Geode.
- El rendimiento medido en movil (RTF 1,29 con 2 hilos) implica sintesis mas lenta que tiempo real en hardware de gama media; para lectura en directo puede ser necesario el motor int8 o GPU.
- No hay datos publicados sobre sesgos, cobertura de dominios tecnicos ni comportamiento ante texto fuera de dominio (siglas, nombres propios, codigo).
- Licencia MIT del modelo, pero conviene revisar las licencias de los componentes incluidos: sherpa-onnx es Apache-2.0 y los diccionarios de cppjieba son MIT.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un re-alojamiento sin validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Maximilian228/Geode-TTS-Melo-zh
- Aplicacion Geode: https://geode.tifu.xyz
- Geode en Google Play: https://play.google.com/store/apps/details?id=xyz.tifu.geode
- MeloTTS (MyShell.ai): https://github.com/myshell-ai/MeloTTS
- sherpa-onnx (k2-fsa): https://github.com/k2-fsa/sherpa-onnx
- Diccionarios cppjieba: https://github.com/yanyiwu/cppjieba
