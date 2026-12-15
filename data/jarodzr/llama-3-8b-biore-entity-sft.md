# jarodzr/Llama-3-8B-BioRE-ENTITY-SFT

## Resumen

Llama-3-8B-BioRE-ENTITY-SFT es un adaptador LoRA sobre Meta-Llama-3-8B-Instruct, desarrollado por el usuario jarodzr, especializado en extraccion de relaciones causales biomoleculares dirigidas con especificacion explicita de entidades (tarea ENTITY_RE del conjunto BioCausal-SFT). El modelo recibe una frase prefijada con una lista de entidades y devuelve relaciones causales dirigidas en un formato compacto: `A--up->B` (activacion, upregulation o fosforilacion), `A--down->B` (inhibicion, downregulation o degradacion) o `null` cuando no existe relacion causal directa entre las entidades indicadas.

El modelo se entrena mediante LoRA de rango 8 sobre todas las capas lineales (aproximadamente un 0,1 % de parametros entrenables), durante 3 epocas en precision bf16 con LLaMA-Factory, sobre una unica NVIDIA RTX 4090 de 24 GB. El conjunto de entrenamiento es el subconjunto ENTITY_RE de BioCausal-SFT, con 2.684 instancias de instruccion. Su relevancia radica en que aborda una tarea de extraccion de informacion biomedica muy especifica (relaciones causales entre entidades moleculares) con un formato de salida estructurado y verificable, lo que facilita su integracion en pipelines de curacion de conocimiento biologico.

