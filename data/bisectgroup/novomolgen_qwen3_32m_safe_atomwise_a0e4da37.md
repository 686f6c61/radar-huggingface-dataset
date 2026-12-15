# bisectgroup/NovoMolGen_qwen3_32m_safe_atomwise_a0e4da37

## Resumen

NovoMolGen_qwen3_32m_safe_atomwise_a0e4da37 es un checkpoint de modelo de lenguaje químico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3, con 31.928.064 parametros totales (aproximadamente 32M), entrenado especificamente para generacion de moleculas y tareas de quimica computacional. El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors compatible con la libreria transformers.

Su relevancia radica en que aplica la parametrizacion muP (maximal-update parameterization) con ancho base d_base = 384, una tecnica de escalado de hiperparametros que permite transferir configuraciones de entrenamiento entre distintos anchos de modelo. El checkpoint tiene d_model = 384, por lo que el multiplicador de logits es logit_mult = 384 / 384 = 1. Es un modelo de nicho orientado a investigacion en generacion molecular, no un modelo de proposito general.

El modelo fue creado el 15 de diciembre de 2026 y no registra descargas ni likes en el Hub en el momento de la consulta. Su tamano de repositorio es de 0.1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3) |
| Parametros totales | 31.928.064 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo orientado a notacion quimica / SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de la familia Qwen3 con 31.928.064 parametros y ancho de modelo d_model = 384. Ha sido entrenado bajo parametrizacion muP (maximal-update parameterization), con ancho base d_base = 384. En muP, los logits se escalan como logits = raw_logits * (384.0 / d_model); para este checkpoint, al coincidir d_model con d_base, el multiplicador es 1.

El entrenamiento esta orientado a generacion molecular ("safe_atomwise" sugiere un esquema de generacion atomo a atomo con restricciones de validez quimica), aunque la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La model card advierte explicitamente de que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de readout muP, y recomienda cargar el modelo mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado de readout.

## Capacidades

- Generacion de texto en el dominio de la quimica, orientada a la generacion de moleculas.
- Generacion molecular atomo a atomo (atomwise) con esquema "safe", orientado a mantener validez quimica.
- Modelo de lenguaje causal (text-generation) basado en Qwen3.
- Compatible con text-generation-inference y endpoints_compatible segun los tags del Hub.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se dispone de informacion sobre modos especiales (thinking mode, vision, audio).

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear estructuras moleculares en notacion quimica para su posterior evaluacion mediante docking o filtros ADMET, aprovechando su entrenamiento especifico en el dominio.
- Filtrado de validez quimica en pipelines de diseño generativo: el esquema "safe_atomwise" permite generar moleculas respetando reglas de validez durante la decodificacion, reduciendo la proporcion de estructuras invalidas frente a modelos de proposito general.
- Investigacion en parametrizacion muP: el checkpoint sirve como caso de estudio para transferencia de hiperparametros entre anchos de modelo, dado que el multiplicador de logits es 1 y el comportamiento es directamente comparable con el ancho base.
- Prototipado rapido en entornos con recursos limitados: con 32M de parametros y un repositorio de 0.1 GB, el modelo puede ejecutarse en CPU o en GPU consumer para experimentos preliminares de generacion molecular.
- Fine-tuning especifico de dominio: al estar bajo Apache 2.0 y en formato transformers/safetensors, puede ajustarse sobre conjuntos de moleculas propietarios para tareas concretas (por ejemplo, generacion condicionada a propiedades).
- Integracion en servicios de inferencia de texto: los tags text-generation-inference y endpoints_compatible permiten desplegarlo en infraestructura compatible con la API de transformers para servir generaciones moleculares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 31,9M de parametros, en precision fp32 ocuparia aproximadamente 128 MB de pesos; en fp16/bf16 unos 64 MB; en cuantizacion de 8 bits unos 32 MB. La VRAM total dependera del contexto y del overhead del runtime.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso GPUs de gama media/entrada pueden ejecutarlo con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1-2 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: transformers (carga mediante load_novomolgen segun la model card), text-generation-inference (segun tags), endpoints compatibles. No se indica soporte explicito de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la familia Qwen3 en su variante de ~32M de parametros, pero no se han encontrado resultados que permitan una comparativa cuantitativa con alternativas de generacion molecular.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_safe_atomwise_a0e4da37 | 31,9M | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de generacion molecular | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de informacion sobre sesgos; al ser un modelo de dominio quimico, su comportamiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion: como modelo generativo, puede producir secuencias quimicamente invalidas o no realistas pese al esquema "safe_atomwise"; se recomienda validacion posterior.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada y los idiomas soportados no estan disponibles; el modelo esta orientado a notacion quimica, no a lenguaje natural general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios.
- Caveat critico para produccion: no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de readout muP (logit_mult = 384 / d_model). Para este checkpoint el multiplicador es 1, pero el uso correcto exige cargar mediante load_novomolgen para garantizar el hook de escalado.
- El checkpoint no registra descargas ni likes en el Hub, lo que sugiere que no ha sido ampliamente validado por la comunidad.
- No hay informacion sobre el dataset de entrenamiento, lo que dificulta evaluar cobertura y sesgos de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_safe_atomwise_a0e4da37
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
