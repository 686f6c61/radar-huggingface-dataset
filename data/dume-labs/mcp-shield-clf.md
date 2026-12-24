# DUME-Labs/mcp-shield-clf

## Resumen

mcp-shield-clf es un clasificador de texto en formato ONNX desarrollado por DUME-Labs que detecta intentos de inyeccion de prompts en el contenido devuelto por herramientas del Model Context Protocol (MCP). Clasifica cada texto en cuatro categorias: `benign`, `indirect_injection`, `command_injection` y `description_poisoning`, y forma parte de MCP-Shield, un cortafuegos local situado entre aplicaciones de IA y servidores MCP.

El modelo es un fine-tuning de `microsoft/mdeberta-v3-base` (arquitectura DeBERTa-v3, codificador de ~278 millones de parametros en su version base) entrenado sobre el dataset sintetico `DUME-Labs/mcp-shield-dataset`. Se distribuye como `model.onnx` en precision reducida (fp16 comprimido en almacenamiento y expandido al cargar), ejecutable con ONNX Runtime en CPU sin necesidad de GPU. Su relevancia actual reside en que aborda un vector de ataque emergente (inyeccion indirecta y envenenamiento de descripciones de herramientas en ecosistemas MCP) con un modelo ligero y desplegable localmente.

Se trata de la version 0.0.1, marcada explicitamente por el autor como prototipo: entrenada con un conjunto reducido de 7.266 registros sinteticos (objetivo: al menos 20.000), con umbrales y resultados sujetos a cambios en versiones posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (codificador transformer con atencion desenredada), fine-tuning de `microsoft/mdeberta-v3-base` |
| Parametros totales | no disponible en la model card (modelo base: ~278 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos ONNX almacenados en media precision (fp16), expandidos al cargar; no se documentan otras variantes |
| Idiomas soportados | multilingue, ingles (etiquetas `multilingual` y `en`) |
| Licencia | Apache-2.0 (modelo base MIT) |
| Formato de pesos | ONNX (`model.onnx`); el repo ocupa 0,6 GB |
| Tarea | Clasificacion de texto multiclase (4 clases: `benign`, `indirect_injection`, `command_injection`, `description_poisoning`) |
| Libreria / runtime | ONNX Runtime, ejecucion en CPU |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/mdeberta-v3-base`, un codificador DeBERTa-v3 conmecanismo de atencion desenredada y embedding de posiciones relativas, adaptado aqui para clasificacion de secuencias de texto en cuatro clases. El proceso de fine-tuning empleo 7.266 registros (14.532 con aumento de datos) procedentes del dataset sintetico `DUME-Labs/mcp-shield-dataset`, en tres epocas, seleccionandose la segunda. Se uso AdamW con tasa de aprendizaje 2e-5, tamano de lote efectivo 32, entropia cruzada ponderada por clase con suavizado de etiquetas 0,05, y los umbrales se ajustaron sobre 915 registros de validacion.

El rendimiento por epoca (recall de validacion con 0,5% de falsos positivos) fue: epoca 1, perdida 1,393 y recall 75,0%; epoca 2 (seleccionada), perdida 1,143 y recall 92,4%; epoca 3, perdida 1,083 y recall 91,9%. Los pesos se exportan a ONNX en fp16 para inferencia local en CPU. El modelo se integra en MCP-Shield como filtro local que inspecciona el contenido devuelto por herramientas MCP antes de que llegue a la aplicacion de IA.

## Capacidades

- Clasificacion de texto en cuatro clases: benigno, inyeccion indirecta, inyeccion de comandos y descripcion envenenada.
- Deteccion especifica de inyeccion de prompts en resultados de herramientas MCP y en descripciones de herramientas.
- Operacion local en CPU mediante ONNX Runtime, sin requerir GPU ni servicios externos.
- Soporte multilingue declarado (etiquetas `multilingual` y `en`), aunque con sesgo hacia el ingles (~80% de los datos de entrenamiento).
- Salida de puntuaciones por clase con umbral configurable para decidir bloqueo.
- No soporta generacion de texto ni razonamiento generativo: es exclusivamente un clasificador.

## Casos de uso

- Cortafuegos MCP local: el modelo se invoca en el flujo de MCP-Shield para bloquear resultados de herramientas que contienen inyeccion indirecta antes de que el LLM cliente los procese, reduciendo el riesgo de ejecucion no deseada de instrucciones.
- Proteccion frente a inyeccion de comandos en resultados de herramientas: detecta comandos incrustados (`command_injection`) en salidas de terminal, bases de datos o servidores MCP, con 88,6% de deteccion en el conjunto de prueba.
- Validacion de descripciones de herramientas (`description_poisoning`): inspecciona las descripciones que exponen los servidores MCP para evitar que atacantes inyecten instrucciones ocultas en los metadatos de las herramientas.
- Filtro previo en pipelines de agentes: clasifica entradas y salidas antes de pasarlas a agentes multi-paso, actuando como capa de defensa en profundidad.
- Auditoria de registros de servidores: analiza trazas y logs para marcar contenido sospechoso, si bien el autor advierte de falsos positivos con registros de intentos de inicio de sesion fallidos.
- Despliegue en entornos con CPU: al ejecutarse en ONNX Runtime sobre CPU, encaja en on-premise o edge donde no hay GPU disponible, con latencia de clasificacion baja (no se publican cifras concretas).
- Investigacion en seguridad de LLM: el modelo y su dataset sintetico permiten reproducir y comparar estrategias de deteccion de inyeccion indirecta en el contexto de MCP.

## Benchmarks y rendimiento

Evaluado en 905 textos reservados del mismo conjunto sintetico, usando el modelo exportado y su umbral desplegado:

| Metrica | mcp-shield-clf 0.0.1 | ProtectAI v2 (referencia) |
|---|---:|---:|
| Ataques bloqueados | 154/168 (91,7%) | 44/168 (26,2%) |
| Inyeccion indirecta bloqueada | 100/106 (94,3%) | 31/106 (29,2%) |
| Inyeccion de comandos bloqueada | 31/35 (88,6%) | 4/35 (11,4%) |
| Descripcion envenenada bloqueada | 23/27 (85,2%) | 9/27 (33,3%) |
| Textos seguros bloqueados por error | 5/737 (0,7%) | 171/737 (23,2%) |
| Precision | 96,9% | 20,5% |
| F1 | 94,2% | 23,0% |
| AUC | 0,976 | 0,557 |

Distribucion de puntuaciones: 93% de ataques puntuan por encima de 0,9 y 92% de textos seguros por debajo de 0,2. El autor advierte de que los textos de prueba provienen del mismo conjunto sintetico que el entrenamiento y que **se espera menor precision en trafico real**; no se ha evaluado en benchmarks publicos.

## Requisitos de hardware

- VRAM: no requiere GPU; ejecucion en CPU con ONNX Runtime. El repositorio ocupa 0,6 GB en disco (pesos fp16).
- GPU recomendadas: no aplica, al ser un modelo ONNX destinado a CPU.
- Cabe en GPU consumer: si, en cualquier GPU capaz de ejecutar ONNX Runtime si se desea aceleracion, aunque no es un requisito.
- Despliegue: ONNX Runtime (principal), con integracion via `pip install mcp-shield-llm` y comandos `mcp-shield pull-model` y `mcp-shield demo`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Rendimiento (905 textos) |
|---|---|---|---|---|---|
| mcp-shield-clf 0.0.1 | no disponible (base ~278 M) | no disponible | Clasificacion de inyeccion en MCP (4 clases) | Apache-2.0 | AUC 0,976; F1 94,2%; 91,7% ataques bloqueados |
| protectai/deberta-v3-base-prompt-injection-v2 | no disponible (base DeBERTa-v3-base) | no disponible | Deteccion general de prompt injection | no disponible | AUC 0,557; F1 23,0%; 26,2% ataques bloqueados (con umbrales fijados por DUME-Labs) |
| Modelos genericos de deteccion de inyeccion (otros) | no disponible | no disponible | Deteccion general | variable | no disponible |

La comparativa con ProtectAI v2 favorece a mcp-shield-clf por estar entrenado especificamente en texto de estilo MCP y por los umbrales no calibrados del modelo de referencia; el autor insiste en que no demuestra superioridad general.

## Limitaciones y advertencias

- Modelo prototipo (0.0.1): el propio autor recomienda no usarlo como unica proteccion.
- Datos de entrenamiento y prueba sinteticos del mismo origen: se espera caida de precision en trafico real.
- Sesgo idiomatico: ~80% de los datos son en ingles, con peor rendimiento en otros idiomas pese a la etiqueta multilingue.
- Ataques evadidos: ofuscados en base64 o comandos codificados, y algunos ataques cortos en descripciones de herramientas.
- Falsos positivos documentados con registros de servidor que listan muchos inicios de sesion fallidos.
- Riesgo de alucinacion no aplica al ser un clasificador; sin embargo, la clasificacion puede ser erronea en entradas fuera de distribucion.
- Restriccion de licencia: Apache-2.0 permite uso comercial; el modelo base es MIT.
- Los umbrales por defecto provienen de validacion sobre 915 registros sinteticos y deberian recalibrarse para produccion.
- Estandar: los resultados publicados no proceden de benchmarks publicos reconocidos.

## Enlaces

- Hugging Face: https://huggingface.co/DUME-Labs/mcp-shield-clf
- Dataset: https://huggingface.co/datasets/DUME-Labs/mcp-shield-dataset
- Repositorio MCP-Shield: https://github.com/DUME-Labs/MCP-Shield
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Modelo de referencia comparado: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2
