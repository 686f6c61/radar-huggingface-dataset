# Meridian21Lab/concept-tree-140m-66.1bt

## Resumen

`Meridian21Lab/concept-tree-140m-66.1bt` es un modelo base de lenguaje en ingles de 141,5 millones de parametros, desarrollado por Meridian21Lab dentro del proyecto de investigacion MrCogito. Se entrenó desde cero sobre 66.100 millones de tokens de datos publicos y su propuesta tecnica diferencial es una arquitectura `perceiver_ar` que organiza el pasado del documento como un arbol de resumenes jerarquico en lugar de depender solo de la ventana de atencion clasica.

El modelo resuelve el problema de recuperar informacion concreta en contextos muy largos con un presupuesto de parametros minimo. Segun la model card, localiza un numero de siete digitos plantado hasta cuatro millones de tokens atras (y la mayoria de sus digitos a diez millones), lo que supone cuarenta veces la longitud de sus filas de entrenamiento mas largas (256k tokens), ejecutandose sobre una unica GPU de 24 GB.

Es relevante ahora porque demuestra que un modelo de 140M puede competir en lectura de documentos largos con modelos de 2,5 veces su tamano (Granite 4.0 350M, Gemma 3 270M, SmolLM2-135M) gracias a la compresion jerarquica del contexto, y porque publica dos interruptores de inferencia (escala de longitud y `carry`) que extienden la lectura mas alla del contexto de entrenamiento sin reentrenar. Es una publicacion de investigacion: modelo base, una sola semilla de entrenamiento y sin ajuste por instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `perceiver_ar` con arbol de conceptos jerarquico (custom code en transformers) |
| Parametros totales | 141.506.176 (141,5M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256k tokens en entrenamiento; lectura extendida a 512k, 1M, 2M, 4M y 10M mediante `length scale` y `carry` |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 0,6 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer autorregresivo de tipo `perceiver_ar` (codigo personalizado, requiere `trust_remote_code`). Su mecanismo central es el arbol de conceptos: cada bloque de 512 tokens se agrupa en 64 grupos de tokens con significado similar, y esos grupos se resumen de nuevo en cada nivel superior (8 por bloque, despues 8 por cada 4k, 32k y 256k tokens), a modo de indice sobre resumenes de capitulo y pagina. Para predecir cada token, el modelo recorre el arbol desde la cima, sigue las ramas relevantes, lee el resto de ramas como un unico resumen y abre los tokens anteriores que mejor coinciden palabra por palabra. El arbol no anade pesos: un resumen es la suma de sus partes.

El entrenamiento cubre 66.100 millones de tokens en varias fases: una etapa base, una ampliacion de 54B tokens sobre una mezcla mayor (un tercio de preguntas y respuestas sinteticas, matematicas y libros de texto), un cool-down de 3,5B tokens sobre documentos largos y una etapa final con filas de 256k tokens mezcladas con un cuarto de texto web corto, que entrena conjuntamente los resumenes y el lenguaje. Las fuentes de datos incluyen Nemotron-CC-v2, Nemotron-CC-Math-v1, Nemotron-Pretraining-Specialized-v1, dclm-edu, fineweb-edu, stackv2_edu_filtered, project_gutenberg_filtered, arxiv_papers_filtered, doab_filtered, usgpo_filtered, uk_hansard_filtered, dolma3_longmino_pool y smol-smoltalk. No se documenta RLHF ni DPO. En tiempo de inferencia se aplican dos interruptores sin reentrenar: una escala de longitud sobre la capa de lectura y un `carry` que permite a las pasadas posteriores de la capa de lectura en bucle conservar lo hallado en las primeras.

## Capacidades

- Generacion de texto autorregresiva en ingles como modelo base (no ajustado por instrucciones).
- Recuperacion de hechos en documentos muy largos: localiza un numero plantado a 4M tokens y la mayoria de sus digitos a 10M.
- Lectura de documentos largos con calidad de modelado de lenguaje competitiva frente a modelos de mayor tamano.
- Compresion jerarquica del contexto en resumenes que conservan mas de la mitad de la informacion del pasado lejano (58 % a 64k y 55 % a 128k).
- Capacidad gramatical medida en BLiMP (80,47 % de precision, 0-shot, 67 conjuntos).
- Extension de contexto en inferencia mas alla de 256k mediante `length scale` y `carry`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo base).
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Recuperacion de agujas en pajar sobre corpus masivos: el modelo puede localizar un dato concreto dentro de cientos de miles o millones de tokens de texto no repetido, util para auditoria documental y busqueda de referencias exactas en archivos legales o tecnicos.
- Analisis de libros y articulos cientificos completos: con 256k tokens de contexto de entrenamiento y lectura extendida, permite resumir y responder sobre documentos que no caben en modelos de contexto corto, ejecutandose en una GPU de 24 GB.
- Modelado de lenguaje para investigacion academica: su perplexity de 1,894 bits por byte en WikiText-2 y su rendimiento en BLiMP lo hacen adecuado como linea base reproducible para estudiar compresion de contexto y arquitecturas de memoria.
- Prototipado de asistentes conversacionales en ingles: aunque es un modelo base, puede usarse como punto de partida para fine-tuning ligero en dominios acotados con presupuesto de computo reducido.
- Evaluacion de tecnicas de extension de contexto: los interruptores `length scale` y `carry` permiten experimentar con lectura mas alla del contexto de entrenamiento sin reentrenar, util para investigar extrapolacion de longitud.
- Despliegue en entornos con recursos limitados: con 141,5M de parametros y pesos safetensors de 0,6 GB, cabe en GPUs de consumo y en CPU, adecuado para pruebas de concepto y entornos educativos.
- Procesamiento de transcripciones y actas largas (por ejemplo, debates parlamentarios o audiencias): el modelo puede mantener coherencia sobre documentos extensos en ingles, como los incluidos en su mezcla de datos (uk_hansard_filtered).

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| RULER (13 tareas, 8k tokens) | precision (respuestas esperadas encontradas) | 56,3 % |
| BLiMP (67 conjuntos, 0-shot) | precision | 80,47 % |
| WikiText-2 | perplexity (bits por byte, menor es mejor) | 1,894 |

