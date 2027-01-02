# CMSManhattan/JiRackUltra_1b

## Resumen
JiRack Ultra 1B (CPU) es un modelo de generacion de texto de aproximadamente 1B de parametros publicado por CMSManhattan, derivado de la familia Qwen2 y con soporte nativo de cuantizacion ternaria (BitNet / 1.58 bit). Su objetivo principal es la inferencia en CPU con un consumo de memoria muy bajo, ofreciendo cifras de 1,12 GB en Q4_K_M y inferiores en Q3_K_M, lo que permite ejecutarlo en equipos sin GPU dedicada. El modelo se distribuye con pesos en safetensors y GGUF listos para usar en llama.cpp y Ollama.

El modelo incorpora un tokenizador propio (JiRackPrecisionTokenizer) con etiquetas especificas para routing, tool calling y robotica, orientado a usarlo como experto en despliegues RAG o como modelo de cliente en arquitecturas multiagente. Su licencia MIT permite uso comercial sin restricciones significativas.

La relevancia actual reside en su combinacion de tamano reducido, contexto declarado de 32 768 tokens (segun los metadatos de configuracion de Qwen2, no confirmado en la model card), soporte multilingue en trece idiomas y opciones de cuantizacion ternaria que llevan la inferencia a entornos de bajo consumo y despliegue en movil o escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen2 con cuantizacion ternaria (BitNet-style, 1.58 bit) |
| Parametros totales | 1 777 088 000 (segun metadatos del Hub) |
| Parametros activos | No aplica (densa, no MoE) |
| Longitud de contexto | No disponible en la model card; el metadato Qwen2 habitual es 32 768 tokens |
| Tipos de cuantizacion | TQ2_0 (ternaria con soporte AVX2 y AVX-512), Q4_K_M, Q3_K_M, cuantizacion ternaria completa de referencia |
| Idiomas soportados | en, zh, ja, ko, fr, es, pt, de, it, ru, ar, vi, th |
| Licencia | MIT |
| Formato de pesos | Safetensors (FP16/ternario), GGUF (TQ2_0, Q4_K_M, Q3_K_M), exportable a ONNX |

## Arquitectura y entrenamiento
El modelo parte de una arquitectura transformer del tipo Qwen2 y la autora la ha re-factorizado con soporte nativo de cuantizacion ternaria al estilo BitNet (1,58 bit por peso). Se distribuyen variantes de referencia en ternario completo y versiones GGUF cuantizadas con K-quants (Q4_K_M, Q3_K_M) y con TQ2_0, una representacion ternaria optimizada para ejecutarse mediante instrucciones AVX2 y AVX-512 en CPU. Las cuantizaciones actuales se generaron a partir del modelo FP16, aunque la model card indica que la arquitectura ternaria permite mayor compresion mediante QAT (quantisation-aware training) personalizable.

Los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO) no se detallan en la model card. El autor menciona la posibilidad de aplicar doble QAT via ONNX QAT y adaptar el proceso de entrenamiento para evitar forgetting catastrofico o plateau temprano, pero no se aportan cifras publicadas de esos procedimientos. Se introducen ademas etiquetas de tokenizador orientadas a routing, tool calling y robotica mediante JiRackPrecisionTokenizer, que actua como capa especifica de dominio sobre el vocabulario base.

## Capacidades
- Generacion de texto en trece idiomas, incluyendo ingles, chino, japones, coreano, lenguas europeas y arabe.
- Soporte de tool calling y function calling mediante etiquetas de tokenizador especificas de JiRack.
- Routing de peticiones y seleccion de herramientas, pensado para su uso como modelo experto en pipelines multiagente o RAG.
- Capacidades orientadas a robotica (etiquetado y control mediante tokens dedicados).
- Capacidad de chat conversacional sin razonamiento explicito ("Jirack chat without reasoning") disponible en Ollama.
- Ejecucion en CPU en formatos cuantizados Q4_K_M y Q3_K_M y en ternario TQ2_0.
- Exportacion a ONNX y compatibilidad con el servidor Java ONNX de JiRack.
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso
- Atencion al cliente multi-turno en CPU: el reducido consumo de memoria (1,6 GB en Q4_K_M) permite desplegar instancias por contenedor en servidores sin GPU, gestionando conversaciones en varios idiomas.
- Clasificacion y routing de consultas en RAG: las etiquetas de routing del tokenizador permiten usar el modelo como enrutador rapido hacia fuentes o sub-modelos especializados.
- Ejecucion de tool calling en agentes pequenos: integracion con bibliotecas como gorilla, ToolBench o Spring AI Alibaba mediante la modificacion del procesador de tool calls para reconocer las etiquetas JiRack.
- Generacion de codigo en IDE agente: el modelo encaja como backend local en plugins de VS Code, Eclipse o JetBrains de JiRack para un IDE agentico offline sobre Ollama.
- Inferencia en movil Android y escritorio: la mochila de compresion ternaria permite ejecutar variantes en telefonos con 4-8 GB de RAM y en aplicaciones de escritorio sin GPU.
- Prototipado de control robotico o generacion de acciones simbolicas: las etiquetas de robotica permiten construir interfaces controladas con bajo consumo de recursos.
- Servicios de baja latencia en CPU con AVX-512: para tareas de generacion corta (respuestas, clasificacion, etiquetado) en entornos donde una GPU no esta disponible ni justificada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM o RAM estimada para inferencia: entorno a 1,6 GB con Q4_K_M, aproximadamente 1,4 GB con Q3_K_M, y circa 4,1 GB con la variante ternaria completa de referencia.
- GPU recomendadas: al ser un modelo orientado a CPU, no hay recomendaciones especificas de GPU en la informacion; cualquier GPU con 4-6 GB de VRAM puede ejecutar las versiones cuantizadas.
- Cabe en GPU de consumo: si, en GPUs como RTX 3050 (6 GB) o superiores con las variantes Q4_K_M/Q3_K_M; la variante completa requiere al menos 6-8 GB.
- Opciones de despliegue: llama.cpp, Ollama (imagenes `cmsmanhattan/jirack-ultra-1b-cpu`), servidor Java ONNX de JiRack, exportacion a ONNX, y ejecucion en Android y escritorio mediante los paquetes distribuidos por el autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JiRack Ultra 1B (CPU) | ~1,78 mil millones | no disponible (32 768 segun metadato Qwen2) | Ternaria (1,58 bit), Q4_K_M, Q3_K_M | MIT | Hugging Face, Ollama, GGUF |
| Qwen2-1.5B | 1 543 millones | 32 768 | GGUF, safetensors | Apache 2.0 (segun repositorio Qwen) | Hugging Face |
| Phi-3-mini | 3 800 millones | 4 096 | GGUF, safetensors | MIT | Hugging Face |
| SmolLM2-1.7B | 1 700 millones | 8 192 (variantes) | GGUF, safetensors | Apache 2.0 | Hugging Face |

