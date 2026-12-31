# Helsinki-NLP/opus-mt-tc-big-ar-gmq

## Resumen

`opus-mt-tc-big-ar-gmq` es un modelo de traducción automática neuronal desarrollado por el grupo de Tecnología del Lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde árabe (`ara`) hacia lenguas nórdicas septentrionales (`gmq`), concretamente danés, noruego bokmål y sueco, mediante un único modelo multilingüe con etiquetas de idioma destino.

Se trata de un transformer de tipo `transformer-big` entrenado originalmente con Marian NMT y convertido a PyTorch para la librería `transformers`. Cuenta con 238.446.751 parámetros y una arquitectura encoder-decoder clásica, sin mecanismos de atención lineal ni decodificación especulativa. Su relevancia actual reside en que ofrece traducción de calidad razonable para pares de baja o media representación (árabe a lenguas nórdicas) con licencia permisiva (Apache 2.0 / CC-BY 4.0), lo que permite integrarlo en pipelines propios sin coste de licencia.

El modelo se publicó en agosto de 2022 y se actualizó en diciembre de 2026. Es una opción ligera y desplegable en hardware modesto para tareas de traducción por lotes, subtitulado o localización de contenidos, aunque no incorpora capacidades generativas generales ni razonamiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, variante transformer-big) |
| Parametros totales | 238.446.751 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos en safetensors/pytorch compatibles con cuantización posterior en GGUF y conversiones de la comunidad |
| Idiomas soportados | Árabe (origen); danés, noruego bokmål y sueco (destino). Etiquetas de destino válidas adicionales: `>>dan<<`, `>>fao<<`, `>>isl<<`, `>>jut<<`, `>>nno<<`, `>>nob<<`, `>>non<<`, `>>nrn<<`, `>>ovd<<`, `>>qer<<`, `>>rmg<<`, `>>swe<<` |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian NMT en configuración `transformer-big`, implementada originalmente en C++ y convertida a PyTorch para su uso con `transformers` (`MarianMTModel` y `MarianTokenizer`). Es un encoder-decoder con atención completa estándar y tokenización SentencePiece con vocabularios de 32k tokens para origen y destino (`spm32k,spm32k`).

El entrenamiento se realizó sobre el corpus `opusTCv20210807`, procedente del repositorio OPUS, con los pipelines de `OPUS-MT-train`. La model card no detalla el número exacto de tokens de entrenamiento ni la composición del dataset, ni menciona etapas de RLHF o DPO, algo esperable en un modelo NMT puro. El modelo requiere una etiqueta de idioma destino al inicio de la frase (`>>dan<<`, `>>nob<<` o `>>swe<<`) para seleccionar la lengua de salida.

## Capacidades

- Traducción de texto de árabe a danés, noruego bokmål y sueco en un único modelo multilingüe con selección de destino mediante etiqueta.
- Generación texto-a-texto (`text2text-generation`) dentro de la tarea de traducción.
- Manejo de frases de entrada por lotes con padding, según el ejemplo oficial de la model card.
- Soporte de las etiquetas de destino listadas en la model card, incluidas variantes como `>>fao<<`, `>>isl<<` o `>>nno<<`, aunque el autor solo evalúa y documenta `dan`, `nob` y `swe`.
- No dispone de tool calling, capacidades de agente, modo de razonamiento ni visión.

## Casos de uso

- Localización masiva de documentación técnica: el modelo puede traducir por lotes contenidos en árabe hacia sueco, danés o noruego bokmål, siendo adecuado por su bajo coste computacional y licencia permisiva.
- Subtitulado y traducción de medios: traducción de guiones o transcripciones de árabe a lenguas nórdicas en pipelines offline donde se prioriza el throughput sobre la creatividad generativa.
- Atención al cliente multilingüe: traducción automática de mensajes entrantes en árabe a la lengua del agente (danés, noruego o sueco) como paso previo a la revisión humana.
- Traducción de contenido periodístico o editorial: generación de borradores traducidos a lenguas nórdicas que posteriormente revisa un editor nativo.
- Comercio electrónico internacional: traducción automática de descripciones de producto y reseñas entre árabe y nórdico para escaparates regionales.
- Investigación en traducción automática de bajos recursos: línea base para experimentos con pares árabe-gmq, dado que el modelo es abierto y reproducible con scripts de `OPUS-MT-train`.
- Traducción de formularios y correspondencia administrativa: automatización de flujos en organismos públicos que reciben documentación en árabe y necesitan versiones en nórdico.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto `flores101-devtest` (no verificados externamente).

