# abcastor/small-llm-superbpe-8000-v2

## Resumen

`abcastor/small-llm-superbpe-8000-v2` no es un modelo de lenguaje, sino un **tokenizador** SuperBPE de 8.000 identificadores para inglés, publicado por el usuario `abcastor` (Edoardo Avenia y Rocco Angelella) como un único fichero `tokenizer.json` de la librería `tokenizers` de Hugging Face. SuperBPE es una variante de BPE a nivel de byte aprendida en dos fases: primero aprende fusiones subword dentro de palabras delimitadas por espacios y después levanta esa restricción para permitir tokens que cruzan espacios y cubren cadenas multi-palabra frecuentes como ` of the`.

El vocabulario resultante contiene 7.992 tokens de texto (alfabeto de bytes más fusiones aprendidas) y 8 identificadores reservados al final del rango (7992–7999) para fin de documento, inicio de mensaje de chat, fin de mensajes de sistema y usuario, y posiciones reservadas. Está pensado para modelos pequeños que quieran una tokenización más eficiente en inglés que el BPE estándar, y se usa, por ejemplo, en el modelo Kefir 1, que rellena la matriz de embeddings hasta 8.192 filas.

Su relevancia es acotada pero clara: para quien entrene o evalúe LLMs pequeños en inglés, un tokenizador SuperBPE de 8k reduce el número de tokens por frase frente a BPE clásico al capturar secuencias multi-palabra, a costa de un vocabulario algo mayor. El repositorio es de tamaño 0,0 GB, con 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador SuperBPE (byte-level BPE en dos fases) |
| Parametros totales | No aplica (no es un modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `tokenizer.json` (librería `tokenizers`) |

Datos adicionales del vocabulario:

| Rango de IDs | Uso |
|---|---|
| 0–7991 | Texto ordinario (alfabeto de bytes más fusiones aprendidas) |
| 7992 | Fin de documento; en el chat de Kefir, fin de turno del asistente |
| 7993 | Inicio de mensaje de chat |
| 7994 | Fin de mensajes de sistema y de usuario |
| 7995–7999 | Reservados |

## Arquitectura y entrenamiento

SuperBPE es un BPE a nivel de byte aprendido en dos etapas. La primera etapa aprende fusiones subword ordinarias dentro de palabras delimitadas por espacios; la segunda elimina esa restricción y añade fusiones que cruzan espacios, de modo que el vocabulario puede representar cadenas multi-palabra frecuentes con un solo token. En esta versión concreta, la etapa 1 aprendió 6.949 fusiones sobre 2,2 millones de documentos, y la etapa 2 añadió 800 fusiones cruzando espacios sobre un subconjunto del 20 % de los datos.

El corpus de entrenamiento son unos 6 GB de prosa en inglés procedente de NVIDIA Nemotron-ClimbMix (revisión `5eaa64b9`, licencia CC BY-NC 4.0), filtrado de forma independiente respecto al corpus de preentrenamiento de Kefir 1: se eliminaron código, matemáticas y marcado, se aplicó un filtro de idioma con fastText inglés con p ≥ 0,90, deduplicación exacta y eliminación de solapamiento con validación. El fichero `tokenizer.json` tiene SHA-256 `068e20ef8a16b1bff2a2a1d161e5a6f1cfd0935befa7c0ae734c9ec376d373bb`. El código del tokenizador está en la carpeta `tokenizer` del repositorio GitHub `ABCastor/kefir-1`.

## Capacidades

- Tokenización y detokenización de texto en inglés a nivel de byte, sin tokens desconocidos (OOV) para texto UTF-8 válido.
- Vocabulario de 8.000 IDs: 7.992 tokens de texto más 8 IDs reservados para control de documento y de chat.
- Tokens que cruzan espacios, lo que permite comprimir secuencias multi-palabra frecuentes en inglés.
- Soporte de tokens especiales de chat: inicio de mensaje, fin de mensajes de sistema y usuario, y fin de turno del asistente (en el wrapper de Kefir).
- Integración con la librería `tokenizers` de Hugging Face mediante `Tokenizer.from_pretrained`.
- No es un modelo generativo: no tiene capacidades de razonamiento, código, matemáticas, visión, tool calling ni agentes por sí mismo.

## Casos de uso

- **Preentrenamiento de LLMs pequeños en inglés**: usar este tokenizador como capa de entrada de un modelo de menos de mil millones de parámetros, rellenando la matriz de embeddings hasta 8.192 filas, para reducir la longitud media de las secuencias frente a un BPE de 32k o 50k en inglés.
- **Evaluación comparativa de tokenizadores**: medir tokens por frase y compresión de corpus en inglés frente a BPE estándar o SentencePiece, usando el `tokenizer.json` directamente con la librería `tokenizers` y el SHA-256 publicado para verificar integridad.
- **Tokenización de corpus de prosa en inglés**: procesar grandes volúmenes de texto en inglés (artículos, documentación, libros) en pipelines de preprocesamiento, aprovechando que el vocabulario está filtrado para prosa sin código ni marcado.
- **Formateo de conversaciones multi-turno**: emplear los IDs reservados 7992–7994 para delimitar turnos de sistema, usuario y asistente en un chat propio, siempre que se use el wrapper de Kefir para que el texto del usuario no pueda generar tokens de control.
- **Prototipado de modelos de chat pequeños**: construir un asistente conversacional mínimo en inglés con un modelo que use este vocabulario, aprovechando los tokens de control ya definidos para el formato de mensajes.
- **Reproducción de experimentos de SuperBPE**: replicar el setup de dos fases (fusiones intra-palabra y luego fusiones cruzando espacios) sobre Nemotron-ClimbMix u otro corpus en inglés, tomando este tokenizador como referencia de hiperparámetros (6.949 + 800 fusiones).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al no ser un modelo neuronal, el tokenizador no requiere GPU ni VRAM para su uso: la inferencia de tokenización se ejecuta en CPU.
- El fichero `tokenizer.json` ocupa unos pocos cientos de kilobytes (el repositorio figura con tamaño 0,0 GB), por lo que cabe en cualquier máquina, incluidos entornos embebidos.
- No aplica el despliegue con vLLM, llama.cpp, Ollama o TGI como modelo; se integra en el pipeline de tokenización del modelo que lo use (por ejemplo, Kefir 1) a través de la librería `tokenizers`.
- Latencia y throughput de tokenización: no disponibles en la información proporcionada; dependen de la implementación (Rust de `tokenizers` frente a wrappers en Python) y del volumen de texto.
- El coste real de hardware vendrá del modelo de lenguaje que consuma este tokenizador, no del tokenizador en sí.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `abcastor/small-llm-superbpe-8000-v2` | 8.000 IDs (7.992 texto + 8 reservados) | Inglés | MIT | `tokenizer.json` | SuperBPE en dos fases, con fusiones cruzando espacios |
| BPE estándar de Llama 3 | 128.256 tokens | Multilingüe | Licencia Llama 3 | `tokenizer.json` | Vocabulario mucho mayor, sin fusiones cruzando espacios por diseño |
| GPT-2 / tiktoken `cl100k_base` | 100.277 tokens | Multilingüe | MIT (código) | BPE en tiktoken | Referencia habitual en inglés; vocabulario ~12 veces mayor |
| SentencePiece BPE de 8k | 8.000 tokens | Configurable | Apache 2.0 (implementación) | `.model` | Alternativa clásica para modelos pequeños; sin la fase de fusiones cruzando espacios de SuperBPE |

La comparación con tokenizadores de modelos comerciales no es directa: este tokenizador está optimizado para inglés y para vocabularios pequeños (8k), mientras que los tokenizadores de Llama 3 o GPT-4 priorizan cobertura multilingüe con vocabularios de 100k o más.

## Limitaciones y advertencias

- Solo soporta inglés: el filtro fastText p ≥ 0,90 sobre el corpus de entrenamiento implica que el rendimiento en otros idiomas será pobre, con más tokens por palabra y peor compresión.
- El corpus de entrenamiento (Nemotron-ClimbMix, CC BY-NC 4.0) es de uso no comercial; aunque la licencia del tokenizador es MIT, conviene revisar las implicaciones de la licencia de los datos de origen si se redistribuye o se usa en contextos comerciales.
- El vocabulario está filtrado para prosa en inglés sin código, matemáticas ni marcado: la tokenización de código o de fórmulas será menos eficiente de lo esperado.
- Los IDs reservados 7992–7999 no deben generarse desde texto ordinario; la model card advierte de que hay que usar el wrapper de Kefir para mantener la paridad de corpus y chat y evitar que el texto del usuario produzca tokens de control.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el README menciona el nombre `abcastor/superbpe-8k-english` en el ejemplo de código, distinto del ID del repositorio (`abcastor/small-llm-superbpe-8000-v2`); conviene verificar el nombre correcto al cargarlo.
- No es un modelo: no genera texto, no razona y no tiene capacidades de tool calling, agentes ni visión. Cualquier evaluación de "rendimiento" debe hacerse sobre el modelo que lo utilice.
- La información sobre el modelo que lo usa (Kefir 1) y su corpus de preentrenamiento está fuera del alcance de esta ficha y no se ha verificado aquí.

## Enlaces

- Hugging Face: https://huggingface.co/abcastor/small-llm-superbpe-8000-v2
- Paper de SuperBPE: https://arxiv.org/abs/2503.13423
- Repositorio GitHub de Kefir 1: https://github.com/ABCastor/kefir-1
- Carpeta del tokenizador en GitHub: https://github.com/ABCastor/kefir-1/tree/7b9bf98c0ca8006d517dd0a3cb71e72060b66257/data/tokenizer
- Modelo Kefir 1: https://huggingface.co/abcastor/kefir-1
- Metadatos del corpus de preentrenamiento: https://huggingface.co/datasets/abcastor/kefir-1-pretraining-corpus-metadata
- Issues del proyecto: https://github.com/ABCastor/kefir-1/issues
- Web del autor: https://abcastor.com
