# kjarni-ai/opus-mt-es-en

## Resumen

`kjarni-ai/opus-mt-es-en` es un paquete de despliegue del modelo de traducción automática `Helsinki-NLP/opus-mt-es-en`, desarrollado originalmente por el grupo de investigación en Tecnología del Lenguaje de la Universidad de Helsinki. No se trata de un modelo nuevo: los pesos de traducción son idénticos al original y lo único que cambia es el formato de empaquetado, orientado a su ejecución local mediante la librería nativa Kjarni, sin necesidad de intérprete de Python, servidor ni servicio en la nube.

El modelo resuelve una tarea concreta: traducción unidireccional de español a inglés. Su arquitectura es Marian, un transformer encoder-decoder seq2seq especializado en traducción automática neuronal, con 78.008.297 parámetros totales y un tamaño de repositorio de 0,3 GB. Está pensado para integrarse en aplicaciones que necesitan traducción offline, de baja latencia y con una huella de recursos mínima.

La relevancia de este paquete radica en su empaquetado: los pesos se almacenan en safetensors con el embedding compartido una sola vez (en lugar de duplicado) y los dos tokenizadores SentencePiece originales se convierten en un único `tokenizer.json`. Según el autor, la salida en CPU y GPU coincide palabra por palabra con la de transformers ejecutando el modelo original, tanto con beam search como con decodificación greedy. Requiere Kjarni 0.8.9 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 78.008.297 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizacion declarada) |
| Idiomas soportados | es (origen), en (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,3 GB |
| Libreria de ejecucion | kjarni (>= 0.8.9) |
| Modelo base | Helsinki-NLP/opus-mt-es-en |
| Pipeline | translation |

## Arquitectura y entrenamiento

La arquitectura es Marian, un transformer seq2seq con encoder y decoder, diseñado específicamente para traducción automática neuronal. El modelo cuenta con 78 millones de parámetros, una cifra propia de la familia OPUS-MT de Helsinki-NLP, pensada para ofrecer traducción de calidad con un coste computacional muy bajo. El paquete de Kjarni conserva los pesos originales sin modificaciones y solo altera el almacenamiento: embedding compartido almacenado una vez y tokenizador unificado en `tokenizer.json`.

Los datos de entrenamiento, el número de tokens y la composición del dataset no se detallan en la información disponible de este repositorio; el autor remite a la model card original de Helsinki-NLP para esos detalles. Tampoco se documenta en esta ficha si hubo RLHF o DPO, ni innovaciones técnicas propias más allá del reempaquetado. La model card original cita el artículo de Tiedemann y Thottingal (EAMT 2020) sobre la construcción de servicios de traducción abiertos OPUS-MT.

## Capacidades

- Traducción de texto de español a inglés, en una única dirección.
- Ejecución local nativa sin Python, servidor ni nube, mediante la librería Kjarni.
- API disponible en línea de comandos, Python, Rust, C#, C++ (C++23) y Go.
- Descarga automática del modelo en el primer uso (aproximadamente 300 MB).
- Salida equivalente a transformers con beam search propio del modelo y con decodificación greedy, según validación del autor sobre 10 frases de prueba.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.
- No es un modelo generativo de propósito general: está especializado exclusivamente en traducción.

## Casos de uso

- Traducción de documentación técnica: integración en pipelines de build para generar versiones en inglés de manuales y README escritos en español, con ejecución local y sin dependencia de APIs externas.
- Atención al cliente multilingüe: traducción en tiempo real de mensajes de usuarios hispanohablantes a inglés antes de pasarlos a un sistema de ticketing o a un agente que opere en inglés, con latencia baja al ejecutarse en CPU.
- Localización de aplicaciones de escritorio: inclusión del modelo dentro de una app nativa (Rust, C#, C++ o Go) para ofrecer traducción offline sin enviar texto del usuario a servidores externos.
- Procesamiento de corpus y datasets: traducción por lotes de grandes volúmenes de texto español a inglés en entornos de investigación, aprovechando el reducido tamaño del modelo para ejecutarlo en hardware modesto.
- Subtitulado y transcripción: traducción de transcripciones en español a inglés como paso previo a la generación de subtítulos, con el modelo ejecutándose localmente en el mismo equipo que procesa el audio.
- Sistemas embebidos y edge computing: despliegue en dispositivos con recursos limitados gracias a los 78 millones de parámetros y al formato safetensors compacto, sin necesidad de runtime de Python.
- Preprocesado en pipelines de NLP: traducción de entradas en español a inglés antes de alimentar modelos de análisis de sentimiento, clasificación o búsqueda que solo funcionan bien en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo declara una validación de equivalencia funcional: sobre 10 frases de prueba, la salida de Kjarni en CPU y GPU coincide palabra por palabra con transformers ejecutando el modelo original, tanto con beam search como con decodificación greedy. No se aportan métricas BLEU, METEOR ni comparaciones cuantitativas con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 78 millones de parámetros en safetensors, el modelo ocupa aproximadamente 300 MB en memoria, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; el modelo no requiere A100 ni H100. Funciona en RTX 4090, RTX 3060, GTX 1650 y similares.
- CPU: el modelo está diseñado para ejecutarse también en CPU, según la validación del autor, por lo que no es imprescindible GPU.
- Opciones de despliegue: la librería Kjarni (CLI, Python, Rust, C#, C++, Go). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles de forma cuantitativa; el autor solo indica que la salida coincide con transformers en CPU y GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kjarni-ai/opus-mt-es-en | 78 M | no disponible | es -> en | Apache 2.0 | safetensors (Kjarni) |
| Helsinki-NLP/opus-mt-es-en | 78 M | no disponible | es -> en | Apache 2.0 (segun original) | PyTorch/bin |
| Helsinki-NLP/opus-mt-en-es | 78 M | no disponible | en -> es | Apache 2.0 (segun original) | PyTorch/bin |

La comparación relevante es con el modelo original de Helsinki-NLP, del que este paquete deriva: mismos pesos y misma licencia, pero empaquetado para ejecución nativa sin Python. Para la dirección inversa existe `opus-mt-en-es`. No se dispone de datos de benchmarks comparativos que permitan evaluar diferencias de calidad entre estas variantes.

## Limitaciones y advertencias

- Modelo unidireccional: solo traduce de español a inglés; para la dirección inversa hay que usar `opus-mt-en-es`.
- No es un modelo nuevo: los pesos son los del original de Helsinki-NLP, por lo que hereda sus sesgos y limitaciones, documentadas en la model card original.
- Riesgo de alucinación y errores de traducción inherentes a los modelos Marian de tamaño reducido, especialmente en textos largos, dominios especializados o lenguaje coloquial.
- Longitud de contexto no documentada en esta información; conviene fragmentar textos largos en segmentos.
- Dependencia de la librería Kjarni (>= 0.8.9); no se documenta compatibilidad con transformers, vLLM u otros runtimes en este repositorio.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no está afiliado ni respaldado por la Universidad de Helsinki; cualquier garantía o soporte debe verificarse con el proveedor del empaquetado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica un paquete reciente y sin validación comunitaria amplia.
- La validación de equivalencia se basa en solo 10 frases de prueba; no constituye una garantía exhaustiva de comportamiento idéntico en todos los casos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kjarni-ai/opus-mt-es-en
- Modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-es-en
- Modelo inverso (en -> es): https://huggingface.co/kjarni-ai/opus-mt-en-es
- Documentación de Kjarni: https://kjarni.ai
- Instalador de Kjarni: https://kjarni.ai/install.sh
- Repositorio Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
- Repositorio de transformers: https://github.com/huggingface/transformers
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Artículo OPUS-MT (Tiedemann y Thottingal, EAMT 2020): no disponible como enlace directo en la información proporcionada.
