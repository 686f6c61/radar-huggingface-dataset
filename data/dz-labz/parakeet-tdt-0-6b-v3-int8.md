# DZ-Labz/parakeet-tdt-0.6b-v3-int8

## Resumen

Parakeet TDT 0.6B v3 (int8, sherpa-onnx) es una réplica byte a byte del export cuantizado a int8 del modelo de reconocimiento automático del habla (ASR) Parakeet TDT 0.6B v3 de NVIDIA, empaquetado en formato ONNX para su uso con la librería sherpa-onnx. No se trata de un modelo nuevo ni de un reentrenamiento: el autor, DZ-Labz, distribuye sin modificaciones los ficheros generados por el proyecto k2-fsa/sherpa-onnx a partir del modelo original de NVIDIA, con el objetivo de servir como artefacto de distribución verificado para la aplicación Scribbler Mac, que realiza transcripción en dispositivo.

El modelo resuelve el problema de la transcripción de voz a texto ejecutable localmente, sin dependencia de servicios en la nube, gracias a su reducido tamaño (0,6 mil millones de parámetros) y a la cuantización int8, que reduce el peso del repositorio a aproximadamente 0,7 GB. La arquitectura subyacente es un modelo FastConformer con decodificación TDT (Token-and-Duration Transducer), una variante de transducer que predice conjuntamente tokens y duraciones, lo que acelera la decodificación frente a los transducers clásicos.

Su relevancia actual radica en que ofrece una vía práctica para integrar ASR de calidad en aplicaciones de escritorio y dispositivos con recursos limitados, con licencia CC-BY-4.0 y artefactos ONNX listos para sherpa-onnx. Al ser una copia de un export de terceros, su interés es fundamentalmente de despliegue y verificación de integridad, no de investigación sobre el modelo en sí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer), exportada a ONNX |
| Parametros totales | 0,6 mil millones (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (encoder, decoder y joiner en ONNX int8) |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX int8 (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx) mas tokens.txt |

## Arquitectura y entrenamiento

El modelo base es Parakeet TDT 0.6B v3 de NVIDIA, un sistema ASR basado en FastConformer, una variante eficiente del encoder Conformer que reduce el coste computacional mediante submuestreo de las representaciones acústicas. Sobre el encoder se sitúa un decodificador de tipo TDT (Token-and-Duration Transducer), que en cada paso predice tanto el siguiente token como su duración, lo que permite emitir varios tokens por paso y acelerar la inferencia frente a los transducers convencionales.

Esta ficha corresponde exclusivamente al export int8 en ONNX realizado por el proyecto k2-fsa/sherpa-onnx y replicado por DZ-Labz. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones adicionales más allá de las propias del modelo original de NVIDIA. El autor declara explícitamente que no se han realizado cambios en los ficheros respecto al export de referencia, y proporciona los hashes SHA-256 de cada artefacto para verificación de integridad.

## Capacidades

- Reconocimiento automático del habla (voz a texto) mediante un pipeline encoder-decoder-joiner en ONNX.
- Decodificación TDT, que predice tokens y duraciones conjuntamente para reducir el número de pasos de decodificación.
- Ejecución en dispositivo mediante sherpa-onnx, sin necesidad de GPU dedicada ni servicios externos.
- Distribución de artefactos verificables: el repositorio incluye hashes SHA-256 de cada fichero para comprobar integridad antes de la instalación.
- Integración con aplicaciones de escritorio: el modelo se usa en la app Scribbler Mac para transcripción local.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplicable (modelo ASR).
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio de entrada más allá de ASR): no disponible.

## Casos de uso

- Transcripción en dispositivo en aplicaciones de escritorio: el modelo se integra mediante sherpa-onnx en apps como Scribbler Mac para convertir audio en texto sin enviar datos a la nube, lo que resulta adecuado por su tamaño reducido (0,7 GB) y su formato ONNX int8.
- Notas de voz y reuniones: transcripción local de grabaciones de reuniones o dictado, aprovechando la ejecución offline para preservar la privacidad del contenido.
- Subtitulado y generación de actas: uso del modelo como motor ASR en pipelines que convierten audio en transcripciones que después se procesan para generar subtítulos o resúmenes.
- Asistentes de voz locales: integración en asistentes de escritorio que necesitan reconocimiento de voz de baja latencia sin conexión.
- Procesamiento por lotes de archivos de audio: al ser un export ONNX, puede ejecutarse en servidores con sherpa-onnx para transcribir lotes de audio de forma económica.
- Verificación de integridad en distribución de software: el repositorio sirve como artefacto de referencia con hashes SHA-256, útil para equipos que necesitan garantizar que el modelo instalado es idéntico al auditado.
- Prototipado de aplicaciones de voz: desarrolladores que quieren probar ASR local rápidamente pueden usar este export con sherpa-onnx sin entrenar ni convertir el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con cuantización int8 y 0,6 mil millones de parámetros, el peso del modelo es de aproximadamente 0,7 GB, por lo que la memoria necesaria es reducida.
- GPU recomendadas: no disponible. Al ejecutarse mediante sherpa-onnx, el modelo está pensado para inferencia en CPU y en dispositivos de recursos limitados.
- ¿Cabe en GPU de consumo? Sí, por tamaño (0,7 GB en int8) cabe holgadamente en cualquier GPU de consumo, aunque la información no especifica requisitos concretos.
- Opciones de despliegue: sherpa-onnx (librería indicada en el repositorio); otros runtimes ONNX no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DZ-Labz/parakeet-tdt-0.6b-v3-int8 | 0,6 mil millones (aprox.) | no disponible | ONNX int8 | CC-BY-4.0 | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 mil millones (aprox.) | no disponible | no disponible | CC-BY-4.0 (segun el modelo base) | Hugging Face |
| csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8 | 0,6 mil millones (aprox.) | no disponible | ONNX int8 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. Las tres referencias corresponden al mismo modelo base en distintos formatos o empaquetados.

## Limitaciones y advertencias

- Es una copia byte a byte de un export de terceros (k2-fsa/sherpa-onnx); no aporta mejoras ni cambios respecto al original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni validación externa.
- No se dispone de información sobre idiomas soportados, sesgos, tasas de alucinación ni comportamiento en dominios acústicos difíciles.
- Al ser un modelo ASR, puede producir transcripciones erróneas en audio con ruido, acentos marcados o vocabulario técnico; no hay datos publicados que cuantifiquen estos errores.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario conservar la atribución a NVIDIA y al proyecto sherpa-onnx.
- Depende de la librería sherpa-onnx y del formato ONNX; la compatibilidad con otros runtimes no está confirmada.
- La fecha de creación indicada (2026-12-03) es posterior a la fecha actual; conviene verificar la vigencia del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DZ-Labz/parakeet-tdt-0.6b-v3-int8
- Modelo base de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Export de referencia de sherpa-onnx: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8
