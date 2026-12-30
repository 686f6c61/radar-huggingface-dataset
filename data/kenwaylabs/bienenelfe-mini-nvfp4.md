# kenwaylabs/Bienenelfe-Mini-NVFP4

## Resumen
Bienenelfe-Mini-NVFP4 es una version cuantizada a 4 bits en formato NVFP4 del modelo Aleph-Alpha/Bienenelfe-Mini, un transformer de tipo mixture-of-experts con 11,9 mil millones de parametros totales y 0,65 mil millones activos, orientado a generacion de texto en ingles y aleman. La publica kenwaylabs sobre el checkpoint final en BF16 de Aleph Alpha (rama `rl-step2000-bf16`), con una ligera puesta a punto de los expertos compartidos.

El modelo resuelve un cuantizante concreto: comprimir el modelo original de 22,2 GiB en BF16 a 6,84 GiB (frente a los 11,4 GiB del lanzamiento oficial en FP8) con una perdida media inferior a 1 punto en 2.430 preguntas independientes, y ademas corrige una debilidad del original (en tareas de problemas de palabras en aleman sin modo thinking el original tendia a adivinar cuando se le pedia un formato fijo). Con 128 usuarios concurrentes en una RTX 3090 ofrece 6,9 veces el throughput del Q4_K_M oficial en llama.cpp, lo que lo hace relevante para despliegues en una unica GPU de 24 GB.

Su publicacion el 26 de diciembre de 2026 lo convierte en uno de los primeros lanzamientos de Bienenelfe-Mini en cuantizacion NVFP4 para vLLM accesibles en abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo mixture-of-experts (MoE), con expertos compartidos y etiquetas think (modo de razonamiento) |
| Parametros totales | 11,9 mil millones (heredados del modelo base) |
| Parametros activos | 0,65 mil millones |
| Longitud de contexto | Hasta 128 000 tokens en evaluacion RULER; ventana de contexto maxima no declarada explicitamente |
| Tipos de cuantizacion | NVFP4 (4 bits) con `compressed-tensors` |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, libreria vLLM |

Tamano del repositorio: 7,4 GB (6,84 GiB). Modelo base: [Aleph-Alpha/Bienenelfe-Mini](https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini).

## Arquitectura y entrenamiento
Bienenelfe-Mini es un modelo de mezcla de expertos con 11,9 mil millones de parametros totales y 0,65 mil millones activos por token, entrenada por Aleph Alpha para ingles y aleman. La version NVFP4 parte del checkpoint final en BF16 de la rama `rl-step2000-bf16` (commit `50bf0e92`), lo que indica que el modelo base incorporo un proceso de aprendizaje por refuerzo (traduccion no confirmada de "rl" en la informacion disponible).

La cuantizacion emplea precision mixta: ciertas capas o proyecciones conservan precision superior mientras el grueso de los pesos se comprime a NVFP4 con `compressed-tensors`, disenado para el backend de vLLM. Ademas, kenwaylabs aplico una puesta a punto ligera (fine-tuning) sobre los expertos compartidos del MoE para corregir el comportamiento del original en problemas de palabras en aleman cuando se exige un formato de respuesta fijo.

No se indica el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF/DPO. El unico detalle de entrenamiento aportado es la valoracion realizada sobre 2.430 preguntas que no se usaron ni para entrenamiento ni para decisiones, lo que sugiere un procedimiento de validacion riguroso.

