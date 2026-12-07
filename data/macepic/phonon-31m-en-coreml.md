# MacEpic/phonon-31m-en-coreml

## Resumen

Phonon 31M English es un modelo de síntesis de voz (text-to-speech) desarrollado por Gradium, distribuido originalmente en formato PyTorch y exportado en esta ficha a Core ML por el usuario MacEpic para su ejecución nativa en Apple silicon. El modelo resuelve la conversión de texto a audio en inglés con un tamaño reducido de 31 millones de parámetros, lo que lo hace adecuado para inferencia en dispositivo (on-device) con latencia baja y sin dependencia de servicios en la nube.

Esta variante concreta, `MacEpic/phonon-31m-en-coreml`, empaqueta los programas Core ML (`flow-c414-t1.mlpackage`, `flow-c414-t48.mlpackage`, `mimi-c266.mlpackage`), los tensores del lado del host, el tokenizador y un conjunto de 37 voces en inglés procedentes de `gradium/phonon-voices`. El paquete se corresponde con el artefacto `phonon-31m-en-coreml.zip` de la release v0.6.0 de xn-ptts, el runtime en Swift de Gradium que se apoya en Pocket TTS de Kyutai.

La relevancia actual del modelo radica en su licencia Apache 2.0, su reducido tamaño (repo de 0,1 GB) y su integración con macOS 15 e iOS 18 sobre Apple silicon mediante el módulo Swift `PhononTTS`, lo que permite incorporar TTS de calidad en aplicaciones de escritorio y móviles sin infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS Phonon de Gradium; exportado a Core ML con programas flow y mimi) |
| Parametros totales | 31 M (según el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos exportados a Core ML; el repo indica `base_model:quantized:gradium/phonon-31m-en`) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlpackage`), safetensors (`host.safetensors`), tokenizer JSON |
| Voces incluidas | 37 voces en inglés |
| Tamaño del repo | 0,1 GB |
| Runtime | xn-ptts v0.6.0 (Swift, módulo `PhononTTS`) |
| Plataformas | macOS 15 o iOS 18 sobre Apple silicon |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original de Gradium, más allá de que se trata de un modelo TTS de 31 millones de parámetros y que el export a Core ML se compone de tres programas: dos variantes de flow (`flow-c414-t1` y `flow-c414-t48`) y un programa `mimi-c266`. El nombre `mimi` sugiere el uso de un códec neuronal de audio tipo Mimi (Kyutai) para la generación o decodificación de la forma de onda, coherente con que el runtime xn-ptts se construya sobre Pocket TTS de Kyutai.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El paquete incluye `source.json` con las revisiones exactas de origen (`gradium/phonon-31m-en@8c64b55` y `gradium/phonon-voices@da6c9ec`), lo que permite trazabilidad de los pesos, pero no aporta información sobre el proceso de entrenamiento.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto de entrada.
- Selección entre 37 voces en inglés incluidas en el paquete (`voices/`).
- Ejecución on-device en Apple silicon mediante Core ML, sin necesidad de GPU dedicada ni servicio remoto.
- Integración nativa en aplicaciones Swift a través del módulo `PhononTTS` (xn-ptts v0.6.0).
- Verificación de integridad de los archivos descargados mediante `bundle.json` (tamaño y SHA-256 por fichero).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura por voz en aplicaciones iOS y macOS: el modelo se carga con `PhononModels.download` y `Phonon.load`, permitiendo narrar texto de la interfaz o contenido de artículos sin conexión y con baja latencia al ejecutarse en el Neural Engine.
- Accesibilidad para personas con discapacidad visual: integración de TTS en lectores de pantalla o apps de asistencia, con 37 voces para ajustar el timbre al usuario y funcionamiento totalmente local.
- Asistentes de voz embebidos: generación de respuestas habladas en asistentes de escritorio o móviles que ya procesan el lenguaje de forma local, evitando enviar texto a servicios externos.
- Audiolibros y podcasts sintéticos de pequeño formato: conversión de texto a audio en pipelines de publicación, aprovechando el tamaño reducido (0,1 GB) para ejecutarse en un Mac sin infraestructura adicional.
- Prototipado rápido de interfaces de voz: gracias a la API Swift y a la descarga verificada del bundle, un desarrollador puede incorporar TTS en una app de demostración en pocas líneas de código.
- Sistemas de navegación o notificaciones habladas: anuncios de voz dinámicos en apps de mapas o domótica donde la inferencia debe ser local, determinista y con consumo de memoria contenido.
- Pruebas de regresión de audio en CI: al ser un paquete Core ML con hashes documentados, permite comparar salidas de audio entre versiones del modelo o del runtime de forma reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo se ejecuta en Apple silicon mediante Core ML, por lo que utiliza memoria unificada. Con 31 M de parámetros y un repo de 0,1 GB, el consumo de memoria es reducido, aunque no se publican cifras exactas.
- GPU recomendadas: Apple silicon (series M1, M2, M3, M4 y posteriores); no se documenta soporte para GPU NVIDIA, AMD ni CPU x86.
- Cabe en hardware de consumo: sí, en cualquier Mac o dispositivo iOS compatible con macOS 15 o iOS 18 sobre Apple silicon.
- Opciones de despliegue: runtime Swift `PhononTTS` de xn-ptts v0.6.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| Phonon 31M English (Core ML, esta ficha) | 31 M | No disponible | Inglés | Apache 2.0 | Core ML, Apple silicon |
| Phonon 31M English (original, Gradium) | 31 M | No disponible | Inglés | Apache 2.0 | Pesos PyTorch (formato no detallado) |
| Pocket TTS (Kyutai) | No disponible | No disponible | No disponible | No disponible | Runtime base sobre el que se construye xn-ptts |
| Otros TTS ligeros on-device | No disponible | No disponible | No disponible | No disponible | No disponible en la información |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan otros idiomas.
- Es un modelo TTS: no realiza comprensión de texto, razonamiento ni generación de lenguaje; su única salida es audio.
- No se publican métricas de calidad (MOS, WER, similitud de voz) ni benchmarks, lo que dificulta evaluar su fidelidad frente a alternativas.
- Riesgo de pronunciación incorrecta en nombres propios, siglas, números o texto no estándar, habitual en modelos TTS pequeños.
- Posibles sesgos acústicos y de prosodia derivados de los datos de entrenamiento y de las 37 voces incluidas, no documentados por el autor.
- Dependencia de plataforma: requiere macOS 15 o iOS 18 sobre Apple silicon y el runtime xn-ptts v0.6.0; no es portable a otras plataformas sin reexportación.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de las voces en sus repositorios originales de Gradium.
- El paquete es una exportación de terceros (MacEpic) sobre el modelo de Gradium; la responsabilidad de mantenimiento y actualizaciones recae en el exportador, no en el autor original.
- No se documentan límites de longitud de texto de entrada ni comportamiento con entradas muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MacEpic/phonon-31m-en-coreml
- Modelo base: https://huggingface.co/gradium/phonon-31m-en
- Voces: https://huggingface.co/gradium/phonon-voices
- Release de xn-ptts v0.6.0: https://github.com/gradium-ai/xn-ptts/releases/tag/v0.6.0
- Repositorio xn-ptts: https://github.com/gradium-ai/xn-ptts
- Web de Gradium: https://gradium.ai
