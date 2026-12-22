# gelatina-stream/gelatina-models

## Resumen

`gelatina-stream/gelatina-models` no es un modelo único, sino un repositorio agregador de 2,9 GB que empaqueta las copias de modelos abiertos que la extensión de navegador Gelatina descarga en su primera ejecución. El repositorio lo mantiene el proyecto gelatina-stream y reúne, en formato ONNX, componentes de traducción, reconocimiento automático de voz (ASR), síntesis de voz (TTS) y verificación de hablante, cada uno con su propia licencia.

Los componentes incluidos son los modelos de traducción de Firefox Translations (Mozilla, MPL-2.0), conversiones ONNX de Whisper base y small de OpenAI (MIT), versiones modificadas por Gelatina de Whisper base y large-v3-turbo (MIT), Supertonic 2 para TTS (OpenRAIL-M) y WeSpeaker ResNet34 para embeddings de voz (CC BY 4.0). El pipeline declarado en Hugging Face es `translation`, aunque el repositorio cubre además ASR y TTS.

Su relevancia es logística más que algorítmica: sirve como espejo reproducible y offline de un conjunto de modelos pequeños orientados a ejecución local en el navegador, con modificaciones concretas en los grafos ONNX de Whisper para aceptar audio de menos de 30 segundos y reducir el coste de las operaciones de atención.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Varias: transformer encoder-decoder (Whisper, Firefox Translations), TTS neuronal (Supertonic 2), red convolucional ResNet34 con embeddings (WeSpeaker) |
| Parámetros totales | No disponible (agregado de varios modelos; Whisper base ~74 M, Whisper small ~244 M, Whisper large-v3-turbo ~809 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (en Whisper, ventana de audio de 30 s; las variantes de Gelatina aceptan menos de 30 s) |
| Tipos de cuantización | ONNX en FP32, FP16 (Supertonic 2 convertido a half precision) y productos 4-bit con enteros de 8 bits en la atención de `whisper-large-v3-turbo` |
| Idiomas soportados | No disponible (Whisper es multilingüe; Firefox Translations cubre varios pares de idiomas; no se detalla la lista) |
| Licencia | Varias por carpeta: MPL-2.0, MIT, OpenRAIL-M, CC BY 4.0 |
| Formato de pesos | ONNX (`.onnx`) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: redistribuye artefactos ya entrenados por terceros. Whisper (OpenAI) es un transformer encoder-decoder con atención completa sobre ventanas de audio de 30 segundos, entrenado con datos de audio etiquetado a gran escala; las conversiones a ONNX las realiza onnx-community y Gelatina aplica modificaciones posteriores. Firefox Translations es el sistema de traducción neuronal de Mozilla, empaquetado para inferencia local en el navegador. Supertonic 2 es un modelo de síntesis de voz de Supertone Inc. y WeSpeaker ResNet34-LM es un extractor de embeddings de hablante entrenado sobre VoxCeleb.

Las modificaciones declaradas por Gelatina (diciembre de 2026) afectan a `gelatina/whisper-*/onnx/encoder_model*.onnx`: el grafo acepta audio de menos de 30 segundos y, en `whisper-large-v3-turbo`, cada atención se expresa como un único operador `MultiHeadAttention` con productos de 4 bits ejecutados con enteros de 8 bits. Los pesos originales se mantienen sin cambios. No se documentan datos de entrenamiento propios, número de tokens, ni procesos de RLHF o DPO.

## Capacidades

- Traducción automática local mediante los modelos de Firefox Translations.
- Reconocimiento automático de voz (ASR) con Whisper base, Whisper small y Whisper large-v3-turbo en ONNX.
- Síntesis de voz (TTS) con Supertonic 2, incluida la variante en FP16.
- Verificación e identificación de hablante mediante embeddings de WeSpeaker ResNet34-LM.
- Ejecución offline en el navegador: todos los artefactos están en ONNX y se descargan una sola vez.
- Procesamiento de clips de audio cortos (menos de 30 s) en las variantes modificadas de Whisper.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Traducción de páginas web en el navegador sin conexión: los modelos de Firefox Translations permiten traducir texto localmente, sin enviar contenido a servidores externos, lo que encaja con una extensión que funciona offline.
- Subtitulado y transcripción de audio corto: Whisper base y small en ONNX procesan clips de menos de 30 segundos en el cliente, adecuados para notas de voz, fragmentos de reuniones o dictado.
- Transcripción de mayor calidad en local: `whisper-large-v3-turbo` con atención optimizada permite ASR de mayor precisión en equipos con GPU o CPU moderna, manteniendo los pesos originales.
- Lectura en voz alta de contenido traducido: Supertonic 2 convierte el texto traducido en audio, cerrando el flujo traducción-TTS dentro de la extensión.
- Verificación de hablante en aplicaciones de accesibilidad o control por voz: WeSpeaker ResNet34-LM genera embeddings que permiten comprobar si el hablante coincide con un perfil registrado.
- Distribución reproducible de modelos para terceros: el repositorio sirve como espejo versionado con licencias separadas por carpeta, útil para auditores o para otros proyectos que quieran replicar el conjunto.
- Evaluación de conversiones ONNX: las variantes modificadas de Whisper permiten medir el impacto de fusionar atenciones en un operador `MultiHeadAttention` y de cuantizar productos a 4 bits con enteros de 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño total del repositorio: 2,9 GB, pero la extensión descarga solo los componentes necesarios; cada carpeta puede usarse por separado.
- Whisper base (~74 M parámetros) y Whisper small (~244 M) en ONNX caben en CPU y en cualquier GPU consumer; el consumo de VRAM es inferior a 1 GB en FP32 para base y de aproximadamente 1-2 GB para small.
- `whisper-large-v3-turbo` (~809 M parámetros) requiere del orden de 3-4 GB en FP32 y menos de 2 GB con las optimizaciones de 4 bits aplicadas por Gelatina; cabe en RTX 3060, RTX 4090 y GPUs de datacenter como A100 o H100.
- Supertonic 2 en FP16 y WeSpeaker ResNet34-LM son modelos pequeños que se ejecutan en CPU sin problema.
- Opciones de despliegue: ONNX Runtime (web, Python, C++), navegadores con WebAssembly/WebGPU y servidores con ONNX Runtime; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que no son modelos de lenguaje generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gelatina-stream/gelatina-models | Agregado ONNX (traducción, ASR, TTS, hablante) | No disponible (agregado) | No disponible | Varias (MPL-2.0, MIT, OpenRAIL-M, CC BY 4.0) | Hugging Face |
| openai/whisper-large-v3-turbo | ASR | ~809 M | Ventana de audio de 30 s | MIT | Hugging Face, repositorio oficial |
| onnx-community/whisper-base | ASR | ~74 M | Ventana de audio de 30 s | MIT | Hugging Face |
| Supertone/supertonic-2 | TTS | No disponible | No disponible | OpenRAIL-M | Hugging Face |

La diferencia principal frente a los modelos individuales es que este repositorio agrupa varios artefactos con modificaciones propias en los grafos ONNX de Whisper; para uso aislado de ASR o TTS conviene acudir a los repositorios originales, que documentan mejor cada modelo.

## Limitaciones y advertencias

- No es un modelo único: las capacidades y licencias dependen de la carpeta que se use; mezclar componentes sin revisar cada licencia puede incumplir términos.
- Supertonic 2 incluye restricciones de uso (Attachment A de su LICENSE), entre ellas la prohibición de usar la voz para engañar o suplantar a personas; afectan a cualquiera que lo use o redistribuya.
- Las modificaciones de Gelatina en Whisper no han sido evaluadas con benchmarks públicos en la información disponible; el impacto en precisión de ASR es desconocido.
- La ventana de audio de Whisper está limitada a 30 segundos (o menos en las variantes modificadas); audios más largos requieren segmentación externa.
- Riesgo de alucinación en transcripciones de audio con ruido o silencios, comportamiento conocido de Whisper, no mitigado en la documentación.
- No se documentan sesgos, idiomas exactos soportados ni evaluación de calidad de traducción.
- El pipeline declarado en Hugging Face (`translation`) no refleja el conjunto completo de tareas del repositorio.
- Gelatina no está afiliada ni respaldada por los autores originales de los modelos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gelatina-stream/gelatina-models
- Enlace de licencia declarado: https://huggingface.co/gelatina-stream/gelatina-models/blob/main/README.md
- Sitio del proyecto Gelatina: https://gelatina.stream
- Firefox Translations (Mozilla): https://github.com/mozilla/translations
- Whisper (OpenAI): https://github.com/openai/whisper
- Conversiones ONNX de Whisper: https://huggingface.co/onnx-community
- Supertonic 2: https://huggingface.co/Supertone/supertonic-2
- WeSpeaker: https://github.com/wenet-e2e/wespeaker
