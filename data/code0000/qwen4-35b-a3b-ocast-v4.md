# Code0000/qwen4-35b-a3b-ocast-v4

## Resumen

OpenCAST v6.2 es un paquete de vectores de control (activation steering) en formato `.ocast` v2, un unico archivo de 17,19 MB con 70 tensores en FP32, publicado por el usuario Code0000 para el modelo base `StillDeadcode/qwen4-35b-a3b-iqr-v4`, un Qwen4 de 35B con arquitectura MoE (35B totales, A3B activos). No es un modelo de pesos: no modifica los pesos base (0 modificaciones) y se aplica en tiempo de inferencia sobre el motor Radiance (versiones 2.7.0 a 2.9.0+) mediante el plugin `opencast.so` del repositorio RadianceOpenCast.

El paquete incorpora mejoras de estabilidad en contexto largo (atenuacion progresiva mas alla de 64k tokens), un detector de bucles en la fase de razonamiento con etiquetas think, y tecnicas de test-time compute basadas en DeepConf (arXiv:2508.15260) con un juez diferencial. Su relevancia actual radica en que permite ajustar el comportamiento del modelo base (reducir "AI slop", fugas de CJK, cortes prematuros de razonamiento) sin reentrenar ni cuantizar de nuevo, y es compatible con cualquier cuantizacion del modelo base (IQ4R, IQ5R, IQ8R, BF16).

