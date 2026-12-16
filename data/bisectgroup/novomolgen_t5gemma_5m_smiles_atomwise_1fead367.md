# bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_1fead367

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico preentrenados por bisectgroup para la generacion de moleculas representadas como cadenas SMILES. Este checkpoint concreto, `NovoMolGen_t5gemma_5m_smiles_atomwise_1fead367`, emplea la arquitectura T5Gemma (encoder-decoder transformer) con aproximadamente 4,86 millones de parametros y un ancho de modelo (`d_model`) de 160, entrenado bajo parametrizacion muP con ancho base 384.

El modelo resuelve la tarea de generacion condicional de moleculas validas en notacion SMILES, un problema central en diseno de farmacos y quimica computacional. Su relevancia practica radica en que es lo suficientemente pequeno (repo de 0,3 GB) para ejecutarse en hardware modesto, y en que aplica una correccion de escala muP en la lectura de logits (`logit_mult = 384 / d_model = 2,4`) que debe respetarse para no degradar la calidad del muestreo.

Se publica bajo licencia Apache 2.0, con pesos en formato safetensors compatibles con `transformers`, y esta etiquetado como `endpoints_compatible`. No se dispone de informacion sobre idiomas naturales soportados ni sobre resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder transformer) |
| Parametros totales | 4.855.040 (~4,86 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de dominio quimico, salida en SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Ancho de modelo (d_model) | 160 |
| Escala muP (logit_mult) | 2,4 (`384 / 160`) |

## Arquitectura y entrenamiento

El modelo se basa en T5Gemma, una variante encoder-decoder de la familia Gemma adaptada al paradigma T5, orientada a tareas de text-to-text generation. En este caso la tarea es quimica: generacion de moleculas en notacion SMILES, con una variante "atomwise" segun el identificador del checkpoint (`smiles_atomwise`). El modelo tiene 4.855.040 parametros y un ancho de capa de 160, lo que lo situa en la gama de modelos muy pequenos para inferencia en CPU o GPU de consumo.

Un detalle tecnico critico es el entrenamiento bajo maximal-update parameterization (muP) con ancho base `d_base = 384`. Esto implica que la lectura de logits debe escalarse por `logits = raw_logits * (384 / d_model)`. Para este checkpoint, `logit_mult = 2,4`. La model card advierte explicitamente de no muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar ese multiplicador, ya que la temperatura efectiva de los logits seria incorrecta. El cargador recomendado es `load_novomolgen`, que instala el hook de escalado de lectura muP de forma automatica. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en notacion SMILES (tarea principal, text2text).
- Modelado de lenguaje quimico condicional: dado un prefijo o contexto, produce continuaciones de SMILES.
- Generacion atomwise: el identificador del checkpoint indica una variante de generacion token a token orientada a atomos.
- Compatibilidad con la libreria `transformers` y con endpoints compatibles (tag `endpoints_compatible`).
- Soporte de escalado muP integrado mediante el cargador `load_novomolgen`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles; el dominio es quimico y la salida es SMILES, no lenguaje natural.

## Casos de uso

- Generacion de librerias virtuales de moleculas: el modelo puede muestrear SMILES validos para construir colecciones de candidatos en cribado virtual temprano, aprovechando su tamano reducido para generar grandes volumenes en poco tiempo.
- Diseno de moleculas guiado por prefijo: partiendo de un fragmento SMILES comun en una familia quimica, el modelo completa la estructura, util para exploracion de analogos de un compuesto lider.
- Filtrado y priorizacion en pipelines de drug discovery: integrar el modelo como generador de candidatos que luego pasan por filtros de validez, propiedades ADMET y docking, reduciendo el espacio de busqueda.
- Aumento de datos para modelos quimicos: generar variantes SMILES sinteticas para ampliar datasets de entrenamiento de clasificadores de actividad o toxicidad.
- Prototipado en entornos con hardware limitado: al tener ~4,86 M de parametros y pesos en safetensors de ~0,3 GB, puede ejecutarse en CPU o en GPUs de consumo para experimentos academicos y pruebas de concepto.
- Investigacion en parametrizacion muP: el checkpoint sirve como caso de estudio para validar el escalado de lectura muP en modelos pequenos (`d_model = 160` frente a `d_base = 384`), comparando calidad de muestreo con y sin el multiplicador `logit_mult = 2,4`.
- Generacion condicional en pipelines de quimica computacional: como componente text2text dentro de flujos que convierten descripciones o propiedades en representaciones SMILES.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de ~4,86 M de parametros, los pesos en precision completa ocupan del orden de decenas de MB (el repo completo es de 0,3 GB, incluyendo posibles ficheros auxiliares). Cabe holgadamente en cualquier GPU de consumo y en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutar inferencia sin problemas.
- Cabe en consumer GPU: si, en practicamente todas las GPU actuales, y tambien en CPU.
- Opciones de despliegue: `transformers` (libreria declarada), con carga via `load_novomolgen` para aplicar el escalado muP. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, este checkpoint pertenece a la familia NovoMolGen (T5Gemma, muP) de bisectgroup, pero no se han facilitado cifras de otros checkpoints de la familia para comparar parametros, contexto o rendimiento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_5m_smiles_atomwise_1fead367 | ~4,86 M | No disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Riesgo de muestreo incorrecto si no se aplica el multiplicador muP: usar `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` directamente sin `logit_mult = 2,4` produce logits con temperatura efectiva incorrecta y degrada la calidad de las moleculas generadas. Es obligatorio cargar via `load_novomolgen`.
- Validez quimica no garantizada: como todo modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validacion con RDKit u herramientas equivalentes antes de usar los resultados.
- Sesgos del dataset de entrenamiento: no se documenta la composicion del corpus, por lo que se desconoce el sesgo hacia ciertas familias quimicas o espacios quimicos infrarrepresentados.
- Limitaciones de contexto: la longitud de contexto no esta disponible, lo que impide planificar tareas de generacion condicional con prefijos largos.
- Idiomas: no se documenta soporte multilingue; el modelo opera sobre notacion SMILES, no sobre lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no obstante, el uso en produccion farmaceutica debe acompanarse de validacion experta independiente.
- Estado del repositorio: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es un checkpoint reciente o poco validado por la comunidad; conviene tratar su calidad con cautela hasta disponer de evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_1fead367
- No se han encontrado en la informacion proporcionada otros enlaces (papers, blogs, repositorios o demos) asociados al modelo.