## Capacidades
- Generacion de texto y conversacion multi-turno en ingles y aleman.
- Razonamiento con modo thinking: niveles de esfuerzo `none`, `medium` y `high` (hasta ~61 000 tokens por respuesta en tareas de razonamiento largo).
- Resolucion de problemas matematicos (GSM8K, AIME 2025 y 2026, BeyondAIME, MSVAMP).
- Conocimiento general y de dominio (MMLU-Pro y MMLU-ProX en aleman).
- Generacion y analisis de codigo (LiveCodeBench v6, SWE-bench Verified en el entorno agente OpenCode).
- Tool calling / function calling en un solo paso (BFCL v4 single-call) y multi-turno (BFCL v4 multi-turn).
- Razonamiento de multiples pasos y uso como agente.
- Soporte de contexto largo (evaluado en RULER con prompts de ~32 000 y ~128 000 tokens).
- Seguimiento de instrucciones estrictas (IFEval strict: 90,0 con thinking y 66,9 sin thinking).

## Casos de uso
- Atencion al cliente automatizada en ingles y aleman: el modelo mantiene conversaciones multi-turno con acceso a contexto largo, y su rendimiento en tool calling multi-turno (BFCL v4: 55,1 % en 800 casos, media de 4 ejecuciones) lo hace apto para agentes de soporte que consultan APIs o bases de datos.
- Generacion de codigo en produccion: con LiveCodeBench v6 a 66,8 %, se puede integrar en pipelines de CI/CD o asistentes de IDE para sugerir y revisar codigo; su licencia Apache 2.0 permite uso comercial sin restricciones.
- Agentes de resolucion de tickets de software: en SWE-bench Verified resuelve el 56,9 % (intervalo 95 %: 50,6-63,4) de 200 tareas aleatorias en OpenCode sin acceso a internet, por lo que sirve de base para agentes de reparacion de codigo en entornos aislados.
- Analisis de documentos extensos en aleman e ingles: el evaluo RULER con contextos de ~128 000 tokens (82,5 %), adecuado para resumen o consulta de contratos, informes tecnicos o expedientes regulatorios.
- Razonamiento matematico y financiero: los resultados en AIME 2025/2026 (75,0-87,3 %) y GSM8K (93,1-97,5 %) permiten usarlo como motor de resolucion de problemas cuantitativos en herramientas internas o sistemas de evaluacion de ensenanza.
- Asistencia con seguimiento estricto de formatos: IFEval strict de 90,0 con thinking lo hace util para extraccion de datos estructurados o generacion de salidas JSON/XML con esquema fijo en pipelines automatizados.
- Despliegue en una sola GPU de 24 GB para varias decenas de usuarios concurrentes: en una RTX 3090 ofrece 3,3 veces el throughput del Q4_K_M oficial con 32 usuarios y 6,9 veces con 128, adecuado para servicios on-premise de una PYME o un departamento con carga moderada.
- Borrador de decodificacion especulativa: la model card menciona un uso como "speed drafter", es decir, para acelerar un modelo mayor mediante decodificacion especulativa.

## Benchmarks y rendimiento

### Prueba principal: 2.430 preguntas nuevas (precision en %)

| Tarea | Original BF16 | 4-bit sin fine-tuning | Este modelo | Diferencia vs. BF16 [IC 95 %] |
|---|---|---|---|---|
| Problemas de palabras en aleman, sin thinking | 63,3 | 64,3 | 87,0 | +23,8 [+21,3, +26,4] |
| Resto de pruebas | 65,5 | 64,8 | 65,3 | -0,2 [-0,6, +0,2] |
| Conocimiento, thinking, ingles | 67,1 | 66,3 | 67,0 | -0,1 [-0,9, +0,7] |
| Conocimiento, thinking, aleman | 63,3 | 62,6 | 62,6 | -0,8 [-1,7, +0,1] |
| Conocimiento, sin thinking, ingles | 60,3 | 59,7 | 59,8 | -0,6 [-1,4, +0,3] |
| Conocimiento, sin thinking, aleman | 41,9 | 40,2 | 42,1 | +0,2 [-1,0, +1,3] |
| Problemas de palabras, sin thinking, ingles | 95,8 | 95,2 | 95,4 | -0,5 [-1,7, +0,8] |
| Problemas de palabras, thinking, ingles | 97,3 | 97,7 | 97,5 | +0,1 [-0,5, +0,7] |
| Problemas de palabras, thinking, aleman | 92,7 | 93,1 | 93,1 | +0,4 [-0,3, +1,1] |