| Tarea | Dataset | BLEU | chr-F |
|---|---|---|---|
| Traducción ara-dan | flores101-devtest | 28.8 | 0.56203 |
| Traducción ara-nob | flores101-devtest | 20.5 | 0.50833 |
| Traducción ara-swe | flores101-devtest | 27.3 | 0.55512 |

El rendimiento hacia noruego bokmål es notablemente inferior al alcanzado hacia danés y sueco, lo que sugiere una menor disponibilidad de corpus paralelo para ese par. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,5–1 GB de pesos más overhead de activaciones y vocabulario; cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, RTX 3060, RTX 4060, RTX 4090); en servidor, A100 o H100 resultan sobredimensionadas para esta carga.
- Cabe en consumer GPU sin problemas e incluso en CPU para traducción por lotes, dado el tamaño de 238 M de parámetros.
- Opciones de despliegue: `transformers` (MarianMTModel), servidor de inferencia con `transformers` o `TorchServe`, y conversiones comunitarias a GGUF para `llama.cpp`; no consta soporte oficial de vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-tc-big-ar-gmq | 238,4 M | no disponible | BLEU 28,8 ara-dan; 20,5 ara-nob; 27,3 ara-swe en FLORES-101 | Apache 2.0 / CC-BY 4.0 | Hugging Face, abierto |
| NLLB-200 distilado (600M) | ~600 M | 512 tokens (según modelo) | no disponible en la información proporcionada | CC-BY-NC 4.0 | Hugging Face |
| M2M-100 (418M) | ~418 M | 1024 tokens (según arquitectura) | no disponible en la información proporcionada | MIT | Hugging Face |
| MarianMT base (ara-sv, etc.) | ~75–130 M | no disponible | no disponible en la información proporcionada | Apache 2.0 / CC-BY 4.0 | Hugging Face |

La comparativa se basa únicamente en datos públicos de los modelos competidores; el rendimiento exacto por par para ellos no se ha verificado aquí. Frente a modelos como NLLB-200, la licencia de OPUS-MT (Apache 2.0 / CC-BY 4.0) es más permisiva para uso comercial que la CC-BY-NC de NLLB. M2M-100 usa licencia MIT y soporta más pares, pero con arquitectura y tamaño distintos.

## Limitaciones y advertencias

- Los datos de entrenamiento provienen de corpus públicos de OPUS, que pueden contener contenido sesgado, ofensivo o estereotipado, como advierte la propia model card.
- Sobreasignación a los pares `dan` y `swe`; el par `nob` muestra una calidad considerablemente menor (BLEU 20,5 frente a 28,8).
- El modelo solo traduce desde árabe hacia las lenguas nórdicas indicadas; no es un modelo bidireccional ni genera texto fuera de la tarea de traducción.
- Requiere etiquetas de idioma destino (`>>dan<<`, `>>nob<<`, `>>swe<<`) al inicio de cada frase; su omisión produce salidas incorrectas.
- Riesgo de alucinación menor que en modelos generativos grandes, pero puede omitir o parafrasear contenido en frases largas o con terminología especializada.
- La pipeline `translation` recomendada por versiones anteriores de la página fue eliminada en `transformers` 5; es necesario usar `MarianMTModel` o instalar `transformers<5`.
- Licencia dual Apache 2.0 / CC-BY 4.0: si se distribuye el modelo o derivados, hay que cumplir los términos de la licencia elegida.
- Los benchmarks oficiales figuran como no verificados por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-ar-gmq
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Repositorio de entrenamiento OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Framework Marian NMT: https://marian-nmt.github.io/
- Repositorio OPUS: https://opus.nlpl.eu/
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- README del par ara-gmq: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/ara-gmq/README.md
- Documentación de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Modelo original: https://object.pouta.csc.fi/Tatoeba-MT-models/ara-gmq/opusTCv20210807_transformer-big_2022-08-09.zip
- Traducciones de test: https://object.pouta.csc.fi/Tatoeba-MT-models/ara-gmq/opusTCv20210807_transformer-big_2022-08-09.test.txt
- Puntuaciones de test: https://object.pouta.csc.fi/Tatoeba-MT-models/ara-gmq/opusTCv20210807_transformer-big_2022-08-09.eval.txt