Resultados adicionales reportados en la model card:

| Evaluacion | Resultado |
|---|---|
| Documentos de 64k (55 documentos retenidos) | 0,776 bits por byte (Granite 4.0 350M: 0,776; Gemma 3 270M: 0,805; SmolLM2-135M: 0,832; concept-tree-140m-12.2bt: 0,789) |
| Lectura solo por resumenes, 64k / 128k | conserva 58 % / 55 % del valor del pasado lejano (12.2bt: 35 % / 32 %) |
| Media de siete pruebas estandar | 48,9 % (12.2bt: 46,2 %) |
| Tiny-ML Leaderboard | puesto 18 de 101 (12.2bt: 23) |
| Recuperacion de numero plantado (con `carry`) | 56, 55, 55 y 48 de 56 digitos a 512k, 1M, 2M y 4M tokens; 25 de 28 digitos a 10M |
| Recuperacion de numero plantado (sin `carry`) | 56, 50, 50 y 29 de 56 digitos a 512k, 1M, 2M y 4M tokens |
| Comparacion con Qwen3.5-0.8B-Base (ultimos 262k) | 31, 15 y 6 de 56 digitos a 512k, 1M y 2M tokens |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 0,6 GB en safetensors; con overhead de activaciones y el arbol de resumenes, el modelo esta disenado para ejecutarse en una unica GPU de 24 GB incluso leyendo ventanas de hasta 10M tokens.
- GPU recomendadas: cualquier GPU con al menos 24 GB (RTX 3090, RTX 4090, A10, L4, A100, H100) para lectura de contexto extendido; para contextos cortos basta con GPUs de consumo de 8-12 GB.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090, dado el tamano de 141,5M de parametros.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el codigo personalizado `perceiver_ar`). Soporte en vLLM, llama.cpp, Ollama o TGI: no disponible (no se documenta).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en documentos de 64k (bits por byte) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| concept-tree-140m-66.1bt | 141,5M | 256k entrenamiento; lectura hasta 10M con extension | 0,776 | Apache 2.0 | Hugging Face |
| Granite 4.0 350M | 350M | no disponible | 0,776 | no disponible en la informacion | publico |
| Gemma 3 270M | 270M | no disponible | 0,805 | no disponible en la informacion | publico |
| SmolLM2-135M | 135M | no disponible | 0,832 | no disponible en la informacion | publico |
| concept-tree-140m-12.2bt | 141,5M | no disponible | 0,789 | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B-Base | 0,8B | 262k | no disponible (31/15/6 de 56 digitos en recuperacion a 512k/1M/2M) | no disponible en la informacion | publico |

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni esta optimizado para conversacion; requiere fine-tuning o prompting especifico para tareas concretas.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Publicado como release de investigacion con una unica semilla de entrenamiento; la reproducibilidad y la varianza entre semillas no estan caracterizadas.
- Riesgo de alucinacion inherente a un modelo base de 141,5M: la generacion libre puede producir texto plausible pero incorrecto, y los benchmarks de recuperacion no garantizan fiabilidad en generacion abierta.
- El mecanismo de arbol de conceptos depende de codigo personalizado (`trust_remote_code`); la compatibilidad con ecosistemas de despliegue estandar (vLLM, llama.cpp, Ollama, TGI) no esta documentada.
- Los resultados de recuperacion a 4M y 10M tokens se obtienen con los interruptores `length scale` y `carry` y sobre textos especificos de evaluacion; el rendimiento en otros dominios o con texto repetitivo no esta caracterizado.
- La licencia Apache 2.0 permite uso comercial, pero al ser un modelo base sin garantias de calidad, su uso en produccion requiere validacion propia.
- Los datos de benchmarks son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Meridian21Lab/concept-tree-140m-66.1bt
- Pagina del proyecto: https://ai.ksopyla.com/projects/concept-reasoning/
- Codigo: https://github.com/ksopyla/MrCogito/tree/09f22039
- Detalles de evaluacion: EVALUATION.md (referenciado en la model card)
- Entrenamiento en W&B (continued pre-training): https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261205_162451_tree_xl_scan_rr_open_m120t_trunk
- Entrenamiento en W&B (cool-down a 16k): https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261211_181728_tree_xl_scan_rr_testread40_m120t_decay
- Entrenamiento en W&B (64k): https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261213_041643_tree_xl_scan_rr_testread40_m120t_long
- Entrenamiento en W&B (etapa 256k): https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261216_202046_tree_xl_scan_rr_testread40_m120t_long
- Version anterior (12.2B tokens): https://huggingface.co/Meridian21Lab/concept-tree-140m-12.2bt
- Modelo relacionado (concept-memory-140m-11.5bt): https://huggingface.co/Meridian21Lab/concept-memory-140m-11.5bt
