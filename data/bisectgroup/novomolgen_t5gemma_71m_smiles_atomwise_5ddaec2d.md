# bisectgroup/NovoMolGen_t5gemma_71m_smiles_atomwise_5ddaec2d

## Resumen

NovoMolGen_t5gemma_71m_smiles_atomwise_5ddaec2d es un checkpoint preentrenado de NovoMolGen, un modelo de lenguaje quimico basado en la arquitectura t5gemma (encoder-decoder de la familia Gemma adaptada a seq2seq) y orientado a la generacion de moleculas representadas como cadenas SMILES con tokenizacion atomwise. Lo publica el usuario bisectgroup en Hugging Face bajo licencia Apache 2.0, con 75.920.384 parametros y un repositorio de 4,6 GB.

El modelo resuelve la tarea de text2text-generation aplicada a quimica computacional: dado un prompt en lenguaje natural o una representacion quimica, genera secuencias SMILES validas. Su relevancia practica reside en que se ha entrenado bajo maximal-update parameterization (muP) con anchura base d_base = 384, lo que permite escalar el ancho del modelo sin reajustar hiperparametros de entrenamiento, una tecnica poco habitual en modelos de dominio cientifico.

El checkpoint tiene d_model = 512, por lo que requiere aplicar un multiplicador de readout muP de 384/512 = 0,75 sobre los logits antes de muestrear. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer, familia Gemma adaptada a seq2seq) |
| Parametros totales | 75.920.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales: d_model = 512, d_base muP = 384, logit_mult = 0,75. Tamano del repositorio: 4,6 GB.

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una adaptacion de tipo encoder-decoder de la familia Gemma de Google, disenada para tareas de text2text-generation. El checkpoint esta etiquetado como "smiles_atomwise", lo que indica que la tokenizacion opera a nivel de atomo sobre cadenas SMILES en lugar de a nivel de caracter o subword convencional.

El entrenamiento se realizo bajo maximal-update parameterization (muP) con anchura base d_base = 384. En muP, la escala de inicializacion, las tasas de aprendizaje y el readout de logits se ajustan en funcion de la anchura del modelo; para este checkpoint con d_model = 512, el multiplicador de readout es 384/512 = 0,75. La model card advierte explicitamente de que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar dicho multiplicador, ya que la temperatura efectiva de los logits seria incorrecta. Se recomienda cargar el modelo mediante la funcion load_novomolgen, que instala el hook de escalado del readout muP de forma automatica.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de ajuste.

## Capacidades

- Generacion de texto en el dominio quimico: produccion de cadenas SMILES que representan moleculas.
- Tokenizacion atomwise sobre SMILES, adecuada para preservar la estructura atomica de las representaciones.
- Tarea text2text-generation: acepta prompts textuales y devuelve secuencias generadas.
- Compatibilidad con la libreria transformers y con endpoints de Hugging Face (tag endpoints_compatible).
- Escalado muP: el checkpoint esta preparado para ser cargado con load_novomolgen, que aplica el escalado de readout necesario.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision, audio ni modos de pensamiento.

## Casos de uso

- Generacion de moleculas candidatas en drug discovery: el modelo puede producir cadenas SMILES a partir de prompts textuales, lo que permite generar bibliotecas de compuestos candidatos para cribado virtual antes de su validacion con herramientas de docking o simulacion.
- Filtrado y expansion de espacios quimicos: dado un prompt que describa una familia de compuestos, el modelo genera variantes estructurales que pueden evaluarse con descriptores moleculares y filtros de ADMET.
- Aumento de datos para modelos predictivos de propiedades: las moleculas generadas pueden usarse para ampliar datasets de entrenamiento de modelos de prediccion de solubilidad, toxicidad o afinidad.
- Exploracion de analogos en quimica medicinal: el modelo puede generar analogos de un esqueleto descrito en texto, utiles para estudiar relaciones estructura-actividad.
- Integracion en pipelines de quimica computacional: al ser compatible con transformers y con endpoints, puede desplegarse como servicio de generacion dentro de un flujo que valide las SMILES con RDKit antes de continuar.
- Prototipado de modelos de lenguaje quimico con muP: el checkpoint sirve como referencia para experimentos de escalado de anchura bajo muP, ya que expone explicitamente el factor logit_mult y la funcion de carga load_novomolgen.
- Generacion de prompts quimicos en tareas de edicion molecular: al ser un modelo seq2seq, puede adaptarse a tareas de transformacion de una molecula en otra si se dispone de datos de pares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 75,9 millones de parametros, en precision fp32 los pesos ocupan aproximadamente 304 MB; en fp16/bf16, unos 152 MB. A ello hay que sumar el overhead de activaciones y del tokenizador, por lo que una GPU consumer de 8 GB o incluso menor deberia ser suficiente en la practica, aunque no se ha publicado una medicion oficial.
- GPU recomendadas: no disponible. Por tamano, el modelo cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en GPU consumer: si, por el numero de parametros (75,9 M), aunque no se ha verificado con mediciones publicadas.
- Opciones de despliegue: transformers (libreria indicada en la model card), endpoints de Hugging Face (tag endpoints_compatible). No se ha confirmado soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

Nota importante: el repositorio ocupa 4,6 GB, muy por encima de lo que corresponderia a 75,9 M de parametros en fp32, lo que sugiere que el repo puede contener varios archivos (checkpoints, optimizador, tokenizador o artefactos auxiliares). Conviene revisar el contenido del repositorio antes de descargarlo.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa rigurosa con alternativas de la misma categoria. Como referencia estructural, el modelo se basa en t5gemma y comparte familia con los modelos Gemma de Google, pero no se han publicado datos de rendimiento que permitan compararlos. Tampoco se han identificado en la informacion proporcionada otros modelos de generacion molecular con tokenizacion atomwise y entrenamiento muP comparables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_71m_smiles_atomwise_5ddaec2d | 75,9 M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; es imprescindible validar las salidas con herramientas como RDKit antes de cualquier uso.
- Escalado muP obligatorio: no se debe muestrear con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador logit_mult = 0,75; hacerlo produce una temperatura efectiva incorrecta. Cargar siempre via load_novomolgen.
- Dependencia de codigo externo: la funcion load_novomolgen y download_revision se importan de src.utils.runtime, un modulo que no forma parte de la libreria transformers estandar; el usuario debe disponer de ese codigo para cargar el modelo correctamente.
- Idiomas soportados no disponibles: no se ha especificado el idioma de los prompts; el dominio es quimico y probablemente en ingles, pero no esta confirmado.
- Longitud de contexto no disponible: se desconoce el maximo de tokens de entrada y salida, lo que limita planificar prompts largos.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; no se han documentado restricciones adicionales.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, y fue creado y actualizado el 2026-12-22; se trata de un checkpoint muy reciente y sin validacion comunitaria.
- Tamano del repositorio: 4,6 GB para 75,9 M de parametros, lo que puede indicar artefactos adicionales; verificar antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_71m_smiles_atomwise_5ddaec2d
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
