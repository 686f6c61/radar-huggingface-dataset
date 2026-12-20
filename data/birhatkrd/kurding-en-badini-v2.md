# birhatkrd/kurding-en-badini-v2

## Resumen

`birhatkrd/kurding-en-badini-v2` es un modelo de generacion texto-a-texto publicado en Hugging Face por el usuario `birhatkrd` el 20 de diciembre de 2026. Los metadatos del Hub lo identifican como una instancia de la arquitectura `m2m_100`, la familia de modelos seq2seq multilingues presentada por Facebook AI Research en el paper arXiv:1910.09700. El checkpoint pesa 615.073.792 parametros y ocupa 2,5 GB en el repositorio, lo que concuerda con un m2m_100 de tamano base (aproximadamente 615M parametros) en precision de 32 bits.

El nombre del repositorio sugiere un fine-tuning orientado a traduccion entre kurdo (probablemente kurmanji, "kurding") e ingles, aunque la model card no lo confirma: se trata de la plantilla autogenerada por el Hub, con todos los campos marcados como "[More Information Needed]". No hay informacion sobre datos de entrenamiento, licencia, idiomas declarados ni evaluacion.

Su relevancia es limitada pero concreta: los modelos m2m_100 son una base solida y bien documentada para tareas de traduccion y generacion seq2seq en idiomas de bajos recursos, y este checkpoint puede servir como punto de partida para quien necesite un modelo kurdo-ingles ligero. No obstante, al carecer de model card sustantiva y de licencia explicita, su uso en produccion requiere verificacion previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | m2m_100 (transformer encoder-decoder seq2seq) |
| Parametros totales | 615.073.792 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a 8 y 4 bits factible con herramientas estandar, no documentada por el autor) |
| Idiomas soportados | no disponible (el nombre del repo sugiere kurdo e ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada en los tags del Hub es `m2m_100`, correspondiente al modelo presentado en "Massively Multilingual Speech Translation" (arXiv:1910.09700). Se trata de un transformer encoder-decoder de tipo seq2seq disenado para traduccion entre pares de idiomas, con vocabulario compartido y mecanismos de adaptacion para lenguas de bajos recursos. El m2m_100 base tiene 12 capas de encoder y 12 de decoder, con dimension de modelo de 1024 y 16 cabezas de atencion, lo que da lugar a los aproximadamente 615M de parametros observados en los metadatos.

No hay informacion sobre el procedimiento de entrenamiento de este checkpoint concreto: se desconoce el dataset, el numero de tokens, si hubo fine-tuning supervisado sobre pares kurdo-ingles, si se aplico RLHF o DPO, y que hiperparametros se usaron. La model card es la plantilla por defecto del Hub sin rellenar. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto condicionada a una entrada, en modalidad texto-a-texto (pipeline `text2text-generation`).
- Traduccion automatica entre idiomas, presumiblemente kurdo e ingles segun el nombre del repositorio, aunque no esta confirmado.
- Adecuado para tareas seq2seq en general: resumen, parafraseo o reescritura, siempre que se haya entrenado para ello (no documentado).
- Soporte multilingue heredado de la arquitectura m2m_100, si el fine-tuning no ha degradado el vocabulario compartido.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion kurdo-ingles en documentos tecnicos: el modelo puede traducir parrafos completos si el fine-tuning se ha realizado sobre ese par de idiomas, aprovechando el vocabulario compartido de m2m_100 para lenguas de bajos recursos.
- Localizacion de interfaces y contenidos web: integrado en un pipeline de preprocesado que envie cadenas cortas al modelo y valide la salida con un corrector ortografico o un modelo de calidad.
- Generacion de subtitulos y transcripciones traducidas: combinado con un sistema ASR previo, el modelo puede traducir segmentos de texto a ingles para publicacion en plataformas internacionales.
- Investigacion en traduccion de bajos recursos: como baseline reproducible para comparar tecnicas de fine-tuning o aumento de datos en kurdo, al ser un checkpoint publico y ligero.
- Prototipado de asistentes multilingues: en entornos de investigacion donde se necesite un componente seq2seq pequeno para normalizar o traducir consultas antes de pasarlas a un LLM mayor.
- Educacion y divulgacion: generacion de materiales bilingues kurdo-ingles en contextos donde no hay traductores automaticos comerciales de calidad para ese par.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,5 GB solo para pesos, mas overhead de activaciones y KV cache; en torno a 3-4 GB en total para secuencias moderadas.
- En fp16/bf16: aproximadamente 1,3 GB de pesos, con un total de 2-3 GB de VRAM.
- En cuantizacion de 8 bits: alrededor de 700 MB de pesos; en 4 bits, unos 400 MB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4060, RTX 4090). En entornos de servidor, A100, H100 o L4 son sobredimensionadas para este tamano y solo tendrian sentido en despliegues de alto throughput.
- Cabe en GPU consumer sin problema, incluso en GPUs integradas con 8 GB de memoria compartida.
- Opciones de despliegue: `transformers` con `M2M100ForConditionalGeneration`, `text-generation-inference` (TGI) para servir el modelo, y exportacion a ONNX para inferencia en CPU. No hay GGUF publicado, pero puede generarse con `llama.cpp` o `ctranslate2` (CTranslate2 es la via habitual para modelos m2m_100).
- Latencia y throughput estimados: no disponibles; para un modelo de 615M en una RTX 4090 se espera del orden de decenas de miles de tokens por segundo en batch, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `birhatkrd/kurding-en-badini-v2` | 615M | no disponible | no disponible | Hugging Face, 0 descargas |
| `facebook/m2m100_418M` | 418M | 1024 tokens (posiciones) | MIT | Hugging Face, ampliamente usado |
| `facebook/m2m100_1.2B` | 1,2B | 1024 tokens (posiciones) | MIT | Hugging Face |
| `facebook/nllb-200-distilled-600M` | 600M | 1024 tokens (posiciones) | CC-BY-NC 4.0 | Hugging Face |

