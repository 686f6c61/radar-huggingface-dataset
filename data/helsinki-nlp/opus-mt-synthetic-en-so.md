# Helsinki-NLP/opus-mt-synthetic-en-so

## Resumen

Helsinki-NLP/opus-mt-synthetic-en-so es un modelo de traduccion automatica neuronal para el par de idiomas ingles-somali, desarrollado por el grupo Helsinki-NLP (Universidad de Helsinki) en el marco del proyecto OPUS. Se trata de un modelo baseline de arquitectura transformer-base entrenado exclusivamente con datos sinteticos generados mediante GPT-4o, disenado para medir el impacto de la generacion de datos sinteticos en escenarios de bajos recursos.

El modelo resuelve el problema de la escasez de corpus paralelos de calidad para idiomas poco representados como el somali. Forma parte del trabajo "Scaling Low-Resource MT via Synthetic Data Generation with LLMs" (arXiv:2505.14423), que propone traducir de forma directa (forward translation) el corpus English Europarl con GPT-4o para enriquecer los datos de entrenamiento. Con 0.3 GB de tamano en el repositorio, el modelo es ligero y esta pensado como referencia comparativa frente a modelos entrenados con datos reales o con combinaciones de datos reales y sinteticos.

El contexto de longitud no esta especificado en la model card; los modelos Marian suelen emplear secuencias de hasta 512 tokens por defecto, aunque este dato no se confirma en la informacion disponible. La licencia dual Apache-2.0 / CC-BY-4.0 facilita su uso tanto academico como comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-base (Marian, seq2seq encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos PyTorch estandar) |
| Idiomas soportados | Ingles (en), Somali (so) |
| Licencia | Apache-2.0 OR CC-BY-4.0 |
| Formato de pesos | PyTorch (modelo MARIAN) |

## Arquitectura y entrenamiento

El modelo usa la arquitectura Marian transformer-base, un encoder-decoder clasico de tipo seq2seq orientado a traduccion automatica. El entrenamiento se realizo sobre datos sinteticos obtenidos mediante forward translation: se partio del corpus Europarl en ingles y se tradujo al somali con GPT-4o, generando un corpus paralelo artificial destinado a paliar la falta de datos reales de alta calidad para el par english-somali.

El objetivo declarado del modelo es servir como baseline sintetico dentro de la comparacion del paper de referencia, no como un sistema de traduccion de produccion. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de ajuste fino adicional (RLHF, DPO o similares); estos datos son "no disponible" en la informacion proporcionada. El modelo se evalua con las metricas ChrF y COMET sobre FLORES+, cuyo enlace al dataset (openlanguagedata/flores_plus) figura en los tags del repositorio.

## Capacidades

- Traduccion automatica de texto entre ingles y somali (el repositorio apunta a direccion bidireccional en-where-so, aunque la generacion de los datos sinteticos fue en.)
- Generacion de texto libre en el dominio de la traduccion (no es un modelo de chat ni de instrucciones)
- Evaluacion de calidad de traduccion mediante metricas ChrF y COMET
- Soporte de procesamiento por lotes con tokenizer y padding (batched inference)
- No dispone de soporte documentado de tool calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues limitadas estrictamente al par en-so.

## Casos de uso

- Evaluacion academica de datos sinteticos: sirve como baseline para comparar el efecto de datos generados por LLM frente a corpus reales en pares de bajos recursos.
- Traduccion de documentos administrativos y legislativos: aunque entrenado con datos sinteticos de Europarl, el dominio se acerca al de textos institucionales, lo que puede resultar util para prototipos en ONG o administraciones con intereses en somali.
- Traduccion de paginas web o contenido de soporte basico: al ser un modelo ligero (0.3 GB), puede integrarse en pipelines con transformers en entornos con recursos limitados.
- Herramientas de traduccion asistida con revision humana: como modelo de primera pasada en un flujo de post-edicion humana.
- Generacion de corpus paralelos sinteticos adicionales: replicando el enfoque del paper para nuevos idiomas o dominios.
- Investigacion en adaptacion de dominio: modelo base para experimentar con fine-tuning en somali, dado su tamano reducido y licencia permisiva.
- Prototipos de traduccion offline o en edge: desplegable con pesos PyTorch en CPU sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre FLORES+ para el par english-somali (en-where-so):

