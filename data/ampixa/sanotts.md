# ampixa/sanoTTS

## Resumen
sanoTTS es una familia de modelos de síntesis de voz neuronal (text-to-speech) de tamano reducido desarrollada por ampixa, orientada a la ejecucion local sin GPU ni NPU. El modelo cubre 401 idiomas ISO-639-3 (449 voces registradas) y abarca desde voces de 8.979 parametros hasta voces de estudio de en torno a 100.000 parametros, con un decoder de harmonic-plus-noise para generar audio a 24 kHz.

La propuesta diferencial es el despliegue en entornos con recursos extremadamente limitados: NumPy puro en CPU, WebAssembly/JavaScript en navegador y C99 sobre microcontroladores como ESP32-S3, RP2040 y Arduino. La version 0.12.0 incluye 72 voces de estudio destiladas y 329 voces de cola larga basadas en MMS sin espeak-ng, lo que permite cobertura global de idiomas con un peso por voz de entre 169 KB y 213 KB.

Su relevancia actual reside en que combina cobertura idiomatica amplia, latencias muy bajas (2,1 ms de time-to-first-audio p50 en la voz heart-nano) y una huella de memoria compatible con microcontroladores, lo que lo situa en una categoria distinta a los TTS de gran tamano basados en transformers condicionados por texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera con decoder harmonic-plus-noise y frontend de fonemas/caracteres; pesos representados en el Hub con 294.279 parametros |
| Parametros totales | 294.279 (metadatos del Hub); por voz: desde 8.979 (9k) hasta 888.097 (heart) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de texto generativo) |
| Tipos de cuantizacion | int8 en el frontend, f16 en el decoder DSP, GGUF, formatos compactos de 2.795 B a 3,44 MB segun voz |
| Idiomas soportados | 401 idiomas ISO-639-3 (449 voces, incluidas 343 variedades de escritura/dialecto); 72 voces de estudio y 329 de cola larga MMS |
| Licencia | GPL-3.0 para el repositorio del modelo; runtime MIT; pesos de cada voz heredan la licencia upstream (CC0, CC-BY, CC-BY-SA, MIT, Apache-2.0, GPL-2.0 y algunas NC) |
| Formato de pesos | GGUF, safetensors y formatos binarios compactos segun la tier |

## Arquitectura y entrenamiento
sanoTTS no sigue la arquitectura transformer habitual de los TTS modernos. Cada voz es una red neuronal pequena con un frontend que convierte texto en fonemas o caracteres y un decoder de harmonic-plus-noise que sintetiza la forma de onda. En la voz heart-nano, el frontend es int8 en streaming y el decoder DSP es f16 a 24 kHz, con un G2P para palabras fuera de vocabulario de 96k entradas.

El entrenamiento combina destilacion desde modelos de estudio (Piper y Kokoro para las voces limpias, AI4Bharat Rasa para las 12 voces de las lenguas indias del Eighth Schedule, y MMS para las 329 voces de cola larga). Las voces limpias se destilan desde audio de estudio a 48 kHz y se renderizan a 24 kHz; las voces de cola larga usan un frontend puramente de caracteres y un vocoder universal compartido `universal-mms-s128` de 761 KB. No se documenta en la informacion disponible el numero de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades
- Sintesis de voz neuronal en streaming con time-to-first-audio muy bajo (2,1 ms p50 en heart-nano, RTFx 173).
- Cobertura de 401 idiomas ISO-639-3 con 449 voces registradas, incluidas 343 variedades de escritura y dialecto.
- Ejecucion en CPU con NumPy puro, en navegador con WebAssembly/JavaScript y en microcontroladores ESP32-S3, RP2040 y Arduino mediante C99.
- Voces de estudio de 24 kHz para 60 idiomas y las 22 lenguas oficiales indias.
- G2P para palabras fuera de vocabulario (96k entradas) en la voz heart-nano.
- Modo de despliegue sin dependencias de espeak-ng en las voces de cola larga MMS.
- Generacion de audio sin cloud, sin GPU y sin NPU.
- No dispone de vision, audio de entrada ni capacidades de razonamiento o tool calling; es un modelo especifico de TTS.

