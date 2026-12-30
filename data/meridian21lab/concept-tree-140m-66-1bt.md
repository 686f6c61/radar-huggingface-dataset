# Meridian21Lab/concept-tree-140m-66.1bt

## Resumen

`concept-tree-140m-66.1bt` es un modelo base de lenguaje en ingles de 141,5 millones de parametros, desarrollado por Meridian21Lab dentro del proyecto de investigacion MrCogito. Se ha entrenado desde cero sobre 66,1 mil millones de tokens de datos publicos y su rasgo diferencial no es el tamano, sino el mecanismo de memoria: en lugar de ampliar la ventana de atencion, cada documento se comprime en un arbol jerarquico de resumenes que el modelo recorre para recuperar informacion lejana.

La arquitectura declarada es `perceiver_ar`, una variante de transformer con capas de lectura en bucle y un arbol de conceptos sin pesos adicionales. Segun el autor, el modelo localiza un numero de siete cifras plantado hasta cuatro millones de tokens atras, y la mayoria de sus digitos a diez millones, sin reentrenamiento, usando dos conmutadores en tiempo de inferencia (una escala de longitud sobre la capa de lectura y un mecanismo de *carry* entre pasadas).

Es relevante ahora porque demuestra que el contexto largo de facto puede abordarse con compresion estructural en modelos de menos de 0,5B de parametros, un regimen donde casi todas las alternativas dependen de la ventana de atencion. Se publica como lanzamiento de investigacion: modelo base, una sola semilla de entrenamiento, sin ajuste por instrucciones y solo en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `perceiver_ar` (transformer con capa de lectura en bucle y arbol jerarquico de resumenes de conceptos) |
| Parametros totales | 141.506.176 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con filas de hasta 256k tokens; el autor reporta lectura ventana a ventana hasta 10M tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; requiere `custom code` de Transformers |

Datos adicionales del Hub: pipeline `text-generation`, libreria `transformers`, tamano del repositorio 0,6 GB, 351 descargas, creado el 2026-12-19 y actualizado el 2026-12-29.

## Arquitectura y entrenamiento

El modelo no amplia la ventana de atencion clasica. Cada bloque de 512 tokens se agrupa en 64 grupos de tokens de significado similar; esos grupos se resumen de nuevo en cada nivel superior (8 resumenes por bloque, y 8 por cada 4k, 32k y 256k tokens), formando una estructura comparable a un indice con resumenes de capitulo y de pagina. En cada prediccion, el modelo recorre el arbol desde la cima, sigue las ramas relevantes, lee el resto de ramas como un unico resumen y abre literalmente los tokens anteriores con mejor coincidencia. El arbol no anade parametros: un resumen es la suma de sus partes.

El entrenamiento consta de varias fases documentadas por el autor: preentrenamiento continuado, un *cool-down* de 3,5 mil millones de tokens sobre documentos largos y una etapa final con filas de 256k tokens mezcladas con un 25 % de texto web corto, que entrena conjuntamente los resumenes y el modelo de lenguaje. Respecto al checkpoint anterior (`concept-tree-140m-12.2bt`), mantiene las mismas capas y pesos hasta su etapa de resumen y anade 54 mil millones de tokens: 50B de una mezcla ampliada (un tercio de preguntas y respuestas sinteticas, matematicas y libros de texto) mas el *cool-down* y la etapa de 256k. Las fuentes declaradas incluyen Nemotron-CC-v2, Nemotron-CC-Math-v1, Nemotron-Pretraining-Specialized-v1, dclm-edu, fineweb-edu, stackv2, project_gutenberg, arxiv_papers, doab, usgpo, uk_hansard, dolma3_longmino_pool y smol-smoltalk. No se documenta RLHF ni DPO: es un modelo base.

## Capacidades

