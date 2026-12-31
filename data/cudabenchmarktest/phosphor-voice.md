# cudabenchmarktest/phosphor-voice

## Resumen

Phosphor Voice es un checkpoint acústico de síntesis de voz (pipeline `audio-to-audio`) derivado del modelo base `adventists-ai/Sophon-Realtime-4B-E2E` y publicado por el usuario `cudabenchmarktest` el 22 de diciembre de 2026. Se trata de un componente aislado: contiene únicamente los pesos acústicos E2 fusionados, la configuración correspondiente y metadatos de reproducibilidad, y no incluye el resto de la pila de voz (Talker, HiFT y condicionamiento de voz), que debe aportarse desde el bundle completo Phosphor.

El problema que resuelve es el rendering de voz en el stack Phosphor: el checkpoint acústico recibe texto público y produce audio especulativo, que se retiene hasta que la pila de decisión (un "Thinker" local de 9B en los experimentos de duplex grafting) admite el turno. La selección de herramientas y los argumentos permanecen en el canal de tools, y la respuesta tras el resultado de una herramienta se emite como un segmento hablado nuevo.

Es relevante por su enfoque de duplex grafting: el protocolo Sophon de turnos puntúa cuatro estados posibles de turno en la etapa cero, y la implementación aplica umbrales del checkpoint a esa distribución para decidir cuándo se puede hablar. El modelo tiene 793.452.961 parámetros de pesos completos según los metadatos del Hub, un tamaño de repositorio de 3,2 GB y 91 descargas; no declara idiomas soportados ni longitud de contexto.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoint acústico de síntesis de voz; el modelo base Sophon-Realtime-4B-E2E no detalla arquitectura en la información disponible) |
| Parametros totales | 793.452.961 (según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | `other` (`component-terms`), enlace a LICENSE.md del repositorio Phosphor |
| Formato de pesos | safetensors (`model.safetensors`; tamaño del checkpoint acústico: 3.173.884.452 bytes, SHA-256 `4f094c2a1f0190eb3fd33a338a9c559c556d13e52c714149f8806a55223fe5e3`) |

## Arquitectura y entrenamiento

La información disponible describe el checkpoint como el "operator-approved native E2 acoustic checkpoint" del 17 de diciembre de 2026, con los pesos E2 fusionados y la configuración E2 coincidente. En los experimentos de grafting con Thinkers de 9B y 35B se cambió la interfaz acústica hacia el Thinker, reutilizando exactamente estos pesos E2. La pila completa incluye un Talker Sophon original, HiFT, un embedding de voz, configuración de runtime y una torre de voz de entrada separada; el paquete aislado solo aporta el decodificador acústico y su configuración.

El entrenamiento del modelo base no se detalla (no se indican número de tokens, composición del dataset ni uso de RLHF o DPO). Sí se documenta un mecanismo de turnos: el protocolo Sophon de turnos (`duplex.py`) pide a la etapa cero un token y puntúa cuatro estados posibles de turno; la implementación de "floor" de Phosphor aplica los umbrales del checkpoint a esa distribución. El profesor original de 4B proporcionaba probabilidades de turno archivadas durante el entrenamiento, y cada Thinker objetivo responde ahora la pregunta de cuatro opciones de turno y genera sus propias respuestas. La guía de timing mide las rutas completas de replay.

## Capacidades

- Síntesis de voz (speech-synthesis) con el decodificador acústico E2: generación de audio a partir de texto público.
- Speech especulativo: el harness puede preparar un primer bloque de voz privado mientras la decisión de turno está pendiente.
- Integración con tool calling: los nombres y argumentos de las funciones se mantienen en el canal de tools y son separados de los campos hablados; la primera llamada lleva un acuse de voz corto en un campo propio.
- Soporte de turnos duplex: la decisión de aceptar el turno se toma con los umbrales del checkpoint sobre cuatro estados; la entrada reanudada invalida el draft.
- Emisión de segmentos hablados tras el resultado de una herramienta.
- No se documentan capacidades multilingües, visión, audio de entrada o modo "thinking" en la información disponible.

## Casos de uso

- Asistentes de voz locales con respuesta inmediata: el checkpoint permite renderizar un acuse de apertura privado mientras el Thinker decide, y solo se emite playback cuando el turno se admite.
- Integración con herramientas y agentes: en la pila Phosphor, las llamadas a función se mantienen en el canal de tools y el resultado se comunica como un nuevo segmento de voz, lo que permite flujos multi-paso hablados.
- Duplex grafting con Thinkers de 9B y 35B: reutilizar estos pesos E2 como interfaz acústica de modelos de decisión más grandes en experimentos de tiempo real.
- Replay y verificación de audio: el checkpoint permite comparar PCM y mel de forma exacta en los 280 casos de evaluación, útil como referencia de regresión.
- Aplicaciones de voz embebidas con control de "floor": el protocolo de turnos con umbrales permite decidir cuándo corresponde hablar y evitar intervenciones prematuras durante la captura.
- Estudio de arquitecturas de voz en tiempo real: como componente acústico aislado con hashes y configuración, sirve para reproducir experimentos de duplex sin arrastrar el resto del bundle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Como dato de verificación, el checkpoint reporta coincidencia exacta de PCM y mel con el replay de producción original en los 280 casos de evaluación; no se ofrecen cifras de WER, MOS ni latencias medidas en la model card.

## Requisitos de hardware

- No se indican requisitos de VRAM en la información disponible.
- El checkpoint acústico pesa 3,17 GB en bytes; el repositorio completo, 3,2 GB. Con 793 millones de parámetros totales, la inferencia en fp16 requeriría del orden de 1,6-3,2 GB de VRAM añadidos a la sobrecarga del runtime, aunque esto no está confirmado por el autor.
- GPU recomendadas: no disponibles. El stack se ejecuta en local (Phosphor Harness 0.4.150); no se especifican modelos de GPU.
- Opciones de despliegue: Phosphor Harness (`phosphor-harness`), con runtime `sophon_runtime.py` de `fine_tuning_suite`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la guía de grafting incluye una tabla de timing de rutas completas de replay, pero su contenido no está en la información proporcionada.

## Comparativa con modelos similares

No disponible.

## Limitaciones y advertencias

- Es un componente parcial: requiere el Talker, HiFT y el condicionamiento de voz del bundle completo Phosphor; por sí solo no produce voz funcional.
- La licencia es `component-terms` con enlace a los términos en el repositorio Phosphor; no se detallan las restricciones de uso comercial, por lo que hay que revisar LICENSE.md antes de producción.
- No se declaran idiomas soportados; las capacidades multilingües no están verificadas.
- Es un experimento de duplex grafting. El paquete de voz no contiene nuevos pesos de decisión; la selección de herramientas ocurre en el Thinker local de 9B.
- Las métricas exactas de PCM y mel se refieren al checkpoint acústico original, no a los grafts completo.
- El modelo tiene 0 likes y 91 descargas, y no se ofrecen benchmarks públicos de calidad de voz; el riesgo de degradar el audio fuera de los 280 casos evaluados no está cuantificado.
- Hay que usar los hashes del lock para emparejar el stack de voz correcto; una combinación incorrecta puede producir salida inválida.
- No hay evidencia sobre sesgos ni riesgo de alucinación en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/cudabenchmarktest/phosphor-voice
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-E2E
- Phosphor: https://huggingface.co/cudabenchmarktest/Phosphor/tree/855bddee8638207b4e7805592d2f6742f54a8790
- Phosphor-Prism: https://huggingface.co/cudabenchmarktest/Phosphor-Prism/tree/cb9f26d60cfe78211d2ca7c6b467f52a2d50c781
- Licencia: https://huggingface.co/cudabenchmarktest/Phosphor/blob/855bddee8638207b4e7805592d2f6742f54a8790/LICENSE.md
- Evaluación del release: https://huggingface.co/cudabenchmarktest/Phosphor/blob/855bddee8638207b4e7805592d2f6742f54a8790/speech/checkpoints/2026-12-17-provider-rich/checkpoint.json
- Phosphor Harness 0.4.150: https://www.npmjs.com/package/phosphor-harness/v/0.4.150
- Speech runtime: https://github.com/robit-man/fine_tuning_suite/blob/25e7d5bffccad192c66ae7bec39034b3623ccdba/training_suite/sophon_runtime.py
- Guía del runtime local: https://github.com/robit-man/phosphor-harness/blob/f4731cb35fbc0dc025c2a1f8cecd2e64c5252fc1/README.md#spoken-tasks-and-system-message
- Protocolo Sophon de turnos: https://github.com/adventists-ai/sophon-realtime/blob/2eddefbdee84fe32e4b27b8c1b67b5e3af0e68b6/e2e/plugin/sophon_realtime/duplex.py
- Implementación del floor de Phosphor: https://github.com/robit-man/fine_tuning_suite/blob/25e7d5bffccad192c66ae7bec39034b3623ccdba/training_suite/sophon_model_floor.py
- HARNESS.md (hashes de runtime y componentes): https://huggingface.co/cudabenchmarktest/phosphor-voice/blob/main/HARNESS.md
- Guía de grafting: https://huggingface.co/cudabenchmarktest/phosphor-voice/blob/main/GRAFTING.md
- Despliegue y verificación: https://huggingface.co/cudabenchmarktest/phosphor-voice/blob/main/DUPLEX_RELEASE.md
- Lock de pesos y evaluación: https://huggingface.co/cudabenchmarktest/phosphor-voice/blob/main/DUPLEX_GRAFT_LOCK.json
- Código fuente de Phosphor-Prism: https://github.com/robit-man/fine_tuning_suite/tree/19c8baf6986f2e928487c011d0a9d9d8a4eda650/experiments/phosphor-prism
- Repositorio Phosphor Harness: https://github.com/robit-man/phosphor-harness
