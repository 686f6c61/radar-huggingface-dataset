# Helsinki-NLP/opus-mt-tc-big-eu-itc

## Resumen

`opus-mt-tc-big-eu-itc` es un modelo de traducción automática neuronal desarrollado por el grupo Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde euskera hacia lenguas itálicas, y su combinación evaluada y principal es euskera-castellano (eus-spa), aunque el modelo admite decenas de etiquetas de lengua destino itálicas mediante el token inicial `>>id<<`.

La arquitectura es un transformer de tipo *big* entrenado originalmente con Marian NMT y convertido a PyTorch para la librería `transformers`. El checkpoint publicado en el Hub tiene 234.769.051 parámetros y un tamaño de repositorio de 3,1 GB, con pesos en safetensors, PyTorch y TensorFlow. El entrenamiento se realizó con el corpus opusTCv20210807 y tokenización SentencePiece de 32.000 unidades.

Es relevante porque cubre una dirección lingüística poco representada (eus-spa con etiquetas para itálicas) con licencia permisiva (Apache 2.0 o CC-BY 4.0), lo que permite integrarlo en producción sin restricciones comerciales y desplegarlo en infraestructura modesta gracias a su tamaño de 235 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq tipo big (Marian NMT), encoder-decoder |
| Parametros totales | 234.769.051 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Origen: euskera (eus). Destino: lenguas itálicas, con eus-spa como par evaluado; etiquetas válidas como `>>fra<<`, `>>ita<<`, `>>spa<<`, `>>por<<`, `>>cat<<`, `>>glg<<`, entre otras |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | safetensors, PyTorch y TensorFlow |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian NMT de tipo transformer-big: encoder y decoder con mecanismo de atención estándar, entrenado en C++ con Marian y posteriormente convertido a `transformers` mediante la clase `MarianMTModel`. La tokenización utiliza SentencePiece con vocabulario de 32.000 unidades para origen y destino (`spm32k,spm32k`). No emplea MoE, ni *thinking mode*, ni mecanismos de atención lineal o decodificación especulativa documentados.

Los datos de entrenamiento provienen de la colección opusTCv20210807, agregada desde OPUS y procesada con los pipelines oficiales de OPUS-MT-train. No se especifica el número exacto de tokens ni si hubo RLHF o DPO; el modelo es de traducción supervisada estándar sin etapas de alineación por preferencias. La versión original de Marian se publicó como `opusTCv20210807_transformer-big_2022-07-23.zip` en el repositorio de Tatoeba-MT-models.

## Capacidades

- Traducción automática neuronal de euskera a una lista amplia de lenguas itálicas seleccionables mediante el token inicial `>>id<<` (por ejemplo, `>>spa<<`, `>>fra<<`, `>>ita<<`).
- Generación de texto condicionada a una tarea de traducción (text2text).
- Soporte multilingüe de destino: el modelo acepta decenas de etiquetas válidas, desde fra, ita o spa hasta variantes como lad, roh, scn o vec.
- Funciona con el pipeline `translation` en versiones de `transformers` anteriores a la 5; en `transformers>=5` se invoca directamente con `MarianMTModel` y `MarianTokenizer`.
- Compatibilidad con `endpoints_compatible` del Hub y con TensorFlow/PyTorch/safetensors.
- No dispone de soporte de *tool calling*, capacidades de agente, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Traducción administrativa euskera-castellano: con una BLEU de 50,3 en Tatoeba, es apto para la localización de comunicaciones institucionales y textos oficiales en el País Vasco donde ambas lenguas son cooficiales.
- Atención al público bilingüe: el modelo permite traducir mensajes de usuarios desde euskera a castellano o a otras lenguas itálicas mediante `>>fra<<`, `>>ita<<` y similares, en chatbots con soporte de varias lenguas de destino sin desplegar modelos distintos.
- Localización de micrositios y catálogos: puede integrarse en pipelines de traducción de contenido corto (producto, FAQ, avisos) con coste bajo gracias a los 235 millones de parámetros.
- Doblaje o subtitulado hacia francés, italiano o castellano: admite `>>fra<<`, `>>ita<<` y `>>spa<<` desde una única fuente en euskera, útil en proyectos audiovisuales de catalogación lingüística.
- Investigación en traducción de lenguas minorizadas: sirve como línea base reproducible (modelo y datos públicos) para comparar arquitecturas o estrategias de adaptación al euskera.
- Generación de datos de entrenamiento: traducir corpus en euskera a castellano para crear datos paralelos sintéticos destinados a otros modelos o sistemas auxiliares en tareas de clasificación y búsqueda.
- Traducción de borradores en entornos educativos: por su tamaño moderado, se puede servir localmente en laboratorios o campus para prácticas y evaluación de traducción sin salida a servicios cloud.

## Benchmarks y rendimiento

Datos declarados por el autor (sin verificación independiente, `verified: false`):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Translation eus-spa | tatoeba-test-v2021-08-07 | BLEU | 50.3 |
| Translation eus-spa | tatoeba-test-v2021-08-07 | chr-F | 0.68019 |

