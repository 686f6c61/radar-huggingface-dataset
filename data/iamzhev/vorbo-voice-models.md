# iamzhev/vorbo-voice-models

## Resumen

Vorbo voice models es un repositorio de distribución que contiene una copia empaquetada del modelo de voz en dispositivo de la aplicación Vorbo para iOS. No se trata de un modelo entrenado por el autor del repositorio (iamzhev), sino de un artefacto derivado: una exportación a CoreML en FP16 del modelo Supertonic 3 de Supertone Inc., redistribuida para que la descarga de la app no dependa de otros repositorios. El peso real del sistema recae en Supertonic 3, un modelo de texto a voz (TTS) orientado a inferencia local.

El paquete incluye cuatro grafos compilados a formato `.mlmodelc`, los ficheros de configuración `tts.json` y `unicode_indexer.json`, diez estilos de voz y los documentos de licencia y atribución, todo empaquetado como un archivo Apple LZFSE. El repositorio ocupa 0,3 GB y declara soporte para diez idiomas (inglés, español, francés, italiano, portugués, alemán, japonés, coreano y ruso).

Su relevancia es acotada pero concreta: sirve como referencia de despliegue de TTS en el ecosistema Apple (CoreML) y como ejemplo de redistribución de pesos bajo una licencia OpenRAIL-M con restricciones de uso. Para un desarrollador que evalúe TTS local en iOS, es un punto de partida útil; para quien busque un modelo entrenado desde cero o con benchmarks publicados, la información disponible es mínima.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (exportación CoreML con cuatro grafos compilados; arquitectura interna de Supertonic 3 no detallada) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 (CoreML); no se documentan otras variantes en este repositorio |
| Idiomas soportados | en, es, fr, it, pt, de, ja, ko, ru |
| Licencia | BigScience OpenRAIL-M |
| Formato de pesos | CoreML (`.mlmodelc`), empaquetado en archivo Apple LZFSE (`.aar`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de Supertonic 3. Lo que sí se documenta es el proceso de exportación: los pesos originales provienen de `Supertone/supertonic-3`, pasan por una exportación a CoreML FP16 publicada en `aufklarer/Supertonic-3-CoreML-FP16` (revisión `2e5aa113851b85195fb694aae1d62cd640365f6b`) y se compilan a cuatro grafos `.mlmodelc`. Este formato es el que emplea CoreML para ejecutar modelos en el Neural Engine y la GPU de dispositivos Apple, lo que confirma que el objetivo es inferencia en dispositivo, no en servidor.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste fino por estilo. Tampoco se detalla si el modelo emplea un vocoder separado, un enfoque de difusión o un decoder autorregresivo. Los diez estilos de voz incluidos sugieren un condicionamiento por speaker embedding o por tokens de estilo, pero es una inferencia, no un dato documentado. El fichero `unicode_indexer.json` apunta a un tokenizador basado en puntos de código Unicode, habitual en TTS multilingüe para cubrir alfabetos latinos, cirílicos, japoneses y coreanos.

## Capacidades

- Síntesis de voz (texto a voz) en diez idiomas: inglés, español, francés, italiano, portugués, alemán, japonés, coreano y ruso.
- Diez estilos de voz predefinidos incluidos en el paquete.
- Inferencia en dispositivo mediante CoreML, con ejecución sobre Neural Engine y GPU de Apple.
- Empaquetado autocontenido: configuración (`tts.json`), indexador Unicode y grafos compilados en un único archivo.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo de voz, no un LLM.
- No se documentan capacidades de clonación de voz, control de prosodia por emoción ni SSML.
- El habla generada es sintética y así debe declararse según la model card.

## Casos de uso

- Síntesis de voz en aplicaciones iOS: el paquete CoreML está pensado para integrarse directamente en una app Apple, con inferencia local y sin llamadas a servidor, lo que reduce latencia y evita enviar texto del usuario a terceros.
- Lectura de contenido accesible: convertir artículos, correos o notificaciones en audio para usuarios con discapacidad visual, aprovechando los diez idiomas y los estilos de voz incluidos.
- Asistentes de voz sin conexión: un asistente embebido que funcione en modo avión o en redes intermitentes, ya que el modelo se ejecuta en el dispositivo y no depende de conectividad.
- Aprendizaje de idiomas: reproducción de frases en los diez idiomas soportados con distintas voces, útil para practicar pronunciación y comprensión auditiva.
- Audiolibros y podcasts generados: narración de textos largos con selección de estilo de voz, siempre que se respeten las restricciones de la licencia OpenRAIL-M sobre el contenido generado.
- Prototipado de interfaces conversacionales: validar flujos de voz en un producto antes de invertir en infraestructura de TTS en la nube, usando el paquete como dependencia local.
- Distribución de artefactos en apps: el propio caso del repositorio, servir como espejo de pesos para que la descarga de una app no dependa de repositorios de terceros ni sufra caídas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad de síntesis (MOS, CMOS), latencia, throughput ni comparaciones con otros sistemas TTS.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 0,3 GB; el paquete descomprimido requerirá espacio adicional en el dispositivo.
- VRAM: no aplica en el sentido tradicional; el modelo se ejecuta en hardware Apple (Neural Engine y GPU integrada) mediante CoreML.
- GPU recomendadas: no disponible. El formato CoreML está orientado a chips Apple (A-series y M-series); no se documenta compatibilidad con CUDA ni con GPUs de NVIDIA o AMD.
- ¿Cabe en hardware de consumo? Sí, por diseño: es un modelo de app iOS. No se especifican los modelos de iPhone o iPad mínimos compatibles.
- Opciones de despliegue: CoreML en iOS/iPadOS/macOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vorbo voice models (Supertonic 3 CoreML FP16) | TTS en dispositivo | 10 | CoreML | BigScience OpenRAIL-M | Hugging Face |
| Supertonic 3 (Supertone) | TTS (pesos originales) | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas TTS comerciales (p. ej. servicios en la nube) | TTS en servidor | variable | API | propietaria | servicios de pago |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas concretas. La comparación relevante es de formato y despliegue: este paquete es una exportación CoreML de un modelo de terceros, no un modelo independiente.

## Limitaciones y advertencias

- Es un artefacto de redistribución, no un modelo entrenado por el autor del repositorio; los méritos y defectos del sistema corresponden a Supertonic 3.
- La licencia BigScience OpenRAIL-M incluye restricciones de uso (Attachment A) que se aplican tanto al modelo como al habla que genera; es obligatorio revisarlas antes de cualquier uso comercial o de distribución del audio.
- El habla producida es sintética y debe identificarse como tal; la model card lo exige explícitamente.
- Solo funciona en el ecosistema Apple (CoreML); no es portable a entornos Linux con GPU NVIDIA sin una reexportación.
- No se documentan sesgos, tasas de alucinación ni calidad por idioma; la cobertura de diez idiomas no garantiza calidad homogénea en todos ellos.
- No hay benchmarks ni evaluaciones de calidad publicadas en la información disponible, lo que dificulta una comparación objetiva.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento activo.
- Los pesos están fijados a una revisión concreta del export CoreML; actualizaciones del modelo original no se reflejarán automáticamente.
- No se documentan requisitos mínimos de hardware Apple ni versiones de iOS compatibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iamzhev/vorbo-voice-models
- Export CoreML de referencia: https://huggingface.co/aufklarer/Supertonic-3-CoreML-FP16
- Modelo original: https://huggingface.co/Supertone/supertonic-3