La ficha se centra en el paquete de vectores de control y en el modelo base al que acompana, ya que la informacion disponible describe principalmente el bundle y sus resultados comparativos frente al modelo sin steer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete de vectores de control (activation steering) para modelo base MoE Qwen4-35B-A3B; no aplica arquitectura propia |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); el bundle contiene 70 tensores F32 (17,19 MB) |
| Parametros activos | A3B (~3B activos, segun nomenclatura del modelo base) |
| Longitud de contexto | 200k+ tokens (soporte de contexto largo declarado); atenuacion de steering entre 64k y 196.608 tokens |
| Tipos de cuantizacion | Compatible con IQ4R, IQ5R, IQ8R y BF16 del modelo base (el bundle no es especifico de cuantizacion) |
| Idiomas soportados | No disponible (la model card menciona fugas de CJK como metrica, sin lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ocast` v2 (archivo unico de vectores de control); el modelo base se distribuye en formato Radiance `.rad` |

## Arquitectura y entrenamiento

El artefacto es un bundle de activation steering compuesto por 70 tensores en FP32 empaquetados en un unico archivo `.ocast` v2. Se aplica sobre el modelo base Qwen4-35B-A3B (MoE con 35B parametros totales y ~3B activos) mediante el plugin `opencast.so` sobre Radiance 2.7.0-2.9.0+. El steering actua sobre token gates (`g0..g5`) y expertos (`0..7`) del modelo base, con escalado (`alpha_scale`) y atenuacion dependiente de la posicion y de la distancia OOD (`L15`).

Entre las innovaciones tecnicas declaradas destacan: un loop-breaker de residuales periodicos en la fase de razonamiento (con etiquetas think) que sobrescribe `hc_token_gate_pid` con prioridad 200 dentro del plugin, evitando cortes a mitad de frase (0% de falsos positivos hasta 335k+ caracteres); atenuacion smooth de steering mas alla de 64k tokens (1,0x hasta 65.536 tokens, decreciente linealmente hasta 0,25x a 196.608 tokens); y tecnicas de test-time compute basadas en DeepConf (arXiv:2508.15260) con ranking de confianza Top-20 `W=2048`, filtrado de sintaxis/outliers, salida rapida por consenso y juez diferencial semantico. No se dispone de datos sobre el dataset de entrenamiento del modelo base ni sobre el proceso de extraccion de los vectores mas alla de la referencia al repositorio `Code000-211/opencast`.

## Capacidades

- Generacion de texto y razonamiento con modo think (etiquetas think) y control fino de la fase de razonamiento.
- Soporte de tool calling / function calling en JSON (ruta `route_map[2] = [-1, -1, 2]`, con think puro en turnos de tool calling).
- Estabilidad agentica en contexto largo (200k+ tokens) con atenuacion OOD.
- Reduccion de "AI slop" en prosa (de 12% a 4% en WildBench) y de fugas de CJK (de 8% a 4%).
- Test-time compute con DeepConf y juez diferencial para tareas de codigo y matematicas formales.
- Compatibilidad con decodificacion especulativa en arbol (Tree SpecDec) del motor Radiance.
- Capacidades multilingues: no disponibles como lista; solo se reporta la tasa de fuga de CJK como metrica de calidad.

## Casos de uso

- Atencion al cliente automatizada: el modelo base con el bundle mantiene conversaciones multi-turno de hasta 200k+ tokens con steering estable, evitando cortes de razonamiento a mitad de frase gracias al loop-breaker en la fase think.
- Generacion de codigo en produccion: con LiveCodeBench-Hard al 66,7% (0 cortes) y soporte de tool calling en JSON, puede integrarse en pipelines de CI/CD para generacion y revision de parches con menor tasa de ramas desperdiciadas (-18,4% tokens por rama).
- Agentes autonomos de varios pasos: la ruta de tool calling con think puro y la atenuacion OOD permiten sesiones agenticas largas sin degradacion del steering mas alla de 64k tokens.
- Asistentes de escritura tecnica: la reduccion de "AI slop" (3x menos en WildBench) y de fugas de CJK hace al modelo adecuado para generar documentacion y prosa tecnica en castellano o ingles con menos artefactos.
- Evaluacion y benchmarking interno: el harness de DeepConf con juez diferencial permite generar respuestas de alta confianza para tareas de matematicas formales y codigo sin reentrenar el modelo base.
- Despliegue sobre cuantizaciones existentes: al no ser especifico de cuantizacion, el bundle se puede aplicar sobre IQ4R, IQ5R, IQ8R o BF16 del Qwen4-35B-A3B sin re-cuantizar, facilitando entornos con restricciones de VRAM.
- Investigacion en interpretabilidad y steering: los 70 tensores F32 y la pipeline de extraccion publica en `Code000-211/opencast` sirven como base para experimentos de activation steering reproducibles.

## Benchmarks y rendimiento

Resultados declarados en la model card (32.768 tokens, temp = 1.0, top_p = 0.95, top_k = 20, Tree SpecDec):

| Split / Metrica | Stock 32k | Stock + 3-Stream TTC | OpenCAST v6.1 / v6.2 |
| --- | ---: | ---: | ---: |
| LiveCodeBench-Hard (30t) | 43,3% (11 cortes) | 46,7% (68,8k tok/tarea) | 66,7% (0 cortes, -18,4% tok/rama) |
| LiveCodeBench-Hard completados (n=19) | 68,4% | — | 89,5% (+21,1 pp) |
| Unseen 130p Macro | 75,41% | — | 77,03% (+1,62 pp, 0 cortes) |
| Unseen GPQA / IFEval | 92,0% / — | — | 96,0% / 92,0% |
| Unseen CJK Leak Rate | 8,0% | — | 4,0% (-50%) |
| Core 300p Macro (hardened) | 73,98% (8 cortes) | — | 74,44% (1 corte) |
| Core IFEval / BFCL | 84,0% / 76,0% | — | 87,7% / 78,0% (98% JSON) |
| Core WildBench AI Slop | 12,0% | — | 4,0% (3x menos slop) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Qwen4-35B-A3B y de la cuantizacion elegida (IQ4R, IQ5R, IQ8R o BF16). El bundle anade solo 17,19 MB en FP32.
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo base de 35B MoE con ~3B activos es compatible con GPUs de datacenter (A100, H100) y, segun cuantizacion, con GPUs consumer de gama alta.
- Cabe en GPU consumer: no disponible como dato explicito; depende de la cuantizacion del modelo base.
- Opciones de despliegue: motor Radiance 2.7.0-2.9.0+ con el plugin `opencast.so` (compilado con `-DCMAKE_BUILD_TYPE=Release`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LiveCodeBench-Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B stock (base) | 35B (A3B) | 32k en benchmarks | 43,3% | Apache-2.0 (segun bundle) | Hugging Face |
| Qwen4-35B-A3B + 3-Stream TTC | 35B (A3B) | 32k | 46,7% | Apache-2.0 (segun bundle) | Hugging Face |
| Qwen4-35B-A3B + OpenCAST v6.2 | 35B (A3B) | 200k+ | 66,7% | Apache-2.0 | Hugging Face (Code0000) |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada; la unica comparacion disponible es frente al propio modelo base con y sin test-time compute.

## Limitaciones y advertencias

- Dependencia fuerte del motor Radiance (2.7.0-2.9.0+) y del plugin `opencast.so` v6.2.2+; no es un artefacto autonomo ni funciona en otros motores de inferencia.
- El bundle no se puede evaluar sin el modelo base `StillDeadcode/qwen4-35b-a3b-iqr-v4` y sin la cuantizacion correspondiente.
- Las metricas de benchmarks son las declaradas por el autor en la model card; no se han verificado de forma independiente.
- La atenuacion de steering mas alla de 64k tokens (hasta 0,25x a 196.608 tokens) implica que el efecto del control se reduce en contextos muy largos.
- Riesgo de alucinacion: no se reportan tasas especificas; el modelo base es un LLM y mantiene el riesgo habitual.
- Sesgos conocidos: no disponibles; solo se reporta la tasa de fuga de CJK (4% tras el bundle) como indicador de mezcla de idiomas.
- Restricciones de licencia: Apache-2.0, permite uso comercial segun los terminos de la licencia; verificar la licencia del modelo base por separado.
- El paquete incluye logica especifica de etiquetas think y de tool calling en JSON; cambios en el prompt o en el formato de tool calling pueden alterar el comportamiento esperado.

## Enlaces

- Hugging Face: https://huggingface.co/Code0000/qwen4-35b-a3b-ocast-v4
- Modelo base: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iqr-v4
- Repositorio RadianceOpenCast: https://github.com/Code000-211/RadianceOpenCast
- Repositorio OpenCAST (pipeline y harness): https://github.com/Code000-211/opencast
- Paper DeepConf: arXiv:2508.15260
