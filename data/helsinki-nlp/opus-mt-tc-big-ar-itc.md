# Helsinki-NLP/opus-mt-tc-big-ar-itc

## Resumen

`opus-mt-tc-big-ar-itc` es un modelo de traducción automática neuronal desarrollado por el grupo de investigación en tecnología del lenguaje de la Universidad de Helsinki (Helsinki-NLP) dentro del proyecto OPUS-MT. Traduce desde árabe (`ara`) hacia siete lenguas itálicas: catalán, francés, gallego, italiano, portugués, rumano y español, además de admitir etiquetas de destino adicionales para variedades menores de la familia itálica.

Se trata de la variante "big" de la familia `transformer-big` de Marian NMT, con 239,476,876 parámetros y un repositorio de 3,1 GB en el Hub. Fue entrenado con datos de OPUS y conversión a PyTorch mediante `transformers`; su valor diferencial es cubrir un par de traducción de gran demanda (árabe hacia lenguas romances) con un único modelo multi-destino, en lugar de mantener siete pares independientes.

Es relevante ahora porque combina licencia permisiva (Apache 2.0 o CC-BY 4.0), disponibilidad en el Hub con soporte de `safetensors`, `pytorch` y `tf`, y resultados medibles en FLORES-101 y Tatoeba, lo que lo hace adecuado para integrarse en pipelines de traducción multilingüe para la península ibérica y Europa meridional.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (Marian NMT, variante `transformer-big`) |
| Parametros totales | 239.476.876 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors/pytorch/tf; cuantización no especificada por el autor) |
| Idiomas soportados | Origen: árabe (`ar`). Destino: catalán (`ca`), francés (`fr`), gallego (`gl`), italiano (`it`), portugués (`pt`), rumano (`ro`), español (`es`) y lenguas itálicas adicionales mediante etiquetas |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer encoder-decoder de Marian NMT, implementación en C++ optimizada para traducción automática neuronal, con variante "big" y parámetros del orden de 239 millones. Se ha convertido a PyTorch para su uso con la librería `transformers`, y el repositorio incluye también pesos en TensorFlow.

El entrenamiento se basa en corpus paralelos extraídos de OPUS (`https://opus.nlpl.eu/`), siguiendo las recetas de OPUS-MT-train y la versión de datos `opusTCv20210807` (versión original del modelo `opusTCv20210807_transformer-big_2022-07-28`). El modelo se entrenó de forma multi-destino con etiquetas de idioma de destino (por ejemplo `>>spa<<`, `>>fra<<`, `>>cat<<`) para dirigir la generación a cada lengua itálica. No se han publicado en la información disponible detalles sobre número de tokens de entrenamiento, tamaño exacto de los corpus ni procesos de RLHF o DPO. Tampoco se detalla si hubo destilación o técnicas de decodificación especulativa; el paquete de datos disponible no menciona optimizaciones de atención lineal.

## Capacidades

- Traducción automática directa de árabe a catalán, francés, gallego, italiano, portugués, rumano y español.
- Traducción hacia lenguas itálicas adicionales menores mediante etiquetas de destino documentadas (por ejemplo `>>ast<<`, `>>oci<<`, `>>fur<<`, `>>scn<<`, entre otras).
- Generación de texto condicionada (pipeline `text2text-generation`), con `pipeline: translation` en el Hub.
- Compatibilidad con `transformers`, `pytorch` y `tf`, así como con endpoints del Hub (`endpoints_compatible`).
- Inferencia por frases y párrafos con tokenización de origen y etiqueta de destino explícita.
- No soporta tool calling, ni razonamiento multi-paso, ni visión, ni audio: las capacidades se limitan a la traducción.

## Casos de uso

- Traducción de prensa y contenidos digitales árabes a español, catalán, francés o portugués: el modelo cubre el par directo `ara-spa`, `ara-cat`, `ara-fra` y `ara-por` con un único artefacto desplegable.
- Localización de documentación técnica y de producto hacia siete mercados: con un solo modelo se enrutan las peticiones mediante etiquetas de destino, reduciendo el coste operativo frente a mantener siete modelos independientes.
- Atención ciudadana multilingüe en administraciones con población arabófona: traducción de formularios, avisos y comunicaciones hacia catalán, gallego, español o rumano.
- Traducción en pipelines de e-commerce y soporte: las reseñas y consultas en árabe se pueden traducir a la lengua del mercado y almacenar como texto normalizado para análisis posterior.
- Subtitulado y transcripción multilingüe: procesado por lotes de textos en árabe hacia lenguas romances mediante el pipeline `translation` de `transformers`.
- Evaluación comparativa de MT: uso como línea base en experimentos de FLORES-101 o Tatoeba para pares árabe-itálicos, aprovechando que el autor publica métricas BLEU y chr-F.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados por el Hub) en el `model-index` de la model card:

| Dataset | Par de traducción | BLEU | chr-F |
|---|---|---|---|
| flores101-devtest | ara-cat | 28,7 | 0,55670 |
| flores101-devtest | ara-fra | 33,4 | 0,59715 |
| flores101-devtest | ara-glg | 23,5 | 0,51898 |
| flores101-devtest | ara-ita | 22,3 | 0,52523 |
| flores101-devtest | ara-por | 31,6 | 0,58260 |
| flores101-devtest | ara-ron | 22,4 | 0,51425 |
| flores101-devtest | ara-spa | 21,8 | 0,50203 |
| tatoeba-test-v2021-08-07 | ara-fra | 41,5 | 0,57876 |
| tatoeba-test-v2021-08-07 | ara-ita | 46,5 | 0,66888 |
| tatoeba-test-v2021-08-07 | ara-spa | 47,2 | 0,64686 |

