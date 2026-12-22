# bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_205429e0

## Resumen

NovoMolGen_qwen3_32m_smiles_gpe_205429e0 es un checkpoint preentrenado de un modelo de lenguaje quimico (chemical language model) denominado NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto de 32,26 millones de parametros basado en la arquitectura Qwen3, especializado en generacion de moleculas representadas como cadenas SMILES. El modelo emplea la libreria transformers y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo resuelve la tarea de generacion de moleculas validas en notacion SMILES, un formato estandar en quimica computacional y diseno de farmacos. Su relevancia radica en su entrenamiento bajo maximal-update parameterization (muP) con anchura base d_base = 384, una tecnica de parametrizacion que facilita la transferencia de hiperparametros entre distintos anchos de modelo. En este checkpoint concreto, d_model = 384, por lo que el multiplicador de logits logit_mult = 384 / 384 = 1.

El modelo tiene un uso muy nichado y pocas descargas (7 en el momento de la consulta), lo que sugiere un modelo de investigacion o experimental mas que un modelo de produccion consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only, segun tags) |
| Parametros totales | 32.260.992 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de lenguaje quimico, no de lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 384 (d_base = 384, logit_mult = 1) |
| Tamano del repositorio | 1,9 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only de generacion de texto, adaptado al dominio quimico mediante el preentrenamiento sobre representaciones SMILES de moleculas. El checkpoint pertenece a la familia NovoMolGen y se ha entrenado bajo maximal-update parameterization (muP) con anchura base d_base = 384. En muP, los logits se escalan mediante el factor logit_mult = 384 / d_model; para este checkpoint con d_model = 384 dicho factor es 1.

La model card advierte de forma explicita que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de lectura muP, ya que en anchuras d_model distintas de 384 los logits tendrian una temperatura efectiva incorrecta. La forma recomendada de carga es la funcion load_novomolgen, que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en el dominio quimico: produccion de moleculas en notacion SMILES.
- Generacion de moleculas validas (molecular generation), segun los tags del modelo.
- Modelo de lenguaje quimico preentrenado (chemical language model).
- Compatible con text-generation-inference y endpoints compatibles segun tags.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica (dominio quimico, no lenguaje natural).
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Generacion de candidatos moleculares para cribado virtual: el modelo puede muestrear cadenas SMILES que se filtran y evaluan posteriormente con herramientas de quimioinformatica (por ejemplo, RDKit) para identificar moleculas validas y con propiedades deseables.
- Exploracion de espacio quimico en diseno de farmacos: como modelo preentrenado de lenguaje quimico, sirve de base para fine-tuning en tareas de generacion condicionada (propiedades, dianas) dentro de pipelines de drug discovery.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas SMILES para ampliar datasets de entrenamiento de modelos de prediccion de actividad o toxicidad.
- Fine-tuning especifico de dominio: al ser un checkpoint preentrenado con licencia Apache 2.0, puede adaptarse a subdominios quimicos concretos (polimeros, materiales, compuestos organicos) mediante ajuste fino supervisado.
- Investigacion en parametrizacion muP: el checkpoint sirve como caso de estudio para experimentos de transferencia de hiperparametros entre anchuras de modelo, dado su entrenamiento explicito bajo muP con d_base = 384.
- Integracion en pipelines de generacion via TGI: los tags de text-generation-inference y endpoints compatibles permiten desplegar el modelo como servicio de generacion de texto para experimentos internos de generacion molecular.
- Generacion de bibliotecas de compuestos para experimentacion: muestreo masivo de SMILES para construir bibliotecas virtuales que se criban con criterios de sintetizabilidad y drug-likeness.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 32,26 millones de parametros, en precision fp32 el modelo ocupa aproximadamente 129 MB de pesos; en fp16/bf16 unos 65 MB; en cuantizacion de 8 bits unos 32 MB y en 4 bits unos 16 MB. El tamano del repositorio (1,9 GB) sugiere que puede incluir otros artefactos ademas de los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente por capacidad de memoria; no se requiere hardware de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia.
- Opciones de despliegue: transformers (carga recomendada via load_novomolgen), text-generation-inference (segun tags), endpoints compatibles. No se menciona soporte explicito de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de informacion suficiente sobre modelos comparables de generacion molecular en la informacion proporcionada. La comparativa detallada con alternativas de la misma categoria (otros modelos de lenguaje quimico para generacion de SMILES) no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_gpe_205429e0 | 32,26 M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al ser un modelo de dominio quimico entrenado sobre SMILES, puede reflejar sesgos del dataset de moleculas de entrenamiento (sobrerrepresentacion de ciertas clases quimicas).
- Riesgo de alucinacion: puede generar cadenas SMILES sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validacion con herramientas como RDKit antes de cualquier uso.
- Limitaciones de contexto o idioma: no disponible; el modelo no esta orientado a lenguaje natural, por lo que su uso fuera del dominio quimico no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se identifican restricciones adicionales en la informacion disponible.
- Caveat critico de produccion: es obligatorio aplicar el multiplicador de lectura muP (logit_mult = 384 / d_model) y cargar mediante load_novomolgen. Muestrear directamente con AutoModelForCausalLM sin ese hook produce logits con temperatura efectiva incorrecta en anchuras distintas de 384.
- Modelo de baja adopcion (7 descargas, 0 likes) y reciente (creado en diciembre de 2026), sin benchmarks publicados; no se recomienda para produccion sin evaluacion propia.
- El codigo de carga mostrado en la model card referencia modulos internos (src.utils.runtime) que no forman parte de la distribucion estandar de transformers; su disponibilidad no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_205429e0
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
