# IOTEverythin/voxi-lite

## Resumen

Voxi Lite 1.0.0 es un sistema de síntesis de voz (text-to-speech) diseñado específicamente para agentes telefónicos en la India, con capacidad de streaming y ejecución exclusiva en CPU. Lo desarrolla IOTEverythin sobre el modelo base Mithi v1 Flash de Oomni (licencia Apache-2.0), al que añade escritores de prosodia y voces propias afinadas. Su relevancia radica en que cubre un nicho poco atendido: TTS de baja latencia para hindi, tamil e inglés con acentos indio, americano y británico, sin necesidad de GPU.

El modelo se distribuye como una colección de pesos safetensors (bf16 para decodificador, codificador de palabras y packs de voz; fp32 para los escritores de prosodia) más una copia ONNX de 214 MB del decodificador para la ruta rápida en CPU. El paquete completo ocupa aproximadamente 920 MB (1,8 GB de repositorio). Las voces indias tienen 99 M parámetros cada una (59 M decodificador, 21 M codificador de palabras, 19 M escritor de prosodia), mientras que las voces americanas y británicas reutilizan Kokoro-82M con 82 M parámetros.

La versión publicada es una *release candidate*, no una versión estable de producción. Ofrece 11 voces, estilos emocionales para `payal` y `arjun`, y sonidos no verbales (risas, titubeos, suspiros) insertables mediante etiquetas en el texto. Está pensada para integrarse en centralitas telefónicas y agentes conversacionales que operen sobre infraestructura sin acelerador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal con decodificador, codificador de palabras y escritor de prosodia separados; voces inglesas basadas en Kokoro-82M |
| Parametros totales | 99 M por voz india (59 M decodificador + 21 M codificador + 19 M escritor); 82 M para voces americanas y británicas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de TTS, no de lenguaje) |
| Tipos de cuantizacion | bf16 (decodificador, codificador, packs de voz), fp32 (escritores de prosodia), ONNX para ruta CPU; no se documentan otros formatos cuantizados |
| Idiomas soportados | Hindi (hi), tamil (ta), inglés (en), hinglish (hindi romanizado + inglés), tanglish (tamil romanizado + inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX, checkpoint PyTorch fp32 (Kokoro-82M) |
| Frecuencia de muestreo | 24 kHz mono (también 8 y 16 kHz) |
| Formatos de salida | WAV, PCM16, G.711 μ-law |
| Voces | 11 (7 indias: payal, arjun, varun, vijay, vysh, sanjana, vishnu; 4 inglesas: harper, ethan, amelia, oliver) |
| Modelo base | Oomni/mithi-v1-flash |
| Hardware mínimo | CPU (sin GPU) |

## Arquitectura y entrenamiento

La arquitectura descompone la síntesis en tres componentes por voz: un decodificador de 59 M parámetros, un codificador de palabras de 21 M y un escritor de prosodia de 19 M. Las voces `payal` y `arjun` disponen de escritores de prosodia propios, mientras que `varun`, `vijay` y `vysh` comparten otro escritor. Las voces americanas y británicas (`harper`, `ethan`, `amelia`, `oliver`) no usan esta pila propia, sino que se apoyan en Kokoro-82M en fp32.

El modelo parte de Mithi v1 Flash (Apache-2.0) y se afina con escritores de prosodia y voces propios del autor. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí indica que `payal`, `arjun`, `varun`, `vijay` y `vysh` se aprendieron a partir de las personas integradas de Maya 2 Native, y que las voces inglesas provienen de Kokoro-82M. La innovación principal es la ruta ONNX optimizada para CPU, que permite síntesis en streaming aproximadamente 2× más rápida que tiempo real en un portátil con 8 hilos.

## Capacidades

- Síntesis de voz en hindi, tamil e inglés, además de hinglish y tanglish (texto romanizado mezclado con inglés).
- Acentos ingleses indio, americano y británico según la voz seleccionada.
- Estilos emocionales para `payal` y `arjun`: `happy`, `sad`, `angry`, `fearful`, `surprised`, `disgusted`, con modificadores `-soft`, `-x2` y `-x3`.
- Emociones por etiqueta en el texto (`[sorry]`, `[cheerful]`, `[firm]`, `[warm]`, `[calm]`), que persisten hasta la siguiente etiqueta.
- Sonidos no verbales: risas, "hmm", "mm-hmm", titubeos, suspiros y toses, mediante etiquetas (`[laughs]`, `[sighs]`, `[coughs]`) o rellenos literales ("Hmm", "Umm").
- Varias tomas rotativas por sonido para evitar repeticiones idénticas.
- Salida en 24 kHz, 16 kHz y 8 kHz en WAV, PCM16 y G.711 μ-law, adecuada para telefonía.
- Streaming y ejecución en CPU sin GPU.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de TTS, no de lenguaje.

## Casos de uso

- Agentes telefónicos de atención al cliente en India: el modelo sintetiza respuestas en hindi, tamil o hinglish con latencia compatible con conversación en tiempo real, y su salida G.711 μ-law se integra directamente en pasarelas SIP sin transcodificación adicional.
- Centralitas de cobro y recordatorios: con las voces `payal@happy` y `arjun@sad-soft` se generan mensajes con tono cálido o disculpa según el contexto de la llamada, manteniendo coherencia emocional durante toda la locución.
- Sistemas de IVR multilingües: la selección de idioma por llamada (`hi`, `ta`, `en`, `hinglish`, `tanglish`) permite enrutar menús y mensajes sin desplegar varios motores TTS.
- Generación de audiolibros y contenido formativo en hindi y tamil: la ventana de salida a 24 kHz y la posibilidad de insertar pausas y suspiros permiten producir narraciones con prosodia natural en CPU, sin coste de GPU.
- Pruebas de integración en CI/CD para asistentes de voz: al ejecutarse en CPU y ocupar menos de 1 GB, puede levantarse en contenedores de test para validar flujos de llamada de extremo a extremo antes de desplegar.
- Localización de contenidos para diáspora india: las voces americanas y británicas (`harper`, `ethan`, `amelia`, `oliver`) cubren anuncios y avisos dirigidos a audiencias en EE. UU. y Reino Unido con acento nativo.
- Prototipado de agentes conversacionales en entornos sin acelerador: desarrolladores que trabajan en portátiles o instancias CPU pueden generar muestras de voz realistas para evaluar guiones y flujos antes de invertir en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta una métrica de rendimiento: en un portátil con 8 hilos, el modelo calcula aproximadamente 2× más rápido que tiempo real en CPU.

## Requisitos de hardware

- VRAM: no requiere GPU; ejecución exclusiva en CPU.
- RAM estimada: el paquete completo ocupa unos 920 MB, incluyendo la copia ONNX de 214 MB del decodificador; se recomienda al menos 2 GB de RAM libre para cargar voces y buffers de audio.
- GPU: no necesaria. No se documenta soporte GPU nativo para esta release.
- CPU: funciona en portátiles convencionales; con 8 hilos se alcanza ~2× tiempo real.
- Despliegue: ruta ONNX para CPU; pesos safetensors para la pila propia; Kokoro-82M como checkpoint PyTorch fp32 para voces inglesas. No se documentan integraciones con vLLM, TGI, llama.cpp ni Ollama (no aplicables a un modelo de TTS de este tipo).
- Latencia y throughput: solo se indica la relación 2× tiempo real en CPU de 8 hilos; no se publican cifras de latencia por petición ni de throughput en streaming.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto/entrada | Licencia | Ejecución en CPU | Disponibilidad |
|---|---|---|---|---|---|---|
| Voxi Lite 1.0.0 | 99 M por voz india; 82 M voces inglesas | hi, ta, en, hinglish, tanglish | Texto con etiquetas de emoción y sonidos | Apache-2.0 | Sí, ~2× tiempo real con 8 hilos | Hugging Face (release candidate) |
| Kokoro-82M | 82 M | Principalmente inglés | Texto plano | Apache-2.0 | Sí | Hugging Face |
| Mithi v1 Flash (base) | No disponible | No disponible | No disponible | Apache-2.0 | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, idiomas y licencia.

## Limitaciones y advertencias

- Estado *release candidate*: el autor advierte explícitamente de que no es una versión estable de producción; pueden existir fallos de prosodia o de estabilidad en llamadas largas.
- Voces sintéticas: la model card exige informar a los interlocutores de que escuchan una voz sintética; su uso sin aviso puede incumplir normativas de telecomunicaciones en algunas jurisdicciones.
- Voces inglesas limitadas: `harper`, `ethan`, `amelia` y `oliver` solo aceptan `lang: en`; el texto en hindi o tamil se rechaza con error 400. Además, no tienen estilos emocionales ni grabaciones de sonidos no verbales.
- Líneas muy cortas: las voces inglesas pueden sonar débiles con frases de dos o tres palabras.
- Etiquetas desconocidas: se descartan silenciosamente, lo que puede provocar pérdida de matices sin aviso.
- Sin respiración: la model card indica que los sonidos de respiración no están disponibles.
- Idiomas: cobertura limitada a hindi, tamil e inglés (con sus variantes romanizadas); no hay soporte documentado para otras lenguas indias.
- Sesgos: no se documentan evaluaciones de sesgo lingüístico, de género o de acento; las voces se derivan de personas de Maya 2 Native y de Kokoro-82M, con los sesgos que ello pueda implicar.
- Alucinación: al ser un modelo de TTS, el riesgo se traduce en prosodia incorrecta o pronunciación errónea de términos fuera del dominio, no en contenido inventado.
- Licencia: Apache-2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` y las atribuciones a Mithi v1 Flash y Kokoro-82M.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IOTEverythin/voxi-lite
- Modelo base Mithi v1 Flash: https://huggingface.co/Oomni/mithi-v1-flash
- Muestras de audio: https://huggingface.co/IOTEverythin/voxi-lite/resolve/main/samples/hi_payal.wav (y demás archivos de la carpeta `samples/`)
- Banner: https://huggingface.co/IOTEverythin/voxi-lite/resolve/main/banner.png
- Kokoro-82M (voces inglesas, Apache-2.0): no se proporciona enlace directo en la información disponible
- Paper, blog o repositorio adicional: no disponible
