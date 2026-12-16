# bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_039a60c0

## Resumen

NovoMolGen_t5gemma_32m_smiles_atomwise_039a60c0 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se basa en la arquitectura t5gemma, una variante encoder-decoder derivada de Gemma, y esta especializado en generacion de moleculas representadas como cadenas SMILES mediante tokenizacion atomwise. El modelo resuelve el problema de la generacion condicionada de moleculas validas en el espacio quimico, un paso clave en pipelines de diseno de farmacos asistido por IA.

El checkpoint tiene 30.829.056 parametros totales (aproximadamente 32M, de ahi el sufijo 32m) y una anchura de modelo d_model = 384, que coincide con la anchura base d_base utilizada en la parametrizacion muP (maximal-update parameterization) del entrenamiento. Precisamente por haberse entrenado bajo muP, el modelo requiere aplicar un multiplicador de lectura logit_mult = 384 / d_model para obtener logits con temperatura efectiva correcta; en este checkpoint concreto, al ser d_model = 384, dicho multiplicador es 1.

Es relevante ahora porque los modelos de lenguaje quimico pequenos y especializados permiten generar y filtrar moleculas con hardware modesto, integrarse en pipelines de descubrimiento de farmacos y servir como base para ajuste fino en tareas de diseno molecular. Su licencia Apache 2.0 facilita el uso comercial e investigador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer) |
| Parametros totales | 30.829.056 (aproximadamente 32M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: SMILES / quimica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 384 (mencionado en la model card) |
| Parametrizacion | muP (base width d_base = 384) |
| Tokenizacion | atomwise sobre SMILES (segun nombre del checkpoint) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder construida sobre componentes de Gemma, orientada a tareas de generacion texto-a-texto (pipeline text2text-generation). El checkpoint esta especializado en representaciones SMILES con tokenizacion atomwise, lo que implica que la secuencia de entrada se descompone en atomos y simbolos quimicos en lugar de en caracteres o subpalabras genericas. El modelo se entrena bajo maximal-update parameterization (muP) con anchura base d_base = 384, de modo que los logits se escalan como logits = raw_logits * (384 / d_model).

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica si el modelo se preentreno desde cero o mediante ajuste fino de un t5gemma base. La innovacion tecnica destacable es el uso de muP, que permite transferir hiperparametros entre anchuras y escalar el modelo sin reajustar la temperatura efectiva de la distribucion de salida, siempre que se aplique el multiplicador de lectura correspondiente.

## Capacidades

- Generacion de moleculas en formato SMILES a partir de prompts o contextos condicionados.
- Generacion texto-a-texto (pipeline text2text-generation) con arquitectura encoder-decoder.
- Tokenizacion atomwise orientada a la representacion de estructuras quimicas.
- Compatibilidad con la libreria transformers y con endpoints compatibles (tag endpoints_compatible).
- Soporte de parametrizacion muP con escalado de lectura automatico mediante la funcion load_novomolgen.
- Capacidades de razonamiento general, codigo, matematicas, vision o audio: no disponibles segun la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el dominio es quimico (SMILES).

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede producir cadenas SMILES validas a partir de prompts, sirviendo como generador en pipelines de cribado virtual donde se filtran propiedades ADMET posteriormente.
- Aumento de datos quimicos: generar moleculas sinteticas en formato SMILES para ampliar datasets de entrenamiento de modelos predictivos de propiedades, aprovechando su tokenizacion atomwise.
- Optimizacion molecular condicionada: usar el encoder-decoder para transformar una molecula de partida (SMILES de entrada) en variantes modificadas, util en campanas de optimizacion de leads.
- Integracion en pipelines de CI/CD quimicos: al ser un modelo de 32M parametros y licencia Apache 2.0, puede desplegarse en servicios de generacion de moleculas dentro de flujos automatizados de evaluacion.
- Prototipado academico de modelos de lenguaje quimico: su tamano reducido permite ajuste fino en una sola GPU consumer, adecuado para investigacion en generacion molecular.
- Servicio de generacion en endpoints compatibles: el tag endpoints_compatible permite exponer el modelo en infraestructuras de inferencia gestionadas para aplicaciones de quimica computacional.
- Base para ajuste fino en tareas especificas: partir de este checkpoint preentrenado para especializar en familias quimicas concretas o en generacion condicionada a propiedades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 30,8M parametros en precision fp32 se requieren aproximadamente 123 MB solo para pesos; en fp16/bf16 aproximadamente 62 MB; en int8 aproximadamente 31 MB. El tamano del repo es de 1,9 GB, lo que sugiere que incluye otros artefactos ademas de los pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para inferencia en fp16; no se requieren A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: la model card indica cargar mediante load_novomolgen (que instala el hook de escalado muP); no se mencionan vLLM, llama.cpp, Ollama ni TGI. El tag endpoints_compatible sugiere compatibilidad con endpoints gestionados de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NovoMolGen_t5gemma_32m_smiles_atomwise_039a60c0 | 30,8M | no disponible | apache-2.0 | Hugging Face (bisectgroup) | t5gemma, tokenizacion atomwise, muP |
| Alternativas de generacion molecular | no disponible | no disponible | no disponible | no disponible | no se dispone de datos comparables en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos concretos de la misma categoria.

## Limitaciones y advertencias

- La model card advierte explicitamente de que no se debe muestrear directamente con AutoModelForCausalLM / AutoModelForSeq2SeqLM sin aplicar el multiplicador de lectura muP; hacerlo produce logits con temperatura efectiva incorrecta en anchuras d_model != 384. En este checkpoint el multiplicador es 1, pero se recomienda cargar via load_novomolgen.
- No se han publicado datos de sesgos, tasas de alucinacion ni validacion de validez quimica de las moleculas generadas.
- La longitud de contexto no esta disponible, lo que limita planificar prompts largos o moleculas grandes.
- Los idiomas soportados no estan disponibles; el modelo esta orientado a SMILES y no a lenguaje natural multilingue.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales ni condiciones de atribucion mas alla de las de la propia licencia.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica de su comportamiento en produccion.
- El repositorio ocupa 1,9 GB frente a los aproximadamente 62-123 MB de los pesos, por lo que conviene revisar que artefactos adicionales se descargan antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_039a60c0
