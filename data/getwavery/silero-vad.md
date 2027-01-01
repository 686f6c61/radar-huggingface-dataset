# getwavery/silero-vad

## Resumen

Silero VAD es un detector de actividad de voz (VAD) desarrollado por el equipo Silero, empaquetado y convertido por el usuario getwavery en formatos GGUF y ggml para su uso en ecosistemas de inferencia local como whisper.cpp, transcribe.cpp y parakeet.cpp. El modelo resuelve el problema de identificar de forma fiable qué segmentos de un audio contienen voz humana frente a silencio, ruido o música, lo que permite segmentar audio, eliminar silencios y optimizar pipelines de reconocimiento automático del habla (ASR).

Los pesos originales han sido entrenados por el equipo Silero y no se han reentrenado; la contribución de este repositorio reside en la conversión y compatibilidad de artefactos en GGUF (versión 6.3, formatos F32 y F16) y ggml (versión 6.2.0, copia sin modificar del repositorio ggml-org/whisper-vad). El modelo pesa aproximadamente 545.282 parámetros, es extremadamente ligero y está pensado para ejecutarse en CPU o en dispositivos con recursos muy limitados, lo que permite realizar detección de voz en tiempo real incluso en entornos de borde.

La relevancia actual radica en que la mayoría de los pipelines de transcripción y asistentes de voz de código abierto requieren un VAD eficiente para evitar procesar segmentos sin voz, reducir costes computacionales y mejorar la calidad de la transcripción. Este repositorio facilita la integración en herramientas del ecosistema GGML/GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal específica para detección de actividad de voz (no detallada en la información disponible; tratamiento como VAD de Silero) |
| Parámetros totales | 545.282 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F32 (GGUF) y F16 (GGUF); versión 6.2.0 en formato ggml |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (F32 y F16) y ggml (.bin) |

## Arquitectura y entrenamiento

El repositorio contiene artefactos derivados del modelo Silero VAD versión 6.3 (convertidos a GGUF F32 y F16) y versión 6.2.0 (copia sin modificar en formato ggml). No se proporciona en la información disponible detalles sobre la arquitectura interna (capas, tipo de red, función de activación) ni sobre el corpus de entrenamiento, número de tokens o técnicas de ajuste (RLHF, DPO). Los pesos originales pertenecen al equipo Silero bajo licencia MIT; Wavery se ha limitado a realizar la conversión de formato sin reentrenar.

La innovación destacable de este repositorio es, por tanto, logística más que algorítmica: ofrecer un conversión ligera y verificada del modelo Silero VAD a GGUF para su uso directo en transcribe.cpp y parakeet.cpp, además de una versión ggml compatible con whisper.cpp, lo que amplía las opciones de despliegue en entornos locales sin necesidad de dependencias de Python ni de frameworks pesados.

## Capacidades

- Detección de actividad de voz en audio: identifica segmentos con voz humana frente a silencio, ruido o música.
- Segmentación de audio: permite dividir flujos de audio largos en intervalos útiles para transcripción.
- Integración con pipelines ASR: compatible con whisper.cpp (formato ggml v6.2.0), transcribe.cpp (GGUF F32) y parakeet.cpp (GGUF F16).
- Ejecución ligera: al contar con ~545K parámetros, puede ejecutarse en CPU y dispositivos con recursos muy limitados.
- Uso en tiempo real: adecuado para detección en streaming por su bajo coste computacional.
- No se reportan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingües en la información disponible.

## Casos de uso

- Segmentación previa a transcripción ASR: el VAD se utiliza para identificar los tramos con voz antes de pasarlos al modelo de reconocimiento, reduciendo el coste computacional y la longitud de audio procesada en whisper.cpp o transcribe.cpp.
- Eliminación de silencios en grabaciones: en aplicaciones de podcasting o grabación de reuniones, el VAD permite recortar automáticamente silencios y pausas largas antes de exportar el audio final o transcribirlo.
- Asistentes de voz en tiempo real: el bajo número de parámetros permite ejecutar detección de voz en dispositivos como Raspberry Pi o teléfonos para activar la escucha solo cuando el usuario habla.
- Pipelines de subtitulado automático: combinando el VAD con un modelo ASR, se generan marcas temporales precisas para cada intervención de voz, mejorando la alineación de subtítulos.
- Detección de habla en entornos ruidosos: se puede usar como filtro previo para descartar audio sin voz en sistemas de vigilancia o monitoreo, evitando procesar ruido ambiental.
- Integración en cadenas de procesamiento de audio en producción: al tener licencia MIT y formatos GGUF/ggml, se puede integrar en servicios basados en el ecosistema GGML sin requerir licencias adicionales ni infraestructura Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de ~545K parámetros, el consumo de memoria es mínimo (del orden de pocos megabytes en F32/F16), aunque no se proporcionan cifras exactas en la información disponible.
- GPU recomendadas: no disponible; por su tamaño, puede ejecutarse en cualquier GPU consumer o incluso en CPU.
- Compatibilidad con GPU consumer: sí, cualquier GPU consumer moderna (y modelos anteriores) puede alojarlo con holgura.
- Opciones de despliegue: whisper.cpp (formato ggml v6.2.0), transcribe.cpp (GGUF F32 v6.3), parakeet.cpp (GGUF F16 v6.3). No se mencionan otras integraciones en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| getwavery/silero-vad (este repo) | 545.282 | GGUF, ggml | MIT | Hugging Face |
| ggml-org/whisper-vad | no disponible | ggml | no disponible en la información | Hugging Face (fuente del .bin v6.2.0) |
| Silero VAD (original, snakers4) | no disponible | paquete original | MIT | GitHub / PyPI |

No se dispone de datos comparativos de rendimiento ni de otros modelos VAD en la información proporcionada.

## Limitaciones y advertencias

- No se proporciona información sobre sesgos del modelo, robustez frente a distintos idiomas o acentos, ni comportamiento en condiciones de ruido extremo.
- Riesgo de alucinación no aplicable en sentido estricto al no ser un modelo generativo, pero pueden existir falsos positivos/negativos en la detección de voz que no se documentan en la información disponible.
- Limitaciones de contexto e idioma: no disponibles; no se indica si el VAD está optimizado para un idioma concreto ni su comportamiento en audio musical.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; conviene mantener el archivo LICENSE.
- Caveat importante: los pesos de la versión 6.3 han sido convertidos por Wavery sin reentrenamiento; para producción se recomienda validar el comportamiento frente a la versión original de Silero y comprobar la compatibilidad exacta con la versión de transcribe.cpp o parakeet.cpp utilizada.
- La versión ggml 6.2.0 es una copia sin modificar de ggml-org/whisper-vad; la versión 6.3 en GGUF está en formatos F32 y F16, por lo que la elección entre ambos afecta a memoria y precisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/getwavery/silero-vad
- Silero VAD (original): https://github.com/snakers4/silero-vad
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- parakeet.cpp: https://github.com/mudler/parakeet.cpp
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- ggml-org/whisper-vad: https://huggingface.co/ggml-org/whisper-vad
