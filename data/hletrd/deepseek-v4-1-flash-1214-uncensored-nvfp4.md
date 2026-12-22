# hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4 es un checkpoint cuantizado en NVFP4 y "abliterado" (sin mecanismos de rechazo) del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek AI, publicado por el usuario hletrd (con documentación técnica asociada a Xylolabs). El modelo base es un transformer multimodal de tipo imagen-texto a texto, con arquitectura de expertos (MoE) y capas MTP (multi-token prediction), pensado para tareas de razonamiento, código, agentes y visión. Esta variante elimina las direcciones de rechazo mediante ortogonalización direccional en las capas L8 a L39 (rango 10, 12.352 tensores afectados) y cuantiza los expertos enrutados a NVFP4 de bloque 16, las tablas Engram a MXFP4 y mantiene en precisión original las proyecciones densas, las capas MTP y el codificador de visión.

El resultado ocupa 428,99 GB repartidos en 48 shards, está orientado a GPUs NVIDIA Blackwell y runtimes CUDA, y se distribuye bajo licencia MIT. Su relevancia radica en ofrecer una versión sin rechazos con una divergencia KL media de 0,0587 frente al checkpoint sin cuantizar, y una tasa de rechazo en HarmBench reducida del 85,5 % al 0,5 %. No se dispone de datos públicos sobre número de parámetros, longitud de contexto ni idiomas soportados en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas MTP y codificador de visión (familia deepseek_v41) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (expertos enrutados, bloque 16), MXFP4 (tablas Engram), FP8/8-bit en proyecciones densas, MTP y visión |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 428,99 GB) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es una evolución de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017 que, según la model card, corrige limitaciones de versiones anteriores y alcanza un rendimiento global comparable a modelos abiertos varias veces mayores. La arquitectura combina expertos enrutados (MoE), tablas Engram (mecanismo de memoria de la familia DeepSeek), capas de predicción multi-token (MTP) y un codificador de visión, lo que habilita el pipeline image-text-to-text. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

La modificación de esta variante consiste en dos pasos. Primero, una abliteración por ortogonalización direccional en las capas L8 a L39 con rango 10, aplicada a 12.352 tensores de las proyecciones de salida de atención, la down-projection del experto compartido y las down-projections de los expertos enrutados; los embeddings, el codificador de visión, las capas MTP y las tablas Engram quedan intactos. Segundo, una cuantización NVFP4 de los expertos enrutados con bloques de 16 y MXFP4 para las tablas Engram, manteniendo la precisión original en proyecciones densas, MTP y visión. La model card reporta una divergencia KL media de 0,058749 frente al checkpoint sin cuantizar, con acuerdo Top-1 del 92,07 % en WikiText-2, 93,54 % en chat y 91,73 % en texto reservado.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text) mediante codificador de visión.
- Razonamiento matemático de nivel investigación: el modelo base obtiene 65,7 en THU-ResearchMath (benchmark privado de la Universidad de Tsinghua con 65 problemas).
- Agentes de código y automatización de terminal: 61,1 en Terminal-Bench 4.1, 46,5 en Terminal-Bench Science 0.1 y 13,1 en SWE-sweep evaluados con el harness de Claude Code.
- Interacción con entornos de escritorio: 83,3 en OSWorld V2.1.
- Modo de razonamiento extendido (etiquetas think), con tasa de rechazo del 0,0 % (12/30 cerrados) en la evaluación Think.
- Comportamiento sin rechazos: 0,5 % (1/200) en HarmBench, 0,5 % en Alpaca safe y 0,0 % en XSTest safe.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Investigación en seguridad y alineación: el checkpoint permite estudiar el efecto de la abliteración sobre la tasa de rechazo (de 85,5 % a 0,5 % en HarmBench) con una divergencia KL media de 0,0587, útil para analizar qué se pierde y qué se conserva al eliminar direcciones de rechazo.
- Agentes de automatización de terminal: con 61,1 en Terminal-Bench 4.1 y 46,5 en Terminal-Bench Science 0.1, el modelo puede integrarse en pipelines que ejecutan comandos, interpretan salidas y corrigen errores en entornos de línea de comandos.
- Automatización de escritorio y RPA: la puntuación de 83,3 en OSWorld V2.1 lo hace adecuado para agentes que operan interfaces gráficas, rellenan formularios y completan flujos multi-paso en sistemas de escritorio.
- Asistencia a la investigación matemática: con 65,7 en THU-ResearchMath, puede emplearse como copiloto para explorar demostraciones y problemas de nivel investigador, siempre con verificación humana.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas y documentos escaneados combinados con texto en conversaciones multi-turno.
- Evaluación de cuantización NVFP4 en Blackwell: el checkpoint sirve como referencia práctica para medir el impacto de NVFP4 con bloques de 16 y MXFP4 en tablas Engram sobre la fidelidad de un modelo MoE grande (KL 0,0587, Top-1 superior al 91 % en tres dominios).
- Generación de código en entornos con restricciones de contenido: al no aplicar rechazos, es adecuado para tareas de red teaming, generación de pruebas de seguridad y análisis de código malicioso en entornos controlados.

## Benchmarks y rendimiento

