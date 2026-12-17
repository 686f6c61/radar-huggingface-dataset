# benjamin/int-10

## Resumen

int-10 es un tokenizador neuronal implícito (*Implicit Neural Tokenizer*, INT) desarrollado por el usuario benjamin (bminixhofer). No es un modelo de lenguaje generativo, sino una red neuronal que decodifica un vector de 64 dimensiones en un vocabulario y una función de tokenización completos y autónomos. El checkpoint está entrenado sobre 10 tokenizadores de subpalabras existentes del Hub de Hugging Face, de modo que cualquier punto del espacio de embeddings produce un tokenizador válido: uno de los 10 de referencia, una interpolación entre dos de ellos o un vector desplazado mediante RL durante el entrenamiento de un LLM.

El problema que resuelve es la rigidez del tokenizador en la cadena de entrenamiento de LLMs: normalmente el vocabulario se fija antes del entrenamiento y no se adapta. Con INT, la tokenización se vuelve un parámetro entrenable de forma diferenciable (a través de la selección de vocabulario y los parámetros de Uni-context-gram), lo que permite ajustar el tokenizador end-to-end junto con el modelo. Tiene 6.656.896 parámetros, una dimensión de embedding de 64, 12 capas con estado GRU de 64 y MLP SwiGLU, y se publica bajo licencia Apache 2.0 con código personalizado (`trust_remote_code=True`).

Es relevante ahora porque propone una alternativa práctica a los tokenizadores BPE estáticos: una vez reconstruido el vocabulario mediante BFS sobre el trie de prefijos de bytes, la tokenización de texto se reduce a decodificación de Viterbi sobre puntuaciones cacheadas, sin llamadas a la red neuronal en tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con tronco GRU con compuerta (estado 64) + MLP SwiGLU + PLE; decodifica un embedding de 64 dimensiones en vocabulario y función de tokenización |
| Parametros totales | 6.656.896 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto; opera sobre texto a tokenizar) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el tamaño es pequeño, ~6,7 M de parámetros) |
| Idiomas soportados | Multilingüe (los tokenizadores de referencia cubren múltiples idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, `custom_code`) |

## Arquitectura y entrenamiento

La arquitectura parte de los 256 bytes individuales y realiza una búsqueda en anchura (BFS) sobre el trie de prefijos de bytes para reconstruir tanto el vocabulario `F(e)` como la función de tokenización `G(e)` a partir de un embedding `e` de 64 dimensiones. En cada prefijo alcanzado, el tronco compartido GRU+SwiGLU predice qué bytes continúan el trie, si un nodo interior es un token (las hojas y los bytes individuales son siempre tokens) y los parámetros `(s, k1, k2)` del Uni-context-gram por token. La puntuación de colocar el token `t` en el desplazamiento de byte `j` es `s(t) + dot(k1(t, e), k2(x_<j, e))`, donde `k2` proviene del sufijo de vocabulario más largo que termina en `j`. Una cabeza lineal separada sobre `e` elige uno de 105 normalizadores de texto. Una vez completado el BFS, tokenizar solo requiere decodificación de Viterbi sobre las puntuaciones cacheadas, sin llamadas neuronales.

El entrenamiento se realizó durante 4.000 pasos sobre 10 tokenizadores de referencia (los 10 tokenizadores distintos con más likes del Hub de Hugging Face). Los datasets citados en la model card son `benjamin/int-tokenizers`, `HuggingFaceFW/fineweb-2`, `epfml/FineWeb-HQ` y `bigcode/the-stack-dedup`. El resultado reportado es un F1 medio de vocabulario de referencia de 98,3 ± 0,3 %. Existen checkpoints adicionales entrenados sobre 100 y 1.000 tokenizadores en la colección Implicit Neural Tokenizers.

## Capacidades

- Reconstrucción de vocabulario y función de tokenización a partir de un vector de 64 dimensiones.
- Interpolación de tokenizadores: combinación lineal de embeddings de dos tokenizadores de referencia (`0.5 * e_a + 0.5 * e_b`) para obtener un tokenizador intermedio.
- Materialización a disco (`save_pretrained`) y recarga posterior sin necesidad del modelo INT.
- Selección de normalizador de texto entre 105 clases mediante cabeza lineal.
- Tokenización multilingüe heredada de los tokenizadores de referencia.
- Exposición de `model.tokenizer_names` (lista de los 10 tokenizadores de referencia en orden de fila) y `model.embeddings` (tabla completa de 10 × 64).
- No es un modelo generativo: no produce texto, no hace razonamiento ni tool calling ni soporta agentes.

## Casos de uso

