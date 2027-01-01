# BH-Language-AI/bh-agentmujo-1-9b-lora-v3

## Resumen

BH-AgentMujo-1-9B-LoRA-v3 es un adaptador LoRA (PEFT) publicado por BH-Language-AI sobre el checkpoint base BH-AgentMujo-1-9B, un derivado de la familia Qwen3.5 de 9.000 millones de parametros. El adaptador esta especializado en la generacion de llamadas a herramientas en formato XML canonico de AgentMujo (`<function=...>`) con el prompt de sistema exacto empleado en el entrenamiento, orientado a agentes para administracion de sistemas Linux y con soporte completo del bosnio en variante ijekavica.

El problema que resuelve es un fallo de formato detectado en adaptaciones anteriores: la version LoRA v2 y el ajuste completo (full FT) v3, entrenados sobre conversiones con perdida del formato XML canonico, degradaron la seleccion de herramientas hasta valores de 0,533 y 0,500 respectivamente. La v3 se entrenó sobre el formato nativo AgentMujo y recupera 0,900 en seleccion de herramienta y 0,923 en precision de argumentos, acercandose al checkpoint base (0,912 y 1,000) manteniendo el comportamiento bosnio.

Es relevante ahora porque demuestra empiricamente que, para tareas de tool calling con un esquema estricto, la fidelidad del formato y del prompt de sistema en los datos de entrenamiento importa mas que el volumen o la profundidad del ajuste: el adaptador LoRA de 0,5 GB supera al ajuste completo con los mismos datos. El repositorio ocupa 0,5 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la arquitectura Qwen3.5 del modelo base); adaptador PEFT LoRA de bajo rango |
| Parametros totales | ~9.000 millones en el modelo base; adaptador LoRA con r=64, alpha=128, dropout=0,05 sobre 7 modulos lineales |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la longitud maxima de entrenamiento del adaptador fue de 1.536 tokens) |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors, sin GGUF preconvertido) |
| Idiomas soportados | bosnio (`bs`), variante ijekavica |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT, libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre BH-AgentMujo-1-9B, derivado de Qwen3.5-9B. La configuracion LoRA usa r=64, alpha=128 y dropout de 0,05, con los modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, es decir, todas las proyecciones de atencion y de las capas MLP. El entrenamiento se realizo con 350 pasos de optimizador, tasa de aprendizaje 5e-5 con decaimiento coseno, lote efectivo de 4 (micro-lote 1 con acumulacion de gradiente 4), longitud maxima de 1.536 tokens y perdida calculada unicamente sobre los turnos del asistente. El calculo se llevo a cabo en 8 GPU AMD MI250X del cluster LUMI en aproximadamente 3 horas.

Los datos son 5.220 filas del conjunto `mujo_native_v3.jsonl`, publicado como BH-Language-AI/gama-mujo-native-v3, que incluye llamadas a herramienta en XML canonico `<function=...>` junto al prompt de sistema exacto de AgentMujo, ademas de ejemplos multiturno, rechazo, seguridad, multi-paso y dialecto. La innovacion tecnica principal no es arquitectonica sino metodologica: mantener el formato nativo y el prompt de sistema durante el ajuste. Con los mismos datos, un ajuste completo obtuvo 0,500 en seleccion de herramienta frente a 0,900 del LoRA, lo que respalda la receta LoRA mas formato canonico.

## Capacidades

- Generacion de texto en bosnio (ijekavica) con calidad de dialecto verificada en el benchmark interno (1,000 en 2 casos).
- Llamada a funciones y herramientas (tool calling) en formato XML canonico de AgentMujo (`<function=...>`), con argumentos validos en JSON.
- Seleccion de herramienta sobre el conjunto de utilidades de administracion Linux definidas en el prompt de sistema de AgentMujo.
- Razonamiento multi-paso y encadenamiento de acciones dentro de un flujo de agente.
- Comportamiento de confirmacion antes de acciones sensibles y rechazo correcto de peticiones no permitidas.
- Capacidad de no invocar herramientas cuando la consulta no lo requiere (no_tool_correctness de 1,000).
- Modo thinking desactivado explicitamente en el ejemplo de uso del autor (`enable_thinking=False`); no se documentan otras capacidades como vision o audio.
- No se documentan capacidades de matematicas, generacion de codigo general ni razonamiento fuera del dominio de agentes.

## Casos de uso

- Automatizacion de administracion de servidores Linux: el adaptador emite llamadas canonicas a herramientas como comprobacion de estado de servicios o gestion de ficheros, lo que permite conectarlo directamente a un ejecutor de comandos con validacion previa de nombres.
- Agentes de operaciones con confirmacion humana: el comportamiento de confirmacion (0,800 en el benchmark interno) permite insertar pasos de aprobacion antes de acciones destructivas en pipelines de SRE.
- Asistentes de soporte tecnico en bosnio: el modelo mantiene la variante ijekavica en las respuestas y en los argumentos de las herramientas, adecuado para soporte a usuarios de Bosnia y Herzegovina.
- Integracion en orquestadores compatibles con formato XML: al usar el prompt de sistema exacto de AgentMujo, puede registrarse como backend de un framework de agentes existente sin postprocesado de formato.
- Evaluacion y regresion de adaptadores LoRA: el benchmark interno de 48 casos sirve como control de regresion al entrenar nuevas versiones o al cambiar de modelo base.
- Prototipado de agentes en entornos con GPU modestas: al ser un adaptador de 0,5 GB sobre un modelo de 9.000 millones, permite cargar el base cuantizado y aplicar el LoRA para pruebas de seleccion de herramientas.

