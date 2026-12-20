# Meridian21Lab/concept-memory-140m-11.5bt

## Resumen

concept-memory-140m-11.5bt es un modelo de lenguaje base en ingles de 141,5 millones de parametros desarrollado por Meridian21Lab dentro del proyecto MrCogito. Se ha entrenado desde cero sobre 11,5B de tokens de datos publicos con un coste estimado de unos 320 dolares, y su interes principal no esta en el rendimiento bruto sino en la arquitectura: una "memoria de conceptos" que agrupa el texto ya leido en clusters de unos 8 tokens relacionados y mantiene un resumen de cada uno.

Cada capa local del modelo ve solo los ultimos 128 tokens, pero mediante esa memoria de conceptos puede aprovechar hasta 64k tokens de un documento (aproximadamente 50.000 palabras, una novela corta). Es un lanzamiento de investigacion: modelo base, sin ajuste de instrucciones, con una sola semilla de entrenamiento y arquitectura `perceiver_ar` con codigo personalizado.

Su relevancia actual radica en que demuestra que un modelo de 140M puede igualar o superar en prediccion de documentos largos a modelos del doble de tamano (Gemma 3 270M, LFM2.5-350M-Base) con una fraccion del presupuesto de entrenamiento, y que la memoria de conceptos no penaliza frente a atencion completa dentro de la ventana de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | perceiver_ar con memoria de conceptos (capas locales de 128 tokens + recuperacion de clusters) |
| Parametros totales | 141.506.176 (141,5M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64k tokens en entrenamiento; uso efectivo hasta 61k tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura `perceiver_ar` en la que cada capa local atiende unicamente a los ultimos 128 tokens. La innovacion es la memoria de conceptos: durante la lectura, el modelo agrupa el texto previo en clusters de tokens relacionados (conceptos de unos 8 tokens) y almacena un resumen de cada uno. Para predecir la siguiente palabra, relee literalmente los pocos clusters mas relevantes y consulta los resumenes del resto. Este diseno permite un contexto efectivo de hasta 64k tokens con un coste computacional muy inferior al de la atencion completa.

El entrenamiento se realizo desde cero sobre 11,5B tokens de datos publicos: Nemotron-CC-v2, Nemotron-CC-Math-v1, Nemotron-Pretraining-Specialized-v1, dclm-edu, stackv2_edu_filtered, Project Gutenberg, arXiv, DOAB, USGPO, UK Hansard, dolma3_longmino_pool y smol-smoltalk. El proyecto mantiene un control experimental estricto: Meridian21 entrena varios modelos con los mismos datos, en el mismo orden, con el mismo presupuesto y las mismas capas, cambiando solo la capa de lectura (memoria de conceptos, topic-index con Latent Sparse Attention, catalogue y atencion completa). No se menciona RLHF ni DPO: es un modelo base sin ajuste de instrucciones.

## Capacidades

- Generacion de texto en ingles como modelo base (sin ajuste de instrucciones ni modo chat).
- Modelado de lenguaje de documentos largos: aprovecha hasta 61k tokens de contexto, con mejora continua de la prediccion a medida que crece el contexto (0,051 bits por byte de ganancia de 1k a 61k).
- Recuperacion de informacion enterrada en textos largos (needle in a haystack de RULER): 1,00 hasta 16k tokens y 0,98 a 32k.
- Razonamiento gramatical y conocimiento cientifico basico evaluado en tareas zero-shot (BLiMP, ARC-Easy).
- Capacidad multilingue: no disponible (solo ingles).
- Tool calling / function calling: no disponible (modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad entrenada.
- Capacidades especiales: memoria de conceptos con recuperacion de clusters relevantes y resumenes del resto del contexto.

## Casos de uso

- Investigacion en arquitecturas de contexto largo: el modelo sirve como referencia reproducible para estudiar memorias compresivas frente a atencion completa, ya que comparte datos, orden y presupuesto con los otros modelos de la familia Meridian21.
- Modelado y puntuacion de documentos extensos: con 0,795 bits por byte en 55 documentos de 64k tokens (libros, papers, informes), es adecuado para evaluar o puntuar la coherencia de textos largos en pipelines de investigacion.
- Recuperacion de hechos en textos largos: su rendimiento en RULER (0,98 a 32k tokens) permite prototipar tareas de localizacion de informacion en documentos extensos, aunque sin interfaz de chat.
- Experimentos de destilacion o ajuste posterior: al ser un modelo base de 141,5M con licencia Apache 2.0, es un punto de partida barato para fine-tuning en tareas especificas de dominio en ingles.
- Educacion e investigacion academica: su coste de entrenamiento (unos 320 dolares) y su documentacion detallada (W&B, EVALUATION.md) lo hacen util para ensenar tecnicas de memoria en transformers.
- Evaluacion comparativa de mecanismos de lectura: permite comparar directamente memoria de conceptos, topic-index, catalogue y atencion completa sobre las mismas pruebas, util para decidir que mecanismo adoptar en un modelo mayor.
- Prototipado de bajo coste en CPU/GPU consumer: con 141,5M de parametros y pesos safetensors de 0,6 GB, se puede ejecutar en hardware modesto para pruebas de generacion de texto en ingles.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Gramatica (67 conjuntos, 0-shot) | BLiMP | accuracy (%) | 80,56 |
| Cuestionario de ciencia (0-shot) | ARC-Easy (test) | accuracy (%) | 48,95 |
| Modelado de lenguaje | WikiText-2 | byte perplexity (menor es mejor) | 1,95 |

Datos adicionales de la model card:

| Metrica | Valor | Comparacion |
|---|---|---|
| Bits por byte en 55 documentos de 64k tokens | 0,795 | SmolLM2-135M: 0,832; Pythia-160M: 0,942; Gemma 3 270M: 0,805; LFM2.5-350M-Base: 0,879; Granite 4.0 350M: 0,776 |
| Ganancia de contexto de 1k a 61k | 0,051 bits por byte | Equiparable a la ganancia de Gemma 3 270M hasta su limite de 32k |
| RULER needle in real essays | 1,00 hasta 16k; 0,98 a 32k | — |
| RULER a 8k con claves similares | 0,62 | Otros siete modelos pequenos: 0,20-0,59 |
| Media en siete tareas estandar | 46,2 % | topic-index-140m-11.5bt: 46,5 %; catalogue-150m-11.5bt: 46,5 %; full-attention-140m-11.5bt: 46,2 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 141,5M de parametros en fp32 serian unos 0,57 GB de pesos, y en fp16/bf16 unos 0,28 GB, mas KV cache y estructuras de memoria de conceptos (no cuantificadas en la informacion disponible).
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU es suficiente para los pesos.
- Cabe en GPU consumer: si, por el tamano del modelo (141,5M de parametros, repo de 0,6 GB).
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere `custom_code` por la arquitectura `perceiver_ar`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Bits por byte (64k docs) | BLiMP | Licencia |
|---|---|---|---|---|---|
| concept-memory-140m-11.5bt | 141,5M | 64k (uso hasta 61k) | 0,795 | 80,56 % | Apache 2.0 |
| SmolLM2-135M | 135M | 8k | 0,832 | 79,72 % (tras 252B tokens) / 80,15 % (final) | no disponible en la informacion |
| Pythia-160M | 160M | 2k | 0,942 | no alcanza 80,56 % hasta 300B tokens | no disponible en la informacion |
| Gemma 3 270M | 270M | 32k | 0,805 | no disponible | no disponible en la informacion |
| LFM2.5-350M-Base | 350M | no disponible | 0,879 (mejor contexto) | 80,17 % | no disponible en la informacion |
| Granite 4.0 350M | 350M | no disponible | 0,776 | no disponible | no disponible en la informacion |

Dentro de la propia familia Meridian21, topic-index-140m-11.5bt obtiene 0,54 en RULER a 8k frente a 0,44 de este modelo, mientras que concept-memory es el mejor de los cuatro en prediccion de documentos largos (0,795 frente a 0,797-0,812).

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no responde a prompts conversacionales ni sigue instrucciones de forma fiable.
- Solo soporta ingles; no hay capacidades multilingues.
- Una sola semilla de entrenamiento: los resultados pueden variar entre ejecuciones y no hay estimacion de varianza.
- Riesgo de alucinacion: como todo modelo de lenguaje pequeno, puede generar texto plausible pero incorrecto; su uso en produccion requiere validacion.
- La arquitectura requiere `trust_remote_code=True` en transformers, lo que implica ejecutar codigo personalizado del autor; conviene auditar el codigo antes de desplegarlo.
- No se han publicado datos de cuantizacion ni de despliegue en motores de inferencia estandar (vLLM, llama.cpp, Ollama, TGI).
- Los benchmarks declarados no estan verificados (`verified: false` en el model-index).
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo de investigacion sin garantias, no se recomienda para produccion sin evaluacion propia.
- El contexto efectivo depende de la memoria de conceptos; el comportamiento fuera del entrenamiento (mas alla de 64k) no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Meridian21Lab/concept-memory-140m-11.5bt
- Pagina del proyecto: https://ai.ksopyla.com/projects/concept-reasoning/
- Codigo: https://github.com/ksopyla/MrCogito/tree/1fddc505
- Detalles de evaluacion: EVALUATION.md (referenciado en la model card, sin URL directa en la informacion disponible)
- Entrenamiento en W&B: https://wandb.ai/ksopyla/MrCogito/reports/150M-concept-memory-vs-earlier-100M-runs--VmlldzoxODMxMjMwMw
- Modelos hermanos: https://huggingface.co/Meridian21Lab/topic-index-140m-11.5bt , https://huggingface.co/Meridian21Lab/catalogue-150m-11.5bt , https://huggingface.co/Meridian21Lab/full-attention-140m-11.5bt , https://huggingface.co/Meridian21Lab/concept-tree-140m-12.2bt , https://huggingface.co/Meridian21Lab/concept-tree-140m-66.1bt