Nota: la comparativa se ofrece a modo orientativo por tamano; no hay datos publicados de rendimiento relativo para JiRack Ultra 1B en la informacion disponible.

## Limitaciones y advertencias
- La model card no documenta datos de entrenamiento, composicion del corpus ni procesos de alineacion (RLHF/DPO), por lo que no es posible auditar sesgos sistematicos con informacion publicada.
- Riesgo de alucinacion propio de un modelo de ~1,8B en tareas generales; el modelo esta orientado a routing, tool calling y uso experto, no a razonamiento abierto complejo.
- La longitud de contexto no esta declarada de forma explicita en la model card; si se asume el valor por defecto de Qwen2 (32 768) debe verificarse antes de usarlo en produccion.
- El tokenizador personalizado introduce etiquetas no estandar que requieren adaptar el procesador de tool calls de las integraciones existentes.
- Algunas variantes mencionadas en la model card (ONNX, Android, escritorio, plugins de IDE) dependen de artefactos externos publicados por el autor y pueden no mantenerse sincronizadas con el repositorio principal.
- La licencia MIT permite uso comercial, pero la informacion disponibles sobre soporte, mantenimiento y compatibilidad futura con Ollama es declarativa y puede cambiar.
- El rendimiento real de las variantes ternarias depende del soporte de AVX2/AVX-512 en la CPU; en procesadores sin estas instrucciones se utilizaran las variantes K-quants.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/CMSManhattan/JiRackUltra_1b
- Tokenizador JiRackPrecisionTokenizer: https://huggingface.co/CMSManhattan/JiRackPrecisionTokenizer
- Demo ternaria de produccion: https://huggingface.co/CMSManhattan/JiRackTernaryPrecision-2B-chat
- Demo live chat: https://huggingface.co/spaces/CMSManhattan/JiRackUltra_1b
- Demos TQ2_0 adicionales: https://huggingface.co/spaces/CMSManhattan/JiRack-2B-Chat, https://huggingface.co/spaces/CMSManhattan/JiRack-8B-Chat, https://huggingface.co/spaces/CMSManhattan/JiRack-16B-Chat, https://huggingface.co/spaces/CMSManhattan/JiRack-36B-Chat
- Guia QAT a TQ2_0: https://huggingface.co/CMSManhattan/JiRackUltra_1b/blob/main/QAT_to_Llama.cpp_GGUF_TQ2_0_JirackUltra_1b.md
- Guia de exportacion a ONNX: https://huggingface.co/CMSManhattan/JiRackUltra_1b/blob/main/jirackultra_1b_onnx_export_guide.md
- Perfil de Ollama: https://ollama.com/cmsmanhattan
- Sitio del IDE agente: https://www.jirack.com
- Plugins de IDE: https://marketplace.eclipse.org/content/jirack-coding-agent, https://plugins.jetbrains.com/plugin/35073-jirack-agent, https://marketplace.visualstudio.com/items?itemName=JiRackautomationCodingAgentIDE.jirack-agent
- Bibliotecas de tool calling mencionadas: https://github.com/ShishirPatil/gorilla, https://github.com/OpenBMB/ToolBench, https://github.com/alibaba/spring-ai-alibaba
- Aplicaciones Android y escritorio: https://play.google.com/store/apps/developer?id=CMS+Manhattan, https://apps.microsoft.com/search/publisher?name=CMS+Manhattan&hl=en-US&gl=US