- Generacion de texto autoregresiva en ingles, con punto de vista de modelo base (no instruct).
- Recuperacion de informacion en documentos extremadamente largos mediante el arbol de conceptos, con lectura ventana a ventana sobre una GPU de 24 GB.
- Modelado de lenguaje de documentos largos: el autor reporta 0,776 bits por byte en las ultimas paginas de documentos de 64k tokens.
- Tareas gramaticales en ingles (BLiMP, 0-shot, 67 conjuntos).
- Tareas estandar de texto corto: el autor reporta una media del 48,9 % en siete pruebas estandar.
- Dos conmutadores de inferencia sin reentrenamiento: escala de longitud sobre la capa de lectura y *carry* entre pasadas de la capa en bucle.
- Sin soporte documentado de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Analisis de contratos y expedientes extensos: el modelo puede rastrear una clausula o cifra concreta enterrada cientos de miles de tokens atras, algo util para revision documental donde el texto no cabe en una ventana convencional.
- Preguntas sobre libros completos o series de informes anuales: la lectura por resumenes permite localizar un dato plantado sin recuperacion externa, reduciendo la necesidad de un indice RAG.
- Investigacion sobre mecanismos de memoria a largo plazo: sirve como banco de pruebas academico para comparar compresion jerarquica frente a atencion completa, dado que el codigo y los registros de entrenamiento en W&B son publicos.
- Evaluacion de escalado de contexto: por su tamano reducido y su licencia Apache 2.0, es adecuado para experimentos repetibles en hardware modesto (una GPU de 24 GB).
- Prototipado de pipelines de summarizacion jerarquica: el propio arbol de resumenes puede inspeccionarse para construir indices navegables de un corpus.
- Generacion de texto base para afinado posterior: al ser un modelo base sin instrucciones, se puede partir de el para ajuste supervisado en dominios tecnicos en ingles, siempre que el presupuesto de contexto del dominio encaje con la arquitectura.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados por terceros):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Busqueda de hechos en texto largo (RULER, 13 tareas, 8k tokens) | RULER | Exactitud (porcentaje de respuestas esperadas encontradas) | 56,3 |
| Gramatica (BLiMP, 67 conjuntos, 0-shot) | BLiMP | Exactitud (%) | 80,47 |
| Modelado de lenguaje | WikiText-2 | Perplejidad por byte (menor es mejor) | 1,894 |

Resultados adicionales citados en la model card (sin clave en el model-index):

| Evaluacion | Resultado del modelo | Referencia |
|---|---|---|
| Bits por byte en las ultimas paginas de 55 documentos de 64k | 0,776 | Granite 4.0 350M: 0,776; Gemma 3 270M: 0,805; SmolLM2-135M: 0,832; concept-tree-140m-12.2bt: 0,789 |
| Digitos recuperados de un numero de 7 cifras a 512k / 1M / 2M / 4M tokens (sobre 56) | 56 / 55 / 55 / 48 con *carry*; 56 / 50 / 50 / 29 sin *carry* | Qwen3.5-0.8B-Base: 31 / 15 / 6 de 56 (512k, 1M, 2M) |
| Digitos recuperados a 10M tokens (sobre 28) | 25 con *carry*; 20 en el checkpoint de 12,2B | no disponible para el resto de modelos |
| Informacion del pasado lejano conservada leyendo solo resumenes | 58 % a 64k y 55 % a 128k | concept-tree-140m-12.2bt: 35 % y 32 % |
| Media de siete pruebas estandar | 48,9 % | concept-tree-140m-12.2bt: 46,2 % |

## Requisitos de hardware