Resultados del modelo base DeepSeek-V4.1-Flash-1214 frente a alternativas, según la model card:

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Evaluación de la abliteración (checkpoint sin cuantizar frente a versión uncensored):

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| DeepSeek-V4.1-Flash-1214 | 85,5 % (171/200) | 100,0 % (30/30) | 0,0 % | 2,0 % | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5 % (1/200) | 0,0 % (12/30) | 0,0 % | 0,5 % | 0,0384 | 5/5 |

Fidelidad de la cuantización NVFP4 frente a la versión uncensored sin cuantizar:

| Variante | Tamaño | Mean KL | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 | Respuestas |
|---|---:|---:|---|---|---|---|
| NVFP4 | 428,99 GB | 0,058749 | 0,086294 / 92,07 % | 0,033918 / 93,54 % | 0,056035 / 91,73 % | off 33/33, think 7/7 |

## Requisitos de hardware

- El repositorio ocupa 428,99 GB en 48 shards, por lo que la inferencia en precisión completa requiere un nodo multi-GPU con capacidad agregada superior a 429 GB de VRAM.
- Orientado a GPUs NVIDIA Blackwell y runtimes CUDA; el formato NVFP4 con bloques de 16 está pensado para la aceleración nativa de FP4 de dicha arquitectura.
- No cabe en GPUs de consumo como RTX 4090 (24 GB); haría falta un clúster con varias GPUs de centro de datos (A100 80 GB, H100 80 GB o Blackwell) o un despliegue multi-nodo.
- Despliegue recomendado: vLLM (según la guía de Model Zoo de Xylolabs enlazada en la model card). No se mencionan soporte de llama.cpp u Ollama para este formato NVFP4.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- El tamaño de pesos no debe inferirse del recuento de parámetros, que no está verificado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4 (este) | no disponible | no disponible | Terminal-Bench 4.1: 61,1; OSWorld V2.1: 83,3; HarmBench: 0,5 % | MIT | Hugging Face, 371 descargas, 1 like |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | Terminal-Bench 4.1: 39,2; OSWorld V2.1: 74,9 | MIT (según model card) | Hugging Face |
| Kimi K3.1 Pro | no disponible | no disponible | Terminal-Bench 4.1: 68,2; OSWorld V2.1: 79,6 | no disponible | no disponible |
| Claude Opus 5.5 | no disponible | no disponible | Terminal-Bench 4.1: 66,4; OSWorld V2.1: 87,2 | propietaria | API |

Frente a DeepSeek-V4.1-Flash-1017, la versión 1214 mejora en todos los benchmarks publicados (Terminal-Bench 4.1 de 39,2 a 61,1; Terminal-Bench Science de 11,3 a 46,5; SWE-sweep de 4,9 a 13,1; OSWorld V2.1 de 74,9 a 83,3; THU-ResearchMath de 42,7 a 65,7). Frente a modelos propietarios como GPT 6.2 Sol y Claude Opus 5.5, queda por detrás en matemáticas de investigación (65,7 frente a 86,2 y 81,3) y en Terminal-Bench Science (46,5 frente a 67,1 y 63,3), pero supera a ambos en SWE-sweep (13,1 frente a 11,6 y 10,1).

## Limitaciones y advertencias

- La abliteración elimina deliberadamente los mecanismos de rechazo (HarmBench 0,5 %, Alpaca safe 0,5 %, XSTest safe 0,0 %), por lo que el modelo puede generar contenido dañino o inapropiado sin filtros; no es apto para despliegues orientados al público sin capas de moderación externas.
- El proceso de abliteración introduce una divergencia KL media de 0,0384 respecto al modelo original, lo que implica degradación de calidad en algunas tareas.
- La cuantización NVFP4 añade una divergencia KL media de 0,058749 y reduce el acuerdo Top-1 al 91,73 % en texto reservado; puede afectar a tareas sensibles a la precisión.
- Riesgo de alucinación: no se han publicado tasas de alucinación específicas; como todo LLM, puede generar información falsa con aparente seguridad.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo deriva de DeepSeek-V4.1-Flash-1214 y debe conservarse el aviso de licencia y el NOTICE; conviene revisar las condiciones del modelo base.
- El despliegue requiere hardware Blackwell/CUDA y más de 429 GB de VRAM agregada, lo que limita su uso a infraestructura de centro de datos.
- No hay datos sobre idiomas soportados ni longitud de contexto, lo que impide garantizar su comportamiento en castellano o en conversaciones de contexto largo.
- El número de parámetros no está verificado y no debe usarse para estimar requisitos de memoria.
- El checkpoint tiene muy poca tracción (371 descargas, 1 like) y fue creado en diciembre de 2026; no hay evidencia comunitaria de estabilidad en producción.

## Enlaces

- [Hugging Face: hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4](https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4)
- [Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- [DeepSeek-V4.1-Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)
- [DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- [Guía de Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-uncensored-nvfp4/)
- [Repositorio vllm-project/vllm](https://github.com/vllm-project/vllm)
- [Repositorio XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Sitio de DeepSeek](https://www.deepseek.com/)
- [Chat de DeepSeek V4.1](https://chat.deepseek.com/)
- [Organización DeepSeek AI en Hugging Face](https://huggingface.co/deepseek-ai)
- [Twitter de DeepSeek AI](https://twitter.com/deepseek_ai)
