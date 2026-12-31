# Helsinki-NLP/opus-mt-tc-big-fa-itc

## Resumen

`opus-mt-tc-big-fa-itc` es un modelo de traducción automática neuronal entrenado por el Grupo de Investigación en Tecnología del Lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde persa (`fas`) hacia lenguas itálicas, con salidas validadas para francés, italiano, portugués, rumano y español, además de un amplio conjunto de etiquetas de destino secundarias (catalán, gallego, occitano, sardo, latín, etc.).

Se trata de un transformer de tipo "big" entrenado con el framework Marian NMT y distribuido en formato compatible con la librería `transformers` (clases `MarianMTModel` y `MarianTokenizer`). El checkpoint declara 238.583.076 parámetros y un repositorio de 3,1 GB, lo que lo sitúa en la gama alta de los modelos OPUS-MT frente a las variantes "base" de menor tamaño.

Su relevancia práctica reside en que cubre un par de bajos recursos como el persa hacia varias lenguas europeas con un único modelo multilingüe, bajo licencia permisiva (Apache 2.0 o CC-BY 4.0) y con resultados publicados en FLORES-101 y Tatoeba. Es una pieza reutilizable para pipelines de traducción sin necesidad de entrenamiento propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante "big") |
| Parametros totales | 238.583.076 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no se documenta en la información proporcionada) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante; cuantización no documentada por el autor) |
| Idiomas soportados | Origen: persa (`fas`). Destino: francés, italiano, portugués, rumano y español; además de etiquetas de destino adicionales de la familia itálica |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | safetensors, PyTorch y TensorFlow (tags del Hub: pytorch, tf, safetensors) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer encoder-decoder de Marian NMT, una implementación en C++ orientada a traducción automática, posteriormente convertida a PyTorch para su uso con `transformers`. La variante "big" implica una configuración de mayor capacidad que las variantes base del proyecto OPUS-MT, coherente con los 238,6 millones de parámetros declarados.

El entrenamiento se realizó con los procedimientos de OPUS-MT-train sobre datos paralelos extraídos de OPUS, con el conjunto de datos de la Tatoeba Translation Challenge (versión `opusTCv20210807`, checkpoint `transformer-big` de fecha 2022-07-23). El modelo es multilingüe en el lado destino: requiere un token inicial de idioma con la forma `>>id<<` (por ejemplo `>>fra<<` o `>>spa<<`) para seleccionar la lengua de salida. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del corpus ni si se aplicaron etapas de RLHF o DPO (en un modelo NMT supervisado de esta familia no es lo habitual). Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Traducción automática de persa a francés, italiano, portugués, rumano y español.
- Salida hacia otras lenguas itálicas mediante etiquetas de destino adicionales declaradas en la model card (catalán, gallego, occitano, sardo, latín, entre otras).
- Generación texto-a-texto en sentido general, según la propia model card.
- Selección explícita de la lengua destino mediante token inicial `>>id<<`.
- Integración directa con `transformers` (`MarianMTModel`, `MarianTokenizer`).
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso, visión, audio ni modo "thinking".
- Capacidad multilingüe limitada a la dirección persa como origen y al conjunto itálico como destino.

## Casos de uso