### Pruebas largas (esfuerzo `high`, hasta 61 440 tokens por respuesta)

| Benchmark | Original (publicado) | Original (prueba kenwaylabs) | Q4_K_M oficial (prueba) | Este modelo |
|---|---|---|---|---|
| AIME 2025 (EN) | 82,1 | 87,5 | 81,2 | 84,6 |
| AIME 2025 (DE) | 72,3 | 70,0 | 70,8 | 75,0 |
| AIME 2026 (EN) | 86,9 | 84,6 | 84,2 | 87,3 |
| AIME 2026 (DE) | 80,8 | 81,7 | 75,8 | 79,6 |
| BeyondAIME | 62,6 | 61,0 | 60,5 | 65,8 |
| GPQA Diamond (EN) | 73,9 | 74,5 | 73,0 | 75,6 |
| GPQA Diamond (DE) | 70,1 | 69,3 | 69,0 | 66,8 |
| Media | 75,5 | 75,5 | 73,5 | 76,4 |

Diferencia frente al BF16 original: +0,9 puntos de media, IC 95 % [-0,6, +2,4]. Frente al Q4_K_M oficial: +2,9 puntos [+1,1, +4,7], con el doble de respuestas evaluadas para este modelo. IFEval (strict, a nivel de prompt): 90,0 con thinking y 66,9 sin thinking.

### Codigo, tool use y textos largos

| Area | Prueba | Original BF16 | Este modelo | Diferencia [IC 95 %] |
|---|---|---|---|---|
| Codigo | LiveCodeBench v6 (131 problemas, 8 respuestas cada uno) | 67,2 | 66,8 | -0,4 [-3,0, +2,1] |
| Tool use, una llamada | BFCL v4 (3.641 casos) | 74,7 | 74,8 | +0,1 [-1,0, +1,2] |
| Tool use, multi-turno | BFCL v4 (800 casos, media de 4 ejecuciones) | 54,5 | 55,1 | +0,7 [-1,0, +2,3] |
| Textos largos | RULER (13 tareas, ~128 000 tokens) | 83,2 | 82,5 | -0,6 [-2,5, +1,1] |
| Ingenieria de software | SWE-bench Verified (200 tareas en OpenCode) | no ejecutado | 56,9 [50,6, 63,4] | referencia publicada para el original: 57,8 |

Las pruebas BFCL de busqueda web y memoria no se ejecutaron.

## Requisitos de hardware
- VRAM para inferencia: el checkpoint pesa 6,84 GiB; con cache KV en FP8 y overhead de vLLM cabe comodamente en una GPU de 24 GB, con margen para la cache KV.
- GPU recomendadas: RTX 3090 (validada por el autor), cualquier GPU de 24 GB (RTX 4090, A10, L4) o superior; para mas concurrencia, A100/H100 de 40-80 GB.
- Cabe en GPU de consumo: si, en RTX 3090 y RTX 4090; tambien en GPUs de 16 GB con margen reducido si se limita la longitud de contexto o la concurrencia (no verificado por el autor).
- Opciones de despliegue: vLLM con `aleph-alpha-inference` (probado con vLLM 0.29 y 0.35) y `compressed-tensors`. No se indica compatibilidad con llama.cpp, Ollama ni TGI; el formato NVFP4 sugieren dependencia de vLLM.
- Throughput: en una RTX 3090, 3,3 veces el del Q4_K_M oficial en llama.cpp con 32 usuarios concurrentes y 6,9 veces con 128 (latencia absoluta no disponible).
- Evaluaciones realizadas sobre 2x RTX 3090 con cache KV FP8.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Tamano en disco | Contexto | Licencia | Rendimiento recogido en la fuente |
|---|---|---|---|---|---|
| Bienenelfe-Mini-NVFP4 (este) | 11,9 B / 0,65 B | 6,84 GiB | ~128k (RULER) | Apache 2.0 | Media 76,4 en pruebas largas; SWE-bench 56,9 % |
| Bienenelfe-Mini BF16 (oficial) | 11,9 B / 0,65 B | 22,2 GiB | ~128k (RULER) | Apache 2.0 | Media 75,5 en pruebas largas (publicado: 75,5) |
| Bienenelfe-Mini Q4_K_M (oficial en llama.cpp) | 11,9 B / 0,65 B | 7,45 GiB | no disponible | Apache 2.0 | Media 73,5 en pruebas largas |
| Bienenelfe-Mini FP8 | 11,9 B / 0,65 B | 11,4 GiB | no disponible | Apache 2.0 | no disponible en la informacion |

