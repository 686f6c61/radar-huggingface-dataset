# manueldona/aria-tts

## Resumen

Aria es un modelo de síntesis de voz (text-to-speech) en italiano desarrollado por manueldona, diseñado específicamente para ejecutarse en dispositivos con recursos muy limitados. Con tan solo 6,1 millones de parámetros y un peso de 25 MB, el modelo genera audio a 24 kHz aproximadamente 80 veces más rápido que el tiempo real en un único hilo de CPU sobre un portátil con Apple M1. Su propuesta diferencial es la combinación de un tamaño extremadamente reducido con capacidades de expresión emocional (alegría, ira, tristeza y miedo) y una arquitectura construida íntegramente desde cero.

El modelo sigue un diseño no autorregresivo inspirado en FastSpeech-2, con un transformer pequeño que predice duraciones, pitch, sonoridad y energía cada 10 ms, acoplado a un sintetizador diferenciable de fuente-filtro sin parámetros. Incorpora además un lector de emociones de 80 KB basado en regresión logística que infiere la emoción a partir del texto de cada frase, eliminando la necesidad de un vocoder neuronal y permitiendo un despliegue verdaderamente on-device.

Su relevancia actual radica en demostrar que es posible obtener síntesis de voz expresiva en italiano con una huella de memoria mínima, sin depender de infraestructura GPU en inferencia. Está publicado con licencia MIT, lo que facilita su integración en productos comerciales y su uso como base para investigación en TTS de bajo coste computacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer no autorregresivo estilo FastSpeech-2 con FiLM para emociones y sintetizador fuente-filtro diferenciable |
| Parámetros totales | 6,1 millones (modelo acústico); sintetizador con 0 parámetros; lector de emociones de 80 KB |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el modelo ya es de 25 MB en precisión nativa) |
| Idiomas soportados | Italiano (it) |
| Licencia | MIT |
| Formato de pesos | safetensors (aria.safetensors) + configuración JSON (aria.json) |

## Arquitectura y entrenamiento

Aria se compone de cuatro bloques diferenciados. El front-end de texto es puramente basado en reglas: normaliza números, fechas, precios, acrónimos y palabras extranjeras, y aplica un fonemizador italiano con reglas de acentuación (diccionarios de excepciones, pronombres enclíticos, palabras compuestas y formas verbales esdrújulas). El modelo acústico es un transformer no autorregresivo de 6,1 millones de parámetros con duraciones explícitas y una cabeza binaria de pausa sí/no. Cuatro valores numéricos de emoción modulan el modelo mediante capas FiLM que son exactamente neutras cuando valen cero. Un módulo de flow-matching denominado "painter" permite generar melodías alternativas con control de temperatura.

El sintetizador es un componente diferenciable de fuente-filtro sin parámetros: un peine armónico más ruido filtrado, moldeado por 60 coeficientes cepstrales de fase mínima y una forma aprendida de clic glotal. Al no emplear vocoder neuronal, el modelo evita el principal coste paramétrico habitual en TTS. El lector de emociones es una regresión logística sobre palabras y subpalabras hasheadas, entrenada con 5.466 frases etiquetadas más 2.171 frases generadas y etiquetadas por Qwen3-8B como profesor, alcanzando un 92 % de acierto en frases no vistas.

El entrenamiento utilizó aproximadamente 20,9 horas de audio (17.248 clips) de una única voz sintética femenina ("voice 7") diseñada con Qwen3-TTS VoiceDesign, clonada con el modelo Base y seleccionada entre 32 candidatas mediante Whisper y pruebas de escucha ciega. Las frases provienen de Mozilla Common Voice (CC0), novelas de dominio público del dataset M-AILABS (incluyendo 1.200 pasajes largos de 25-45 palabras) y plantillas con números, fechas y precios. Las emociones se entrenaron en una segunda fase con el codificador de texto congelado, usando aproximadamente 1.100 clips emocionales generados por "actrices" de Qwen3-TTS VoiceDesign, convertidos a la voz 7 con ChatterboxVC y filtrados por emotion2vec+ large. El proceso total fue de 50.000 pasos, seguidos de 30.000 con críticos GAN de periodo y resolución, y 6.000 + 8.000 pasos para las emociones, aproximadamente 5 horas en una RTX 4090.

## Capacidades

- Síntesis de voz en italiano con voz femenina a 24 kHz.
- Expresión emocional controlable: alegría, ira, tristeza, miedo y neutro, mediante vector de emoción explícito o inferencia automática desde el texto.
- Control de velocidad, tono e intensidad emocional en la llamada a `speak()`.
- Generación de melodías alternativas mediante el modo "painter" con parámetro de temperatura y semilla.
- Normalización de números, fechas, precios, acrónimos y palabras extranjeras en el front-end.
- Fonemización italiana con reglas de acentuación y diccionarios de excepciones.
- Inferencia en CPU sin GPU, con latencia muy baja (aproximadamente 80 veces más rápido que tiempo real en un hilo de Apple M1).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (es un modelo exclusivamente TTS).
- No dispone de capacidades de visión, audio de entrada ni comprensión de texto.

## Casos de uso

