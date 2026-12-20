# Meridian21Lab/concept-tree-140m-66.1bt

## Resumen
concept-tree-140m-66.1bt es un modelo de lenguaje base en ingles de 141,5 millones de parametros desarrollado por Meridian21Lab (proyecto MrCogito), entrenado desde cero sobre 66,1B de tokens de datos publicos. Su propuesta diferencial es una arquitectura `perceiver_ar` con un mecanismo propio de "arbol de conceptos": cada bloque de 512 tokens se agrupa en 64 grupos semanticos, que se resumen recursivamente en niveles superiores (8 por bloque, luego 8 por 4k, 32k y 256k tokens), de modo que el modelo recorre ese arbol para recuperar informacion del pasado lejano sin anadir pesos extra.

Es relevante ahora porque demuestra que un modelo de 140M puede localizar un dato plantado hasta cuatro millones de tokens atras (16 veces su fila de entrenamiento mas larga) ejecutandose ventana a ventana en una unica GPU de 24 GB, con dos conmutadores de inferencia (length scale y carry) que no requieren reentrenamiento. El objetivo del proyecto es construir modelos que compriman texto largo en conceptos y razonen sobre ellos, con miras a unos 10M de tokens de contexto.

Se trata de una publicacion de investigacion: modelo base, una sola semilla de entrenamiento y sin ajuste por instrucciones. La ficha se basa exclusivamente en los metadatos y la model card publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `perceiver_ar` (transformers, `custom_code`), con arbol de resumenes jerarquico sobre bloques de 512 tokens |
| Parametros totales | 141.506.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Filas de entrenamiento de hasta 256k tokens; lectura en inferencia hasta 4M tokens mediante ventana deslizante y los conmutadores length scale y carry |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 0,6 GB) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura `perceiver_ar` con una capa de lectura en bucle y un arbol de conceptos que organiza el historial del documento. Cada bloque de 512 tokens se reparte en 64 grupos de tokens con significado similar; esos grupos se resumen en cada nivel superior (8 resumenes por bloque, 8 por cada 4k, 32k y 256k tokens), a modo de indice de contenidos sobre resumenes de capitulo y pagina. Para predecir cada palabra, el modelo baja por el arbol desde la raiz, sigue las ramas relevantes, lee el resto de ramas como un unico resumen y abre palabra por palabra los tokens anteriores que mejor coinciden. Los resumenes no anaden pesos: son la suma de sus partes.

El entrenamiento total fue de 66,1B de tokens sobre un conjunto publico que incluye Nemotron-CC-v2, Nemotron-CC-Math-v1, Nemotron-Pretraining-Specialized-v1, dclm-edu, fineweb-edu, stackv2_edu_filtered, project_gutenberg_filtered, arxiv_papers_filtered, doab_filtered, usgpo_filtered, uk_hansard_filtered, dolma3_longmino_pool y smol-smoltalk. Respecto a concept-tree-140m-12.2bt comparte capas y pesos hasta su etapa de resumen y suma 54B de tokens adicionales: 50B de una mezcla mas amplia (un tercio de preguntas y respuestas sinteticas, matematicas y libros de texto), un cool-down de 3,5B tokens sobre documentos largos y una etapa con filas de 256k tokens y una cuarta parte de texto web corto, que entrena conjuntamente los resumenes y el lenguaje. No se menciona RLHF ni DPO: es un modelo base. Los dos conmutadores de prueba (length scale sobre la capa de lectura y carry para que las pasadas posteriores de la capa en bucle conserven lo hallado en las primeras) permiten extender la lectura mas alla de las filas de 256k sin reentrenar.

## Capacidades
- Generacion de texto autoregresiva en ingles como modelo base (sin ajuste por instrucciones).
- Recuperacion de informacion en contextos muy largos: localizacion de un numero de 7 digitos plantado en 512k, 1M, 2M y 4M tokens de texto no repetitivo.
- Comprension de documentos largos mediante resumenes jerarquicos: los resumenes conservan el 58 % del valor del pasado lejano a 64k y el 55 % a 128k.
- Modelado de lenguaje y conocimiento gramatical evaluado en BLiMP (67 conjuntos, 0-shot) y WikiText-2.
- Lectura ventana a ventana en inferencia con los conmutadores length scale y carry.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso
- Recuperacion de datos en corpus masivos: el modelo puede localizar un dato concreto dentro de millones de tokens de libros, articulos y informes sin indexado externo, gracias a la lectura en ventana sobre el arbol de resumenes y a los conmutadores de inferencia.
- Analisis de documentos legales o administrativos extensos: resumenes jerarquicos de 512 tokens en adelante permiten consultar el contenido de las primeras paginas de un expediente de decenas de miles de tokens con un modelo que cabe en una GPU de consumo.
- Investigacion sobre mecanismos de memoria y contexto largo: sirve como banco de pruebas reproducible (una semilla, licencia Apache 2.0, codigo publico) para estudiar compresion de contexto en modelos pequenos.
- Evaluacion comparativa de arquitecturas eficientes: su rendimiento en bits por byte sobre documentos de 64k lo hace util como referencia frente a modelos de 135M-350M en tareas de modelado de lenguaje largo.
- Prototipado de asistentes conversacionales en ingles: aunque es un modelo base, puede usarse como punto de partida para ajuste fino en tareas de dialogo de contexto largo.
- Filtrado y clasificacion de documentos largos en pipelines de datos: la capacidad de leer el pasado lejano permite tareas de deteccion de duplicados o coherencia en corpus de gran extension.
- Demostraciones de inferencia con memoria extendida en hardware modesto: lectura de hasta 4M tokens en una tarjeta de 24 GB, util para experimentos academicos sin infraestructura de gran escala.

