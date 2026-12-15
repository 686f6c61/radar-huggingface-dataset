# hdae/karume-sbv2-jvnv

## Resumen

`hdae/karume-sbv2-jvnv` es una distribución de síntesis de voz (text-to-speech) en japonés que empaqueta las voces JP-Extra de Style-Bert-VITS2 del repositorio `litagin/style_bert_vits2_jvnv` (cuatro voces: F1, F2, M1 y M2) en el formato de contenedor `.krm` del runtime de inferencia WebGPU Karume. No es un modelo entrenado desde cero: es una conversión no oficial, con truncado y cuantización de pesos, pensada para ejecutar TTS directamente en el navegador, en Node (con una implementación de WebGPU) y en Deno.

La cadena acústica se distribuye como grafos fusionados: un `text_encoder` basado en el modelo japonés DeBERTa-v2-large-char-wwm de KU-NLP, un módulo `front` (encoder de fonemas y predictores de duración) y un módulo `voice` (flow + decodificador HiFi-GAN). El estilo y el hablante se resuelven en tiempo de ejecución mediante tablas (`style_vectors` y `speaker_embeddings`), lo que permite cambiar de voz sin recargar pesos.

Su relevancia radica en el despliegue: frente a las implementaciones habituales de Style-Bert-VITS2 en Python, esta conversión ofrece un contenedor con grafo embebido y cuantizaciones agresivas (`i8`, `i4`, mixtas) que reducen el peso del repositorio a 4,7 GB y habilitan inferencia local en cliente sin servidor. La licencia es CC BY-SA 4.0, heredada del corpus JVNV, con uso comercial permitido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Style-Bert-VITS2 JP-Extra (version 2.0-JP-Extra): text encoder DeBERTa-v2-large-japanese-char-wwm truncado a 22 capas + encoder de fonemas con predictores de duración + flow + decodificador HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de TTS; la entrada es texto/fonemas, no una ventana de contexto generativa) |
| Tipos de cuantizacion | `f16+bert8`, `i8`, `i8-a8`, `i8+bert4` (por defecto), `i4`; en las formas mixtas los pesos agrupables se guardan en `i4` y el resto en `i8` |
| Idiomas soportados | japonés (las voces son JP-Extra y el corpus de entrenamiento es JVNV, japonés) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | contenedor Karume `.krm` (secuencia de partes; la primera lleva el grafo y los descriptores del modelo); manifiesto `karume.json` (esquema `karume/6`) |

## Arquitectura y entrenamiento

El modelo subyacente es Style-Bert-VITS2 JP-Extra, una arquitectura de TTS de dos etapas: un encoder de texto que extrae representaciones contextuales del japonés (DeBERTa-v2-large con tokenización por caracteres y whole-word masking, de KU-NLP) y una cadena acústica VITS con modelado de estilo explícito, formada por un encoder de fonemas con predictores de duración, un flow normalizador y un vocoder HiFi-GAN. En esta conversión, el text encoder se ha truncado a sus primeras 22 capas de encoder, de modo que termina exactamente en el estado oculto que Style-Bert-VITS2 consume; las capas posteriores se han descartado.

No hubo reentrenamiento ni ajuste fino: las voces son los checkpoints originales de `litagin/style_bert_vits2_jvnv` (commit `205830ca1d49e666ddfbf2a755f0108e9cade4dd`) en un formato de almacenamiento distinto. Los cambios documentados en `NOTICE.md` son tres: conversión al contenedor Karume, truncado del text encoder y cuantización de pesos (voces en `f16`/`i8`/mixto, text encoder en `i8`/mixto). El entrenamiento original de las voces se realizó sobre el corpus JVNV, un corpus de habla emocional japonesa con contenido verbal y expresiones no verbales. La implementación de entrenamiento fue Style-Bert-VITS2 (AGPL-3.0), aunque Karume es una implementación separada que no contiene el código original.

## Capacidades

- Síntesis de voz en japonés a partir de texto, con cuatro voces disponibles: F1 (por defecto), F2, M1 y M2.
- Control de estilo mediante vectores de estilo consultados en tiempo de ejecución (`style_vectors`), sin recargar el modelo.
- Selección de hablante en tiempo de ejecución mediante `speaker_embeddings`.
- Inferencia en navegador vía WebGPU, además de Node (con una implementación de WebGPU inyectada) y Deno.
- Análisis de texto japonés con lectura de yomi: el ejemplo de uso emplea `@hdae/yomi` (`analyzeWithWords` y `getDictionary`), lo que implica soporte de conversión de kanji a lectura para la entrada.
- Salida en audio WAV mediante `encodeWav` del paquete `@karume/models`.
- Pipeline declarado `sbv2/1`, con lector propio que implementa ese esquema; no es legible por Style-Bert-VITS2.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es un modelo exclusivamente de TTS.

## Casos de uso

