# Maximilian228/Geode-TTS-sw

## Resumen

Geode-TTS-sw es un paquete de voz sintetica en suajili (codigo de idioma `sw`) distribuido por Maximilian228 para la aplicacion Geode. No es un modelo entrenado desde cero: es una redistribucion del generador VITS de una sola hablante de Mycroft AI, la voz `sw/lanfrica_low` de Mimic 3, a 22,05 kHz, reempaquetado para el runtime sherpa-onnx 2.0.1 con metadatos estilo piper.

El objetivo es la sintesis de voz completamente en el dispositivo (on-device), sin conexion y con huella reducida: el repositorio ocupa unos 0,1 GB y el paquete completo en el telefono ronda los 351 MB. La innovacion principal no esta en el modelo acustico, que permanece sin cambios, sino en el front-end de texto: un G2P (grafema a fonema) en suajili basado en reglas, sin lexico ni eSpeak, cuyos identificadores de token se pasan directamente al modelo mediante `GenerationConfig.tokens`.

Es relevante porque demuestra un flujo de trabajo reproducible para portar voces VITS existentes a sherpa-onnx y a un motor propio int8, con evaluacion objetiva de calidad (CER sobre 30 frases de FLEURS) y metricas de rendimiento en un telefono de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (generador acustico + vocoder integrado), una sola hablante |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | ONNX en coma flotante; el autor menciona un motor int8 propio de Geode 0.10.12 y versiones posteriores |
| Idiomas soportados | suajili (`sw`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX (`model.onnx`) + `tokens.txt` |
| Frecuencia de muestreo | 22,05 kHz |
| Runtime | sherpa-onnx 2.0.1 (metadatos estilo piper, `add_blank=0`, escalas 0,667 / 0,8 / 1,2) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo acustico es el generador VITS original de Mimic 3 para la voz `sw/lanfrica_low`, obtenido a traves de la revision `8ee7dff` del repositorio `Phoonnx/vits-sw-lanfrica-low-gruut`. VITS combina un codificador de texto, un estimador de duracion y un vocoder generativo en un unico modelo de extremo a extremo, lo que permite inferencia en una sola pasada y lo hace adecuado para ejecucion en dispositivo. El unico cambio respecto al original es la anadicion de metadatos de sherpa-onnx y un archivo `tokens.txt` que nombra cada id de token con el punto de codigo de uso privado U+E000 + id, conservando los simbolos `_`, `^` y `$`.

Los datos de entrenamiento provienen del conjunto "A Kiswahili Dataset for Development of Text-To-Speech System" de Kiptoo Rono (Dedan Kimathi University of Technology, Mendeley Data, DOI 10.17632/vbvj6j6pm9.1), grabado a partir de una Biblia en audio en suajili y publicado bajo CC BY 4.0. No se indica el numero de horas, hablantes ni si hubo etapas de ajuste fino adicionales. El front-end de texto es un G2P en suajili basado en reglas, sin lexico ni eSpeak, especificado en el repositorio de Geode (`docs/tts-frontends/sw.md`) junto con vectores de prueba (`sw_vectors.jsonl`).

## Capacidades

- Sintesis de voz en suajili a partir de texto, con una unica voz de hablante femenina (voz `lanfrica_low`).
- Ejecucion completamente offline y en dispositivo mediante sherpa-onnx o el motor int8 propio de Geode.
- Entrada por identificadores de token precalculados por el front-end G2P de la aplicacion, en lugar de texto plano.
- Lectura en voz alta de respuestas de un asistente conversacional dentro de la app Geode.
- Integracion con la funcion de conversacion manos libres y entrada de voz de Geode 0.10.11 y posteriores.
- Seleccion de GPU como opcion de ejecucion en los ajustes de voz de Geode 0.10.12 y posteriores.
- No se documentan capacidades de clonacion de voz, control de emocion, SSML, multilenguaje ni tool calling.

## Casos de uso

- Lectura de respuestas de un asistente en el telefono: Geode usa este paquete como una de sus voces para leer en voz alta las respuestas del chat, de forma offline y sin enviar texto a servidores externos, lo que encaja con el requisito de privacidad de la aplicacion.
- Accesibilidad para personas con discapacidad visual en paises de habla suajili: el paquete permite que una app lea notificaciones, articulos o mensajes en suajili con un consumo de almacenamiento de 351 MB y RTF de 0,19-0,22 en un Redmi Note 9 Pro, es decir, mas rapido que tiempo real en hardware de gama media.
- Navegacion manos libres en vehiculo: la funcion de conversacion manos libres de Geode 0.10.11 y posteriores puede leer indicaciones y respuestas mientras el usuario conduce, sin depender de conectividad.
- Aprendizaje de idiomas y alfabetizacion: el G2P basado en reglas y los vectores de prueba publicados permiten usar el modelo para practicar pronunciacion de suajili y para generar material de lectura graduado.
- Integracion en pipelines de sherpa-onnx ya existentes: al usar metadatos estilo piper y un `tokens.txt` estandar, el paquete se puede cargar en cualquier aplicacion basada en sherpa-onnx 2.0.1 sin reentrenar nada.
- Evaluacion y comparacion de front-ends: el autor publica CER sobre 30 frases de FLEURS con tres configuraciones, lo que permite usar el paquete como referencia para medir mejoras en el G2P (5,6 con gruut frente a 7,3 con el front-end propio).
- Redistribucion en aplicaciones de terceros: la licencia CC-BY-SA-4.0 permite uso comercial si se acredita a Mycroft AI y a los autores del conjunto de datos, se declaran los cambios y se comparte lo derivado bajo la misma licencia.

## Benchmarks y rendimiento

Evaluacion de ida y vuelta sobre 30 frases de FLEURS, transcritas con ASR CTC Omnilingual 1B, medida como tasa de error de caracteres (CER):

| Entrada | CER |
|---|---|
| Grabaciones reales | 3,5 |
| Pipeline gruut original | 5,6 |
| Este paquete con el front-end de Geode | 7,3 |

Rendimiento en dispositivo (Redmi Note 9 Pro): RTF de 0,19 a 0,22 y 351 MB de almacenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo TTS.

## Requisitos de hardware

- Inferencia en CPU: RTF de 0,19-0,22 en un Redmi Note 9 Pro, lo que indica que el modelo es mas rapido que tiempo real en un SoC movil de gama media.
- Almacenamiento: 351 MB para el paquete completo en el telefono; el repositorio en Hugging Face ocupa 0,1 GB.
- VRAM estimada: no disponible. El modelo esta disenado para ejecucion en CPU y en memoria de telefono; Geode indica que la memoria del modelo cuenta dentro del limite de memoria de la aplicacion.
- GPU: el autor menciona que Geode 0.10.12 y posteriores ofrecen la GPU como opcion de ejecucion en los ajustes de voz, pero no se especifican modelos de GPU ni requisitos de VRAM.
- Opciones de despliegue: sherpa-onnx 2.0.1 (runtime principal documentado) y el motor int8 propio de Geode 0.10.12 y posteriores. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo VITS.
- Latencia y throughput: no disponibles mas alla del RTF citado.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Geode-TTS-sw | VITS, una hablante | suajili | 22,05 kHz | CC-BY-SA-4.0 | ONNX + sherpa-onnx |
| Mimic 3 `sw/lanfrica_low` (Mycroft AI) | VITS, una hablante | suajili | 22,05 kHz | CC-BY-SA-4.0 | Repositorio mimic3-voices |
| `Phoonnx/vits-sw-lanfrica-low-gruut` | VITS, una hablante | suajili | 22,05 kHz | no disponible en la informacion proporcionada | ONNX en Hugging Face |
| Otras voces de Mimic 3 | VITS | varios | 22,05 kHz | CC-BY-SA-4.0 | Repositorio mimic3-voices |

No se dispone de datos comparativos de parametros, contexto ni CER frente a otros sistemas TTS en suajili (por ejemplo, soluciones comerciales o modelos multilingues), por lo que no se puede establecer una comparacion cuantitativa con ellos.

## Limitaciones y advertencias

- Una sola hablante y una sola voz: no hay control de genero, edad, emocion ni estilo.
- El CER de 7,3 con el front-end propio es peor que el de las grabaciones reales (3,5) y que el del pipeline gruut original (5,6), por lo que la calidad de pronunciacion es inferior a la del modelo sin modificar.
- El G2P basado en reglas no tiene lexico: las palabras irregulares, los prestamos y las siglas pueden pronunciarse de forma incorrecta.
- El modelo esta entrenado con una Biblia en audio en suajili, por lo que el dominio y el estilo del habla pueden estar sesgados hacia ese registro.
- Riesgo de artefactos y alucinaciones acusticas propio de VITS en entradas fuera de distribucion o muy largas; no se documenta el manejo de textos largos.
- Licencia CC-BY-SA-4.0: el uso comercial esta permitido, pero exige acreditar a Mycroft AI y a los autores del conjunto de datos, declarar los cambios y compartir las obras derivadas bajo la misma licencia. Esto puede ser incompatible con productos de codigo cerrado.
- El conjunto de datos original es CC BY 4.0 y sus autores anaden el deseo de que se use para fines no lucrativos, educativos y de beneficio publico; no es una condicion de licencia, pero el autor pide respetarlo.
- El paquete depende de la version 2.0.1 de sherpa-onnx y de los identificadores de token generados por el front-end de Geode; usar otro front-end requiere regenerar los ids.
- No se documentan parametros totales, VRAM ni requisitos de GPU, lo que dificulta planificar despliegues en servidor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Maximilian228/Geode-TTS-sw
- Modelo base en Hugging Face: https://huggingface.co/Phoonnx/vits-sw-lanfrica-low-gruut
- Aplicacion Geode: https://geode.tifu.xyz
- Geode en Google Play: https://play.google.com/store/apps/details?id=xyz.tifu.geode
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Voces de Mimic 3 (Mycroft AI): https://github.com/MycroftAI/mimic3-voices
- Conjunto de datos: "A Kiswahili Dataset for Development of Text-To-Speech System", Kiptoo Rono, Dedan Kimathi University of Technology, Mendeley Data, DOI 10.17632/vbvj6j6pm9.1
