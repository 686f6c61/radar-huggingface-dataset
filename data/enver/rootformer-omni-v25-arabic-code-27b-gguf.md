# enver/rootformer-omni-v25-arabic-code-27b-GGUF

## Resumen

Rootformer-Omni v25.3 (Arabic + Code 27B) es un modelo de lenguaje bilingüe arabe-ingles con capacidades destacadas de generacion de codigo e ingenieria de software, desarrollado por el autor de Hugging Face `enver`. Esta ficha corresponde a la cuantizacion oficial `Q4_K_M` en formato GGUF del modelo base `enver/rootformer-omni-v25-arabic-code-27b`, pensada para ejecucion local en una unica GPU de 24 GB de VRAM o en Apple Silicon con 32 GB o mas de memoria unificada.

El modelo parte de una base Qwen3.8-27B (segun los tags y la model card) y anade capas de especializacion en traduccion arabe-ingles (incluido arabe clasico), generacion de codigo y resolucion de tareas de software engineering de forma agentica. Su propuesta de valor es combinar un rendimiento solido en SWE-bench Verified con competencia en traduccion de arabe moderno estandar y arabe clasico, algo poco habitual en modelos de este tamano.

La cuantizacion `Q4_K_M` ocupa 15,84 GiB y conserva precision `q6_K` en tensores criticos (`attn_v`, `ffn_down`) y `f32` en normas y compuertas del SSM Gated DeltaNet, lo que segun el autor minimiza la perdida de calidad respecto al modelo BF16. Incluye ademas un proyector de vision opcional (`mmproj-BF16.gguf`, 888 MiB) para inferencia multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con SSM Gated DeltaNet (base Qwen3.8-27B) |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (valor usado en los ejemplos de la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyector de vision en BF16 |
| Idiomas soportados | arabe (incluido arabe clasico), ingles, codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base BF16) |

## Arquitectura y entrenamiento

El modelo se presenta como un transformer hibrido que incorpora componentes de espacio de estados (SSM) del tipo Gated DeltaNet, segun la mencion explicita a "Gated DeltaNet SSM gates" en la descripcion de la cuantizacion. La model card referencia la base Qwen3.8-27B y describe tecnicas de fusion ortogonal ("orthogonal-merge") y un pipeline de entrenamiento por etapas (se menciona un "Stage 25.2" con LoRA de codigo en 4 bits como paso intermedio). No se detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

El autor indica que las metricas de referencia se midieron sobre el modelo padre sin cuantizar (BF16 o FP8 online). El ajuste incluye un agente propio, KhalilSWE (version 4.4.0/4.5.3), que orquesta razonamiento multi-turno y modo de razonamiento "qata". La cuantizacion Q4_K_M aplica precision q6_K a tensores criticos y f32 a normas y compuertas SSM, y fue verificada localmente con `llama-cli` en traduccion de arabe clasico y generacion de tool-calls en Python.

## Capacidades

- Generacion de texto y razonamiento general en arabe e ingles.
- Traduccion automatica arabe-ingles, con soporte especifico de arabe clasico y gramatica arabe clasica.
- Generacion de codigo y resolucion de problemas de software engineering en repositorios reales.
- Razonamiento agentico multi-paso mediante el agente KhalilSWE (hasta 20 turnos, modo de razonamiento adaptativo K=2).
- Tool calling / function calling (se valida generacion de tool-calls en Python).
- Capacidades multimodales de vision a traves del proyector `mmproj-BF16.gguf` (opcional).
- Modo de razonamiento configurable ("reasoning-mode qata").
- Soporte de conversacion multi-turno.

## Casos de uso

