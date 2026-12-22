# bisectgroup/NovoMolGen_t5gemma_71m_smiles_atomwise_109e74b6

## Resumen

NovoMolGen_t5gemma_71m_smiles_atomwise_109e74b6 es un checkpoint preentrenado de un modelo de lenguaje quimico basado en la arquitectura t5gemma, desarrollado por bisectgroup dentro del proyecto NovoMolGen. Su proposito es la generacion de moleculas representadas como cadenas SMILES mediante una tarea text2text, lo que lo situa en la interseccion entre el modelado del lenguaje y el diseno molecular asistido por computacion.

El modelo cuenta con 75.920.384 parametros (aproximadamente 71M en la nomenclatura del checkpoint, con d_model = 512) y se distribuye en formato safetensors bajo licencia Apache 2.0. Un aspecto tecnico critico es que fue entrenado bajo maximal-update parameterization (muP) con anchura base d_base = 384, lo que obliga a aplicar un multiplicador de lectura (logit_mult = 384 / d_model = 0.75) para que la temperatura efectiva de los logits sea correcta al muestrear.

Su relevancia actual radica en que ejemplifica una tendencia creciente: adaptar arquitecturas encoder-decoder modernas (t5gemma) a dominios cientificos especializados como la quimica computacional, ofreciendo un modelo pequeno y desplegable en hardware modesto para tareas de generacion molecular. La informacion publica disponible es muy limitada (descargas y likes practicamente nulos, sin benchmarks ni model card extensa), por lo que esta ficha refleja unicamente los datos verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder tipo T5/Gemma) |
| Parametros totales | 75.920.384 (aproximadamente 71M segun el nombre del checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, salida en SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, un diseno encoder-decoder derivado de la familia T5 adaptado con componentes de Gemma. Segun los metadatos del checkpoint, la anchura del modelo es d_model = 512 y fue entrenado bajo maximal-update parameterization (muP) con anchura base d_base = 384. Esta parametrizacion implica que la lectura de logits debe escalarse con el factor logit_mult = 384 / d_model = 0.75; de lo contrario, la temperatura efectiva de los logits sera incorrecta al muestrear. El autor indica explicitamente que no se debe usar AutoModelForCausalLM ni AutoModelForSeq2SeqLM directamente, sino cargar mediante load_novomolgen, que instala el hook de escalado de lectura muP automaticamente.

La tarea es text2text-generation orientada a la generacion de moleculas en notacion SMILES, con una variante "atomwise" indicada en el nombre del checkpoint. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o mecanismos de atencion lineal.

## Capacidades

- Generacion de moleculas en notacion SMILES a partir de entradas textuales (tarea text2text).
- Modelado de lenguaje quimico especializado en el dominio molecular.
- Variante "atomwise" segun la nomenclatura del checkpoint, orientada a la generacion a nivel de atomo.
- Compatibilidad con la libreria transformers y con endpoints compatibles (tag endpoints_compatible).
- Soporte de escalado muP mediante load_novomolgen para inferencia correcta.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni multilingue general.

## Casos de uso

- Generacion de moleculas candidatas en pipelines de descubrimiento de farmacos: el modelo produce cadenas SMILES que pueden filtrarse posteriormente con herramientas de quimioinformatica (RDKit) para evaluar propiedades ADME y sintetizabilidad.
- Aumento de datos en quimica computacional: generar variantes moleculares para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Exploracion de espacio quimico en diseno de materiales: muestrear moleculas con caracteristicas deseadas codificadas en la entrada textual.
- Integracion en flujos de generacion condicionada: al ser text2text, puede recibir descripciones o restricciones en la entrada y devolver SMILES, sirviendo como componente en sistemas de diseno generativo.
- Prototipado e investigacion academica: por su tamano reducido (71M) y licencia Apache 2.0, es adecuado para experimentos reproducibles en entornos con recursos limitados.
- Fine-tuning especifico de dominio: el checkpoint preentrenado puede adaptarse a subdominios quimicos concretos (por ejemplo, familias de compuestos) con coste computacional bajo.
- Evaluacion de tecnicas muP: sirve como caso practico para estudiar el efecto del escalado de lectura en modelos de lenguaje de dominio cientifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 75,9M de parametros, en fp32 el peso ocupa aproximadamente 0,3 GB, y en fp16/bf16 aproximadamente 0,15 GB, mas el overhead de activaciones y cache.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: si, con amplio margen, incluso en GPUs de gama baja con 4-6 GB de VRAM.
- Opciones de despliegue: transformers con load_novomolgen (metodo recomendado por el autor); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia de categoria, el modelo se situa entre los modelos de lenguaje quimico de ~70M de parametros basados en arquitecturas encoder-decoder, pero no se han encontrado cifras verificables para establecer una comparativa cuantitativa con alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_71m_smiles_atomwise_109e74b6 | 75,9M | no disponible | apache-2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente validas pero quimicamente invalidas o no sintetizables; se recomienda validacion con herramientas como RDKit.
- Sesgos conocidos: no documentados, pero al estar entrenado en un dataset quimico concreto, puede reflejar sesgos de la distribucion de moleculas de entrenamiento.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados; el dominio es exclusivamente quimico (SMILES).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe respetar la atribucion y las condiciones de la licencia.
- Caveat critico de produccion: es obligatorio aplicar el multiplicador muP (logit_mult = 0.75 para d_model = 512) mediante load_novomolgen; usar AutoModelForSeq2SeqLM directamente produce logits con temperatura incorrecta.
- Informacion muy escasa: sin benchmarks, sin model card extensa, sin documentacion de dataset ni de proceso de entrenamiento; el checkpoint tiene 1 descarga y 0 likes en el momento de la consulta, lo que sugiere un uso muy limitado o reciente.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para esos escenarios.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_71m_smiles_atomwise_109e74b6
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