No se han publicado resultados de benchmarks adicionales en la información disponible. La model card referencia también ficheros de evaluación (`benchmark_results.txt` y `benchmark_translations.zip`) accesibles desde los enlaces de evaluación indicados en la ficha.

## Requisitos de hardware

- Memoria estimada para inferencia: en FP32, aproximadamente 0,94 GB para los 234,8 millones de parámetros, más activaciones y búferes; en FP16/BF16 se reduce a unos 0,47 GB de pesos. Con cuantización a 8 bits se puede bajar a unos 0,24 GB de pesos, aunque los formatos de cuantización no están documentados en la información disponible.
- GPU recomendadas: cualquier GPU con más de 2 GB de VRAM es suficiente para inferencia en FP16; resultan adecuadas A100, H100, L4, L40, RTX 4090, RTX 3090 o A10G, donde el modelo ocupa una fracción mínima de la VRAM.
- Cabe en GPU de consumo: sí, en cualquiera con al menos 2-4 GB de VRAM (GTX 1650, RTX 3050, RTX 4090); también puede ejecutarse en CPU.
- Opciones de despliegue: `transformers` con `MarianMTModel` (PyTorch o TensorFlow), servidores de inferencia compatibles con `transformers` como TGI o vLLM (no documentado específicamente, pero soportado por el formato safetensors); también en el Hub mediante Inference Endpoints.
- Latencia y rendimiento: no disponible. Con 235 M de parámetros y un encoder-decoder compacto se espera baja latencia por frase y buen throughput en GPU, pero no hay cifras oficiales publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Helsinki-NLP/opus-mt-tc-big-eu-itc | 234,8 M | No disponible | Apache 2.0 / CC-BY 4.0 | Objeto de esta ficha; eus → itálicas con etiquetas `>>id<<` |
| Helsinki-NLP/opus-mt-eu-es | No disponible en la información proporcionada | No disponible | Apache 2.0 / CC-BY 4.0 | Variantes anteriores del mismo grupo, tamaño menor, sin soporte multilingüe de destino |
| Marriage/opus-mt-eu-es o recetas similares | No disponible en la información proporcionada | No disponible | No disponible | No hay datos en la búsqueda web para comparar con rigor |

No se dispone en la información proporcionada de cifras comparativas homogéneas (parámetros, contexto, benchmarks) de alternativas como OPUS-MT `eu-es` estándar o modelos comerciales de traducción; la única comparativa verificable es que `opus-mt-tc-big-eu-itc` es la variante *big* y multilingüe de destino del proyecto OPUS-MT para eus-itálicas.

## Limitaciones y advertencias

- Sesgos: el modelo se entrena sobre conjuntos públicos de OPUS que pueden contener contenido ofensivo, estereotipos y sesgos históricos; la propia model card advierte de este riesgo.
- Alucinación y errores: como todo modelo NMT, puede producir traducciones plausibles pero incorrectas en dominios poco representados, nombres propios y términos técnicos o jurídicos.
- Idioma y cobertura: la fuente es exclusivamente euskera; el destino se restringe a lenguas itálicas con etiquetas `>>id<<`. No cubre otras familias lingüísticas.
- Restricciones de licencia: doble licencia Apache 2.0 o CC-BY 4.0; conviene verificar cuál aplica en el uso comercial y citar adecuadamente al grupo de la Universidad de Helsinki.
- Longitud de contexto no documentada: textos largos deben segmentarse en frases o párrafos para evitar degradaciones y truncamientos.
- Dependencia de versión: el pipeline `translation` de `transformers` se elimina en la versión 5; en versiones nuevas hay que usar las clases `MarianMTModel` y `MarianTokenizer` directamente.
- Uso responsable en producción: conviene añadir revisión humana en sectores regulados (sanidad, justicia, administración) y evaluar la calidad en el dominio concreto antes de desplegar.
- No disponibilidad de cuantización oficial ni de datos de latencia/throughput: cualquier cifra de rendimiento operativo debe medirse internamente.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-eu-itc
- Modelo original Marian: https://object.pouta.csc.fi/Tatoeba-MT-models/eus-itc/opusTCv20210807_transformer-big_2022-07-23.zip
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Tatoeba Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- README del par eus-itc: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/eus-itc/README.md
- Recursos OPUS: https://opus.nlpl.eu/
- Marian NMT: https://marian-nmt.github.io/
- Documentación de Marian en `transformers`: https://huggingface.co/docs/transformers/model_doc/marian
- Traducciones del conjunto de test: https://object.pouta.csc.fi/Tatoeba-MT-models/eus-itc/opusTCv20210807_transformer-big_2022-07-23.test.txt
- Puntuaciones del conjunto de test: https://object.pouta.csc.fi/Tatoeba-MT-models/eus-itc/opusTCv20210807_transformer-big_2022-07-23.eval.txt
- Ficheros de evaluación en el repositorio: benchmark_results.txt y benchmark_translations.zip
