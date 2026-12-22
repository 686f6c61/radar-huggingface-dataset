# bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_7400e0fb

## Resumen

NovoMolGen_t5gemma_157m_smiles_atomwise_7400e0fb es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se basa en la arquitectura t5gemma (un encoder-decoder derivado de Gemma adaptado al paradigma T5) y esta especializado en generacion de moleculas representadas como cadenas SMILES con tokenizacion atomwise, es decir, token a token por atomo.

El modelo cuenta con 156.052.992 parametros (aproximadamente 157 millones) y se distribuye en formato safetensors bajo licencia Apache 2.0. Su relevancia radica en que aplica la parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384, lo que permite escalar el ancho del modelo sin reajustar hiperparametros de entrenamiento; para este checkpoint, con d_model = 768, el multiplicador de readout es logit_mult = 0,5.

Es un modelo de nicho, orientado a investigacion en generacion molecular y diseno de farmacos asistido por IA, no a proposito general. La informacion publica disponible es escasa: no se documentan idiomas, benchmarks ni detalles del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer derivado de Gemma) |
| Parametros totales | 156.052.992 (~157M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| d_model | 768 |
| d_base (muP) | 384 |
| logit_mult (muP readout) | 0,5 (384 / 768) |
| Tarea | text2text-generation (SMILES atomwise) |
| Tamano del repo | 9,4 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura t5gemma, una adaptacion del transformer de Gemma al esquema encoder-decoder de T5, disenada para tareas de generacion condicionada (text2text). En este caso la entrada y la salida son cadenas SMILES tokenizadas a nivel de atomo (atomwise), lo que permite al modelo operar sobre la estructura molecular con una granularidad mas fina que la tokenizacion por subpalabras.

El entrenamiento se realiza bajo parametrizacion muP con anchura base d_base = 384. Esto implica que los logits deben escalarse por el factor 384 / d_model antes de muestrear; para este checkpoint (d_model = 768) el factor es 0,5. La model card advierte explicitamente de que no se debe muestrear con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar dicho multiplicador, ya que la temperatura efectiva de los logits seria incorrecta. Se recomienda cargar el modelo mediante la funcion load_novomolgen, que instala el hook de escalado de readout automaticamente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en formato SMILES a partir de representaciones tokenizadas atomwise.
- Modelado de lenguaje quimico condicionado (text2text): transformacion de una secuencia de entrada en una secuencia de salida.
- Aplicable a tareas de generacion molecular y exploracion del espacio quimico.
- Soporte de escalado muP para ajuste de hiperparametros al cambiar la anchura del modelo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni multilingue.
- No se documenta modo de pensamiento (thinking) ni etiquetas think.

## Casos de uso

- Generacion de moleculas candidatas en pipelines de descubrimiento de farmacos: el modelo produce cadenas SMILES validas que pueden filtrarse posteriormente con herramientas de quimioinformatica (RDKit) para evaluar propiedades ADMET y similitud estructural.
- Aumento de datos para entrenamiento de modelos quimicos: dado un conjunto semilla de moleculas, el modelo puede generar variantes que amplien el espacio de entrenamiento de clasificadores o predictores de propiedades.
- Exploracion de espacio quimico en investigacion academica: util para estudiar la distribucion aprendida de SMILES y comparar estrategias de tokenizacion (atomwise frente a subword).
- Generacion condicionada de analogos estructurales: al ser un modelo text2text, puede adaptarse para transformar una molecula de entrada en analogos con modificaciones controladas, util en quimica medicinal.
- Prototipado rapido de modelos de lenguaje quimico: su tamano (~157M) permite experimentar en una sola GPU consumer, lo que lo hace adecuado para validar hipotesis antes de escalar a modelos mayores.
- Base para fine-tuning en tareas especificas de quimica: el checkpoint preentrenado puede ajustarse con datasets propios (por ejemplo, moleculas con actividad biologica conocida) para tareas de generacion dirigida.
- Evaluacion de tecnicas de parametrizacion muP: sirve como caso de estudio reproducible para verificar el efecto del escalado de readout en modelos de distinta anchura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,6 GB solo para pesos (157M parametros x 4 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,3 GB para pesos, mas overhead.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,16 GB; en 4 bits: aproximadamente 0,08 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia; cabe en GPUs consumer como RTX 3060, RTX 4090, e incluso en CPU para inferencia lenta.
- Opciones de despliegue: la model card solo menciona carga mediante load_novomolgen con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la categoria de modelos de lenguaje quimico de ~150M parametros basados en t5gemma, pero no se han encontrado alternativas comparables con datos verificables en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_157m_smiles_atomwise_7400e0fb | 156M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card advierte de que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador muP (logit_mult = 0,5 para d_model = 768); hacerlo produce una temperatura efectiva incorrecta.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre datos quimicos, puede reflejar sesgos del dataset de entrenamiento (sobrerrepresentacion de ciertas familias de moleculas).
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validacion con RDKit u otras herramientas.
- No se documentan idiomas soportados; el modelo opera sobre SMILES, no sobre lenguaje natural.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni condiciones de atribucion especificas.
- El modelo tiene solo 2 descargas y 0 likes en Hugging Face, lo que sugiere que es un checkpoint de investigacion poco validado por la comunidad.
- El tamano del repo (9,4 GB) es desproporcionado respecto al tamano de los pesos (~0,6 GB en fp32), lo que sugiere que puede contener otros artefactos (checkpoints intermedios, optimizador, etc.) no documentados.
- No se documenta la longitud de contexto, lo que limita el diseno de aplicaciones que requieran secuencias largas.
- La fecha de creacion del repositorio (2026-12-22) es posterior a la fecha actual, lo que puede indicar un error en los metadatos o una fecha futura de publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_7400e0fb
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