En FLORES-101 los pares con francés y portugués destacan (BLEU 33,4 y 31,6), mientras que gallego, italiano, rumano y español quedan en el rango 21,8–23,5. En Tatoeba los valores son notoriamente más altos, lo que es coherente con la naturaleza de dominio más simple y de frases cortas de dicha colección.

## Requisitos de hardware

- VRAM estimada en FP32: en torno a 4,3 GB solo para pesos (3,1 GB de repositorio considerando pesos en varios formatos); en FP16 o BF16, aproximadamente 2–2,5 GB en inferencia.
- Con cuantización en 8 bits, el requisito de pesos se reduce a unos 1,2 GB; con 4 bits, aproximadamente 0,6–0,8 GB (no hay cifras oficiales publicadas; son estimaciones a partir del tamaño de parámetros).
- GPU recomendadas: cualquier GPU consumer con 4–8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente en FP16 o int8. Para procesamiento en lotes de alta concurrencia conviene A10, L4, A100 o H100.
- Cabe en GPU de consumo con holgura dado el tamaño de 239 M de parámetros: no se requiere hardware de datacenter para inferencia por lotes moderados.
- Despliegue: `transformers` (`pipeline('translation')`), exportación a ONNX, TensorFlow Serving y despliegue sobre Marian NMT en C++ para mayor throughput. También es convertible a GGUF mediante herramientas comunitarias, aunque el formato GGUF no aparece en los tags del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada. A título orientativo, un modelo de 239 M suele dar decenas a cientos de frases por segundo en GPUs modernas, pero no hay datos publicados por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-tc-big-ar-itc | 239,5 M | ara → ca/fr/gl/it/pt/ro/es y lenguas itálicas menores | Apache 2.0 / CC-BY 4.0 | no disponible | Hugging Face, `transformers` |
| Helsinki-NLP/opus-mt-ar-es (modelo bilingüe OPUS-MT) | no disponible | ara → es | Apache 2.0 (según la familia OPUS-MT) | no disponible | Hugging Face |
| Helsinki-NLP/opus-mt-ar-it (modelo bilingüe OPUS-MT) | no disponible | ara → it | Apache 2.0 (según la familia OPUS-MT) | no disponible | Hugging Face |
| NLLB-200 (Meta), variantes menores | 600 M a 54 B | más de 200 idiomas | CC-BY-NC 4.0 en variantes abiertas | no disponible en esta ficha | Hugging Face |

El modelo `ar-itc` aporta como ventaja táctica frente a los OPUS-MT bilingües la cobertura simultánea de siete destinos con etiquetas de voz compartidas y un tamaño "big". Frente a modelos multilingües de mayor escala (tipo NLLB), tiene menor cobertura lingüística global pero mucha menor huella de memoria y licencia claramente permisiva (Apache 2.0/CC-BY 4.0 frente a CC-BY-NC 4.0 de algunas variantes de NLLB).

## Limitaciones y advertencias

- El modelo solo traduce en la dirección árabe → itálico; no está diseñado para la dirección inversa.
- El autor no documenta sesgos específicos, pero al entrenarse sobre OPUS (corpus procedente de textos web y paralelos mixtos) puede heredar sesgos de dominio, registro y estandarización de corpus.
- Riesgo de alucinación en traducción: como cualquier NMT, puede omitir segmentos, duplicar contenido o inventar nombres propios cuando la entrada contiene baja frecuencia o dialectos árabes no estándar.
- La model card no especifica longitud máxima de contexto ni requisitos de preprocesado específicos para segmentos largos; conviene partir el texto en frases/unidades menores antes de traducir.
- La calidad cae en pares como ara-spa o ara-glg según FLORES (BLEU en el entorno de 21–23), por lo que pasa a ser una línea base aceptable pero no de estado del arte.
- La licencia del modelo es dual ("apache-2.0" o "cc-by-4.0" en los metadatos); el usuario debe revisar qué términos aplica a su uso comercial concreto.
- No hay información sobre cuantizaciones oficiales en el repositorio, ni sobre decodificación beam ni hiperparámetros recomendados más allá de los descargables por el usuario.
- El bajo número de descargas y likes (108 y 1 respectivamente en la fecha de la ficha) sugiere poca comunidad activa alrededor de este checkpoint concreto, en contraste con la familia bilingüe OPUS-MT.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-ar-itc
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Pipelines de entrenamiento OPUS-MT-train: https://github.com/Helsinki-NLP/Opus-MT-train
- Marian NMT: https://marian-nmt.github.io/
- OPUS, corpus paralelos: https://opus.nlpl.eu/
- Modelo original: https://object.pouta.csc.fi/Tatoeba-MT-models/ara-itc/opusTCv20210807_transformer-big_2022-07-28.zip
- Familia OPUS-MT para árabe en el Hub: https://huggingface.co/Helsinki-NLP (mockup de la model card truncada en el material disponible)