## Casos de uso
- Asistentes de voz en microcontroladores: con 8.979 a 26.435 parametros y un peso de 2,8 KB a 53 KB, el modelo cabe en la memoria de un ESP32-S3 o RP2040 y genera avisos hablados en tiempo real sin conexion.
- Lectura accesible en navegador: la version WebAssembly de 380 idiomas permite ofrecer lectura de texto a voz en la propia pagina, sin llamadas al servidor, util para aplicaciones de accesibilidad.
- Atencion al cliente en dispositivos IoT: las voces de estudio de 24 kHz permiten emitir respuestas habladas locales en routers, altavoces inteligentes o terminales de point-of-sale con una latencia de milisegundos.
- Domotica con Home Assistant: la integracion de la version 0.12.0 permite anuncios de estado y alertas en 401 idiomas sin depender de servicios en la nube.
- Educacion y alfabetizacion en lenguas minoritarias: las 329 voces de cola larga MMS cubren idiomas sin recursos, por lo que el modelo sirve para materiales de lectura en lenguas con poca representacion en otros TTS.
- Kioscos interactivos multilingues: las 401 voces y el G2P de 96k entradas permiten atender usuarios en su idioma sin instalar motores externos.
- Generacion sintetica en pipelines de CI/CD: el runtime MIT y el formato GGUF facilitan empaquetar audios de prueba o notificaciones en builds automatizados sin GPU.

## Benchmarks y rendimiento

| Tier / voz | Parametros | WER | UTMOS | TTFA p50 | RTFx |
|---|---:|---:|---:|---:|---:|
| 9k en 1 QR | 8.979 | 11,04 % | 2,46 | no disponible | no disponible |
| en-hfc-26k | 26.435 | 4,23 % | 3,69 | no disponible | no disponible |
| heart-nano | 104.215 | 0,92 % | 3,88 | 2,1 ms | 173 |
| heart | 888.097 | 2,83 % | 4,05 | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K, al no ser un modelo de texto generativo. Tampoco se dispone de comparaciones cuantitativas frente a Piper, Kokoro o MMS en este mismo conjunto de metricas.

## Requisitos de hardware
- VRAM estimada para inferencia: 0 GB; el modelo se ejecuta en CPU, WebAssembly o microcontrolador.
- GPU recomendadas: no requiere GPU; funciona sin aceleracion grafica.
- Compatibilidad con GPU de consumo: no aplica, se ejecuta en cualquier CPU moderna y en navegador.
- Integracion en hardware embebido: ESP32-S3, RP2040 y Arduino con el runtime C99.
- Opciones de despliegue: `pip install sanotts` (Python), `sanotts-web` (npm), Home Assistant 0.12.0, GitHub Pages y playground en ampixa.com.
- Latencia y throughput: 2,1 ms de time-to-first-audio p50 y RTFx 173 en heart-nano; el resto de tiers no tiene metricas de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros por voz | Idiomas | Licencia | Despliegue | Datos de rendimiento |
|---|---:|---:|---|---|---|
| sanoTTS | 8.979 a 888.097 | 401 | GPL-3.0 (runtime MIT; pesos heredados) | CPU, WASM, microcontrolador, Home Assistant | WER 0,92 % a 11,04 %, UTMOS 2,46 a 4,05 |
| Piper | ~100k a varios millones | decenas | GPL-3.0 / pesos heredados | CPU, Raspberry Pi | no disponible en esta informacion |
| Kokoro | 82M | decenas | Apache-2.0 | CPU con PyTorch, GPU opcional | no disponible en esta informacion |
| MMS TTS (Meta) | no disponible | ~300 | CC-BY-NC-4.0 | Python, GPU recomendada | no disponible en esta informacion |

## Limitaciones y advertencias
- Licencia GPL-3.0 en el repositorio del modelo: el uso comercial exige revisar la compatibilidad de esta licencia con el producto final.
- Los pesos de cada voz heredan la licencia upstream; algunas voces de cola larga son CC-BY-NC-4.0, por lo que no se pueden usar en produccion comercial.
- El modelo no tiene capacidad de razonamiento ni tool calling; es solo un sistema de sintesis de voz.
- Riesgo de alucinacion fonetica elevado en la voz 9k (WER 11,04 %) y moderado en en-hfc-26k (WER 4,23 %), no recomendables para locucion en produccion.
- Las voces de cola larga MMS tienen calidad inferior a las voces de estudio y no se recomiendan para narracion profesional.
- La cobertura de idiomas de las voces de estudio es de 72; el resto son de cola larga con calidad heterogenea.
- Las metricas de calidad (WER, UTMOS) no estan publicadas para la mayoria de voces de los tiers superiores.
- El runtime se distribuye bajo MIT, pero las dependencias de frontend de algunas voces (espeak-ng, pinyin, pyopenjtalk, tltk) pueden tener licencias propias.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ampixa/sanoTTS
- Playground: https://ampixa.com/playground/#/sanotts
- Web demo: https://ampixa.com/sanotts/
- QR con voz 9k: https://ampixa.com/Q
- GitHub: https://github.com/Ampixa/sanoTTS
- PyPI: https://pypi.org/project/sanotts/
- npm: https://www.npmjs.com/package/sanotts-web
