# jarodzr/GLM-4-9B-BioRE-ENTITY-SFT

## Resumen

GLM-4-9B-BioRE-ENTITY-SFT es un adaptador LoRA publicado por el usuario jarodzr sobre el modelo base GLM-4-9B-0414 de Zhipu AI (THUDM). Su propósito es especializar un modelo causal de propósito general en la extracción de relaciones causales biomoleculares dirigidas con especificación explícita de entidades, una tarea bautizada como ENTITY_RE dentro del conjunto de datos BioCausal-SFT. Dado un texto con una lista de entidades prefijada, el adaptador devuelve relaciones del tipo `A--up->B` (activación, fosforilación), `A--down->B` (inhibición, degradación) o `null` cuando no existe relación causal directa entre las entidades indicadas.

El adaptador se entrenó con LoRA de rango 8 sobre todas las capas lineales, lo que supone aproximadamente un 0,1 % de parámetros entrenables, durante 3 épocas con LLaMA-Factory en precisión bf16 y una única RTX 4090 de 24 GB. El conjunto de entrenamiento consta de 2.684 instancias de instrucción del subconjunto ENTITY_RE de BioCausal-SFT. El repositorio ocupa 1,7 GB y se distribuye con la librería PEFT.

Su relevancia es acotada pero concreta: demuestra que un modelo de 9B puede adaptarse con recursos de consumo para una tarea de extracción de relaciones biomédicas estructurada, publicada junto a un dataset alojado en Zenodo y un artículo en preparación para la revista Database de Oxford.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (GLM-4-9B-0414) con adaptador LoRA (rango 8, capas lineales) |
| Parametros totales | No disponible (modelo base de 9B; adaptador ~0,1 % entrenable) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en bf16; cuantizaciones del base no documentadas) |
| Idiomas soportados | No disponible |
| Licencia | CC BY 4.0 (coherente con la licencia de SIGNOR) |
| Formato de pesos | PEFT/LoRA (safetensors del adaptador; requiere cargar el modelo base THUDM/GLM-4-9B-0414) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre GLM-4-9B-0414, un transformer causal de la familia GLM-4 de Zhipu AI. El ajuste fino emplea LoRA de rango 8 en todas las capas lineales, con aproximadamente el 0,1 % de parámetros entrenables, durante 3 épocas en bf16 mediante LLaMA-Factory. El entrenamiento se ejecutó en una sola NVIDIA RTX 4090 de 24 GB, lo que confirma que la adaptación es viable en hardware de consumo.

Los datos provienen del subconjunto ENTITY_RE de BioCausal-SFT (2.684 instancias de instrucción). La tarea consiste en recibir una frase con un prefijo de entidades (`ENTITY: A, B——...`) y emitir relaciones causales dirigidas en un formato restringido (`A--up->B`, `A--down->B` o `null`). La fuente de las anotaciones es SIGNOR, de ahí la licencia CC BY 4.0. No se documentan detalles sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Extracción de relaciones causales biomoleculares dirigidas entre entidades especificadas en la entrada.
- Clasificación de la dirección de la relación: activación/upregulación/fosforilación (`--up->`) o inhibición/downregulación/degradación (`--down->`).
- Detección de ausencia de relación causal directa mediante la salida `null`.
- Generación de texto condicionada a instrucciones con formato estructurado restringido.
- Capacidad multilingüe: no disponible (los datos de entrenamiento son presumiblemente en inglés, pero no se documenta).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Anotación asistida de literatura biomédica: el adaptador puede procesar frases de artículos científicos con listas de entidades preextraídas y devolver relaciones causales dirigidas, reduciendo el trabajo manual de curación en bases de datos como SIGNOR.
- Construcción de grafos de conocimiento biomoleculares: las salidas `A--up->B` y `A--down->B` se pueden convertir directamente en aristas etiquetadas de un grafo dirigido para análisis de vías de señalización.
- Enriquecimiento de pipelines de minería de texto: integrar el adaptador tras un NER biomédico para pasar de entidades detectadas a relaciones causales estructuradas en un flujo automatizado.
- Preguntas de validación sobre pares de entidades: dado un par concreto (por ejemplo, una proteína y un gen), el modelo responde `null` o la dirección de la relación, útil en herramientas de consulta interactiva.
- Generación de datasets sintéticos etiquetados: usar el adaptador para preanotar grandes volúmenes de frases y luego revisar manualmente, acelerando la creación de nuevos corpus de relaciones causales.
- Evaluación comparativa de extracción de relaciones: servir como línea base especializada frente a modelos generalistas en benchmarks de RE biomédico, dado su formato de salida restringido y verificable.
- Docencia e investigación en NLP biomédico: ejemplo reproducible de ajuste LoRA de bajo coste (una RTX 4090) sobre un modelo de 9B para una tarea estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un artículo en preparación (Database, Oxford) para la evaluación completa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base GLM-4-9B-0414 en bf16 requiere aproximadamente 18-20 GB, por lo que cabe en una GPU de 24 GB como la RTX 4090 usada en entrenamiento. Con cuantización de 4 bits del base podría reducirse a unos 6-8 GB, aunque no se documenta.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) confirmada para entrenamiento; para inferencia se puede usar cualquier GPU con VRAM suficiente para el base de 9B (A100, H100, L40S, RTX 4090, etc.).
- Cabe en consumer GPU: sí, en RTX 4090 (24 GB) en bf16; en GPUs de 16 GB requeriría cuantización del base.
- Opciones de despliegue: el adaptador es PEFT/LoRA, por lo que se carga con la librería `peft` sobre el base GLM-4-9B-0414; es compatible con frameworks que soporten LoRA (vLLM, TGI con adaptadores, transformers). No se documentan recetas específicas para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el adaptador se apoya en GLM-4-9B-0414 (9B parámetros, licencia del base no especificada en esta ficha) y se orienta a extracción de relaciones biomédicas, una tarea para la que existen otros sistemas especializados (por ejemplo, modelos basados en BioBERT o enfoques de RE supervisados), pero no se aportan datos comparativos de rendimiento, parámetros ni licencia en la información disponible.

## Limitaciones y advertencias

- El adaptador está especializado exclusivamente en la tarea ENTITY_RE; fuera de ese formato de entrada y salida su comportamiento no está garantizado.
- No se documentan sesgos conocidos, pero al entrenarse sobre SIGNOR (una base curada de señalización) puede heredar sesgos de cobertura hacia vías bien estudiadas y especies modelo.
- Riesgo de alucinación: el formato restringido (`--up->`, `--down->`, `null`) reduce la libertad generativa, pero no elimina la posibilidad de emitir relaciones incorrectas o inventadas entre entidades.
- Limitaciones de contexto e idioma: no disponibles; se desconoce la ventana de contexto efectiva y si el adaptador generaliza a textos en castellano u otros idiomas.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución, pero la licencia del modelo base GLM-4-9B-0414 debe verificarse por separado antes de producción.
- El repositorio tiene 0 descargas y 0 likes, y el artículo asociado está en preparación; la madurez y validación externa del adaptador son limitadas.
- Requiere cargar el modelo base THUDM/GLM-4-9B-0414 además del adaptador, lo que implica gestionar dos artefactos y sus dependencias.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/jarodzr/GLM-4-9B-BioRE-ENTITY-SFT
- Modelo base: https://huggingface.co/THUDM/GLM-4-9B-0414
- Dataset BioCausal-SFT: https://huggingface.co/datasets/jarodzr/BioCausal-SFT
- Archivo del dataset en Zenodo: https://doi.org/10.5281/zenodo.24419977
