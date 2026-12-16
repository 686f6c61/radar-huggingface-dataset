# bisectgroup/NovoMolGen_t5gemma_32m_smiles_gpe_9a09e308

## Resumen

NovoMolGen_t5gemma_32m_smiles_gpe_9a09e308 es un checkpoint preentrenado de un modelo de lenguaje quimico (chemical language model) de la familia NovoMolGen, desarrollado por el grupo bisectgroup. Se trata de un modelo de arquitectura t5gemma (variante encoder-decoder derivada de Gemma adaptada al esquema T5) con 31.494.912 parametros, orientado a la generacion de moleculas representadas en formato SMILES. El identificador del checkpoint sugiere un entrenamiento sobre datos de tipo GPE con un identificador de ejecucion (9a09e308).

El modelo resuelve el problema de la generacion de estructuras moleculares validas mediante modelado de secuencias de texto quimico, una tarea central en descubrimiento de farmacos y diseno computacional de materiales. Su relevancia practica radica en que se distribuye bajo licencia Apache 2.0, con pesos en safetensors y compatibilidad con la libreria transformers, lo que facilita su integracion en pipelines de generacion molecular.

Un detalle tecnico critico es que todos los modelos NovoMolGen se entrenan bajo maximal-update parameterization (muP) con anchura base d_base = 384. Para este checkpoint, con d_model = 384, el multiplicador de logits es 384/384 = 1, por lo que no requiere reescalado adicional, pero el autor recomienda cargar siempre mediante `load_novomolgen` para garantizar la aplicacion correcta del hook de escalado de lectura muP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer, variante T5/Gemma) |
| Parametros totales | 31.494.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion generica de transformers) |
| Idiomas soportados | no disponible (modelo de dominio quimico, secuencias SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, un diseno encoder-decoder que combina el esquema de preentrenamiento de T5 con bloques tipo Gemma. Cuenta con 31,49 millones de parametros totales y fue entrenado bajo maximal-update parameterization (muP), una tecnica de parametrizacion que permite transferir hiperparametros de forma estable entre anchuras de modelo. La anchura base declarada es d_base = 384, coincidente con la d_model de este checkpoint, de modo que el multiplicador de lectura de logits es 1.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El identificador del checkpoint incluye el sufijo "smiles_gpe", que indica que la tarea de entrenamiento se centra en secuencias SMILES, aunque no se detalla el corpus fuente ni el procedimiento de filtrado de moleculas validas. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de moleculas en representacion SMILES mediante text2text-generation.
- Modelado de lenguaje quimico de dominio especifico (chemical language model).
- Compatibilidad con la libreria transformers y el pipeline text2text-generation.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento (thinking) ni capacidades de vision o audio.
- Capacidades multilingues: no disponibles (dominio quimico, no lenguaje natural).

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede producir secuencias SMILES a partir de prompts o condiciones, sirviendo como generador inicial en pipelines de cribado virtual.
- Aumento de datos para modelos de propiedad molecular: generar moleculas sinteticas validas para ampliar datasets de entrenamiento de predictores de actividad o toxicidad.
- Exploracion de espacio quimico en diseno de materiales: muestrear estructuras candidatas dentro de un espacio SMILES controlado por el modelo.
- Filtrado y priorizacion en pipelines de quimica computacional: usar el modelo como componente generativo previo a un filtro de validez SMILES y a un calculo de descriptores.
- Integracion en flujos con transformers: al cargarse via `load_novomolgen`, puede insertarse en scripts de inferencia batch sobre GPU para generar grandes volumenes de candidatos.
- Prototipado rapido en investigacion: con 31,5 millones de parametros, el modelo es ligero y adecuado para experimentos de generacion condicionada en entornos academicos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,49 millones de parametros, los pesos en fp16 ocupan aproximadamente 63 MB; en fp32, unos 126 MB, mas el overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU para inferencia de baja escala.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: transformers (carga via `load_novomolgen`), endpoints compatibles; no se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la fuente proporcionada. El modelo pertenece a la categoria de chemical language models basados en transformers para generacion SMILES, pero no se ofrecen datos de rendimiento ni de alternativas concretas para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo de dominio quimico, puede reflejar sesgos del corpus SMILES de entrenamiento (sobrerrepresentacion de ciertas familias moleculares).
- Riesgo de alucinacion: alto en el sentido de que puede generar secuencias SMILES sintacticamente plausibles pero quimicamente invalidas o inestables; se recomienda validacion con RDKit u otro parser antes de uso.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo esta orientado a SMILES y no a lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; revisar obligaciones de distribucion de avisos de licencia.
- Caveat critico de produccion: no muestrear directamente con `AutoModelForCausalLM` / `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP; cargar siempre via `load_novomolgen` para instalar el hook de escalado. Para este checkpoint el multiplicador es 1, pero el procedimiento debe respetarse para mantener consistencia entre anchuras.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_smiles_gpe_9a09e308
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