El repositorio ocupa 1,5 GB y se distribuye como adaptador PEFT, por lo que requiere cargar el modelo base Meta-Llama-3-8B-Instruct para su uso. La licencia declarada en la model card es CC BY 4.0, coherente con la licencia de la fuente SIGNOR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Llama 3) con adaptador LoRA |
| Parametros totales | Modelo base de 8B; adaptador LoRA de rango 8 (~0,1 % de parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | No disponible (el adaptador se entrena en bf16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | No disponibles en la model card (heredados del modelo base, no especificados) |
| Licencia | CC BY 4.0 (segun la model card); el campo de licencia del repositorio figura como no disponible |
| Formato de pesos | Adaptador PEFT/LoRA (libreria `peft`); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA del modelo base Meta-Llama-3-8B-Instruct, un transformer causal decoder-only de 8.000 millones de parametros. El adaptador LoRA tiene rango 8 y se aplica sobre todas las capas lineales, lo que representa aproximadamente un 0,1 % de parametros entrenables respecto al modelo base. El entrenamiento se realizo durante 3 epocas en precision bf16 utilizando LLaMA-Factory sobre una unica GPU NVIDIA RTX 4090 de 24 GB.

Los datos de entrenamiento provienen del subconjunto ENTITY_RE del conjunto BioCausal-SFT, con 2.684 instancias de instruccion. La tarea consiste en, dada una frase con una lista de entidades prefijada, producir relaciones causales dirigidas entre esas entidades en un formato estructurado (`A--up->B`, `A--down->B` o `null`). No se documenta en la informacion disponible el uso de RLHF, DPO ni otras tecnicas de alineacion adicionales, ni el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla del recuento de instancias.

## Capacidades

- Generacion de texto con formato estructurado para extraccion de relaciones causales dirigidas entre entidades biomoleculares.
- Clasificacion de relaciones en tres categorias: activacion/upregulation/fosforilacion (`--up->`), inhibicion/downregulation/degradacion (`--down->`) y ausencia de relacion (`null`).
- Extraccion de relaciones condicionada a una lista explicita de entidades proporcionada en el prompt (tarea ENTITY_RE).
- Razonamiento de un solo paso sobre frases biomedicas; no se documentan capacidades de razonamiento multi-paso ni modo de pensamiento.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo exclusivamente de texto).

## Casos de uso

- Curacion de bases de conocimiento biologico: el modelo extrae relaciones causales dirigidas entre entidades moleculares de frases cientificas, lo que permite poblar grafos de conocimiento con aristas tipadas (`--up->`, `--down->`) de forma automatizada y con formato verificable.
- Analisis de literatura biomedica a escala: dado un corpus de articulos, se prefija cada frase con las entidades detectadas y el modelo devuelve las relaciones causales, reduciendo el trabajo manual de revision.
- Validacion de hipotesis mecanisticas: investigadores pueden consultar si una frase respalda una relacion de activacion o inhibicion entre dos genes o proteinas concretas, usando la salida `null` para descartar relaciones no respaldadas.
- Integracion en pipelines de extraccion de informacion: al devolver un formato compacto y parseable, la salida se puede post-procesar directamente en scripts de NLP biomedico sin necesidad de un segundo modelo de estructura.
- Anotacion asistida de datasets: el modelo puede pre-anotar relaciones causales en nuevos corpus biomedicos para que revisores humanos confirmen o corrijan, acelerando la creacion de datos etiquetados.
- Extraccion de relaciones en textos de farmacologia: identificar relaciones de activacion o inhibicion entre farmacos y dianas moleculares a partir de frases con entidades explicitadas.
- Comparacion con extractores basados en reglas: sirve como linea base neuronal para evaluar frente a patrones lexicos o modelos BERT especializados en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa una fraccion minima; el modelo base de 8B requiere aproximadamente 16 GB en bf16/fp16 o alrededor de 6-8 GB con cuantizacion de 4 bits (estimacion estandar para un modelo de 8B, no documentada en la model card).
- GPU recomendadas: el entrenamiento se realizo en una unica NVIDIA RTX 4090 de 24 GB, por lo que esa GPU es suficiente para entrenamiento e inferencia del adaptador. Para inferencia en produccion se puede usar cualquier GPU con VRAM suficiente para el modelo base (A100, H100, L40S, RTX 4090, etc.).
- Cabe en GPU de consumo: si, en tarjetas como RTX 4090 (24 GB) en bf16 y en GPUs de 12-16 GB con cuantizacion del modelo base.
- Opciones de despliegue: el adaptador es compatible con la libreria `peft`; para servir el modelo combinado se pueden usar vLLM, TGI o llama.cpp tras fusionar el adaptador con el modelo base y, si procede, cuantizar. No se documentan configuraciones especificas de despliegue en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-BioRE-ENTITY-SFT | 8B + LoRA rango 8 | No disponible | Extraccion de relaciones causales biomedicas (ENTITY_RE) | CC BY 4.0 (model card) | Hugging Face (adaptador PEFT) |
| Meta-Llama-3-8B-Instruct | 8B | No disponible en esta ficha | Instrucciones generales | Licencia Llama 3 | Hugging Face |
| Modelos BERT especializados en RE biomedica | ~110M-340M | ~512 tokens | Clasificacion de relaciones | Variable | Variable |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada, por lo que la comparativa se limita a parametros, enfoque y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar del modelo base Llama 3, hereda los sesgos de este.
- Riesgo de alucinacion: el modelo puede emitir relaciones causales no respaldadas por la frase; la salida `null` no garantiza ausencia real de relacion, solo la prediccion del modelo.
- Limitaciones de contexto o idioma: la model card no especifica longitud de contexto ni idiomas soportados; el entrenamiento se realizo sobre un unico subconjunto de 2.684 instancias, lo que limita la generalizacion a dominios o formatos distintos.
- Restricciones de licencia para uso comercial: la model card declara CC BY 4.0, pero el campo de licencia del repositorio figura como no disponible; ademas, el uso del modelo base Meta-Llama-3-8B-Instruct esta sujeto a la licencia de Llama 3, que impone condiciones adicionales para uso comercial.
- Caveat para produccion: al ser un adaptador LoRA, requiere cargar el modelo base y fusionar o aplicar el adaptador; no es un modelo autonomo. El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia publica de validacion externa.
- El formato de salida (`A--up->B`, `A--down->B`, `null`) es especifico de la tarea ENTITY_RE; fuera de ese formato el modelo puede degradarse.
- No se documentan evaluaciones independientes ni resultados de benchmarks, lo que impide verificar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/jarodzr/Llama-3-8B-BioRE-ENTITY-SFT
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Dataset BioCausal-SFT: https://huggingface.co/datasets/jarodzr/BioCausal-SFT
- Dataset archivado (Zenodo): https://doi.org/10.5281/zenodo.24419977
