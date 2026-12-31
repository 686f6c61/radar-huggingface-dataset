# inioinio/kokoro-82m-coreml

## Resumen

`inioinio/kokoro-82m-coreml` es un repositorio publicado en Hugging Face por el usuario `inioinio` que, por su nomenclatura y sus etiquetas (únicamente `license:apache-2.0` y `region:us`), corresponde a una conversión a CoreML del conocido modelo de síntesis de voz Kokoro de 82 millones de parámetros. El repositorio se creó y actualizó el 31 de diciembre de 2026, cuenta con 0 descargas y 0 likes, y su model card no contiene más información que la declaración de licencia.

El interés de este tipo de publicación radica en el despliegue en dispositivos Apple: CoreML permite ejecutar el modelo de forma nativa y eficiente en el Neural Engine y la GPU de chips de la serie M y de iPhone/iPad, sin depender de frameworks de servidor. Sin embargo, la información disponible sobre esta conversión concreta es mínima: no se documenta el pipeline, los idiomas, la arquitectura, los formatos de cuantización ni el procedimiento de conversión, por lo que cualquier evaluación debe tratarse como preliminar.

La ficha siguiente recoge exclusivamente los datos verificables en la información proporcionada y marca como "no disponible" todo aquello que el autor no ha documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre del repositorio indica una conversión a CoreML del modelo Kokoro de 82M) |
| Parametros totales | 82M (según el nombre del repositorio; no confirmado en la model card) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (se infiere CoreML por el sufijo `coreml`, no documentado) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura, los datos de entrenamiento, el proceso de conversión ni si se aplicaron técnicas como cuantización o paletización de pesos para CoreML. La única información explícita es la licencia Apache 2.0 y la etiqueta de región `us`.

Por el identificador del repositorio (`kokoro-82m-coreml`) y el tamaño aproximado de 82 millones de parámetros, cabe esperar que se trate de una exportación del modelo Kokoro de síntesis de voz, pero el autor no aporta detalles sobre la versión base, el tokenizador, la tasa de muestreo del audio ni los pasos de conversión. Se recomienda tratar estos aspectos como no verificados.

## Capacidades

- No hay capacidades documentadas en la model card.
- Por el nombre del repositorio, se infiere que el propósito es la síntesis de voz (texto a audio) en formato CoreML, pero no se confirma en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponible.

## Casos de uso

- Síntesis de voz en aplicaciones iOS/macOS: si la conversión CoreML es correcta, el modelo podría integrarse en apps nativas para leer texto en local sin conexión, aprovechando el Neural Engine.
- Lectura denotificaciones y accesibilidad: conversión de texto a voz para usuarios con discapacidad visual en dispositivos Apple, con procesamiento en el dispositivo.
- Asistentes de voz offline: generación de respuestas habladas en asistentes locales que no quieren enviar texto a servicios en la nube.
- Audiolibros o podcasts generados en local: síntesis por lotes de grandes volúmenes de texto en un Mac, si el rendimiento de la conversión lo permite.
- Generación de voz para prototipos de investigación: evaluación rápida de un TTS pequeño en entornos Apple sin infraestructura de servidor.
- Pruebas de conversión de modelos: uso como caso de estudio para validar pipelines de conversión a CoreML de modelos de 82M de parámetros.

En todos los casos, la viabilidad real depende de que el repositorio incluya los pesos y la configuración de CoreML, algo que no se puede confirmar con la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible; para un modelo de 82M de parámetros, la huella típica en punto flotante de 16 bits sería de aproximadamente 164 MB, pero el formato real de los pesos no está documentado.
- GPU recomendadas: no disponible; por ser CoreML, el destino natural son chips Apple (series M, A) con Neural Engine.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: no documentadas; teóricamente CoreML en macOS/iOS y, si se dispusiera de los pesos originales, herramientas como llama.cpp u Ollama no aplicarían a un modelo de audio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inioinio/kokoro-82m-coreml | 82M (según nombre) | no disponible | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Kokoro (versión original) | 82M | no disponible | no disponible en esta ficha | no disponible en esta ficha | no disponible |
| Alternativas TTS CoreML | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La model card no documenta arquitectura, idiomas, cuantización ni formato de pesos; la evaluación técnica rigurosa no es posible con la información disponible.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- No se confirma que los archivos de pesos estén incluidos ni que la conversión CoreML sea funcional.
- No se especifican sesgos ni riesgos de alucinación del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que la obra derivada cumpla las condiciones de la licencia del modelo original Kokoro.
- Para producción, se recomienda validar la calidad del audio, la latencia y la compatibilidad con las versiones de CoreML/iOS antes de adoptar este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/inioinio/kokoro-82m-coreml
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