La comparativa se basa en la arquitectura declarada y en el tamano de parametros; no hay datos de rendimiento del checkpoint de `birhatkrd` para comparar calidad de traduccion. Frente a `facebook/m2m100_418M`, este modelo es un 47% mas grande y probablemente herede el vocabulario y la base del m2m_100 original, pero la falta de model card impide confirmar si el fine-tuning mejora o degrada la calidad respecto al modelo base. `nllb-200-distilled-600M` es el competidor mas directo en tamano, pero su licencia CC-BY-NC restringe el uso comercial, mientras que la licencia de este checkpoint es desconocida.

## Limitaciones y advertencias

- La model card es la plantilla autogenerada del Hub: no hay informacion sobre datos de entrenamiento, evaluacion, sesgos ni uso previsto.
- Licencia no disponible: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de cualquier despliegue en produccion.
- Idiomas no declarados: aunque el nombre sugiere kurdo e ingles, no hay confirmacion oficial; el modelo podria no funcionar correctamente en otros idiomas pese a la base multilingue de m2m_100.
- Riesgo de alucinacion en traduccion: los modelos seq2seq de este tamano pueden omitir, duplicar o inventar contenido en segmentos largos o con vocabulario especializado.
- Longitud de contexto no documentada: la arquitectura m2m_100 original usa posiciones absolutas con un maximo de 1024 tokens, pero no se confirma que este checkpoint respete ese limite.
- Sin resultados de benchmarks: no hay evidencia publicada de calidad de traduccion ni de comparacion con modelos establecidos.
- 0 descargas y 0 likes en el Hub: no hay senales de uso o validacion por parte de la comunidad.
- El nombre "badini" podria referirse a un dialecto kurdo concreto (badini, kurmanji del norte de Irak); la calidad puede variar segun el dialecto de la entrada.

## Enlaces

- Hugging Face: https://huggingface.co/birhatkrd/kurding-en-badini-v2
- Paper de la arquitectura m2m_100: https://arxiv.org/abs/1910.09700
- Modelo base de referencia: https://huggingface.co/facebook/m2m100_418M
- Modelo base de mayor tamano: https://huggingface.co/facebook/m2m100_1.2B
- Alternativa multilingue comparable: https://huggingface.co/facebook/nllb-200-distilled-600M
