# IteraCompute/IteraCoder-4B-v4-FP8

## Resumen
IteraCoder-4B-v4-FP8 es la version cuantizada en FP8 con bloques de 128x128 del modelo IteraCoder-4B-v4 de IteraCompute, un modelo multimodal (image-text-to-text) de tipo coder orientado a generacion de codigo, razonamiento y uso de herramientas. La arquitectura deriva de Qwen/Qwen3.5-4B (familia qwen3_5 en transformers) y el checkpoint contiene 4.659.865.088 parametros en pesos completos, con un repositorio de 5,8 GB. El autor declara una reduccion del 38,2% en huella frente a BF16 (5,36 GiB), una SQNR de 31,55 dB y un Pass@1 del 63,89% en su evaluacion de 36 tareas.

La relevancia de esta publicacion radica en que permite desplegar un modelo coder multimodal de ~4,6 mil millones de parametros en GPUs de gama media mediante formatos de cuantizacion aceptados por vLLM y SGLang, con licencia apache-2.0 y soporte de tool calling. El modelo se distribuye en safetensors y su model card documenta un pipeline de entrenamiento en tres fases (rsLoRA+ SFT, ORPO y Online GRPO-RLVR), lo que lo convierte en un candidato practico para agentes de codigo y automatizacion local.

La informacion publicada esta centrada en los datos de cuantizacion y en el ecosistema del autor; no se detallan idiomas, datos de entrenamiento concretos ni benchmarks comparativos externos. Todo dato no presente en la informacion disponible se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia qwen3_5; no se detalla si es MoE o densa (parametros activos no disponibles) |
| Parametros totales | 4.659.865.088 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 blockwise 128x128 (version publicada); repositorio de 5,8 GB y 5,36 GiB declarados |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo parte de IteraCompute/IteraCoder-4B-v4, a su vez derivado de Qwen/Qwen3.5-4B. La arquitectura base es de tipo transformer multimodal qwen3_5 con pipeline image-text-to-text, es decir, acepta texto e imagenes como entrada y genera texto. Los pesos publicados en esta version se han cuantizado a FP8 con bloques de 128x128, lo que reduce el peso a 5,36 GiB (-38,2% frente a BF16) con una SQNR medida de 31,55 dB. La model card recomienda el despliegue con `vllm serve IteraCompute/IteraCoder-4B-v4-FP8 --dtype bfloat16 --gpu-memory-utilization 0.90`, y el repositorio etiqueta compatibilidad con vLLM y SGLang.

El autor documenta que la familia IteraCoder ha sido entrenada mediante un pipeline de tres etapas: rsLoRA+ SFT, seguido de ORPO (optimizacion por preferencias) y una fase final de Online GRPO-RLVR (refuerzo con verificacion ejecutable). No se publican en esta ficha el numero total de tokens de entrenamiento, la composicion del dataset ni si el modelo emplea tecnicas de decodificacion especulativa o atencion lineal. La cuantizacion se realizo con el cuantizador propio de IteraCompute, que tambien soporta NVFP4 y OCP MXFP4 en otros releases.

## Capacidades
- Generacion de codigo en multiples lenguajes (orientado a modelos coder; no se especifica la lista).
- Razonamiento de varios pasos con modo de pensamiento extenso (el autor reporta metricas de reduccion de longitud de las etiquetas think en modelos hermanos de la familia).
- Resolucion de problemas matematicos y tareas algoritmicas (el autor reporta datos de Math en releases hermanos).
- Capacidad multimodal image-text-to-text: entrada de imagenes junto con texto.
- Soporte de tool calling / function calling (etiqueta tool-use en el Hub).
- Soporte de agentes y flujos multi-paso, orientado a integracion con MCP y Skills del ecosistema IteraCompute.
- Conversacion multilingue: no se detallan idiomas soportados.
- Compatible con endpoints y con los motores vLLM y SGLang.

## Casos de uso
- Autocompletado y generacion de codigo en IDE local: el modelo, de ~4,6 mil millones de parametros y cuantizado a FP8 en 5,36 GiB, puede ejecutarse en GPUs de 8-12 GB y ofrecer sugerencias con baja latencia en estaciones de trabajo de desarrollo, sin depender de APIs externas.
- Agentes de codigo con tool calling: la etiqueta tool-use y el pipeline SFT+ORPO+RLVR permiten integrar el modelo en bucles agenticos que invocan bash, editores y herramientas MCP para resolver tareas de reparacion de bugs en repositorios.
- Revision de codigo asistida con capturas o diagramas: al ser image-text-to-text, admite junto a la peticion una imagen (captura de un error de compilacion, diagrama de arquitectura, tabla de especificaciones) y generar parches o explicaciones coherentes con el contenido visual.
- Asistente de documentacion tecnica: generar READMEs, docstrings y guias a partir de fragmentos de codigo y diagramas, con soporte de conversacion multi-turno para refinar el resultado.
- Integracion en pipelines CI/CD: mediante vLLM o SGLang puede exponerse como servicio OpenAI-compatible que genere tests unitarios o parches ante fallos de build, aprovechando la licencia apache-2.0 para uso comercial sin restricciones.
- Procesamiento de documentacion mixta en backoffice: extraer informacion de capturas de pantalla o PDFs renderizados a imagen combinados con texto, generando estructuras JSON mediante tool calling.
- Prototipado rapido en entornos academicos: el modelo puede ejecutarse en una GPU de consumo con cuantizacion FP8 o GGUF (via releases hermanos de la familia), lo que permite experimentar con tecnicas de RLVR y agentes sin acceso a clusters.

