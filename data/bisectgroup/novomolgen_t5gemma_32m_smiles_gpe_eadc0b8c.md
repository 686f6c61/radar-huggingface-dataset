# bisectgroup/NovoMolGen_t5gemma_32m_smiles_gpe_eadc0b8c

## Resumen

NovoMolGen_t5gemma_32m_smiles_gpe_eadc0b8c es un checkpoint de un modelo de lenguaje quimico basado en la arquitectura t5gemma (encoder-decoder derivada de Gemma 2 adaptada a la familia T5), publicado por bisectgroup bajo el proyecto NovoMolGen. Con 31.494.912 parametros, esta disenado para generacion de moleculas representadas como cadenas SMILES mediante la tarea text2text-generation, es decir, recibe una descripcion textual o condicion y produce una secuencia SMILES valida.

El modelo se entrena bajo maximal-update parameterization (muP) con ancho base d_base = 384, lo que permite escalar hiperparametros de forma transferible entre anchos de modelo. Para este checkpoint concreto, d_model = 384, por lo que el multiplicador de readout muP (logit_mult = 384 / d_model) es igual a 1. El proyecto esta orientado a investigacion en quimica computacional y diseno de moleculas asistido por lenguaje natural.

Su relevancia actual reside en la combinacion de una arquitectura moderna (t5gemma) con tecnicas de parametrizacion muP y un dominio muy especifico (generacion molecular en SMILES), publicado con licencia Apache 2.0 y pesos en safetensors, lo que facilita su integracion en pipelines de transformers. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un checkpoint recien publicado o de uso interno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer) |
| Parametros totales | 31.494.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder derivada de la familia Gemma 2 adaptada al paradigma T5. El checkpoint tiene 31.494.912 parametros y un ancho de modelo d_model = 384, coherente con la etiqueta "32m" del identificador. Se entrena bajo maximal-update parameterization (muP) con ancho base d_base = 384, una tecnica que permite transferir hiperparametros optimos (learning rate, inicializacion, escalado de logits) entre modelos de distinto tamano sin reajuste.

La tarea de entrenamiento es text2text-generation aplicada a quimica, concretamente generacion molecular en formato SMILES. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El sufijo "gpe" del identificador sugiere alguna variante de preentrenamiento o condicionamiento especifico, pero no se documenta en la informacion disponible. La innovacion tecnica destacable es el uso de muP con readout scaling (logit_mult = 384 / d_model), que obliga a cargar el modelo mediante el helper load_novomolgen para aplicar correctamente el multiplicador de logits.

## Capacidades

- Generacion de moleculas en formato SMILES a partir de entradas textuales (text2text-generation).
- Modelado de lenguaje quimico especifico del dominio (secuencias SMILES).
- Condicionamiento mediante prompts textuales (segun el pipeline text2text-generation).
- Compatibilidad con la libreria transformers y con endpoints compatibles (tag endpoints_compatible).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni vision.
- Capacidades multilingues: no disponibles; el dominio es quimico y el entrenamiento se centra en SMILES.
- No se documenta modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo recibe una descripcion textual o condicion y produce SMILES que pueden filtrarse por propiedades fisicoquimicas y sintetizabilidad en pipelines de cribado virtual.
- Aumento de datos para quimica computacional: generar variantes de moleculas validas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (QSAR, ADMET).
- Exploracion de espacio quimico en investigacion: muestrear SMILES condicionados para estudiar regiones del espacio molecular poco representadas en bases de datos existentes.
- Integracion en pipelines de transformers: al estar en formato safetensors y ser compatible con endpoints, puede desplegarse como servicio text2text-generation detras de una API interna de quimica.
- Experimentacion con muP: sirve como checkpoint de referencia para estudiar transferencia de hiperparametros entre anchos de modelo en el dominio quimico.
- Prototipado de asistentes de diseno molecular: combinado con validadores de SMILES (RDKit) y filtros de propiedades, puede formar parte de un asistente que propone estructuras y las valida automaticamente.
- Docencia e investigacion academica: modelo pequeno (32M) y licencia Apache 2.0 que permiten experimentar en entornos academicos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,5M de parametros, en fp32 ocupa aproximadamente 126 MB de pesos; en fp16/bf16 unos 63 MB; en int8 unos 32 MB. La VRAM total dependera de la longitud de secuencia y del batch, pero cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo es tan pequeno que incluso CPU es viable.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en GPUs integradas.
- Opciones de despliegue: transformers (libreria principal), endpoints compatibles; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI. La carga debe hacerse via load_novomolgen para aplicar el readout scaling muP.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NovoMolGen_t5gemma_32m_smiles_gpe_eadc0b8c | 31,5M | no disponible | Apache 2.0 | t5gemma, muP, SMILES, text2text |
| Alternativas de generacion molecular en SMILES | no disponible | no disponible | no disponible | no se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables en la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un modelo de dominio quimico entrenado sobre datos posiblemente sesgados hacia ciertas familias de moleculas, puede sobrerrepresentar quimica tipica de los datasets de entrenamiento.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validacion con RDKit u herramientas equivalentes.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; los idiomas soportados no estan disponibles, aunque el dominio es quimico y el entrenamiento se centra en SMILES.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero se debe conservar el aviso de licencia.
- Caveat critico de produccion: es obligatorio cargar el modelo mediante load_novomolgen para aplicar el multiplicador muP (logit_mult = 384 / d_model). Para este checkpoint concreto d_model = 384 y logit_mult = 1, pero usar AutoModelForCausalLM o AutoModelForSeq2SeqLM directamente puede producir temperaturas efectivas incorrectas en otros anchos y romper la coherencia del muestreo.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere un checkpoint sin validacion comunitaria extensa; conviene evaluarlo exhaustivamente antes de usarlo en produccion.
- No se documentan datos de entrenamiento, composicion del dataset ni proceso de alineacion, lo que dificulta evaluar su robustez y reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_smiles_gpe_eadc0b8c
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
