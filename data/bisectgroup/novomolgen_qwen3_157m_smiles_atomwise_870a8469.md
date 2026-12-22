# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_870a8469

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado de 158 millones de parametros, desarrollado por bisectgroup, especializado en generacion de moleculas representadas como cadenas SMILES con tokenizacion atomwise. Se basa en la arquitectura Qwen3 (transformer causal) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas. El checkpoint concreto (`NovoMolGen_qwen3_157m_smiles_atomwise_870a8469`) corresponde a un modelo de 157M de parametros con `d_model = 768`, entrenado bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`.

El modelo resuelve el problema de generar moleculas validas y quimicamente plausibles mediante generacion autorregresiva de secuencias SMILES, una tarea habitual en descubrimiento de farmacos, diseno de materiales y cribado virtual. Su relevancia tecnica radica en el uso de muP, que permite escalar la anchura del modelo sin reajustar hiperparametros de entrenamiento, y en la necesidad de aplicar un multiplicador de lectura (`logit_mult = 384 / d_model = 0.5` en este checkpoint) para obtener una temperatura efectiva correcta durante el muestreo.

El repositorio ocupa 9.5 GB, lo que sugiere la presencia de multiples checkpoints o artefactos auxiliares ademas de los pesos principales en formato safetensors. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Qwen3) |
| Parametros totales | 158.240.256 (158M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, salida en SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 768 |
| Anchura base muP (d_base) | 384 |
| Multiplicador de lectura muP | 0.5 (384 / 768) |
| Tokenizacion | atomwise sobre SMILES |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de la familia Qwen3 con 158M de parametros y anchura `d_model = 768`. El entrenamiento se realiza bajo parametrizacion muP con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros optimos desde un modelo de anchura base a modelos mas anchos sin reajuste. En este esquema, la capa de salida (readout) debe escalarse por el factor `384 / d_model`, que para este checkpoint es 0.5.

La tokenizacion es atomwise sobre cadenas SMILES, lo que significa que cada atomo o token quimico se representa de forma granular, facilitando la generacion de estructuras moleculares validas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras etapas de alineacion. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

Un detalle critico de implementacion es que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP, ya que los logits tendrian una temperatura efectiva incorrecta. El autor recomienda cargar el modelo mediante `load_novomolgen`, que instala automaticamente el hook de escalado del readout.

## Capacidades

- Generacion autorregresiva de moleculas en formato SMILES con tokenizacion atomwise.
- Generacion de texto de dominio quimico (secuencias SMILES), no de lenguaje natural general.
- Capacidad de modelado de distribuciones de moleculas para tareas de cribado y diseno.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue (el dominio es quimico, no linguistico).
- No se documenta modo de razonamiento (etiquetas think) ni capacidades de vision o audio.

## Casos de uso

- Descubrimiento de farmacos: el modelo puede generar bibliotecas de moleculas candidatas en SMILES para cribado virtual, aprovechando su entrenamiento especifico en espacio quimico y su tokenizacion atomwise para producir estructuras validas.
- Diseno de moleculas con restricciones: mediante prompting o filtrado posterior, se pueden generar moleculas que cumplan propiedades deseadas (peso molecular, grupos funcionales) y validarlas con herramientas quimioinformaticas como RDKit.
- Aumento de datos para modelos predictivos: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos de propiedad molecular (ADMET, toxicidad, solubilidad).
- Exploracion de espacio quimico: muestrear regiones poco representadas del espacio de moleculas para identificar scaffolds novedosos en proyectos de investigacion.
- Generacion de librerias para materiales: producir moleculas organicas candidatas para aplicaciones en materiales, como electrolitos o polímeros, con filtrado posterior por propiedades.
- Integracion en pipelines de quimioinformatica: el modelo se puede desplegar con transformers o TGI (text-generation-inference) para servir generacion de SMILES en un flujo automatizado de diseno molecular.
- Fine-tuning de dominio: al estar bajo Apache 2.0 y con 158M de parametros, es viable ajustarlo con datasets propietarios de una empresa farmaceutica o quimica en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0.3-0.4 GB para los pesos (158M parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU consumer.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0.16 GB; en 4 bits: aproximadamente 0.08 GB (estimaciones teoricas, no verificadas en la model card).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien A100/H100 para despliegues en lote o serving de alto throughput.
- Cabe en GPU consumer sin problemas, incluso en GPUs con 4 GB de VRAM.
- Opciones de despliegue: transformers (con `load_novomolgen` para aplicar el escalado muP), text-generation-inference (TGI) segun los tags del repositorio; no se documenta soporte de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, se puede comparar con otros modelos de generacion molecular basados en transformers:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 157M | 158M | no disponible | Apache 2.0 | Hugging Face |
| Modelos comparables de generacion SMILES | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada alternativas concretas con datos verificables para comparar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Riesgo de generar moleculas quimicamente invalidas o inestables: aunque la tokenizacion atomwise favorece la validez, se recomienda validar con RDKit u otra herramienta quimioinformatica antes de usar las salidas.
- Uso incorrecto del escalado muP: si se carga con `AutoModelForCausalLM` sin aplicar `logit_mult = 0.5`, la temperatura efectiva sera incorrecta y la calidad de las muestras se degradara. Es obligatorio usar `load_novomolgen`.
- No es un modelo de lenguaje natural: no debe usarse para conversacion, codigo, matematicas ni tareas generales de NLP.
- Sesgos del dataset de entrenamiento: no se documenta la composicion del dataset, por lo que puede haber sesgos hacia ciertos scaffolds o clases de moleculas.
- Riesgo de alucinacion quimica: el modelo puede generar secuencias SMILES sintacticamente validas pero quimicamente improbables o no sintetizables.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del repositorio y las dependencias (transformers, Qwen3) para produccion.
- Longitud de contexto no documentada: no se conoce la ventana maxima, lo que limita el diseno de prompts con multiples moleculas o instrucciones largas.
- Repositorio de 9.5 GB: el tamano del repo es desproporcionado respecto a los 158M de parametros, lo que sugiere artefactos adicionales; se recomienda descargar solo los archivos necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_870a8469
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
