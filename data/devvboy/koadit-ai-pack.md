# devvboy/koadit-ai-pack

## Resumen

Koadit AI pack es un paquete de pesos en formato LiteRT-LM (`.litertlm`) para ejecución en dispositivo, distribuido por el usuario devvboy como parte de la aplicación Koadit Exam Prep para iPhone, iPad y Mac. No se trata de un modelo entrenado por el autor: es una copia sin modificar del fichero `Gemma3-1B-IT_multi-prefill-seq_q4_ekv4096.litertlm` publicado por la comunidad litert-community, derivado a su vez del modelo `google/gemma-3-1b-it` de Google DeepMind.

El interés del paquete es práctico: ofrece un artefacto listo para integrarse en apps nativas de Apple mediante LiteRT-LM, con cuantización de 4 bits y una ventana de clave-valor de 4096 tokens, lo que permite inferencia local sin conexión en hardware de consumo. El repositorio ocupa 0,6 GB y el fichero principal pesa exactamente 584.417.280 bytes, con un SHA-256 publicado que permite verificar la integridad de la descarga.

Al ser una redistribución, las capacidades reales del modelo son las de Gemma 3 1B IT: un transformer decoder-only de aproximadamente 1.000 millones de parámetros, ajustado con instrucciones y con soporte multilingüe. No hay métricas de benchmarks propias ni datos de entrenamiento específicos en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), pesos en formato LiteRT-LM |
| Parametros totales | Aproximadamente 1.000 millones (modelo base `google/gemma-3-1b-it`) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens de ventana KV según el nombre del fichero (`ekv4096`); contexto máximo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Cuantizacion de 4 bits (`q4`) en el artefacto distribuido |
| Idiomas soportados | No disponible en la informacion proporcionada; el modelo base Gemma 3 es multilingüe |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | `.litertlm` (LiteRT-LM), fichero de 584.417.280 bytes |
| Repositorio | 0,6 GB |
| Modelo base | `google/gemma-3-1b-it` |
| Origen del artefacto | `litert-community/Gemma3-1B-IT`, revision `d448835d84411a08f577e25f3afebe528402d73b` |
| SHA-256 del fichero | `1325ae366d31950f137c9c357b9fa89448b176d76998180c08ceaca78bba98be` |

## Arquitectura y entrenamiento

El paquete no aporta entrenamiento propio: es una copia byte a byte del artefacto publicado por litert-community, según declara el autor en la model card ("This file has not been modified"). La arquitectura subyacente es la de Gemma 3 1B IT, un transformer decoder-only de la familia Gemma 3 de Google, ajustado con instrucciones (IT). El fichero incorpora una variante de prefill múltiple (`multi-prefill-seq`) y una ventana de clave-valor de 4096 tokens (`ekv4096`), optimizada para ejecución en dispositivo mediante LiteRT-LM.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni las etapas de alineación (RLHF, DPO u otras) aplicadas al modelo base. Tampoco se documentan innovaciones técnicas adicionales más allá del propio formato LiteRT-LM y la cuantización de 4 bits, que reducen el tamaño del artefacto a unos 584 MB para su despliegue en dispositivos Apple.

## Capacidades

- Generación de texto conversacional con ajuste por instrucciones, heredado de `google/gemma-3-1b-it`.
- Razonamiento básico y respuesta a preguntas de dominio general, limitado por el tamaño de 1B parámetros.
- Soporte multilingüe heredado del modelo base; la lista exacta de idiomas no está disponible en la información proporcionada.
- Ejecución completamente local y sin conexión en iPhone, iPad y Mac mediante LiteRT-LM.
- Inferencia con ventana de clave-valor de 4096 tokens, adecuada para conversaciones de varios turnos y documentos cortos.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Preparación de exámenes en dispositivos Apple: es el uso previsto por la app Koadit Exam Prep, que descarga el paquete para generar preguntas, explicaciones y resúmenes de estudio sin conexión, aprovechando la ventana de 4096 tokens para mantener el contexto de un temario corto.
- Asistentes de estudio offline: el modelo puede responder dudas y generar ejercicios de práctica en un iPhone o iPad sin enviar datos a la nube, lo que resulta adecuado por privacidad y por funcionamiento en entornos sin cobertura.
- Prototipado de apps iOS/macOS con IA local: desarrolladores que quieran integrar un chatbot en una app nativa pueden usar el artefacto LiteRT-LM directamente, con un tamaño de 584 MB que encaja en el presupuesto de una app descargable.
- Resumen de notas y apuntes breves: con 4096 tokens de contexto, el modelo puede condensar fragmentos de texto de estudio o documentación corta en el propio dispositivo.
- Corrección de textos y generación de borradores: tareas de redacción asistida de baja complejidad donde la latencia local y la ausencia de coste por token son prioritarias frente a la calidad máxima.
- Demos y pruebas de concepto de inferencia en dispositivo: útil para evaluar el rendimiento de LiteRT-LM en hardware Apple antes de invertir en modelos mayores o en infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto pesa 584.417.280 bytes (unos 0,54 GiB); en ejecución hay que sumar la memoria de la ventana KV de 4096 tokens y los buffers de trabajo de LiteRT-LM, no cuantificados en la información disponible.
- Hardware objetivo: iPhone, iPad y Mac con soporte de LiteRT-LM; el autor no detalla los modelos mínimos compatibles.
- GPU de escritorio: no se documenta soporte para A100, H100 o RTX 4090; el formato `.litertlm` está orientado a aceleradores móviles y Apple, no a CUDA.
- Opciones de despliegue: LiteRT-LM es el runtime previsto; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Koadit AI pack (este) | ~1B | 4096 tokens de KV | `.litertlm` q4 | Gemma Terms of Use | Hugging Face, 0 descargas |
| `google/gemma-3-1b-it` | ~1B | No disponible en la informacion proporcionada | Safetensors y otros | Gemma Terms of Use | Hugging Face (oficial) |
| `litert-community/Gemma3-1B-IT` | ~1B | 4096 tokens de KV en la variante `ekv4096` | `.litertlm` | Gemma Terms of Use | Hugging Face (comunidad) |

La comparativa se limita a las variantes del mismo modelo base porque no se dispone de datos de benchmarks ni de especificaciones de alternativas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Es una redistribución sin modificaciones: cualquier sesgo, alucinación o limitación del modelo Gemma 3 1B IT se hereda íntegramente.
- Con 1B parámetros y cuantización de 4 bits, la calidad en razonamiento complejo, matemáticas y código es limitada en comparación con modelos mayores; no se han publicado evaluaciones que lo cuantifiquen.
- Riesgo de alucinación inherente a los modelos de lenguaje pequeños, especialmente en preguntas factuales y en dominios especializados como el temario de exámenes.
- La ventana de contexto efectiva está acotada a 4096 tokens por la configuración `ekv4096`; textos más largos requieren truncado o segmentación.
- El uso comercial está sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy de Google, no a una licencia permisiva estándar.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-12), sin historial de mantenimiento; conviene verificar el SHA-256 antes de usarlo en producción.
- No se documentan idiomas soportados ni pipeline de la librería en la ficha de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/devvboy/koadit-ai-pack
- Modelo base en Hugging Face: https://huggingface.co/google/gemma-3-1b-it
- Artefacto original de la comunidad: https://huggingface.co/litert-community/Gemma3-1B-IT
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
