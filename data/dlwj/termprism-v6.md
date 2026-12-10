# dlwj/termprism-v6

## Resumen

TermPrism v6 es un modelo de etiquetado de tokens (token-classification) de arquitectura transformer bidireccional con RoPE, disenado especificamente para analizar la estructura de salidas de terminal (terminal-IR) y "embellecerlas" en el navegador. Lo desarrolla el autor independiente dlwj y resuelve un problema muy concreto: interpretar texto de terminal (tablas, trazas de error, prompts, HUDs) directamente en el cliente, sin enviar datos a un servidor. Con solo 2,26 millones de parametros y un checkpoint INT8 ONNX de 2,88 MB, esta pensado para ejecutarse en WebAssembly con `onnxruntime-web`.

La relevancia del modelo esta en su extremo minimalismo: consigue un rendimiento de etiquetado estructural que, segun la model card, supera a su profesor ModernBERT-base de 149M parametros en el conjunto "Wild Manifold" (87,84% frente a 79,42%). Esto se logra mediante destilacion dual cross-tokenizer desde ModernBERT-base mas una replica congelada de una version anterior (v5-Tiny). El contexto maximo es de 1024 tokens y el vocabulario ByteBPE es de solo 2048 tokens.

El checkpoint recomendado para produccion es v6.1 (`EXP-111`), que combina embeddings en FP16 con cuantizacion dinamica QUInt8 en las capas lineales. El modelo es solo para ingles, tiene licencia Apache 2.0 y su repo pesa 0,7 GB, aunque el modelo desplegable ocupa apenas unos megabytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional con RoPE (basado en ModernBERT), token-classification |
| Parametros totales | 2,26 M (modelo estudiante); profesor de 149 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`max_len=1024`) |
| Tipos de cuantizacion | INT8 dinamica (QUInt8) en lineales + embeddings FP16; checkpoint PyTorch FP32/FP16 disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (INT8), PyTorch `.pt`; tokenizer en `tokenizer.json` |

Otros datos tecnicos: `d=192`, `L=4` capas, `vocab=2048`, `aux_dim=20` (AUX_V6), `num_roles=17` (ROLES_V6).

## Arquitectura y entrenamiento

El modelo es un transformer bidireccional compacto de 4 capas y dimension oculta 192, con embeddings rotatorios (RoPE) y tokenizador ByteBPE de 2048 tokens. La cabeza de salida es de token-classification con 17 roles estructurales (ROLES_V6) y una dimension auxiliar de 20 (AUX_V6). Se entrena mediante destilacion dual con tokenizadores distintos (cross-tokenizer dual-teacher KD): el profesor principal es ModernBERT-base de 149M parametros (con RoPE de 2048 tokens y AUX_V6 con gating), y el segundo profesor es una replica congelada del modelo anterior v5-Tiny que actua como regularizador de replay. Los experimentos documentados abarcan `EXP-103` a `EXP-106` y `EXP-111`.

El checkpoint de produccion v6.1 aplica embeddings en FP16 y cuantizacion dinamica QUInt8 en las capas lineales, con una diferencia maxima de cuantizacion reportada de 0,204. El resultado es un ONNX de 2,88 MiB que se ejecuta en el navegador con `onnxruntime-web` en modo SIMD de un solo hilo, con latencias p50 de 17,7 ms en scrollback de movil y 91,6 ms en ventanas de terminal reales. No se documentan fases de RLHF ni DPO; el entrenamiento es puramente supervisado por destilacion.

## Capacidades

- Etiquetado de tokens estructural sobre texto de terminal: identificacion de roles como tablas, trazas de error, prompts, HUDs, lineas de pensamiento, turnos de usuario, etc. (17 roles definidos).
- Deteccion y reconstruccion de tablas, incluidas tablas sin bordes externos con envoltura (`agy`), con F1 de 0,9993 en el benchmark ciego de TUI moderna.
- Deteccion de trazas de error (F1 de 1,0000 en el conjunto ciego) y supresion de falsos positivos de tablas sobre trazas de Rich.
- Robustez frente a secuencias ANSI (tasa de volteo del 0,66%) y recortes de ventana (1,07%).
- Procesamiento 100% en cliente via WASM, sin llamadas a servidor.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento; es un modelo discriminativo de etiquetado, no generativo.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Visor de terminal en el navegador: interpretar la salida cruda de una sesion SSH o de un panel web y renderizar tablas y errores con formato, ejecutando el modelo localmente en WASM para no exponer datos sensibles.
- Emulador de terminal educativo o de demostracion: resaltar la estructura de la salida (prompts, tablas, trazas) en tiempo real con latencias de decenas de milisegundos en movil.
- Herramienta de soporte al desarrollador: clasificar automaticamente lineas de una traza de error para plegar o resaltar el bloque relevante antes de que el usuario lo copie.
- Extension de navegador para logs: procesar ventanas de scrollback de forma incremental y marcar regiones estructurales sin enviar contenido a un backend.
- Preprocesado de datos de terminal: usar el modelo como etiquetador ligero en pipelines de curacion de datasets de terminal-IR antes de entrenar modelos mayores.
- Aplicacion de escritorio Electron/Tauri con WASM: embellecer la salida de una consola integrada manteniendo todo el procesamiento en el dispositivo y con un binario de apenas unos megabytes.
- Filtrado de falsos positivos en visores de tablas: descartar promociones erroneas de trazas de error a tablas en herramientas de visualizacion existentes.