- 141,5 M de parametros: la inferencia en fp16/bf16 ocupa en torno a 0,3 GB de pesos, mas las estructuras del arbol de resumenes; cabe holgadamente en cualquier GPU consumer con 8 GB o mas.
- El autor indica que la lectura a 10M de tokens, ventana a ventana, se ejecuta en una sola tarjeta de 24 GB (por ejemplo RTX 3090, RTX 4090, A5000 o L4/L40).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cualquier A100, H100, RTX 4090 o superiores es sobredimensionada para el modelo en si, y el cuello de botella sera el procesamiento de secuencias largas.
- Opciones de despliegue: al requerir `custom_code`, es necesario cargar con `trust_remote_code=True` en Transformers. No se documentan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se conoce la referencia al uso de W&B para los entrenamientos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante (declarado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| concept-tree-140m-66.1bt | 141,5 M | 256k en entrenamiento; lectura hasta 10M segun autor | 0,776 bpb a 64k; media 48,9 % en siete pruebas; 56,3 en RULER 8k | Apache 2.0 | Hugging Face |
| concept-tree-140m-12.2bt | 141,5 M | Igual arquitectura, etapa anterior | 0,789 bpb a 64k; media 46,2 %; 20 de 28 digitos a 10M | Apache 2.0 | Hugging Face |
| Granite 4.0 350M | 350 M aprox. | no disponible | 0,776 bpb a 64k | no disponible | Hugging Face |
| Gemma 3 270M | 270 M | no disponible | 0,805 bpb a 64k | no disponible | Hugging Face |
| SmolLM2-135M | 135 M | no disponible | 0,832 bpb a 64k | no disponible | Hugging Face |
| Qwen3.5-0.8B-Base | 0,8 B | 262k | 31 / 15 / 6 de 56 digitos recuperados a 512k / 1M / 2M | no disponible | Hugging Face |

Existe tambien `concept-tree-490m-126.9bt` (misma familia, 490 M de parametros) y `concept-memory-140m-11.5bt` (mismas capas y primera etapa), ambos de Meridian21Lab.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde a prompts conversacionales de forma fiable ni sigue formatos de tarea; requiere ingenieria de prompt o afinado.
- Solo ingles: no hay soporte multilingue declarado.
- Una sola semilla de entrenamiento y lanzamiento de investigacion: la varianza entre ejecuciones no esta caracterizada.
- Los benchmarks estan declarados por el autor y marcados como no verificados; no hay evaluaciones independientes.
- El mecanismo de lectura a millones de tokens usa dos conmutadores de inferencia y procesamiento ventana a ventana; los resultados de 10M se reportan sobre un conjunto muy pequeno (4 textos), por lo que la varianza puede ser alta.
- Riesgo de alucinacion no medido formalmente: al ser un modelo base de 141 M, la generacion libre sera incoherente con frecuencia.
- Requiere ejecutar codigo personalizado (`trust_remote_code`) al cargarlo, lo que implica revisar el codigo del repositorio antes de desplegarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no esta preparado para aplicaciones finales sin afinado.
- No se especifican tecnicas de cuantizacion disponibles ni rutas de despliegue estandar (vLLM, llama.cpp), lo que limita la integracion directa en stacks de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Meridian21Lab/concept-tree-140m-66.1bt
- Pagina del proyecto: https://ai.ksopyla.com/projects/concept-reasoning/
- Codigo: https://github.com/ksopyla/MrCogito/tree/09f22039
- Detalles de evaluacion: EVALUATION.md (en el repositorio del modelo)
- W&B, preentrenamiento continuado: https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261205_162451_tree_xl_scan_rr_open_m120t_trunk
- W&B, cool-down a 16k: https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261211_181728_tree_xl_scan_rr_testread40_m120t_decay
- W&B, etapa de 64k: https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261213_041643_tree_xl_scan_rr_testread40_m120t_long
- W&B, etapa de 256k: https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261216_202046_tree_xl_scan_rr_testread40_m120t_long
- Checkpoint de 12,2B tokens: https://huggingface.co/Meridian21Lab/concept-tree-140m-12.2bt
- Variante concept-memory: https://huggingface.co/Meridian21Lab/concept-memory-140m-11.5bt
- Modelo de 0,49B de la misma familia: https://huggingface.co/Meridian21Lab/concept-tree-490m-126.9bt
