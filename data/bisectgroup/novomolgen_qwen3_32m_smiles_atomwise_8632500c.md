# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_8632500c

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_8632500c es un checkpoint de lenguaje químico preentrenado de la familia NovoMolGen, publicado por bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3 con 31,9 millones de parametros, orientado a la generacion de moleculas representadas en notacion SMILES mediante un esquema de tokenizacion atomwise. El modelo esta entrenado bajo maximal-update parameterization (muP) con una anchura base de 384, lo que permite escalar hiperparametros entre distintos tamanos de la familia.

El modelo resuelve la tarea de modelado de lenguaje aplicado a quimica computacional: generar, completar y puntuar cadenas SMILES validas como representacion de estructuras moleculares. Su relevancia radica en que forma parte de una familia disenada con muP para transferir configuraciones de entrenamiento entre escalas, y en que se distribuye con licencia Apache 2.0 y pesos en safetensors compatibles con transformers y text-generation-inference.

El checkpoint tiene un tamano de repositorio de 1,9 GB y no registra descargas ni likes en el momento de la consulta. La model card advierte de un requisito critico: la escala de readout de muP (`logit_mult = 384 / d_model`), que en este checkpoint concreto (`d_model = 384`) resulta igual a 1, por lo que no requiere correccion numerica, aunque si se recomienda cargar mediante `load_novomolgen` para mantener la coherencia con el resto de la familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (decoder-only, causal LM) |
| Parametros totales | 31.928.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de la familia Qwen3, con `d_model = 384` y 31,9 millones de parametros totales. El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, de modo que la escala de readout aplicada a los logits es `logits = raw_logits * (384.0 / d_model)`. Para este checkpoint, al coincidir `d_model` con `d_base`, el multiplicador `logit_mult` es exactamente 1.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La tokenizacion es atomwise sobre cadenas SMILES, lo que implica que el vocabulario y la segmentacion estan adaptados a la sintaxis de notacion molecular en lugar de a texto general. La carga debe realizarse a traves de `load_novomolgen`, que instala automaticamente el hook de escalado de readout de muP; muestrear directamente con `AutoModelForCausalLM` sin aplicar dicho multiplicador produciria una temperatura efectiva incorrecta en anchuras distintas de 384.

## Capacidades

- Generacion de cadenas SMILES validas como representacion de moleculas.
- Modelado de lenguaje causal sobre secuencias quimicas tokenizadas atomwise.
- Puntuacion de probabilidad de secuencias SMILES (util para filtrado y ranking de candidatos).
- Completado de prefijos moleculares y generacion condicionada por prefijo.
- Integracion con el ecosistema transformers y con text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`).
- Compatibilidad con el esquema de escalado muP de la familia NovoMolGen para transferencia de hiperparametros entre escalas.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de librerias de moleculas candidatas: el modelo muestrea SMILES desde la distribucion aprendida para construir conjuntos de candidatos en fases tempranas de descubrimiento de farmacos, antes de aplicar filtros de propiedad y docking.
- Filtrado y ranking de moleculas: al ser un modelo de lenguaje causal, permite calcular la verosimilitud de SMILES propuestos y ordenarlos por plausibilidad quimica, descartando estructuras improbables antes de simulaciones costosas.
- Completado de fragmentos moleculares: dado un prefijo SMILES correspondiente a un fragmento o scaffold, el modelo genera continuaciones que completan la estructura, util en diseno basado en fragmentos.
- Aumento de datos en quimica computacional: generacion de variantes sintacticamente validas de SMILES para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Experimentacion con muP: al ser un checkpoint de 32M con `d_model = 384`, sirve como punto de partida de bajo coste para estudiar el escalado de hiperparametros y la transferencia de configuraciones a modelos mayores de la misma familia.
- Prototipado en pipelines de TGI: los tags de compatibilidad con text-generation-inference y endpoints permiten desplegar el modelo como servicio de generacion de texto para integrarlo en flujos internos de generacion molecular.
- Evaluacion comparativa de tokenizacion atomwise: permite analizar el impacto de la tokenizacion atomwise frente a tokenizaciones basadas en caracteres o en fragmentos sobre la validez de los SMILES generados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 128 MB para los pesos (31,9M parametros x 4 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 64 MB para los pesos, mas overhead de runtime.
- El modelo cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia de baja latencia.
- El tamano del repositorio (1,9 GB) es muy superior al de los pesos, por lo que la descarga y el almacenamiento dominan el coste frente a la inferencia.
- Opciones de despliegue: transformers (via `load_novomolgen`), text-generation-inference (tags `text-generation-inference` y `endpoints_compatible`). No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el checkpoint comparte arquitectura Qwen3 con otros modelos de la familia NovoMolGen de bisectgroup, pero no se han facilitado parametros, contexto ni resultados de esos otros checkpoints.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_atomwise_8632500c | 31,9M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Otros checkpoints NovoMolGen (qwen3) | no disponible | no disponible | Apache 2.0 (segun tags de la familia) | no disponible |
| Alternativas de generacion molecular | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requisito critico de muP: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de readout `logit_mult = 384 / d_model`; en este checkpoint es 1, pero en otros de la familia con `d_model` distinto de 384 la temperatura efectiva seria incorrecta. Cargar siempre mediante `load_novomolgen`.
- El modelo esta especializado en notacion SMILES; no es un modelo de lenguaje natural y no se documentan idiomas soportados.
- No se documenta la longitud de contexto, por lo que la generacion de moleculas muy grandes podria truncarse sin garantia explicita.
- No hay informacion sobre sesgos, tasa de alucinacion (SMILES invalidos) ni validacion quimica de las salidas; en produccion es imprescindible aplicar un validador de SMILES y filtros de propiedad.
- No se documenta el dataset de entrenamiento ni posibles sesgos hacia clases de moleculas sobrerrepresentadas.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; revisar obligaciones de distribucion de avisos de licencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria y de reportes de rendimiento en produccion.
- El repositorio ocupa 1,9 GB frente a los ~64-128 MB de los pesos, lo que sugiere artefactos adicionales no documentados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_8632500c
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
