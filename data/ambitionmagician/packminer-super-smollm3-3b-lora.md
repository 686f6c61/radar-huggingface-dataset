# ambitionmagician/packminer-super-smollm3-3b-lora

## Resumen

PackMiner SUPER es un adaptador LoRA de rango 32 (aproximadamente 242 MB) entrenado sobre el modelo base HuggingFaceTB/SmolLM3-3B, desarrollado por Dr. Brent Allen Jensen (Radical Blueprinting Research) y publicado en el repositorio ambitionmagician/packminer-super-smollm3-3b-lora. Su proposito es clasificar registros de fuentes de datos de entrenamiento en tres categorias de licencia —ALLOW, INHOUSE_ONLY y REJECT— antes de que ese material se incorpore a un dataset o se use para entrenar modelos.

El adaptador aborda un problema concreto de curacion de datasets: detectar material no comercial, sin licencia o prohibido antes del entrenamiento y no despues. Segun la model card, en un examen sellado de 300 elementos no vistos durante el entrenamiento, el modelo pasa de un F1 de 0,0716 en el base a 0,8833 con el adaptador (+0,8117 en F1), y alcanza una precision de veredicto de licencia de 1,000 (60/60 en ALLOW, 60/60 en INHOUSE_ONLY y 60/60 en REJECT). El repo publico es una tarjeta de demostracion gratuita con el recibo de evaluacion; un kit Pro de pago en Gumroad incluye el adaptador, configuracion, tokenizador, una biblioteca RAG de 1.348 fragmentos, embeddings de 1024 dimensiones (BAAI/bge-large-en-v1.5) y script offline de busqueda RAG.

