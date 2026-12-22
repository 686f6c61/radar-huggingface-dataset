# mauroneto/cohere-transcribe-2.0-nano-coreml

## Resumen

`mauroneto/cohere-transcribe-2.0-nano-coreml` es un espejo (mirror) de `FluidInference/cohere-transcribe-2.0-nano-coreml`, la conversión a Core ML del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0-nano` desarrollado por Cohere y Cohere Labs. El modelo original está entrenado para transcripción de voz multilingüe en 14 idiomas, y esta versión ha sido convertida a formato Core ML (pesos en 8 y 16 bits) por FluidInference para ejecución en dispositivo (on-device) en el ecosistema Apple.

El repositorio existe únicamente como copia fija de una revisión concreta (`e7abe35295a4d6e7cea3d8c81655f7223f10b31f`) para que una aplicación pueda descargar el modelo desde una revisión estable y siempre disponible. No es una publicación oficial ni de Cohere ni de FluidInference, y no se ha realizado ningún entrenamiento, cuantización ni conversión adicional: los archivos son idénticos a los del repositorio fuente.

El paquete incluye un encoder, un decoder con caché externa y una cabeza de alineamiento (`cohere_alignment_head`) que permite obtener marcas de tiempo por palabra. Se ejecuta con la librería FluidAudio 0.18.7 (`CoherePipeline`, modelo `.transcribe2Nano`). La licencia es Apache 2.0, la misma del modelo original y de la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (conversión Core ML del modelo Cohere Transcribe 2.0 Nano) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (q8) y 16 bits (f16) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlmodelc`), con encoder, decoder y alignment head separados |

## Arquitectura y entrenamiento

La información disponible indica que se trata de una conversión Core ML del modelo `CohereLabs/cohere-transcribe-2.0-nano`, que sigue un esquema encoder-decoder para reconocimiento automático del habla. El paquete Core ML separa el modelo en tres componentes: `cohere_encoder_v3.mlmodelc` (encoder con pesos de 8 bits), `cohere_decoder_cache_external_v4.mlmodelc` (decoder con caché externa) y `cohere_alignment_head.mlmodelc` (cabeza de alineamiento para obtener el tiempo de cada palabra), acompañados de `alignment_tokenizer.json` y `vocab.json`.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del modelo original más allá de la propia conversión a Core ML y la inclusión de la cabeza de alineamiento para marcas de tiempo a nivel de palabra. Este repositorio no ha realizado entrenamiento ni cuantización: es una copia byte a byte del repositorio de FluidInference.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Transcripción con marcas de tiempo por palabra gracias al alignment head incluido.
- Ejecución on-device en plataformas Apple mediante Core ML, sin necesidad de conexión a red ni de GPU dedicada.
- Dos variantes de precisión: q8 (8 bits) y f16 (16 bits), para ajustar el equilibrio entre tamaño y precisión.
- Integración con FluidAudio 0.18.7 a través de `CoherePipeline` con el modelo `.transcribe2Nano`.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones en dispositivo: la inclusión de la cabeza de alineamiento permite generar actas con marcas de tiempo por palabra sin enviar audio a la nube, lo que resulta adecuado para aplicaciones de notas de voz en macOS o iOS.
- Subtitulado de vídeo: las marcas de tiempo por palabra facilitan la generación de subtítulos sincronizados en 14 idiomas, útil en editores de vídeo o pipelines de postproducción que corren localmente.
- Dictado en aplicaciones de productividad: integrado mediante FluidAudio en apps nativas Apple, el modelo permite dictado multilingüe offline con latencia baja al ejecutarse en el dispositivo.
- Atención al cliente con transcripción local: para centros de contacto que necesitan transcribir llamadas por motivos de privacidad o cumplimiento normativo, la ejecución on-device evita el envío de audio a servidores externos.
- Accesibilidad: transcripción en tiempo real de conversaciones para personas con discapacidad auditiva en aplicaciones móviles, aprovechando el soporte de 14 idiomas y la ejecución local.
- Archivado y búsqueda de audio: transcripción por lotes de grabaciones (podcasts, entrevistas, notas de voz) para indexar y buscar contenido textual, con marcas de tiempo que permiten saltar al fragmento exacto.
- Investigación en ASR multilingüe: como punto de partida para experimentos con modelos Core ML en entornos Apple, comparando precisión entre las variantes q8 y f16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio fuente (`README.fluidinference.md`) menciona que contiene datos de precisión y velocidad, pero esos valores no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio completo ocupa 1,5 GB y el subconjunto para transcripción on-device con marcas de tiempo ocupa aproximadamente 585 MB (variante q8), lo que da una idea del espacio en disco necesario.
- GPU recomendadas: al ser Core ML, está diseñado para ejecutarse en el Neural Engine y la GPU integrada de chips Apple (serie M y A). No se especifican requisitos de GPU dedicada NVIDIA o AMD.
- Cabe en hardware consumer: sí, en equipos Apple con Neural Engine; el tamaño de ~585 MB en q8 es compatible con dispositivos móviles y portátiles.
- Opciones de despliegue: Core ML nativo en macOS/iOS, a través de FluidAudio 0.18.7 (`CoherePipeline`, modelo `.transcribe2Nano`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato es Core ML y la tarea es ASR.
- Latencia y throughput estimados: no disponible en la información proporcionada; la model card del repositorio fuente indica que contiene datos de velocidad, pero no se han incluido aquí.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano-coreml (este repo) | no disponible | no disponible | Apache 2.0 | Core ML (q8, f16) | Mirror de FluidInference; 14 idiomas; alignment head |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | Apache 2.0 | no disponible | Modelo original de Cohere Labs |
| FluidInference/cohere-transcribe-2.0-nano-coreml | no disponible | no disponible | Apache 2.0 | Core ML | Repositorio fuente, mantenido y actualizado |

## Limitaciones y advertencias

- El modelo no es un dispositivo médico y no ha sido validado para uso clínico; puede cometer errores, incluyendo palabras y números incorrectos u omitidos. Cualquier transcripción debe revisarse antes de confiar en ella.
- Este repositorio es un mirror no oficial: no es una publicación de Cohere ni de FluidInference. Para uso general se recomienda el repositorio de FluidInference, que se mantiene actualizado.
- Al ser una copia fija de una revisión concreta, no recibirá actualizaciones ni correcciones de errores del modelo original.
- No se dispone de información sobre sesgos conocidos, tasas de alucinación ni limitaciones específicas de contexto o idioma más allá de los 14 idiomas listados.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo original de Cohere Labs por si existieran condiciones adicionales no reflejadas en esta ficha.
- El despliegue está restringido al ecosistema Core ML (Apple); no es directamente utilizable en entornos Linux o Windows sin herramientas de conversión adicionales.
- No se han publicado datos de precisión ni velocidad en la información disponible, por lo que no es posible evaluar el rendimiento real frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mauroneto/cohere-transcribe-2.0-nano-coreml
- Repositorio fuente (FluidInference): https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml
- Modelo original (Cohere Labs): https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Librería FluidAudio: https://github.com/FluidInference/FluidAudio
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