| Par de idiomas | ChrF | COMET |
|---|---|---|
| English <-> Somali | 45.10 | 78.15 |

El paper tambien reporta resultados para otros pares de bajos recursos con el mismo enfoque sintetico (basque, scottish gaelic, icelandic, georgian, macedonian, ukrainian), con ChrF entre 49.49 y 57.72 y COMET entre 78.04 y 82.24. El par english-somali es el de menor ChrF de la tabla, lo que indica que se trata de un escenario de muy bajos recursos incluso dentro de la comparativa del propio paper.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 0.3 GB; con pesos en fp32 el consumo de inferencia es inferior a 1 GB (estimacion basada en el tamano del repo, no dato publicado).
- GPU recomendadas: innecesarias; el modelo puede ejecutarse en CPU. En caso de usar GPU, cualquier tarjeta consumer reciente (RTX 3060, RTX 4090) es sobrada; tambien A100/H100 por compatibilidad, aunque no aportan ventaja.
- Cabe en cualquier GPU consumer y en entornos sin GPU (CPU, Raspberry Pi, contenedores ligeros).
- Opciones de despliegue: Hugging Face transformers (MarianMTModel y MarianTokenizer), servidores de inferencia basados en transformers; no hay soporte documentado para llama.cpp, vLLM u Ollama en la informacion disponible (formato PyTorch, no GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento FLORES en-so | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-synthetic-en-so | no disponible (repo 0.3 GB) | no disponible | ChrF 45.10 / COMET 78.15 | Apache-2.0 OR CC-BY-4.0 | Hugging Face |
| Helsinki-NLP/opus-mt-en-so (modelo OPUS estandar) | no disponible | no disponible | no disponible | Apache-2.0 OR CC-BY-4.0 | Hugging Face |
| Modelos NLLB-200 (Meta, 600M-54B) | 600M a 54B | no disponible | no disponible | CC-BY-NC 4.0 | Hugging Face |

Nota: la comparativa con otros modelos del ecosistema OPUS o NLLB se menciona de forma general; los valores concretos de parametros, contexto y rendimiento de los modelos alternativos no estan disponibles en la informacion proporcionada y no se han completado.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos generados por GPT-4o: los errores sistematicos del traductor generador pueden propagarse al modelo, especialmente en terminologia tecnica o expresiones idiosincraticas del somali.
- El par english-somali presenta el ChrF mas bajo (45.10) de los pares evaluados en el paper, lo que sugiere limitaciones notables de calidad frente a idiomas con mas recursos.
- Sesgos heredados de Europarl y de GPT-4o: dominio restringido a textos institucionales y potencial sesgo de genero o terminologico.
- Riesgo de alucinacion en frases fuera del dominio de entrenamiento; no es un modelo de proposito general.
- Solo soporta ingles y somali; no es multilingue mas alla de ese par.
- No es un modelo de chat ni sigue instrucciones; el uso esperado es el de traduccion directa.
- Restricciones de licencia: Apache-2.0 y CC-BY-4.0 permiten uso comercial, pero el usuario debe cumplir los terminos de atribucion en el caso de CC-BY 4.0.
- No hay documentacion sobre el truncado o la longitud maxima de secuencia efectiva; se recomienda validar en textos largos antes de produccion.
- Las cifras de benchmark corresponden a evaluacion automatica sobre FLORES+; no hay resultados de evaluacion humana especificos para este par publicados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-synthetic-en-so
- Paper: https://arxiv.org/abs/2505.14423
- Dataset FLORES+: https://huggingface.co/datasets/openlanguagedata/flores_plus
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/
