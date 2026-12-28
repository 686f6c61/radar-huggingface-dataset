# Helsinki-NLP/opus-mt-tc-big-fa-itc

## Resumen

opus-mt-tc-big-fa-itc es un modelo de traducción automática neuronal desarrollado por el grupo de investigación de Tecnología del Lenguaje de la Universidad de Helsinki, dentro del proyecto OPUS-MT y del Tatoeba Translation Challenge. Traduce desde persa (fas) hacia lenguas itálicas, con etiquetas de idioma objetivo válidas para francés, italiano, portugués, rumano y español, entre otras muchas variantes románicas.

Se trata de un transformer de tipo "big" de Marian NMT con 238.583.076 parámetros, entrenado sobre datos paralelos del corpus OPUS (versión TCv20210807) y convertido a PyTorch para su uso con la librería transformers. Su relevancia actual radica en que cubre un par de baja disponibilidad (persa hacia lenguas románicas) con un modelo multilingüe único, licencia permisiva y resultados publicados en FLORES-101 y Tatoeba, lo que facilita su integración en pipelines de traducción sin depender de servicios propietarios.

El modelo requiere una etiqueta de idioma objetivo al inicio de la frase (por ejemplo `>>spa<<` para español) y está pensado exclusivamente para traducción y generación texto-a-texto, no para tareas generativas generales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq de Marian NMT (transformer-big) |
| Parámetros totales | 238.583.076 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en fp32; conversión a otros formatos no documentada en la información proporcionada) |
| Idiomas soportados | Origen: persa (fas). Destino: lenguas itálicas, incluidas fra, ita, por, ron, spa y decenas de etiquetas adicionales (acf, aoa, arg, ast, cat, cos, glg, hat, lad, lat, nap, oci, pap, roh, scn, srd, vec, wln, etc.) |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | safetensors, PyTorch y TensorFlow (repo de 3,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer encoder-decoder de Marian NMT, implementada originalmente en C++ y posteriormente convertida a PyTorch mediante la librería transformers de Hugging Face. La variante "big" implica una configuración de mayor tamaño que las variantes estándar de OPUS-MT, con 238,6 millones de parámetros. Es un modelo multilingüe en el lado destino: una única red decodifica hacia múltiples lenguas itálicas, seleccionando el idioma mediante un token inicial con formato `>>id<<`.

Los datos de entrenamiento proceden del corpus OPUS (recopilación de corpus paralelos de dominio público y con licencias abiertas) en la versión TCv20210807, y el entrenamiento sigue los pipelines de OPUS-MT-train. El número exacto de tokens de entrenamiento, la composición detallada del dataset y el uso de técnicas de ajuste como RLHF o DPO no están disponibles en la información proporcionada. Tampoco se documentan innovaciones técnicas específicas más allá del propio pipeline de Marian y la conversión a transformers.

## Capacidades

- Traducción automática neuronal de persa hacia francés, italiano, portugués, rumano, español y otras lenguas itálicas identificadas por etiqueta.
- Generación texto-a-texto condicionada por la etiqueta de idioma objetivo al inicio de la secuencia.
- Soporte multilingüe en el lado destino mediante etiquetas `>>id<<` válidas (más de 70 etiquetas listadas en la model card).
- Integración nativa con transformers mediante `MarianMTModel` y `MarianTokenizer`.
- Compatibilidad con endpoints de inference del Hub (`endpoints_compatible`).
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Traducción de documentación técnica del persa al español: el modelo recibe texto en persa con el prefijo `>>spa<<` y devuelve la traducción en español, adecuado para localizar manuales o guías de producto con licencia permisiva.
- Atención al cliente multilingüe: integrado en un backend que recibe mensajes en persa y genera respuestas en francés, portugués o español según la etiqueta, con latencia baja al ser un modelo de 238 M de parámetros.
- Traducción de noticias y contenido editorial: el rendimiento en FLORES-101 (BLEU 27,6 en fas-por y 28,9 en fas-fra) lo hace viable para pre-traducción asistida por humanos en redacciones.
- Procesamiento de corpus de investigación: investigadores que trabajan con corpus persas pueden traducirlos a lenguas románicas para análisis comparativo o anotación, aprovechando la licencia Apache 2.0 o CC-BY 4.0.
- Localización de interfaces y catálogos: traducción por lotes de cadenas cortas desde persa hacia italiano, rumano o español mediante inferencia en GPU consumer.
- Pipelines de extracción de información: pre-traducción de documentos persas a español antes de pasarlos a un modelo de análisis semántico o de recuperación, reduciendo la dependencia de modelos multilingües grandes.
- Servicios de traducción autoalojados: despliegue en infraestructura propia con transformers o servidores compatibles, sin coste por token ni envío de datos a terceros.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Tarea | Dataset | BLEU | chr-F |
|---|---|---|---|
| fas-fra | flores101-devtest | 28,9 | 0,55883 |
| fas-ita | flores101-devtest | 19,7 | 0,49512 |
| fas-por | flores101-devtest | 27,6 | 0,54829 |
| fas-ron | flores101-devtest | 19,7 | 0,48821 |
| fas-spa | flores101-devtest | 19,4 | 0,47722 |
| fas-fra | tatoeba-test-v2021-08-07 | 37,5 | 0,57949 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (238,6 M de parámetros) más memoria para activaciones y buffers, en torno a 1,5-2 GB en total; no se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el modelo es pequeño y no requiere A100 ni H100, aunque puede ejecutarse en ellas.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria; también es viable en CPU para cargas por lotes.
- Opciones de despliegue: transformers (MarianMTModel), endpoints de inference del Hub; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt-tc-big-fa-itc | 238,6 M | no disponible | BLEU 28,9 fas-fra (FLORES-101) | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Otros modelos OPUS-MT fa-* | no disponible | no disponible | no disponible | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Modelos NLLB de Meta | no disponible | no disponible | no disponible | CC-BY-NC (no comercial) | Hugging Face |
| M2M-100 | no disponible | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos comparativos detallados de alternativas en la información proporcionada; la comparativa se limita a características generales conocidas de las familias de modelos.

## Limitaciones y advertencias

- El modelo está entrenado sobre corpus públicos de OPUS que pueden contener contenido perturbador, ofensivo o estereotipos históricos y actuales; la model card incluye un aviso explícito al respecto.
- Riesgo de alucinación y errores de traducción, especialmente en dominios especializados o frases largas; no se documenta una longitud máxima de contexto.
- Es obligatorio prefijar la frase con una etiqueta `>>id<<` válida; el uso de etiquetas incorrectas o ausentes degrada la calidad de la traducción.
- El modelo traduce únicamente desde persa; no cubre el sentido inverso ni otros pares de idiomas.
- La licencia dual Apache 2.0 / CC-BY 4.0 permite uso comercial, pero CC-BY 4.0 exige atribución; conviene verificar cuál aplicar según el caso de uso.
- No dispone de mecanismos de moderación ni de filtrado de contenido; en producción se recomienda añadir capas de validación posteriores.
- El rendimiento en lenguas itálicas minoritarias (etiquetas poco representadas) no está documentado y es probablemente inferior al de francés, portugués o español.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-fa-itc
- Modelo original: https://object.pouta.csc.fi/Tatoeba-MT-models/fas-itc/opusTCv20210807_transformer-big_2022-07-23.zip
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- README de OPUS-MT fas-itc: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/fas-itc/README.md
- Documentación de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Framework Marian NMT: https://marian-nmt.github.io/
- Corpus OPUS: https://opus.nlpl.eu/