- Resolucion agentica de issues en repositorios Git: emparejado con KhalilSWE, el modelo recibe un repositorio y un issue, explora el codigo y genera parches; su 63% de resolucion en SWE-100 lo hace util para triaje y resolucion automatica de incidencias.
- Traduccion de documentacion tecnica arabe-ingles: el modelo alcanza BLEU 40,42 en FLORES-200 y 34,09 en NTREX-128, adecuado para localizar manuales y documentacion de producto.
- Procesamiento de textos de arabe clasico: con BLEU 28,54 en el corpus de 200 capitulos clasicos, sirve para digitalizar y traducir patrimonio textual y literatura historica.
- Asistente de programacion local en estaciones de trabajo con una sola GPU de 24 GB: la cuantizacion Q4_K_M cabe en RTX 3090/4090/5090 y permite autocompletado, refactorizacion y explicacion de codigo sin enviar datos a la nube.
- Generacion de tool-calls en pipelines de automatizacion: la capacidad de function calling en Python permite integrar el modelo como planificador en flujos de CI/CD o agentes de operaciones.
- Atencion al cliente bilingue arabe-ingles: la ventana de 16.384 tokens y el soporte multi-turno permiten gestionar conversaciones con contexto amplio en ambos idiomas.
- Analisis de imagenes con el proyector de vision: en LM Studio u Ollama se pueden procesar capturas, diagramas o documentacion escaneada junto con texto.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el modelo padre sin cuantizar (BF16/FP8). Los valores del GGUF Q4_K_M no se reportan de forma separada.

| Benchmark | Rootformer-Omni v25.3 | Referencia |
|---|---|---|
| SWE-100 resueltos (KhalilSWE v4.4.0) | 63/100 (63,0%) | Base Qwen3.8-27B + ReAct: 10/100 (10,0%) |
| SWE-100 Unseen-76 | 48/76 (63,2%) | Base Qwen3.8-27B + ReAct: 6/76 |
| SWE-100 parches no vacios | 95/100 | — |
| FLORES-200 MSA→En (BLEU / chrF++) | 40,42 / 64,52 | Stage 25.2: +1,86 / +1,67 |
| NTREX-128 MSA→En (BLEU / chrF++) | 34,09 / 60,34 | — |
| Arabe clasico 200 capitulos (BLEU / chrF++) | 28,54 / 53,97 | Stage 25.2: +4,97 / +3,07 |

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 16 GB para el archivo Q4_K_M (15,84 GiB) mas overhead de contexto; con 16.384 tokens de contexto conviene disponer de 20-24 GB.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090 (24 GB de VRAM); el autor indica compatibilidad directa con estas.
- Apple Silicon: requiere 32 GB o mas de memoria unificada.
- Opciones de despliegue: Ollama, llama.cpp (`llama-server`), LM Studio; el modelo padre BF16 (52,6 GB) esta pensado para vLLM, SGLang y Transformers.
- Vision: el proyector `mmproj-BF16.gguf` (888 MiB) se usa con `llama-mtmd-cli`, LM Studio u Ollama.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-100 | Licencia | Formato |
|---|---|---|---|---|---|
| Rootformer-Omni v25.3 Q4_K_M | 27,3B | 16.384 | 63,0% | Apache 2.0 | GGUF |
| Base Qwen3.8-27B + ReAct | 27B | no disponible | 10,0% | no disponible | no disponible |
| Qwen4-35B-A3B (IQ3_XXS) | 35B (MoE, A3B) | no disponible | comparado por el autor en la model card, resultados no incluidos en la informacion disponible | no disponible | GGUF |

La model card menciona una comparacion directa con `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` en GPUs de 24 GB, pero los resultados de esa comparacion no se incluyen en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas de referencia se midieron sobre el modelo padre sin cuantizar; el rendimiento real del Q4_K_M puede ser inferior, aunque el autor afirma que la perdida es minima.
- Riesgo de alucinacion en generacion de codigo y traduccion, especialmente en dominios especializados o textos de arabe clasico poco representados.
- Cobertura limitada a arabe, ingles y codigo; no se declaran otros idiomas.
- El contexto documentado es de 16.384 tokens; no se especifica si el modelo soporta ventanas mayores.
- El rendimiento agentico depende en gran medida del agente KhalilSWE y de su configuracion (numero de turnos, modo de razonamiento); los resultados no son directamente trasladables a otros orquestadores.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las obligaciones de atribucion y las condiciones del modelo base.
- El proyector de vision es opcional y su calidad no se documenta con benchmarks.
- Modelo con pocas descargas (497) y sin likes en el momento de la ficha; ecosistema y validacion externa limitados.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/enver/rootformer-omni-v25-arabic-code-27b-GGUF
- Modelo base BF16: https://huggingface.co/enver/rootformer-omni-v25-arabic-code-27b
- Repositorio GitHub: https://github.com/ihyatafsir/rootformer-code-v25
- Demo interactiva: https://huggingface.co/spaces/enver/rootformer-code-v25-showcase