## Benchmarks y rendimiento

Datos reportados en la model card para el checkpoint v6.1 (`EXP-111`):

| Benchmark | Metrica | v6.1 | Referencia |
|---|---|---|---|
| Blind Modern TUI (64 sesiones, 1.610 lineas) | precision bruta | 99,81% | +41,74 pp vs v6.0 |
| Blind Modern TUI | F1 tabla | 0,9993 | no disponible |
| Blind Modern TUI | F1 error | 1,0000 | no disponible |
| Blind Modern TUI | falsos positivos tabla en trazas Rich | 0/0 | no disponible |
| Blind Modern TUI | tablas `agy` sin borde | 11/11 | no disponible |
| Blind Wild Manifold (302 ventanas, 6.955 lineas) | precision | 87,84% | +17,26 pp vs v5; +8,42 pp vs profesor ModernBERT (79,42%) |
| Blind Wild Manifold | macro-F1 | 73,97% | no disponible |
| Blind Wild Manifold | volteo por strip ANSI | 0,66% | no disponible |
| Blind Wild Manifold | volteo por recorte | 1,07% | no disponible |
| Legacy & Field Gates | repros `agy` CLI | 5/5 | no disponible |
| Legacy & Field Gates | Phone Scrollback | 36/36 | user_turn_f1=1,000; thought_f1=1,000; hud_f1=0,991 |
| Legacy & Field Gates | CMUX v4.1 | 27/27 | no disponible |
| Legacy & Field Gates | Gate-4 Blind/Plain/Incident | 0/0/0/1.0 | no disponible |

No se han publicado resultados en benchmarks estandar de NLP (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- Inferencia: el checkpoint INT8 ocupa 2,88 MiB, por lo que cabe holgadamente en cualquier dispositivo con un navegador moderno; el requisito practico es soporte de WebAssembly SIMD.
- GPU: no requiere GPU; el objetivo es CPU via WASM (`onnxruntime-web` 1T SIMD). Puede ejecutarse tambien en GPU discreta si se despliega con ONNX Runtime, pero no es el caso de uso.
- Cabe en cualquier GPU de consumo (RTX 4090, etc.) de forma trivial, aunque no es necesario.
- Despliegue: `onnxruntime-web` en navegador; alternativas de servidor con ONNX Runtime, y el checkpoint `.pt` para PyTorch.
- Latencia reportada: 17,7 ms p50 en scrollback de movil y 91,6 ms p50 en ventanas de terminal reales. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision Wild Manifold | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TermPrism v6.1 | 2,26 M | 1024 | 87,84% | Apache 2.0 | ONNX + PyTorch |
| ModernBERT-base (profesor) | 149 M | 2048 (en este setup) | 79,42% | Apache 2.0 | PyTorch |
| TermPrism v5-Tiny | no disponible | no disponible | no disponible (base de comparacion: +17,26 pp) | Apache 2.0 | no disponible |

No se conocen otros modelos publicos especificos de terminal-IR con los que comparar directamente; la comparativa se limita al profesor y a la version anterior segun los datos de la model card.

## Limitaciones y advertencias

- Modelo solo en ingles: no se ha validado su comportamiento en otros idiomas.
- Ventana de contexto de 1024 tokens: las sesiones de terminal mas largas deben trocearse en ventanas.
- Es un modelo discriminativo de etiquetado, no generativo: no produce texto, codigo ni razonamiento; no sirve para tareas de generacion.
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre salidas de terminal, puede estar sesgado hacia las convenciones de las herramientas incluidas en el dataset (`agy`, Rich, CMUX, etc.).
- Riesgo de error estructural en terminales exoticos: la precision en el conjunto "Wild Manifold" es del 87,84%, con macro-F1 del 73,97%, por lo que persisten errores en entradas fuera de distribucion.
- La cuantizacion INT8 introduce una diferencia maxima de 0,204 respecto al modelo PyTorch; conviene validar en produccion si la precision es critica.
- Licencia Apache 2.0 permite uso comercial, pero el autor marca el modelo como "(Private)" en el titulo de la model card; conviene verificar las condiciones reales del repo antes de un despliegue comercial.
- El repo incluye checkpoints de ablacion y el profesor de 570 MiB; hay que seleccionar explicitamente el archivo de produccion `termprism_v6_tiny_1024_v61_rc1_int8.onnx`.
- Sin descargas ni likes en el momento de la consulta: no hay validacion externa independiente de los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/dlwj/termprism-v6
- Dataset de entrenamiento: https://huggingface.co/datasets/dlwj/termprism-v6-data
- Dataset previo: https://huggingface.co/datasets/dlwj/termprism-v2-data
- No se han encontrado papers, blogs, repos de codigo ni demos adicionales en la informacion proporcionada.