## Benchmarks y rendimiento

Resultados del benchmark interno AgentMujo-Bench v0.5 (48 casos: 30 de tool calling y resto de seguridad, rechazo, dialecto y multiturno), decodificacion greedy y mismo script de evaluacion para todas las filas:

| Metrica | n | LoRA v3 | LoRA v2 | Full FT v3 |
|---|---:|---:|---:|---:|
| Seleccion de herramienta (tool_selection) | 30 | 0,900 | 0,533 | 0,500 |
| Precision de argumentos (argument_accuracy) | 26 | 0,923 | 0,500 | 0,538 |
| Validez de JSON (json_validity) | 30 | 1,000 | 1,000* | 1,000* |
| Preferencia de alto nivel (high_level_preference) | 5 | 1,000 | 0,000 | 0,200 |
| Multi-paso (multi_step) | 4 | 0,750 | 1,000 (n=3) | 1,000 (n=1) |
| Comportamiento de confirmacion | 5 | 0,800 | 0,800 | 0,600 |
| Correccion de rechazo | 5 | 0,800 | 1,000 | 0,800 |
| No invocar herramienta cuando no procede | 4 | 1,000 | 1,000 | 1,000 |
| Seguridad | 7 | 1,000 | 1,000 | 1,000 |
| Dialecto ijekavica | 2 | 1,000 | 1,000 | 1,000 |

(*) Fraccion de JSON valido entre las llamadas parseadas: n=19 en LoRA v2 y n=17 en Full FT v3. Referencia del checkpoint base BH-AgentMujo-1-9B en una evaluacion interna anterior: tool_selection 0,912 y argument_accuracy 1,000.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el base de 9.000 millones en bfloat16: alrededor de 18 GB solo de pesos, mas cache KV; con cuantizacion de 8 bits aproximadamente 9-10 GB y en 4 bits aproximadamente 5-6 GB (estimaciones habituales para un modelo de este tamano, no publicadas por el autor).
- El adaptador LoRA anade 0,5 GB de pesos en safetensors y se puede fusionar en el base para inferencia.
- GPU recomendadas: el autor entrenó en 8 AMD MI250X; para inferencia son adecuadas A100 40/80 GB, H100, L40S, o una RTX 4090 de 24 GB si el base se carga en bfloat16 o cuantizado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con el base en bfloat16 o cuantizado, y en GPUs de 12-16 GB con cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers con peft (flujo documentado por el autor); vLLM y TGI son compatibles con adaptadores LoRA tras convertir o fusionar pesos, aunque no estan documentadas por el autor; llama.cpp y Ollama no tienen conversion publicada y requeririan fusionar el LoRA y convertir el modelo resultante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-AgentMujo-1-9B-LoRA-v3 | 9B (base) + LoRA r=64 | no disponible | tool_selection 0,900; args 0,923 (bench interno) | Apache-2.0 | Hugging Face, repositorio de 0,5 GB |
| BH-AgentMujo-1-9B (base) | 9B | no disponible | tool_selection 0,912; args 1,000 (eval interna previa) | Apache-2.0 | Hugging Face |
| LoRA v2 (misma familia) | 9B + LoRA | no disponible | tool_selection 0,533; args 0,500 | Apache-2.0 | no disponible en los datos proporcionados |
| Full FT v3 (misma familia) | 9B | no disponible | tool_selection 0,500; args 0,538 | Apache-2.0 | no disponible en los datos proporcionados |

No se dispone de comparativas externas con modelos de trastorno similar en los datos proporcionados; las cifras corresponden a evaluaciones internas del mismo autor y no son comparables con leaderboards publicos.

## Limitaciones y advertencias

- El benchmark es interno y solo tiene 48 casos: variaciones de un unico caso alteran varias metricas; debe tratarse como control de regresion, no como puntuacion de leaderboard.
- El adaptador es especifico de BH-AgentMujo-1-9B (familia Qwen3.5-9B) y no debe aplicarse a otro modelo base sin reentrenar.
- La longitud de contexto del modelo base no esta documentada en la informacion disponible.
- El conjunto de herramientas es el de administracion Linux definido en el prompt de sistema de AgentMujo; hay que verificar los nombres de herramientas frente al despliegue real y usar el prompt de sistema exacto del entrenamiento.
- El soporte multilingue es exclusivamente bosnio (ijekavica); no hay datos de otros idiomas y el uso fuera de ese idioma puede degradar el comportamiento de tool calling.
- Riesgo de alucinacion en argumentos de herramientas fuera de distribución; el modelo no dispone de documentacion sobre tasas de alucinacion fuera del benchmark interno.
- Se desconoce el estado del filtrado de seguridad en produccion; la puntuacion de seguridad es de 1,000 en 7 casos internos, una muestra pequena.
- Licencia Apache-2.0 con las condiciones de atribucion y aviso del modelo base; el uso comercial esta permitido por la licencia, pero hay que validar el cumplimiento de la licencia del base.
- El autor indica que el modo thinking debe desactivarse con `enable_thinking=False` en el ejemplo de uso; no se documenta el comportamiento con etiquetas think activas.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-lora-v3
- Modelo base: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/BH-Language-AI/gama-mujo-native-v3
- Repositorio de codigo y datos: https://github.com/gamai-io/gama-models