- Lectura de contenido web en el navegador: integración directa en una aplicación cliente que convierte artículos o noticias en japonés a audio mediante WebGPU, sin enviar texto a un servidor y sin coste de infraestructura de inferencia.
- Asistentes de voz locales en aplicaciones de escritorio o extensiones: el modelo corre en Node o Deno con WebGPU, lo que permite añadir TTS en japonés a un asistente que ya procesa texto en local.
- Accesibilidad para personas con discapacidad visual: narración de interfaces, documentos y mensajes en japonés dentro de una aplicación web, con las cuatro voces para ajustar el timbre al usuario.
- Prototipado y demos de TTS en el navegador: el contenedor `.krm` con grafo embebido elimina la necesidad de montar un backend Python con Style-Bert-VITS2, acelerando la publicación de demos interactivas.
- Generación de audio para contenido educativo o de idiomas: síntesis de frases en japonés con control de estilo para materiales de aprendizaje, aprovechando el corpus JVNV de habla emocional en el que se entrenaron las voces.
- Videojuegos y experiencias interactivas en cliente: diálogos de personajes generados en tiempo de ejecución con selección de hablante y estilo, sin depender de servicios de TTS en la nube.
- Automatización de locuciones en pipelines de contenido: generación por lotes de narraciones en japonés desde scripts en Node/Deno para vídeos o pódcast, con cuantización `i4` para reducir el peso desplegado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite explícitamente a las fichas de los modelos originales (`litagin/style_bert_vits2_jvnv` y `ku-nlp/deberta-v2-large-japanese-char-wwm`) para capacidades, limitaciones, evaluaciones y guía de seguridad, y no reproduce métricas propias.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio completo ocupa 4,7 GB e incluye cuatro voces con cinco variantes de cuantización cada una; cada combinación de voz y cuantización carga solo su subconjunto, por lo que el consumo real es una fracción de ese tamaño.
- GPU recomendadas: no disponible. El runtime objetivo es WebGPU, por lo que se apoya en la GPU del dispositivo cliente (navegador, Node o Deno) en lugar de en GPUs de servidor concretas.
- Cabe en GPU de consumo: sí, en principio, al ejecutarse sobre WebGPU en el equipo del usuario; no se especifican modelos de GPU mínimos ni compatibilidades verificadas.
- Opciones de despliegue: runtime Karume (paquetes `@karume/models` y `@karume/models/sbv2`), con soporte de navegador, Node y Deno. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponible.
- Nota de reproducibilidad: la model card recomienda fijar un commit del repositorio en `Pipeline.fromPretrained` para evitar roturas por actualizaciones del manifiesto o renombrado de ficheros.

## Comparativa con modelos similares

| Modelo | Tipo | Voces / idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hdae/karume-sbv2-jvnv` | TTS Style-Bert-VITS2 JP-Extra en contenedor Karume | 4 voces (F1, F2, M1, M2), japonés | no disponible | cc-by-sa-4.0 | Hugging Face, runtime Karume (WebGPU) |
| `litagin/style_bert_vits2_jvnv` | TTS Style-Bert-VITS2 JP-Extra original | mismas 4 voces, japonés | no disponible | cc-by-sa-4.0 | Hugging Face, implementación Style-Bert-VITS2 (Python) |
| `ku-nlp/deberta-v2-large-japanese-char-wwm` | Encoder de lenguaje japonés (no TTS) | japonés | no disponible | cc-by-sa-4.0 | Hugging Face, transformers |

La comparación relevante es con el modelo original: esta conversión no mejora la calidad del original, sino que cambia el formato (grafo embebido, cuantización `i8`/`i4`, truncado del text encoder a 22 capas) para habilitar inferencia en WebGPU sin backend Python. Frente a otras alternativas de TTS en japonés no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión no oficial: no está afiliada ni respaldada por litagin ni por KU-NLP.
- El contenedor `.krm` no es legible por Style-Bert-VITS2; requiere el lector que implementa el esquema `sbv2/1`.
- El text encoder está truncado a 22 capas y los pesos están cuantizados (`i8`, `i4` y formas mixtas): puede haber degradación de calidad respecto a los checkpoints originales en `f16`, aunque no se publican evaluaciones que lo cuantifiquen.
- Solo japonés: las voces son JP-Extra y el corpus JVNV es japonés; no hay soporte multilingüe documentado.
- Licencia CC BY-SA 4.0: permite uso comercial y modificación, pero exige atribución, indicar la fuente y la URL de la licencia, declarar que los pesos fueron convertidos y cuantizados, y licenciar cualquier obra derivada bajo la misma CC BY-SA 4.0, sin restricciones adicionales.
- La model card no documenta sesgos, riesgo de alucinación acústica ni límites de longitud de entrada; remite a las fichas de los modelos originales para esa información.
- La implementación de entrenamiento original (Style-Bert-VITS2) es AGPL-3.0, aunque el repositorio distribuido no contiene ese código; conviene revisar obligaciones si se combina con componentes derivados de la implementación original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de uso ni validación comunitaria.
- Al no fijar commit, una actualización futura del repositorio (renombrado de ficheros o cambio de formato del manifiesto) puede romper la aplicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hdae/karume-sbv2-jvnv
- Modelo base (voces): https://huggingface.co/litagin/style_bert_vits2_jvnv
- Modelo base (text encoder): https://huggingface.co/ku-nlp/deberta-v2-large-japanese-char-wwm
- Implementación Style-Bert-VITS2: https://github.com/litagin02/Style-Bert-VITS2
- Paper del corpus JVNV: https://arxiv.org/abs/2310.06072
- Página del corpus JVNV: https://sites.google.com/site/shinnosuketakamichi/research-topics/jvnv_corpus
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
