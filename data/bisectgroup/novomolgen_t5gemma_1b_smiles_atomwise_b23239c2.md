# bisectgroup/NovoMolGen_t5gemma_1b_smiles_atomwise_b23239c2

## Resumen

NovoMolGen es un modelo de lenguaje quimico especializado en generacion de moleculas, desarrollado por bisectgroup. Se trata de un checkpoint de la familia NovoMolGen construido sobre la arquitectura t5gemma (un encoder-decoder tipo T5 con backbone Gemma) con 992 millones de parametros, orientado a la tarea text2text de generacion de moleculas representadas como cadenas SMILES en modo atomwise. El modelo resuelve el problema de la generacion controlada de estructuras moleculares validas a partir de descripciones o condiciones, un caso de uso central en descubrimiento de farmacos y diseno computacional de materiales.

El checkpoint se publica bajo licencia Apache 2.0 en Hugging Face con la libreria transformers y pesos en formato safetensors. Su relevancia tecnica reside en que fue entrenado bajo maximal-update parameterization (muP) con anchura base d_base = 384, lo que obliga a aplicar un factor de escala en la lectura de logits (logit_mult = 384 / 1792 = 0.214286 para este checkpoint con d_model = 1792) para obtener una temperatura efectiva correcta durante el muestreo. Sin esa correccion, la generacion resulta inutilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder tipo T5 con backbone Gemma) |
| Parametros totales | 992.384.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo especializado en quimica, no multilingue general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, un diseno encoder-decoder que combina el esquema seq2seq de T5 con componentes del backbone Gemma. El checkpoint esta especializado en generacion molecular atomwise a partir de representaciones SMILES, por lo que la entrada y la salida son secuencias textuales en el dominio quimico. Los pesos suman 992.384.512 parametros y se distribuyen en un repositorio de 51,6 GB, lo que sugiere la presencia de multiples ficheros de pesos o revisiones en el Hub.

El entrenamiento se realizo bajo maximal-update parameterization (muP) con anchura base d_base = 384. Esta parametrizacion implica que la lectura de logits debe escalarse por logit_mult = 384 / d_model; en este checkpoint, con d_model = 1792, el factor es 0,214286. La model card advierte explicitamente de que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar dicho multiplicador, ya que la temperatura efectiva seria incorrecta. La carga correcta se realiza mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de moleculas en representacion SMILES en modo atomwise.
- Generacion condicionada texto-a-molecula (text2text-generation) dentro del dominio quimico.
- Modelado de lenguaje quimico especializado mediante el checkpoint pretrained NovoMolGen.
- Compatibilidad con la libreria transformers y con endpoints compatibles (tag endpoints_compatible).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- No se documenta soporte multilingue general; el modelo esta orientado al dominio quimico.

## Casos de uso

- Generacion de candidatos moleculares en descubrimiento de farmacos: el modelo produce cadenas SMILES atomwise que pueden filtrarse posteriormente por propiedades (Lipinski, QED, toxicidad) en un pipeline de cribado virtual, reduciendo el espacio de busqueda frente a metodos de enumeracion combinatoria.
- Diseno molecular condicionado por texto: dado un prompt descriptivo en el dominio quimico, el modelo genera estructuras candidatas que sirven como punto de partida para quimicos medicinales o para modelos de docking.
- Aumento de datos para modelos predictivos de propiedades: la generacion de moleculas validas permite ampliar datasets de entrenamiento de modelos QSAR o de prediccion de actividad, siempre que las moleculas generadas se validen con RDKit.
- Exploracion de espacio quimico en materiales: el modelo puede generar estructuras candidatas para aplicaciones de materiales (polimeros, disolventes, ligandos) a partir de descripciones textuales, que luego se evaluarian con simulacion o DFT.
- Integracion en pipelines de generacion controlada: al ser un modelo seq2seq con pesos safetensors y soporte transformers, puede desplegarse detras de una API o en un servicio batch para generar lotes de moleculas bajo demanda.
- Prototipado de modelos generativos quimicos en investigacion: sirve como checkpoint pretrained para fine-tuning en tareas especificas (generacion de scaffolds, edicion molecular, generacion condicionada por proteinas) gracias a su licencia Apache 2.0 y a la infraestructura NovoMolGen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 992 millones de parametros, en fp16 el peso ocupa aproximadamente 2 GB, por lo que la inferencia cabe en GPUs consumer de 8-12 GB con margen para el contexto y los buffers de atencion. El tamano del repositorio (51,6 GB) indica que existen multiples ficheros o revisiones, no que la inferencia requiera ese espacio.
- GPU recomendadas: no se especifican en la model card. Por tamano, cabria en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100; para despliegue en produccion se recomienda A100 o H100 por throughput.
- Cabe en GPU consumer: si, previsiblemente en GPUs con 8 GB o mas en fp16.
- Opciones de despliegue: transformers con la funcion load_novomolgen (obligatoria para aplicar el escalado muP). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI; dado que es un modelo seq2seq especializado y requiere el hook de escalado, el despliegue via transformers es la via documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_t5gemma_1b_smiles_atomwise_b23239c2 | 992 M | no disponible | Quimica (SMILES atomwise) | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- El muestreo directo con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador muP (logit_mult = 384 / 1792 = 0,214286) produce logits con temperatura efectiva incorrecta; es obligatorio usar load_novomolgen.
- Riesgo de generacion de SMILES invalidos o quimicamente implausibles; toda molecula generada debe validarse con herramientas como RDKit antes de su uso.
- No se documentan sesgos conocidos ni evaluaciones de seguridad, pero al ser un modelo de dominio quimico existe riesgo de generacion de estructuras no deseadas o peligrosas si se usa sin filtros.
- No se documenta la longitud de contexto soportada, lo que limita el diseno de prompts largos.
- No se documenta soporte multilingue general; el modelo esta orientado al dominio quimico y su comportamiento fuera de ese dominio es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la validez quimica de las salidas.
- El checkpoint tiene 1 descarga y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria extensa.
- El repositorio ocupa 51,6 GB, lo que puede implicar multiples revisiones o ficheros; conviene revisar el contenido antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_1b_smiles_atomwise_b23239c2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