## Benchmarks y rendimiento
La informacion proporcionada incluye un unico resultado agregado declarado por el autor:

| Metrica | Valor | Notas |
|---|---|---|
| Pass@1 (evaluacion 36 tareas) | 63,89% | Dato del autor en la model card |
| SQNR tras cuantizacion FP8 | 31,55 dB | Reduccion de peso -38,2% frente a BF16 |
| Tamano del checkpoint | 5,36 GiB | Declarado por el autor; repo Hub: 5,8 GB |

No se han publicado resultados detallados por benchmark (MMLU, HumanEval, GSM8K, SWE-bench, etc.) en la informacion disponible para este modelo. El autor menciona cifras de releases hermanos (por ejemplo, IteraCoder-9B-v2 con 91,7% Pass@1, o IteraCoder-27B-v3 con 86,1% Pass@1) pero no corresponden a este checkpoint.

## Requisitos de hardware
- VRAM estimada: aproximadamente 5,4 GiB para los pesos FP8; con overhead de KV cache y activaciones se recomienda reservar 8-10 GB para inferencia en vLLM. El autor sugiere `--gpu-memory-utilization 0.90` sobre la GPU objetivo.
- GPU recomendadas: NVIDIA L4 (24 GB), RTX 4090 (24 GB), H100, A100; el modelo cabe en GPUs consumer de 8 GB con restricciones de longitud de contexto, y con comodidad en GPUs de 12-24 GB.
- Admite consumer GPU: si (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB, RTX 4090 24 GB). La cuantizacion FP8 nativa requiere GPUs Ada Lovelace o superior para aprovecharla; en GPUs Ampere o anteriores puede ejecutarse con kernels emulados de menor rendimiento.
- Opciones de despliegue: vLLM (recomendado y documentado por el autor), SGLang (etiquetado en el Hub), transformers; para formatos adicionales existen releases GGUF en la familia IteraCoder-4B (por ejemplo, IteraCoder-4B-v2-GGUF con 2,62 GiB Q4_K_M) utilizables con llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponibles. El autor reporta factores de aceleracion (1,54x-2,58x) para releases hermanos, pero no para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-4B-v4-FP8 (este) | 4,66 B | no disponible | 63,89% Pass@1 (autor, 36 tareas); 31,55 dB SQNR | apache-2.0 | Hugging Face |
| IteraCoder-4B-v2 | no disponible | no disponible | 69,4% Pass@1 (autor); 2,62 GiB GGUF | apache-2.0 | Hugging Face |
| IteraCoder-2B-v2 | no disponible | no disponible | 47,2% Pass@1 (autor); 1,23 GiB GGUF | apache-2.0 | Hugging Face |
| IteraCoder-9B-v2 | no disponible | no disponible | 91,7% Pass@1 (autor); 5,43 GiB GGUF | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Nota: los modelos IteraCoder hermanos estan siendo presentados con cifras declaradas por el autor y no se dispone de evaluacion independiente. Los datos de contexto y parametros de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos especificos; al derivar de Qwen/Qwen3.5-4B, el modelo puede heredar sesgos presentes en los datos del modelo base.
- Alucinacion: como modelo coder de 4,6 B, puede generar APIs inexistentes, imports incorrectos o fragmentos que compilan pero no resuelven el problema; conviene validar todo codigo generado con tests.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible, por lo que no se puede garantizar el comportamiento en ventanas largas.
- Idiomas: no se listan idiomas soportados; el autor no confirma cobertura multilingue mas alla del ingles implicito en el contexto de codigo.
- Licencia: apache-2.0 permite uso comercial y modificacion; conviene conservar el aviso de licencia y las atribuciones asociadas a la cuantizacion.
- Cuantizacion: aunque la SQNR reportada (31,55 dB) es razonable para FP8, la cuantizacion blockwise 128x128 puede degradar ligeramente el rendimiento en tareas de razonamiento matematico o tool calling comparado con BF16; el autor no publica evaluacion por tarea de la version FP8 frente a BF16.
- Soporte de FP8 nativo: requiere GPUs con aceleracion FP8 (Ada/Hopper); en GPUs antiguas puede degradar el throughput o no funcionar.
- Produccion: el modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia publica independiente de su calidad ni casos de uso reportados por terceros.
- La model card incluye contenido promocional del ecosistema del autor (IteraBot, API platform, etc.) que no constituye documentacion tecnica del modelo en si.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/IteraCompute/IteraCoder-4B-v4-FP8
- Modelo base (IteraCoder-4B-v4): https://huggingface.co/IteraCompute/IteraCoder-4B-v4
- Modelo base original (Qwen3.5-4B): https://huggingface.co/Qwen/Qwen3.5-4B
- Organizacion IteraCompute: https://huggingface.co/IteraCompute
- Coleccion familia IteraCoder Adaptive: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Coleccion cuantizaciones NVFP4/MXFP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Plataforma y API: https://iteracompute.com/ · https://iteracompute.com/models/ · https://iteracompute.com/docs.html
- Repositorio quantizer: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Repositorio pipeline de entrenamiento: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Repositorio Agent Skills: https://github.com/IteraCompute/agent-skills-mcp
- IteraBot: https://iteracompute.com/harness/ · https://github.com/IteraCompute/IteraBot-Releases
- *No se dispone de papers academicos, blogs o demos especificas del modelo en la informacion proporcionada.*