## Benchmarks y rendimiento
Datos declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Localizacion de hechos en texto largo (13 tareas, 8k tokens) | RULER | Precision (respuestas esperadas encontradas, %) | 56,3 |
| Gramatica (67 conjuntos, 0-shot) | BLiMP | Precision (%) | 80,47 |
| Modelado de lenguaje | WikiText-2 | Perplejidad por byte (menor es mejor) | 1,894 |

Datos adicionales de la model card (declarados por el autor):
- Numero plantado de 7 digitos en 512k, 1M, 2M y 4M tokens: 56, 55, 55 y 48 de 56 digitos con carry (sin carry: 56, 50, 50 y 29); numero completo en 8, 7, 7 y 4 de 8 textos. Qwen3.5-0.8B-Base obtiene 31, 15 y 6 de 56 desde sus ultimos 262k en 512k, 1M y 2M.
- Ultimas paginas de 55 documentos de 64k en held-out: 0,776 bits por byte, frente a Granite 4.0 350M (0,776), Gemma 3 270M (0,805), SmolLM2-135M (0,832) y concept-tree-140m-12.2bt (0,789).
- Lectura solo mediante resumenes: conserva el 58 % del valor del pasado lejano a 64k y el 55 % a 128k (frente al 35 % y 32 % de concept-tree-140m-12.2bt).
- Media de siete pruebas estandar: 48,9 % (concept-tree-140m-12.2bt: 46,2 %); puesto 18 de 101 en Tiny-ML Leaderboard y puesto 8 en gramatica. Frente al primer checkpoint publico de SmolLM2-135M (252B tokens): mejor en gramatica (80,47 % frente a 79,72 %) y 1,6 puntos por detras en las siete pruebas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 141,5M de parametros en fp32 serian unos 0,57 GB de pesos y en bf16 unos 0,28 GB, mas la memoria del arbol de resumenes y de la ventana activa.
- La model card indica que la lectura de hasta 4M tokens se realiza ventana a ventana en una unica tarjeta de 24 GB.
- GPU recomendadas: no se especifican modelos concretos; por tamano, cabe con holgura en GPUs de consumo (RTX 3090, RTX 4090, etc.) y en GPUs de datacenter (A100, H100).
- Opciones de despliegue: transformers con `custom_code` (carga en una linea segun la model card); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| concept-tree-140m-66.1bt | 141,5M | Entrenamiento 256k; lectura hasta 4M | 0,776 bits/byte en 64k; BLiMP 80,47 %; media 7 pruebas 48,9 % | Apache 2.0 | Hugging Face |
| concept-tree-140m-12.2bt | ~141M (misma arquitectura) | no disponible | 0,789 bits/byte en 64k; media 7 pruebas 46,2 % | no disponible | Hugging Face |
| SmolLM2-135M | 135M | no disponible | 0,832 bits/byte en 64k; BLiMP 79,72 % (primer checkpoint publico) | no disponible | Hugging Face |
| Gemma 3 270M | 270M | no disponible | 0,805 bits/byte en 64k | no disponible | Hugging Face |
| Granite 4.0 350M | 350M | no disponible | 0,776 bits/byte en 64k (≈15T tokens) | no disponible | Hugging Face |

## Limitaciones y advertencias
- Es un modelo base sin ajuste por instrucciones: no sigue ordenes ni mantiene formato conversacional de forma fiable sin ajuste posterior.
- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado.
- Publicacion de investigacion con una unica semilla de entrenamiento: la varianza entre ejecuciones no se ha caracterizado.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados en el model-index.
- Riesgo de alucinacion no evaluado de forma especifica; al ser un modelo de 140M, la fiabilidad factual en generacion abierta es limitada.
- La lectura mas alla de 256k depende de los conmutadores length scale y carry en tiempo de prueba; su comportamiento fuera del rango evaluado (hasta 4M) no esta documentado.
- Requiere `custom_code` en transformers, lo que limita la compatibilidad con servidores de inferencia estandar.
- Licencia Apache 2.0: permite uso comercial, pero no se detallan condiciones adicionales en la informacion disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Meridian21Lab/concept-tree-140m-66.1bt
- Pagina del proyecto: https://ai.ksopyla.com/projects/concept-reasoning/
- Codigo: https://github.com/ksopyla/MrCogito/tree/09f22039
- Detalles de evaluacion: EVALUATION.md (en el repositorio del modelo)
- Entrenamiento en W&B (continued pre-training): https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261205_162451_tree_xl_scan_rr_open_m120t_trunk
- Entrenamiento en W&B (cool-down a 16k): https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261211_181728_tree_xl_scan_rr_testread40_m120t_decay
- Entrenamiento en W&B (64k): https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261213_041643_tree_xl_scan_rr_testread40_m120t_long
- Entrenamiento en W&B (etapa 256k): https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261216_202046_tree_xl_scan_rr_testread40_m120t_long
- Version con 12,2B tokens: https://huggingface.co/Meridian21Lab/concept-tree-140m-12.2bt
- Modelo con las mismas capas y primera etapa: https://huggingface.co/Meridian21Lab/concept-memory-140m-11.5bt
