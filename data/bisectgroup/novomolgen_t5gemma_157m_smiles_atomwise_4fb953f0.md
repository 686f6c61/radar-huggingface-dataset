# bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_4fb953f0

## Resumen

NovoMolGen_t5gemma_157m_smiles_atomwise_4fb953f0 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Emplea una arquitectura t5gemma (variante encoder-decoder derivada de Gemma adaptada al framework T5) con aproximadamente 156 millones de parametros, orientada a la generacion y manipulacion de moleculas representadas como cadenas SMILES en modo atomwise (operaciones a nivel de atomo).

El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors para la libreria transformers, con pipeline text2text-generation y etiquetas de quimica y generacion molecular. Su relevancia radica en que aplica parametrizacion muP (maximal-update parameterization) con ancho base d_base = 384, lo que exige aplicar un multiplicador de lectura (logit_mult = 384 / d_model = 0.5 para d_model = 768) al muestrear; de lo contrario, la temperatura efectiva de los logits es incorrecta.

El checkpoint tiene un uso muy limitado en el Hub (1 descarga, 0 likes) y no incluye informacion detallada sobre datos de entrenamiento, benchmarks ni idiomas soportados en la model card disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder tipo transformer derivado de Gemma/T5) |
| Parametros totales | 156.052.992 (~157M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo (d_model) | 768 (inferido del aviso muP: logit_mult = 384/768 = 0.5) |
| Ancho base muP (d_base) | 384 |
| Tamano del repositorio | 9.4 GB |
| Libreria | transformers |
| Pipeline | text2text-generation |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura t5gemma, una variante encoder-decoder construida sobre componentes de Gemma adaptados al esquema T5, con aproximadamente 157 millones de parametros totales y una dimension de modelo (d_model) de 768. Esta disenado para tareas de generacion de texto a texto aplicadas al dominio quimico, concretamente a la representacion y generacion de moleculas en formato SMILES con operaciones atomwise.

El entrenamiento se realiza bajo parametrizacion muP (maximal-update parameterization) con ancho base d_base = 384. Esto implica que los logits deben escalarse por el factor 384 / d_model antes del muestreo; para este checkpoint, con d_model = 768, el multiplicador es 0.5. La model card advierte explicitamente de no muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar dicho multiplicador, y recomienda cargar el modelo mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en formato SMILES mediante text2text-generation.
- Operaciones atomwise sobre representaciones moleculares (edicion o generacion a nivel de atomo).
- Modelado de lenguaje quimico especializado, no de lenguaje natural general.
- Compatible con la libreria transformers y con endpoints del Hub (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, aplicando el escalado muP correcto para controlar la temperatura efectiva.
- Edicion atomwise de estructuras existentes: al operar a nivel de atomo, permite proponer modificaciones locales sobre una molecula dada (sustituciones, inserciones) en pipelines de optimizacion de leads.
- Aumento de datos quimicos: generacion de variantes SMILES para ampliar datasets de entrenamiento de modelos predictivos de propiedades, siempre que se filtre la validez quimica de la salida.
- Exploracion de espacio quimico en entornos de investigacion: integrado en scripts de Python con load_novomolgen para muestreo masivo y posterior analisis con RDKit.
- Prototipado de modelos de lenguaje quimico: como checkpoint preentrenado base para fine-tuning en tareas especificas de quimica computacional.
- Evaluacion de tecnicas muP: sirve como caso de estudio para validar implementaciones de escalado de lectura en modelos encoder-decoder de distinta anchura.
- Generacion condicionada en pipelines text2text: al ser encoder-decoder, puede recibir prompts descriptivos y devolver SMILES, integrándose en flujos de generacion condicionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0.6 GB solo para pesos (157M x 4 bytes), mas overhead de activaciones y KV cache; en la practica, alrededor de 1-2 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0.3 GB para pesos, con overhead total en torno a 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente por tamano; tambien A100/H100 para despliegues por lotes.
- Cabe en GPU consumer: si, con amplio margen, en cualquier GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: transformers (carga via load_novomolgen segun la model card); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Nota importante: el repositorio ocupa 9.4 GB pese a los 157M de parametros, lo que sugiere la presencia de ficheros adicionales (posibles checkpoints multiples o artefactos de entrenamiento); conviene revisar el contenido antes de descargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NovoMolGen_t5gemma_157m_smiles_atomwise_4fb953f0 | ~157M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) | Modelo quimico SMILES atomwise con muP |
| Alternativas de generacion molecular SMILES | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Riesgo critico de uso incorrecto: muestrear con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador muP (logit_mult = 0.5 para d_model = 768) produce logits con temperatura efectiva incorrecta. Es obligatorio usar load_novomolgen.
- Sesgos conocidos: no disponibles; al ser un modelo de dominio quimico, puede reflejar sesgos del dataset de entrenamiento (no documentado).
- Riesgo de alucinacion: las cadenas SMILES generadas pueden ser quimicamente invalidas; se requiere validacion con herramientas como RDKit antes de cualquier uso.
- Limitaciones de contexto o idioma: no disponibles; no es un modelo de lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de la licencia.
- Caveat de produccion: el modelo tiene un uso muy bajo en el Hub (1 descarga, 0 likes) y la model card es minima; falta documentacion sobre datos de entrenamiento, evaluacion y contexto maximo.
- Tamano del repositorio (9.4 GB) desproporcionado respecto a los parametros: verificar contenido antes de desplegar.
- No se documentan pipelines de despliegue alternativos (vLLM, TGI, llama.cpp, Ollama).

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_4fb953f0
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