- Traducción de documentación técnica del persa al español o al francés: el modelo permite procesar lotes de frases con `MarianMTModel` y seleccionar el idioma destino con el token `>>spa<<` o `>>fra<<`, sin entrenar un modelo específico por par.
- Localización de contenidos web y boletines hacia varias lenguas europeas: una misma instancia sirve para generar versiones en español, francés, portugués, italiano y rumano cambiando únicamente el token de destino.
- Atención al cliente multilingüe en mercados donde se reciben consultas en persa: se puede integrar como paso de traducción previo a un clasificador o a un sistema de respuesta en español.
- Subtitulado y traducción de transcripciones: al operar frase a frase, encaja en pipelines que segmentan audio transcrito y traducen cada segmento antes de la revisión humana.
- Investigación en traducción automática de bajos recursos: el par persa-itálico es un caso de estudio útil para comparar modelos OPUS-MT frente a sistemas neuronales de mayor tamaño.
- Preselección y anotación de corpus paralelos: traducción automática de textos persas para generar candidatos que luego se filtran con métricas de calidad o revisión humana.
- Traducción en entornos con recursos moderados: con 238,6 millones de parámetros puede desplegarse en una GPU de consumo o incluso en CPU para volúmenes moderados, a diferencia de modelos multilingües de miles de millones de parámetros.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Tarea | Dataset | BLEU | chr-F |
|---|---|---|---|
| Traducción fas-fra | flores101-devtest | 28,9 | 0,55883 |
| Traducción fas-ita | flores101-devtest | 19,7 | 0,49512 |
| Traducción fas-por | flores101-devtest | 27,6 | 0,54829 |
| Traducción fas-ron | flores101-devtest | 19,7 | 0,48821 |
| Traducción fas-spa | flores101-devtest | 19,4 | 0,47722 |
| Traducción fas-fra | tatoeba-test-v2021-08-07 | 37,5 | 0,57949 |

No se han publicado en la información disponible resultados de benchmarks adicionales ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): en torno a 1 GB solo para pesos (238,6 M de parámetros), más memoria para activaciones y el tokenizador; el repositorio completo ocupa 3,1 GB por incluir varios formatos de pesos.
- En fp16/bf16 la huella de pesos baja aproximadamente a 0,5 GB, lo que permite ejecución cómoda en GPU de consumo.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A10, A100 o H100 funcionan sin problemas, aunque el modelo no aprovecha el exceso de memoria.
- Cabe en GPU de consumo (GTX 1660, RTX 3050, RTX 4060, etc.) y también en CPU para cargas por lotes moderadas.
- Opciones de despliegue: `transformers` con `MarianMTModel` es la vía documentada; al ser un modelo Marian también puede exportarse a otros runtimes de inferencia, aunque la información proporcionada no detalla soporte específico en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-tc-big-fa-itc | 238,6 M | no disponible | BLEU 28,9 fas-fra (FLORES-101), 19,4 fas-spa | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Otras variantes OPUS-MT "base" para pares persa-itálico | no disponible | no disponible | no disponible | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Modelos NMT multilingües de gran escala (familia NLLB) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de cifras concretas de los modelos comparables, por lo que la comparación cuantitativa queda limitada a los datos del propio `opus-mt-tc-big-fa-itc`.

## Limitaciones y advertencias

- Sesgos: el modelo se entrenó con conjuntos públicos de OPUS que pueden contener contenido ofensivo, estereotipos históricos y actuales; la propia model card incluye un aviso al respecto.
- Riesgo de alucinación y errores de traducción: como todo modelo NMT, puede producir traducciones fluidas pero incorrectas, omitir información o inventar contenido en segmentos ambiguos; se recomienda revisión humana en usos sensibles.
- Cobertura lingüística asimétrica: el persa solo funciona como idioma origen y el destino está restringido a la familia itálica; no traduce en sentido inverso ni entre lenguas itálicas.
- Requisito de etiqueta de idioma: es obligatorio prefijar el texto con `>>id<<`; omitirlo o usar una etiqueta no válida degrada o invalida la salida.
- Longitud de contexto no documentada: los modelos Marian tienen límites de longitud por segmento; no se especifica el valor exacto en la información disponible.
- Licencia: doble opción Apache 2.0 o CC-BY 4.0; conviene verificar cuál se aplica al uso comercial concreto y mantener la atribución correspondiente.
- Calidad desigual por par: los BLEU declarados varían entre 19,4 y 28,9 en FLORES-101, con francés y portugués claramente por encima de español, italiano y rumano.
- Uso en producción: al ser un modelo de 2022 y con métricas no verificadas (`verified: false`), conviene evaluarlo en el dominio objetivo antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-fa-itc
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- README del par fas-itc: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/fas-itc/README.md
- Modelo original (Marian): https://object.pouta.csc.fi/Tatoeba-MT-models/fas-itc/opusTCv20210807_transformer-big_2022-07-23.zip
- Documentación de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Marian NMT: https://marian-nmt.github.io/
- Corpus OPUS: https://opus.nlpl.eu/
