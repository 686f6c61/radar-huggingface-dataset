# mradermacher/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x-GGUF

## Resumen

Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x es un ajuste fino (finetune) del modelo MoE Qwen4 de 35B de parametros totales y 3B activos, publicado por DavidAU y cuantizado a GGUF por mradermacher. El modelo combina la base Qwen4 MoE con las modificaciones de la familia Turbo-Brilliance V 2.0, que introduce modos de razonamiento, constructos de agente y una eliminacion parcial de filtros de seguridad (uncensored/abliterated). Esta ficha cubre la version cuantizada en GGUF, distribuida en 12 cuantizaciones desde Q2_K hasta Q8_0, ademas de dos ficheros mmproj para uso multimodal.

El modelo resulta relevante por su licencia Apache 2.0, su soporte multilingue en 16 idiomas y su amplia gama de modos de razonamiento (low, high y Xhigh) e instruct, orientados a casos de uso creativos, de codigo y de agentes. La cuantizacion QQ/GGUF permite ejecutarlo en hardware de consumo, algo poco habitual en un modelo MoE de 35B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen4 (qwen4_moe) |
| Parametros totales | 35B (metadatos del Hub: 56.376.690.560 parametros en el checkpoint base) |
| Parametros activos | 3B (segun la nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en safetensors/bfloat16 |
| Tamano del repositorio | 413,0 GB (todos los cuantos) |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Mixture of Experts de la familia Qwen4, con 35B parametros totales y 3B activos por token. El checkpoint base de DavidAU se distribuye en bfloat16 y ha sido cuantizado por mradermacher con la herramienta de cuantizacion de llama.cpp en su version 2 (output_tensor_quantised: 1, convert_type: hf). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El ajuste Turbo-Brilliance V 2.0 anade 54 modos instruct, 54 modos de razonamiento low, 54 high y 54 Xhigh, asi como una familia de constructos (15 AI Constructs, 5 Super AI Constructs, 21 AGI Constructs y otros especificos para brainstorming, negocio, docencia, agentes y programacion). Las etiquetas del modelo indican que se ha aplicado abliteration para reducir el rechazo de contenido (uncensored). El proceso de cuantizacion ha generado 12 variantes de GGUF y dos ficheros mmproj (Q8_0 y f16) para componentes multimodales.

## Capacidades

- Generacion de texto en 16 idiomas (arabe, chino, ingles, frances, aleman, hindi, indonesio, italiano, japones, coreano, polaco, portugues, ruso, espanol, tailandes y vietnamita).
- Razonamiento en multiples niveles (instruct, low, high y Xhigh) mediante modos predefinidos.
- Programacion y soporte de tool calling / function calling segun las etiquetas del modelo (tools, agents, harness).
- Capacidades de agente y razonamiento multi-paso, con constructos especificos para agentes.
- Escritura creativa, ficcion y roleplaying en todos los generos.
- Capacidades multimodales con los ficheros mmproj (Q8_0 y f16).
- Modo "thinking" (etiquetas think) para trazas de razonamiento.
- Constructos especializados: Brainstorm AI Construct, Brainstorm Business AI Construct, Universal Teacher AI Construct, Agent AI Construct y Coder AI Construct.

## Casos de uso

- Atencion al cliente automatizada en varios idiomas: el modelo cubre 16 idiomas y puede gestionar conversaciones multi-turno; su naturaleza MoE de 3B activos reduce el coste por token en produccion.
- Generacion de codigo en pipelines de CI/CD: las etiquetas tools, agents y harness habilitan el uso del modelo como planificador en agentes de codigo con function calling.
- Escritura creativa y ficcion en produccion: los modos instruct y los constructos de brainstorming permiten generar relatos, guiones y material editorial con control de estilo.
- Roleplaying y experiencias conversacionales: la version uncensored reduce rechazos en escenarios creativos complejos, lo que resulta util en videojuegos y simulaciones.
- Asistente de agentes multi-paso: los constructos de agente y los modos Xhigh permiten descomponer tareas largas en subtareas dentro de un harness de agentes.
- Docencia y generacion de material educativo: el Universal Teacher AI Construct esta disenado para explicar conceptos y generar ejercicios en varios idiomas.
- Analisis multimodal ligero: combinando el GGUF principal con los ficheros mmproj se puede procesar imagen y texto en un entorno de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~26 GB.
  - Q3_K_M: ~30 GB.
  - IQ4_XS: ~32 GB.
  - Q4_K_S: ~35 GB (recomendado por el autor del cuantizado).
  - Q4_K_M: ~37 GB.
  - Q5_K_M: ~42 GB.
  - Q6_K: ~52 GB.
  - Q8_0: ~60 GB.
- GPU recomendadas: A100 80GB o H100 para Q5-Q8 sin offloading; A100 40GB o L40S para Q4-Q5; dos RTX 4090 (24 GB cada una) para Q4_K_M con tensor parallel o con offloading a CPU.
- Consumer GPU: si cabe en RTX 4090 (24 GB) utilizando Q2_K o Q3_K_S siempre que el contexto sea corto; en el resto de cuantizaciones se necesita offloading a RAM o una segunda GPU.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, vLLM con soporte GGUF parcial, TGI (no disponible para GGUF), y servidores compatibles con la API de OpenAI (endpoints_compatible segun la model card).
- Latencia y throughput: no disponibles. Al ser MoE con 3B activos, la latencia por token deberia aproximarse a la de un modelo denso de 3-7B, aunque la memoria de pesos sea la de un 35B.

## Comparativa con modelos similares

No se han proporcionado resultados comparativos en la informacion disponible. Como referencias de la misma categoria (MoE de 30-50B con cuantizaciones GGUF), los modelos comparables serian Qwen4-35B-A3B base, Qwen3-MoE y Mixtral 8x7B; sin embargo, no hay datos de rendimiento para realizar una comparativa cuantitativa fiable.

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Dystopia-Turbo-Brilliance-2.0-200x (este) | 35B | 3B | no disponible | Apache 2.0 | GGUF y safetensors |
| Qwen4-35B-A3B base | 35B | 3B | no disponible | Apache 2.0 | no disponible |
| Qwen3-MoE | no disponible | no disponible | no disponible | no disponible | no disponible |
| Mixtral 8x7B | 46,7B | 12,9B | 32k | Apache 2.0 | GGUF y safetensors |

## Limitaciones y advertencias

- Es un modelo uncensored/abliterated: puede generar contenido sensible o inapropiado sin rechazo, lo que exige moderacion externa en entornos de produccion.
- Riesgo de alucinacion no cuantificado: no hay datos de evaluacion de fidelidad.
- La longitud de contexto no se ha publicado; las cargas con contextos largos pueden degradar la calidad o requerir mas VRAM de la estimada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento originales no se documentan mas alla de la model card.
- Es un finetune comunitario sin evaluacion publica: la calidad del ajuste Turbo-Brilliance no ha sido verificada con benchmarks.
- El proceso de cuantizacion (especialmente Q2_K y Q3_K_M) introduce perdida de calidad apreciable; el autor recomienda Q4_K_S o superior para uso serio.
- El uso multimodal requiere cargar adicionalmente el fichero mmproj, que solo esta disponible en Q8_0 y f16.
- El repo ocupa 413 GB; conviene descargar solo la cuantizacion necesaria.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x-i1-GGUF
- Listado de cuantizaciones: https://hf.tst.eu/model#Qwen4-35B-A3B-Dystopia-UNCENSORED-Turbo-Brilliance-2.0-200x-GGUF
- FAQ de solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