- Investigación en tokenización diferenciable: usar INT como capa de tokenización entrenable end-to-end junto con un LLM, permitiendo que el vector `e` se actualice por RL o gradiente durante el entrenamiento del modelo.
- Exploración del espacio de tokenizadores: interpolar entre dos tokenizadores de referencia (por ejemplo, DeepSeek-R1 y Llama-3-8B) para estudiar cómo varía el vocabulario y la segmentación con la posición en el espacio de embeddings.
- Selección automática de tokenizador para un corpus concreto: materializar varios tokenizadores candidatos a partir de embeddings y evaluar su F1 de compresión o cobertura sobre un dataset objetivo antes de fijar el tokenizador de un LLM.
- Adaptación de tokenizador a dominios específicos: desplazar el embedding `e` para favorecer vocabularios más adecuados a código (usando los datos de `the-stack-dedup`) o a texto multilingüe (`fineweb-2`).
- Reproducibilidad y auditoría de tokenizadores: reconstruir un tokenizador de referencia desde su embedding y compararlo con el original para verificar fidelidad (F1 reportado de 98,3 %).
- Integración en pipelines de preprocesado: una vez materializado el tokenizador con `save_pretrained`, usarlo como tokenizador estándar en pipelines de entrenamiento o inferencia sin cargar el modelo INT.
- Estudio de normalización de texto: aprovechar la cabeza de 105 normalizadores para analizar el efecto de la normalización en la tokenización de corpus multilingües.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| F1 medio de vocabulario de referencia | 98,3 ± 0,3 % |
| Tokenizadores de referencia | 10 |
| Pasos de entrenamiento | 4.000 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican al ser un tokenizador y no un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 6.656.896 parámetros en fp32 son aproximadamente 27 MB de pesos, más overhead de PyTorch. Cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU (RTX 3060, RTX 4090, A100, H100) es sobrada.
- Cabe en GPU consumer: sí, en todas, e incluso en CPU.
- Opciones de despliegue: librería `transformers` con `trust_remote_code=True` y `AutoModel.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica a un tokenizador).
- Latencia y throughput: no disponibles en la información proporcionada. La tokenización tras el BFS es decodificación de Viterbi sobre puntuaciones cacheadas, sin llamadas neuronales, por lo que la latencia de tokenización es la de un Viterbi sobre el vocabulario reconstruido.

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada modelos comparables de tokenizadores neuronales implícitos. Como referencia del propio proyecto, existen checkpoints hermanos entrenados sobre 100 y 1.000 tokenizadores en la colección Implicit Neural Tokenizers, pero no se dispone de sus métricas ni especificaciones en esta ficha.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. No debe evaluarse con benchmarks de LLM.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar código personalizado del autor; conviene auditar el código antes de usarlo en producción.
- El F1 medio de vocabulario de referencia es 98,3 ± 0,3 %, lo que implica que la reconstrucción no es exacta en todos los casos; puede haber discrepancias entre el tokenizador reconstruido y el original.
- El checkpoint está entrenado solo sobre 10 tokenizadores de referencia; la cobertura de estilos de tokenización fuera de ese conjunto no está garantizada.
- La tokenización resultante depende de la calidad del BFS y de la cabeza de normalización; textos con normalizaciones poco representadas entre las 105 clases pueden segmentarse de forma subóptima.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el código personalizado asociado debe revisarse por si tuviera términos adicionales no reflejados en la model card.
- El repositorio tiene un tamaño de 0,0 GB y solo 4 descargas en el momento de la consulta; es un proyecto de investigación con poca validación comunitaria.
- Los enlaces de búsqueda web proporcionados no son relevantes (corresponden al nombre propio "Benjamin") y no aportan información técnica sobre el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benjamin/int-10
- Paper (arXiv:2612.26601): https://arxiv.org/abs/2612.26601
- Código (GitHub): https://github.com/bminixhofer/implicit-neural-tokenizers
- Colección Implicit Neural Tokenizers: https://huggingface.co/collections/benjamin/implicit-neural-tokenizers-6b1c2a8a3b73efb7f871b50a
- Colección de los 10 tokenizadores de entrenamiento: https://huggingface.co/collections/benjamin/int-10-training-tokenizers-6b1fd26371bfb89b0621f298
- Dataset benjamin/int-tokenizers: https://huggingface.co/datasets/benjamin/int-tokenizers
- Dataset HuggingFaceFW/fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset epfml/FineWeb-HQ: https://huggingface.co/datasets/epfml/FineWeb-HQ
- Dataset bigcode/the-stack-dedup: https://huggingface.co/datasets/bigcode/the-stack-dedup