## Limitaciones y advertencias
- Sesgos conocidos: no se detallan en la model card; al ser un modelo entrenado principalmente en aleman e ingles, su cobertura mas alla de esos idiomas (y de registros no estandar) no esta garantizada.
- Riesgo de alucinacion: la model card no cuantifica tasas de alucinacion; en las pruebas de conocimiento sin thinking el rendimiento en aleman baja a 42,1 % en MMLU-ProX, senal de que las respuestas de conocimiento puro pueden ser poco fiables en configuracion rapida.
- Limitacion de idioma y contexto: solo soporta aleman e ingles de forma declarada; la longitud maxima de contexto no se cuantifica explicitamente en la ficha (RULER llega a ~128 000 tokens, pero la ventana nominal podria ser mayor o igual).
- Restricciones de licencia: Apache 2.0, sin restricciones para uso comercial; deben respetarse las atribuciones correspondientes al modelo base de Aleph Alpha.
- Modo thinking: los niveles `medium` y `high` incrementan la latencia y el consumo de tokens (hasta ~61 440 por respuesta en modo `high`); el modo `none` reduce calidad en tareas de conocimiento y formatos fijos.
- Cuantizacion: aunque la perdida media es inferior a 1 punto, algunas tareas puntuales muestran caida mayor, como GPQA Diamond en aleman (66,8 frente a 69,3 del BF16 original, aunque el resultado del original en la prueba propia fue 69,3 y el publicado 70,1).
- Dependencia de software: el formato NVFP4 con `compressed-tensors` requiere una version reciente de vLLM; no se garantiza su funcionamiento en otros runtimes de inferencia.
- Mediciones del autor: la mayoria de las comparaciones las realizo el propio autor del modelo en 2x RTX 3090, no en un entorno independiente. Algunos IC 95 % cruzan cero (diff de -0,6 a +2,4 en pruebas largas frente a BF16), por lo que no se puede afirmar superioridad estadistica clara frente al original BF16.
- Limitacion de evaluacion: BFCL v4 no se ejecuto en las partes de busqueda web y memoria, y no se aportan datos de uso malicioso o jailbreaks.
- Uso de agentes: el resultado de SWE-bench se midio en un entorno concreto (OpenCode, `aleph-alpha-inference` 4.0.0) y sin acceso a internet; no es extrapolable a cualquier framework de agentes.

## Enlaces
- Hugging Face: https://huggingface.co/kenwaylabs/Bienenelfe-Mini-NVFP4
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Rama BF16 de referencia mencionada en la model card: rama `rl-step2000-bf16`, commit `50bf0e92` (repositorio Aleph Alpha; no hay URL directa en la informacion proporcionada)
- Documentacion de vLLM: no disponible en la informacion proporcionada
- Documentacion de `compressed-tensors`: no disponible en la informacion proporcionada
- Paper o blog de Aleph Alpha sobre Bienenelfe-Mini: no disponible en la informacion proporcionada
- Repositorio o demo adicional de kenwaylabs: no disponible en la informacion proporcionada