- Lectura de contenido en aplicaciones móviles offline: el modelo de 25 MB puede empaquetarse dentro de una app iOS o Android y generar voz italiana sin conexión, gracias a su inferencia en CPU y su reducida huella de memoria.
- Audiolibros y lectura de novelas: la ventana de contexto y el entrenamiento con pasajes largos de 25-45 palabras permiten narrar párrafos completos con prosodia natural y pausas controladas por la cabeza de pausa.
- Asistentes de voz embebidos en dispositivos IoT: con 6,1 millones de parámetros y 80x tiempo real en un solo hilo, puede integrarse en Raspberry Pi o microcontroladores de gama alta para respuestas habladas en italiano.
- Sistemas de accesibilidad para personas con discapacidad visual: lectura de pantalla en italiano con control de velocidad y tono, ejecutable localmente sin depender de servicios en la nube.
- Contenido emocional para videojuegos o narrativa interactiva: el lector de emociones de 80 KB permite que el propio texto de un diálogo module la entonación (alegría, miedo, tristeza) sin etiquetado manual adicional.
- Prototipado rápido de interfaces de voz: la instalación vía `uv` y el comando `python -m aria.speak` permiten generar muestras en segundos, útil para pruebas de UX y demos en entornos de desarrollo.
- Generación de avisos y anuncios dinámicos: la normalización integrada de fechas, precios y números facilita la síntesis de mensajes variables (por ejemplo, horarios de transporte o precios) sin preprocesado externo.
- Investigación en TTS de bajo coste: al ser código y pesos abiertos con licencia MIT, sirve como base reproducible para experimentar con arquitecturas fuente-filtro y modulación FiLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas operativas: 6,1 millones de parámetros, 25 MB de peso, audio a 24 kHz, aproximadamente 80 veces más rápido que tiempo real en un hilo de CPU sobre Apple M1, y un 92 % de acierto del lector de emociones en frases no vistas durante su entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo ocupa 25 MB en memoria y puede ejecutarse en CPU.
- GPU recomendadas: no necesarias para inferencia. Para reentrenamiento se empleó una RTX 4090 (aproximadamente 5 horas).
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada; también en CPU de un solo hilo.
- Opciones de despliegue: paquete Python propio (`aria.speak`), con dependencias gestionadas por `uv`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput: aproximadamente 80 veces más rápido que tiempo real en un hilo de CPU sobre Apple M1; el resto de plataformas no está documentado.
- Existe una demo en Hugging Face Spaces que ejecuta el modelo localmente en el navegador (7 MB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Aria (manueldona) | 6,1 M | No disponible | Italiano | MIT | TTS no autorregresivo con sintetizador fuente-filtro sin vocoder |
| Piper (rhasspy) | Variable por voz (típicamente 5-20 M) | No disponible | Múltiples | MIT | TTS ligero on-device basado en VITS |
| Coqui TTS (XTTS) | Cientos de millones | No disponible | Multilingüe | MPL-2.0 / Coqui CPML | TTS neuronal con clonación de voz |
| Qwen3-TTS | No disponible | No disponible | Multilingüe | Apache 2.0 (modelo Base) | TTS de gran escala usado como generador de datos para Aria |

La comparativa se basa en categorías generales; no se dispone de datos de benchmarks comunes que permitan una comparación cuantitativa directa entre Aria y estos modelos.

## Limitaciones y advertencias

- El modelo solo soporta italiano; no genera voz en otros idiomas.
- La voz es sintética y diseñada artificialmente; no imita a ninguna persona real, lo que limita su uso en clonación de voz.
- El lector de emociones tiene un 92 % de acierto reportado en frases no vistas, por lo que puede clasificar erróneamente la emoción en textos ambiguos o irónicos.
- Al ser un modelo no autorregresivo con duraciones explícitas, la prosodia en frases muy largas o con estructuras sintácticas atípicas puede resultar menos natural.
- No se han publicado evaluaciones formales de calidad (MOS, WER, similitud de voz) en la información disponible, lo que dificulta valorar su calidad subjetiva frente a alternativas.
- El entrenamiento se realizó sobre una única voz sintética, lo que puede introducir sesgos prosódicos y limitar la diversidad de estilos.
- Aunque la licencia MIT permite uso comercial, el usuario debe verificar las licencias de los datasets de origen (Common Voice CC0, M-AILABS de dominio público) y de las herramientas empleadas en la generación de datos (Qwen3-TTS Base con Apache 2.0, ChatterboxVC con MIT).
- Riesgo de alucinación no aplicable en el sentido de generación de texto; sin embargo, el front-end basado en reglas puede producir pronunciaciones incorrectas en palabras extranjeras o neologismos no cubiertos por los diccionarios.
- No dispone de mecanismos de seguridad de contenido ni de moderación; la responsabilidad recae en la aplicación que lo integre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manueldona/aria-tts
- Repositorio GitHub: https://github.com/manuel-ds/aria-tts
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/manueldona/aria-tts
- Paper de Qwen3-TTS (referencia arXiv:2601.15621): https://arxiv.org/abs/2601.15621
- Dataset Mozilla Common Voice: https://commonvoice.mozilla.org/
- Dataset M-AILABS: https://www.caito.de/2019/01/03/the-m-ailabs-speech-dataset/
