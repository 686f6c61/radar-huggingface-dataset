# byjp/piper-voices-int8

## Resumen

`byjp/piper-voices-int8` es un repositorio de conversiones a cuantización int8 de las voces del proyecto Piper, un sistema de síntesis de voz (TTS) neuronal de código abierto mantenido por Rhasspy. El autor, `byjp`, ha empaquetado las voces originales de `rhasspy/piper-voices` (revisión `8906ee338f2b6ae9049217f711d93875525f4eb6`) tras aplicarles una cuantización a 8 bits mediante el script `quantise-voices.py`, con el objetivo de reducir el tamaño de los modelos y facilitar su despliegue en entornos con recursos limitados.

El repositorio ocupa aproximadamente 0,2 GB y los pesos se distribuyen en formato ONNX, lo que permite ejecutar la inferencia con el runtime de ONNX Runtime en CPU, sin necesidad de GPU. Cada voz conserva la licencia declarada en su `MODEL_CARD` original, por lo que la licencia global figura como `other`.

Es relevante porque Piper se utiliza habitualmente para TTS local en asistentes de voz, sistemas embebidos y aplicaciones de accesibilidad, y las versiones int8 reducen el consumo de memoria y el tiempo de carga manteniendo una calidad de síntesis aceptable para muchos casos de uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz (TTS) tipo VITS, exportada a ONNX; no disponible el detalle exacto por voz |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | No disponible (heredados de las voces originales de `rhasspy/piper-voices`) |
| Licencia | other (cada voz mantiene la licencia de su `MODEL_CARD`) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado desde cero, sino conversiones de pesos ya entrenados. Las voces originales de Piper emplean arquitecturas de síntesis neuronal del tipo VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), que combinan un codificador de texto, un prior de duración y un decodificador generativo para producir audio directamente a partir del texto. El autor ha aplicado una cuantización a int8 sobre los pesos exportados a ONNX, lo que reduce el tamaño en disco y la memoria en tiempo de inferencia.

No se dispone de información sobre el dataset de entrenamiento original, el número de tokens o pasos, ni sobre procesos de ajuste fino o alineación. Tampoco se detalla el método exacto de cuantización (por ejemplo, cuantización dinámica o estática de pesos y activaciones) más allá de la referencia al script `quantise-voices.py`.

## Capacidades

- Síntesis de voz (texto a audio) a partir de texto de entrada, usando las voces incluidas en el repositorio.
- Ejecución en CPU mediante ONNX Runtime, sin requerir GPU.
- Compatibilidad con el ecosistema Piper para integrar las voces en pipelines de TTS locales.
- Soporte multilingüe dependiente de las voces originales incluidas (no se detalla la lista en la información disponible).
- No incluye capacidades de generación de texto, razonamiento, código, visión ni tool calling, al tratarse de un modelo de TTS.
- No se documentan modos especiales como thinking mode, audio de entrada o agentes.

## Casos de uso

- Asistentes de voz locales: el modelo permite generar respuestas habladas en un asistente doméstico (por ejemplo, Home Assistant) ejecutándose en CPU, gracias a que los pesos int8 en ONNX reducen el consumo de memoria y permiten correr en dispositivos como Raspberry Pi.
- Sistemas embebidos y edge computing: la cuantización int8 y el formato ONNX facilitan desplegar TTS en dispositivos con RAM limitada, sin depender de servicios en la nube.
- Accesibilidad: lectura en voz alta de textos, notificaciones o contenidos web para usuarios con discapacidad visual, ejecutándose de forma local y sin conexión.
- Automatización de atención telefónica o IVR: generación de mensajes pregrabados dinámicamente a partir de plantillas de texto, con latencia baja al ejecutarse en CPU.
- Generación de audiolibros y contenidos narrados: síntesis por lotes de textos largos usando las voces disponibles, aprovechando el menor tamaño de los modelos int8 para procesar múltiples voces en un mismo servidor.
- Pruebas y prototipado de pipelines de voz: integración en flujos de desarrollo de aplicaciones de voz (por ejemplo, con el runtime de Piper) para validar la calidad de síntesis antes de elegir voces definitivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en GPU; el repositorio está pensado para ejecución en CPU con ONNX Runtime.
- GPU recomendadas: no disponibles; no se requiere GPU.
- Cabe en consumer GPU: sí, aunque su uso típico es en CPU; el tamaño total del repositorio es de aproximadamente 0,2 GB, por lo que cada voz individual ocupa una fracción de esa cifra.
- Opciones de despliegue: ONNX Runtime; el ecosistema Piper (por ejemplo, el servidor HTTP de Piper o la integración con Home Assistant) para cargar las voces exportadas a ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `byjp/piper-voices-int8` | TTS (voces Piper cuantizadas int8) | ~0,2 GB (repo completo) | No aplica | other (por voz) | Hugging Face |
| `rhasspy/piper-voices` | TTS (voces Piper originales) | No disponible | No aplica | Por voz (ver `MODEL_CARD`) | Hugging Face |
| Coqui TTS / XTTS | TTS neuronal | No disponible | No aplica | MPL-2.0 / otras según modelo | GitHub / Hugging Face |

La comparativa detallada con alternativas concretas (por ejemplo, voces de Coqui o modelos TTS de otros proyectos) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La licencia global es `other` y cada voz mantiene la licencia indicada en su `MODEL_CARD` original; es necesario revisar la licencia de cada voz antes de usarla en producción o con fines comerciales.
- Al ser una cuantización int8, puede producirse una pérdida de calidad en la síntesis respecto a las voces originales en punto flotante; no se documenta el grado de degradación.
- No se detalla la lista de idiomas ni de voces incluidas en el repositorio, por lo que el soporte multilingüe depende de las voces heredadas de `rhasspy/piper-voices`.
- No hay información sobre sesgos, calidad subjetiva (MOS) ni evaluación perceptual de las voces cuantizadas.
- El repositorio no incluye código de inferencia propio; depende del ecosistema Piper y de ONNX Runtime para funcionar.
- No se documentan requisitos de versiones de ONNX Runtime ni compatibilidad con versiones concretas de Piper.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/byjp/piper-voices-int8
- Voces originales de Piper: https://huggingface.co/rhasspy/piper-voices
- Proyecto Piper (Rhasspy): https://github.com/rhasspy/piper