El modelo se relevante ahora como ejemplo de especializacion mediante PEFT sobre un base de 3B parametros para una tarea de cumplimiento normativo, accesible en hardware modesto y ejecutable completamente offline una vez descargado el base. La model card advierte de que, a fecha de 14 de diciembre de 2026, el archivo de pesos del adaptador en este repo gratuito estaba pendiente de subida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre SmolLM3-3B (transformer decoder-only); el adaptador LoRA tiene rango 32 |
| Parametros totales | 3B en el base SmolLM3-3B; adaptador LoRA de aproximadamente 242 MB (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE en los datos disponibles) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (depende del soporte del base SmolLM3-3B: safetensors/bfloat16, GGUF o cuantizaciones via bibliotecas PEFT) |
| Idiomas soportados | No disponibles (la model card esta en ingles; la tarea de clasificacion de licencias se describe en ingles) |
| Licencia | No disponible |
| Formato de pesos | Adaptador PEFT/LoRA (safetensors presumiblemente, no confirmado); el base se descarga desde Hugging Face en formato transformers (aprox. 6 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM3-3B (HuggingFaceTB/SmolLM3-3B) mediante LoRA con rango 32, gestionado a traves de la libreria peft y compatible con -transformers. El base es un modelo de 3.000 millones de parametros de tipo transformer; en los datos disponibles no se detalla su arquitectura interna ni si incorpora mecanismos hibricos.

Respecto al entrenamiento del adaptador, la informacion disponible no incluye el numero de tokens, la composicion del dataset, ni si se emplearon RLHF, DPO u otras tecnicas de alineacion. La model card solo especifica que el rendimiento se evaluo en un examen sellado de 300 elementos retenidos y nunca vistos durante el entrenamiento, pertenecientes a la misma distribucion de tarea que la especializacion. La innovacion principal es la tarea misma: un clasificador de tres vias (ALLOW, INHOUSE_ONLY, REJECT) para curacion de datasets, desplegado como adaptador ligero sobre un base ampliamente disponible.

## Capacidades

- Clasificacion de licencias de fuentes de datos en tres categorias: ALLOW, INHOUSE_ONLY y REJECT.
- Generacion de texto condicionada a registros de fuente y veredictos de licencia (pipeline text-generation).
- Especializacion de curacion de datasets para entrenamiento de modelos y kits vendibles.
- Ejecucion offline una vez descargado el modelo base (aproximadamente 6 GB la primera vez).
- Capacidad de ser integrado en un kit Pro con biblioteca RAG de 1.348 fragmentos y embeddings BAAI/bge-large-en-v1.5 para consulta de referencias de licencias.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Filtrado previo de datasets mixtos: antes de entrenar un modelo, pasar cada fuente por PackMiner SUPER para separar material comercial permitido, restringido a uso interno y prohibido; evita entrenar sobre material no comercial o sin licencia.
- Curacion de packs defendibles comercialmente: el modelo clasifica los registros con su veredicto de licencia antes de que se incorporen al pack, lo que facilita la trazabilidad y reduce el riesgo de "lavar" material sin licencia en un producto.
- Auditoria de datasets heredados: para conjuntos de datos ya existentes, aplicar el adaptador sobre una muestra o sobre el total para marcar fuentes dudosas antes de un lanzamiento.
- Integracion en pipelines de CI/CD de datos: ejecutar el adaptador en etapas de preparacion de datos (por ejemplo, antes de un proceso de fine-tuning) como control automatico de cumplimiento de licencias.
- Soporte a equipos pequenos sin asesoria legal permanente: primera pasada de clasificacion para desarrolladores y curadores que no pueden permitirse descubrir tarde que parte del pack era no comercial.
- Componente de un kit comercial de curdion: combinado con la biblioteca RAG de 1.348 fragmentos y embeddings BAAI/bge-large-en-v1.5 del kit Pro, el adaptador sirve como clasificador de primer nivel con referencias consultables offline.
- Evaluacion rapida de fuentes en estudios academicos: procesar registros de fuentes heterogeneas para caracterizar su estado de licencia antes de usar datos en investigacion.

## Benchmarks y rendimiento

Segun la model card (examen sellado de 300 elementos retenidos, no vistos en entrenamiento):

| Metrica | Base SmolLM3-3B | PackMiner SUPER (LoRA) | Diferencia |
|---|---|---|---|
| F1 | 0,0716 | 0,8833 | +0,8117 |
| Precision de veredicto de licencia (global) | no disponible | 1,000 (60/60 ALLOW, 60/60 INHOUSE_ONLY, 60/60 REJECT) | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada: no disponible en los datos proporcionados. Como referencia del base SmolLM3-3B de 3.000 millones de parametros, en precision bf16/fp16 el peso ronda los 6 GB (la model card indica aproximadamente 6 GB para el base), y el adaptador LoRA anade unos 242 MB.
- GPU recomendadas: no disponibles en la informacion. La model card indica que se recomienda una GPU para el adaptador y que CPU funciona lentamente, sin especificar modelos concretos.
- Cabida en GPU de consumo: no disponible; no se indican modelos concretos (por ejemplo, RTX 4090 u otras) en la informacion proporcionada.
- Opciones de despliegue: transformers + peft + torch (requisitos indicados en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.
- Nota de disponibilidad: la model card (14 de diciembre de 2026) indica que la subida del archivo de pesos del adaptador esta pendiente; el base de aproximadamente 6 GB se descarga de Hugging Face en la primera ejecucion y despues el sistema funciona completamente offline.

## Comparativa con modelos similares

| Modelo | Tipo / parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PackMiner SUPER (SmolLM3-3B LoRA) | Adaptador LoRA r32 sobre base 3B | No disponible | F1 0,8833 en examen sellado propio (300 items); precision de veredicto 1,000 | No disponible | Repo gratuito (adaptador de demo; pesos pendientes de subida a 14-12-2026) y kit Pro de pago en Gumroad |
| SmolLM3-3B base (HuggingFaceTB) | Transformer 3B | No disponible en los datos de esta ficha | F1 0,0716 en el mismo examen | No disponible en los datos de esta ficha | Hugging Face (descarga de aproximadamente 6 GB) |
| Otros clasificadores de licencias | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos sobre otros modelos comparables en la informacion proporcionada; la unica comparativa con numeros es frente al base SmolLM3-3B en el examen propio del autor.

## Limitaciones y advertencias

- El recibo de evaluacion proviene de un examen sellado dentro de la misma distribucion de tarea para la que se entreno el especialista: demuestra rendimiento fuerte en distribucion, no inteligencia general ni rendimiento en formatos no relacionados.
- PackMiner SUPER es una herramienta de clasificacion, no un abogado; la propia model card pide verificar las salidas antes de confiar en ellas y buscar asesoramiento legal cualificado para decisiones de licencia de alto impacto.
- Los datos de la ficha no incluyen la licencia, los idiomas soportados, la longitud de contexto ni el numero de tokens de entrenamiento del adaptador; su uso comercial y su alcance multilingue deben verificarse antes de integrarlo en produccion.
- A fecha de 14 de diciembre de 2026, el archivo de pesos del adaptador en el repositorio gratuito estaba pendiente de subida; el kit completo de pago en Gumroad se presenta con adaptador, configuracion, tokenizador, biblioteca RAG, embeddings, harness de verificacion y manifiesto de hashes.
- No hay informacion sobre sesgos conocidos ni sobre el riesgo de alucinacion en los datos disponibles; al estar especializado en clasificacion de licencias, los errores pueden tener consecuencias legales o de cumplimiento, de ahi la recomendacion de verificacion.
- El modelo base (aproximadamente 6 GB) debe descargarse de Hugging Face en la primera ejecucion; ya descargado, el sistema funciona offline.
- El autor es un particular (ambitionmagician / Dr. Brent Allen Jensen) con un repositorio sin descargas ni likes en el momento de la consulta; el soporte y la mantenibilidad no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/packminer-super-smollm3-3b-lora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Kit Pro de pago (Gumroad): https://drbrentallenjensen.gumroad.com/l/ojeqx
- Embeddings de la biblioteca RAG del kit: BAAI/bge-large-en-v1.5 (referencia indicada en la model card)
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
