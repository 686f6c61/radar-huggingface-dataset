# bisectgroup/NovoMolGen_qwen3_1b_smiles_atomwise_fb34e5bc

## Resumen

NovoMolGen_qwen3_1b_smiles_atomwise_fb34e5bc es un checkpoint de modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup y construido sobre la arquitectura Qwen3. Su proposito es la generacion de moleculas representadas en notacion SMILES, orientada a tareas de diseno molecular atomwise (generacion a nivel de atomo). El modelo tiene 992.388.608 parametros y un tamano de repositorio de 55,6 GB, lo que sugiere la presencia de multiples ficheros de pesos o artefactos de entrenamiento junto al checkpoint principal.

La relevancia tecnica del checkpoint radica en que se entrena bajo maximal-update parameterization (muP) con anchura base d_base = 384, lo que impone una regla de escalado del readout: logits = raw_logits * (384 / d_model). Para este checkpoint, con d_model = 2048, el multiplicador es 0,1875. Esta particularidad hace que no sea seguro muestrear directamente con AutoModelForCausalLM sin aplicar el escalado, y obliga a cargar el modelo mediante la utilidad load_novomolgen, que instala el hook de escalado automaticamente. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only, segun tags del Hub) |
| Parametros totales | 992.388.608 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint se basa en la arquitectura Qwen3, un transformer decoder-only, segun los tags declarados en el Hub (transformers, safetensors, qwen3). El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base d_base = 384, y el readout de logits se escala como logits = raw_logits * (384 / d_model). En este checkpoint, d_model = 2048, por lo que logit_mult = 0,1875. Los tags indican especializacion en quimica, generacion molecular y el prefijo novomolgen, y el nombre del checkpoint sugiere una variante atomwise sobre SMILES.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales mas alla del esquema muP y la utilidad de carga load_novomolgen, que instala el hook de escalado del readout.

## Capacidades

- Generacion de texto especializado en quimica y generacion de moleculas en notacion SMILES.
- Generacion molecular atomwise (a nivel de atomo), segun el identificador del checkpoint.
- Integracion con la libreria transformers y compatibilidad con text-generation-inference y endpoints_compatible, segun los tags del Hub.
- Carga mediante la utilidad load_novomolgen, que aplica el escalado muP del readout de forma automatica.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Otras capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de moleculas candidatas en pipelines de descubrimiento de farmacos: el modelo produce cadenas SMILES validas que pueden filtrarse y priorizarse en etapas posteriores de docking o cribado virtual.
- Diseno molecular atomwise: la variante atomwise permite construir moleculas modificando atomos individuales, util para exploracion local de espacios quimicos alrededor de un compuesto de referencia.
- Aumento de datos quimicos: generacion de moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Generacion condicionada por prompt quimico: uso directo con transformers y TGI para completar o continuar secuencias SMILES en tareas de edicion molecular.
- Evaluacion de modelos generativos quimicos: como checkpoint de referencia para comparar metricas de validez, unicidad y novedad de moleculas generadas.
- Integracion en servicios de inferencia: los tags endpoints_compatible y text-generation-inference indican que puede desplegarse en infraestructura de inferencia compatible con Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 992.388.608 parametros, en precision completa (fp32) se requieren aproximadamente 4 GB de pesos; en fp16/bf16, unos 2 GB; en cuantizacion de 8 bits, alrededor de 1 GB; en 4 bits, aproximadamente 0,5 GB. Estos calculos son estimaciones a partir del numero de parametros, no datos publicados.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: por tamano de parametros, es compatible con GPUs de consumo con 8 GB o mas de VRAM en fp16, aunque no se confirma en la documentacion.
- Opciones de despliegue: transformers con load_novomolgen (obligatorio para el escalado muP); text-generation-inference y endpoints_compatible segun los tags del Hub. Otras opciones (vLLM, llama.cpp, Ollama) no estan confirmadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_1b_smiles_atomwise_fb34e5bc | 992.388.608 | no disponible | no disponible | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El muestreo directo con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador muP (384 / d_model = 0,1875) produce logits con temperatura efectiva incorrecta; es obligatorio cargar con load_novomolgen.
- No se dispone de informacion sobre sesgos conocidos del modelo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en generacion molecular implica riesgo de producir SMILES invalidos o quimicamente implausibles, que deben validarse.
- Limitaciones de contexto e idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; no se indican restricciones adicionales.
- El tamano del repositorio (55,6 GB) es muy superior al de los pesos del modelo, lo que puede indicar artefactos adicionales; conviene revisar el contenido antes de descargarlo completo.
- El checkpoint tiene 9 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_1b_smiles_atomwise_fb34e5bc
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
