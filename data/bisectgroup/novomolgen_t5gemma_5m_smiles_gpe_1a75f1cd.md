# bisectgroup/NovoMolGen_t5gemma_5m_smiles_gpe_1a75f1cd

## Resumen

NovoMolGen_t5gemma_5m_smiles_gpe_1a75f1cd es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por el grupo bisectgroup sobre la arquitectura t5gemma (un encoder-decoder tipo T5 basado en Gemma). El modelo esta especializado en generacion de moleculas representadas como cadenas SMILES, es decir, en la tarea text2text de generar estructuras quimicas validas a partir de una entrada textual (por ejemplo, una descripcion o una molecula de partida).

Con 5.132.480 parametros en los pesos completos, es un modelo muy pequeno orientado a experimentacion y despliegue ligero en el dominio de la quimica computacional. Su relevancia radica en que aplica parametrizacion muP (maximal-update parameterization) con ancho base d_base = 384, lo que permite escalar el ancho del modelo sin reajustar hiperparametros de entrenamiento y, en particular, exige aplicar un multiplicador de lectura (logit_mult = 384 / d_model) para muestrear correctamente.

El checkpoint se distribuye en formato safetensors bajo licencia Apache 2.0 y esta pensado para cargarse mediante la utilidad `load_novomolgen`, que instala automaticamente el hook de escalado muP. No se dispone de informacion sobre el pipeline, los idiomas soportados ni datos de entrenamiento detallados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder tipo T5 basado en Gemma) |
| Parametros totales | 5.132.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura t5gemma, una variante encoder-decoder de la familia T5 construida sobre bloques de Gemma. El checkpoint corresponde a un modelo de 5,1 millones de parametros con ancho de modelo d_model = 160, entrenado bajo parametrizacion muP con ancho base d_base = 384. Esta parametrizacion implica que los logits deben escalarse por el factor 384 / d_model = 2,4 antes de muestrear; de lo contrario, la temperatura efectiva de la distribucion de salida seria incorrecta.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card unicamente indica que se trata de un checkpoint preentrenado de NovoMolGen para generacion molecular en formato SMILES, y que debe cargarse a traves de `load_novomolgen` para que el escalado muP se aplique de forma automatica.

## Capacidades

- Generacion de moleculas en representacion SMILES mediante tarea text2text.
- Modelado de lenguaje quimico especializado en estructuras moleculares.
- Generacion condicionada por texto de entrada (encoder-decoder).
- Compatible con el ecosistema transformers y con endpoints (tag endpoints_compatible).
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Generacion de candidatos moleculares en descubrimiento de farmacos: el modelo puede producir cadenas SMILES a partir de una descripcion textual o una molecula semilla, sirviendo como generador rapido de candidatos que luego se filtran por propiedades fisicoquimicas.
- Aumento de datos en quimica computacional: al ser un modelo de 5 millones de parametros, puede generar variantes de moleculas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (QSAR, ADMET).
- Prototipado de pipelines de generacion molecular: su tamano reducido permite integrarlo en notebooks y entornos de investigacion para validar rapidamente ideas de generacion condicionada antes de escalar a modelos mayores.
- Filtrado y exploracion de espacio quimico: combinado con validadores de SMILES (por ejemplo, RDKit), puede usarse para explorar regiones del espacio quimico poco representadas en un dataset.
- Educacion e investigacion en modelado de lenguaje quimico: sirve como ejemplo reproducible de un modelo t5gemma pequeno entrenado con muP para tareas de text2text en dominio cientifico.
- Despliegue ligero en entornos con recursos limitados: al ocupar 0,3 GB en el repositorio y tener ~5 millones de parametros, puede ejecutarse en CPU o en GPUs de consumo para tareas de generacion de bajo volumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano (5,1 millones de parametros, repo de 0,3 GB), el modelo cabe holgadamente en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con al menos unos pocos GB de VRAM es suficiente, incluidas RTX 4090, RTX 3090 o GPUs de gama de entrada.
- Cabe en GPU de consumo: si, con amplio margen.
- Opciones de despliegue: transformers (libreria indicada en los metadatos); no se dispone de informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se incluyen modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparativa rigurosa.

## Limitaciones y advertencias

- El muestreo directo con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP (logit_mult = 384 / d_model = 2,4 para este checkpoint) produce logits con temperatura efectiva incorrecta; es obligatorio cargar mediante `load_novomolgen`.
- No se dispone de informacion sobre sesgos conocidos del modelo.
- No se dispone de informacion sobre la tasa de alucinacion ni sobre la validez quimica de los SMILES generados; se recomienda validar las salidas con herramientas como RDKit.
- No se dispone de informacion sobre limitaciones de contexto o de idioma.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales del autor.
- Al ser un checkpoint preentrenado de 5 millones de parametros, su capacidad generativa es limitada en comparacion con modelos de mayor tamano; conviene evaluarlo en la tarea concreta antes de usarlo en produccion.
- No se dispone de informacion sobre el pipeline oficial ni sobre los idiomas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_5m_smiles_gpe_1a75f1cd
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
