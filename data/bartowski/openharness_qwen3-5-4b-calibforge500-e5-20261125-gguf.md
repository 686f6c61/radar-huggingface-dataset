# bartowski/openharness_Qwen3.5-4B-CalibForge500-E5-20261125-GGUF

## Resumen

Openharness Qwen3.5-4B-CalibForge500-E5-20261125 es un ajuste fino completo (full fine-tune) del modelo Qwen3.5-4B, una variante de chat con capacidad de vision desarrollada por el equipo openharness. El modelo se ha entrenado sobre trayectorias completas de agentes en tareas de software guiadas por herramientas, con el modo de razonamiento (thinking) activado, y esta disenado especificamente para trabajo de codificacion agentico multi-paso a traves de una interfaz de seis herramientas. La version aqui descrita es la cuantizacion GGUF publicada por bartowski, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp.

El modelo parte de una arquitectura transformer de la familia Qwen3.5 con aproximadamente 4.200 millones de parametros (el checkpoint fuente declara 5B), lo que lo situa en la gama compacta pero con capacidades multimodales (texto e imagen). Su interes radica en que combina un tamano reducido con un entrenamiento orientado a agentes y uso de herramientas, un nicho habitualmente cubierto por modelos mucho mas grandes. La licencia Apache 2.0 facilita su adopcion comercial.

La relevancia actual del modelo esta en la demanda creciente de agentes de codigo que quepan en una sola GPU consumer y puedan desplegarse localmente. Al ofrecerse en multiples cuantizaciones GGUF (desde Q4_1 de 2,84 GB hasta bf16 de 8,42 GB), bartowski facilita su integracion en entornos con recursos limitados sin renunciar al soporte de tool calling ni al razonamiento extendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), multimodal texto-imagen |
| Parametros totales | 4.205.751.296 (~4,2B); el checkpoint fuente declara 5B |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M (entre otras) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp b12600); incluye mmproj para vision |

## Arquitectura y entrenamiento

El modelo es un full fine-tune de Qwen3.5-4B, un transformer de la familia Qwen3.5 con capacidades multimodales (entrada de texto e imagen mediante un fichero mmproj separado). El entrenamiento se realizo sobre el dataset AweAI-Team/CalibForge, descrito como trayectorias completas de agentes en tareas de software guiadas por herramientas, con el modo thinking habilitado. Se trata por tanto de un SFT (supervised fine-tuning) orientado a comportamiento agentico, no de un ajuste por RLHF o DPO segun la informacion disponible.

La innovacion principal del checkpoint es su especializacion en el bucle agente-herramienta: el modelo ha sido entrenado para emitir llamadas a funciones en un formato XML estricto dentro de etiquetas tool_call, con soporte para razonamiento previo a la llamada. La cuantizacion GGUF de bartowski emplea calibracion imatrix para preservar la calidad en las versiones de baja precision, e incluye la recomendacion de Q4_K_M (2,74 GB) como punto de equilibrio entre tamano y rendimiento. No se emplea decodificacion especulativa segun la model card.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking activado.
- Capacidad de vision: acepta imagenes como entrada si se carga el fichero mmproj correspondiente.
- Tool calling / function calling mediante un formato XML estructurado (etiquetas tool_call y function).
- Comportamiento agentico para tareas de software: el modelo esta entrenado sobre trayectorias completas de agentes con una interfaz de seis herramientas.
- Generacion y edicion de codigo en el contexto de tareas agenticas.
- Conversacion multi-turno con formato de prompt tipo chat (etiquetas im_start e im_end).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de endpoints compatibles (tag endpoints_compatible).

## Casos de uso

- Agente de codificacion local: el modelo puede gestionar bucles de edicion de codigo, ejecucion de pruebas y correccion de errores mediante sus seis herramientas, ejecutandose en una GPU consumer gracias a las cuantizaciones de 2,7-3,3 GB. Es adecuado porque el SFT sobre trayectorias agenticas lo orienta especificamente a este flujo.
- Automatizacion de tareas de software en CI/CD: integrado como paso de un pipeline, puede invocar herramientas de compilacion, test o lint y razonar sobre los resultados antes de proponer cambios.
- Asistente de terminal o IDE: con soporte de tool calling y contexto de conversacion, puede conectarse a herramientas del sistema para consultar ficheros, ejecutar comandos y reportar resultados.
- Procesamiento de capturas o diagramas: gracias a la entrada de imagen (con mmproj), puede interpretar pantallas de error o diagramas tecnicos y actuar en consecuencia dentro de un flujo agentico.
- Despliegue en entornos con recursos limitados: las versiones Q4_K_M y Q5_K_M permiten ejecutar el modelo en portatiles o mini-PC con GPU integrada, algo relevante para prototipado y demos.
- Evaluacion de agentes en investigacion: al ser un fine-tune especializado con licencia Apache 2.0, sirve como referencia reproducible para estudiar comportamiento agentico en modelos pequenos.
- Chat multimodal ligero: conversacion con soporte de imagenes en aplicaciones de asistencia tecnica donde no se dispone de infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,8-3,3 GB con Q4_1/Q5_K_M; 3,5-3,9 GB con Q6_K; 4,5 GB con Q8_0; 8,4 GB con bf16 (mas el fichero mmproj si se usa vision).
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) para cuantizaciones Q4-Q6; A100/H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con 4 GB o mas; las versiones Q4 caben incluso en GPUs integradas con memoria compartida.
- Opciones de despliegue: llama.cpp (version b12600 o superior), Ollama, y cualquier runtime compatible con GGUF; los tags indican compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Openharness Qwen3.5-4B-CalibForge500 (este) | ~4,2B | no disponible | Si (mmproj) | Apache 2.0 | GGUF |
| Qwen3.5-4B base | ~4B | no disponible | no disponible | no disponible | safetensors/GGUF |
| Alternativas de 4B para agentes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Qwen3.5, hereda los sesgos del modelo base, no documentados aqui.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; el modo thinking no elimina la posibilidad de llamadas a herramientas incorrectas o parametros inventados.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y los idiomas soportados no se especifican; el entrenamiento SFT se centra en tareas de software, lo que puede degradar el rendimiento en dominios ajenos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5 y del dataset CalibForge.
- Caveat de produccion: el formato de tool calling es estricto (XML anidado); un parseo laxo puede romper el bucle agentico. Ademas, el modelo fuente declara 5B mientras que los pesos safetensors suman ~4,2B, discrepancia a tener en cuenta al planificar recursos.
- La cuantizacion GGUF introduce perdida de precision; para tareas agenticas criticas se recomienda Q6_K o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/openharness_Qwen3.5-4B-CalibForge500-E5-20261125-GGUF
- Modelo base: https://huggingface.co/openharness/Qwen3.5-4B-CalibForge500-E5-20261125
- Dataset: https://huggingface.co/datasets/AweAI-Team/CalibForge
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp b12600: https://github.com/ggml-org/llama.cpp/releases/tag/b12600
