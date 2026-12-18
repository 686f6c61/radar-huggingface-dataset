# MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v4-GGUF

## Resumen

Inkling-2-Distill-Qwen3.5-0.8B-v4-GGUF es un ajuste fino experimental orientado a tool calling y busqueda multi-salto, derivado de Qwen/Qwen3.5-0.8B y publicado por MoAusaf. El modelo se distribuye en formato GGUF (con un archivo Q4_K_M de 522 MB) y esta pensado para entornos de computo en el borde (edge), donde el presupuesto de memoria y latencia es muy limitado.

El entrenamiento combina dos etapas: SFT con LoRA enmascarado por segmentos y GRPO on-policy con recompensas verificables (RLVR), seguido de una fusion WiSE-FT al 50% (0.5 * W_base + 0.5 * W_ft) para conservar la capacidad de seguimiento de instrucciones del modelo base mientras se incorporan las mejoras en llamadas a herramientas. El modelo base Qwen3.5-0.8B aporta arquitectura hibrida con proyecciones Gated DeltaNet recurrentes, que en esta ficha aparecen congeladas durante el SFT.

Su relevancia actual radica en que demuestra que un modelo por debajo de 1B de parametros puede mejorar de forma medible en function calling (BFCL v3 Live Simple: +24,42 puntos sobre el base) y en aritmetica asistida por herramienta (GSM8K: +11,00 puntos), a costa de sacrificar rendimiento en otras tareas como el cumplimiento estricto de instrucciones (IFEval cae de 52,68% a 39,74%). Es, por tanto, un modelo especializado y con compromisos claros, no un reemplazo generalista del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con proyecciones Gated DeltaNet recurrentes (heredada de Qwen3.5-0.8B) |
| Parametros totales | 0,8B (segun el nombre del modelo base; no disponible el desglose exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; el autor reporta Q4_K_M (522 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repositorio de 1,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer hibrido que incorpora proyecciones recurrentes Gated DeltaNet. Durante el SFT de esta variante de 0,8B se congelaron las proyecciones de compuerta Gated DeltaNet, de modo que el ajuste se concentra en las capas de atencion y feed-forward mediante LoRA. El pipeline de entrenamiento tiene dos fases: primero un SFT con LoRA de rango 16 enmascarado por segmentos (1,2 epocas, lr=4e-5), y despues un GRPO on-policy con LoRA de rango 8 (24 actualizaciones activas, lr=6e-6) guiado por 7 verificadores RLVR deterministas. Finalmente, los pesos se fusionan con WiSE-FT a alpha=0,5 (0,5 * W_base + 0,5 * W_ft); el repositorio incluye tambien el artefacto con LoRA completo (alpha=1,0).

Los datos de entrenamiento son un conjunto unificado de trayectorias nativas con etiquetas tools: 850 trayectorias de SFT y 266 escenarios de GRPO. Las fuentes incluyen trayectorias multi-salto de web_search y calc adaptadas de MuSiQue (CC-BY-4.0), function calling contrastivo 1:1 y abstencion ante irrelevancia adaptados de APIGen (CC-BY-4.0) y OASST2 (Apache-2.0), replay de formato verificado por verificador estricto de Tulu-3 (ODC-BY), aritmetica del split de entrenamiento de GSM8K (MIT) y trayectorias de profesor de Inkling-2-Mini (Apache-2.0). El dataset de trayectorias y logs de evaluacion esta publicado como Inkling-2-Edge-Orchestrator-MultiTurn-v2, con 0 solapamientos 13-gram y 8-gram en la evaluacion held-out sobre 3.774 elementos.

## Capacidades

- Generacion de texto conversacional en ingles.
- Function calling y tool use nativo mediante etiquetas tools, con llamadas a web_search y calc.
- Razonamiento multi-salto para busqueda encadenada (multi-hop search).
- Abstencion ante herramientas irrelevantes: el modelo puede declinar invocar una herramienta cuando la peticion no la requiere.
- Aritmetica asistida por herramienta calc con racionales C (mgpu_rechen).
- Modo de razonamiento con etiquetas think, evaluado tanto en modo think como en modo No-Think.
- Razonamiento de varios pasos orientado a agentes de borde (edge orchestrator).
- No se declaran capacidades de vision, audio ni multilingues fuera del ingles.

## Casos de uso

- Agente de busqueda multi-salto en dispositivos de borde: el modelo puede encadenar varias llamadas a web_search para responder preguntas que requieren combinar informacion de varias fuentes, con un rendimiento de 19,20% SubEM en Bamboogle, superior al base (12,80%), en un archivo de 522 MB apto para hardware limitado.
- Orquestador de herramientas en asistentes locales: con 60,08% de AST accuracy en BFCL v3 Live Simple, puede integrarse en pipelines de function calling en aplicaciones de escritorio o moviles donde no es viable desplegar un modelo de mayor tamano.
- Aritmetica verificable en agentes: el modelo delega en la herramienta calc para obtener 47,50% de exact match en GSM8K, lo que lo hace adecuado para asistentes que necesitan calculos exactos y trazables en lugar de aritmetica generada por el propio modelo.
- Filtrado y abstencion en sistemas de tool calling: con 63,33% de abstention accuracy en BFCL v3 Irrelevance, puede usarse como primera capa para decidir si una peticion requiere invocar una herramienta o debe responderse directamente, reduciendo llamadas innecesarias.
- Prototipado rapido de agentes en CPU o GPU integrada: al distribuirse en GGUF Q4_K_M (522 MB), permite iterar sobre disenos de agentes y prompts en portatiles sin GPU dedicada antes de escalar a modelos mayores.
- Evaluacion comparativa de tecnicas de destilacion y RL: el repositorio incluye trayectorias, logs por item y artefactos WiSE-FT 0,5 y 1,0, lo que lo convierte en un banco de pruebas reproducible para investigar SFT enmascarado, GRPO con verificadores y fusion de pesos.
- Runtime C11 de borde: el proyecto asociado exp-edge-gpu-compute incluye un daemon C con endpoints /api/search y /api/calc, pensado para desplegar el modelo junto a las herramientas en el mismo dispositivo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en GGUF Q4_K_M, temperatura 0,0, con el checkpoint WiSE-FT 0,5. N = 1.514 items por ejecucion.

| Benchmark | 0.8B No-Think Base | 0.8B-v3 | 0.8B-v4 (think) | 2B No-Think Base | 2B-v3 | 2B-v4 (think) | 2B-v4 (No-Think) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Bamboogle (N=125, SubEM) | 12,80% | 10,40% | 19,20% | 24,00% | 23,20% | 19,20% | 20,00% |
| Bamboogle (N=125, Token F1) | 5,31% | 8,60% | 12,50% | 8,22% | 16,44% | 12,61% | 9,77% |
| Google FRAMES (N=150, SubEM) | 9,33% | 6,00% | 9,33% | 13,33% | 8,00% | 14,00% | 10,00% |
| BFCL v3 Live Simple (N=258, AST) | 35,66% | 51,94% | 60,08% | 59,69% | 68,99% | 69,38% | 55,43% |
| BFCL v3 Irrelevance (N=240, abstencion) | 94,17% | 63,75% | 63,33% | 90,83% | 74,17% | 74,58% | 91,25% |
| Google IFEval (N=541, Prompt Strict) | 52,68% | 16,82% | 39,74% | 64,88% | 39,93% | 55,08% | 58,78% |
| OpenAI GSM8K (N=200, calc) | 36,50% | 23,50% | 47,50% | 66,00% | 53,50% | 66,00% | 67,50% |
| Media no ponderada 6 benchmarks | 40,19% | 28,73% | 39,86% | 53,12% | 44,63% | 49,71% | 50,49% |

El propio autor senala los compromisos: 0.8B-v4 mejora sobre 0.8B-Base (No-Think) en 3 de 6 benchmarks y empata en 1 (BFCL Live Simple +24,42 puntos, GSM8K +11,00 puntos, Bamboogle +6,40 puntos, FRAMES empatado en 9,33%), pero retrocede en IFEval (52,68% a 39,74%) y en BFCL Irrelevance (94,17% a 63,33%). La media global de 0.8B-v4 (39,86%) es practicamente identica a la del base (40,19%).

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 522 MB; en inferencia con llama.cpp el consumo tipico se situa en torno a 0,7-1,2 GB de memoria total incluyendo contexto, dependiendo de la longitud de la ventana (no hay cifra oficial publicada).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente; tambien es viable en CPU y en GPU integradas.
- Cabe en GPU consumer: si, incluidas GTX 1050 Ti, RTX 3050, RTX 4060 y similares, y en Apple Silicon via Metal.
- Opciones de despliegue: llama.cpp / llama-server (el autor evalua con llama-server chat completions), Ollama y cualquier runtime compatible con GGUF; el repositorio incluye ademas un runtime C11 propio en exp-edge-gpu-compute.
- Latencia y throughput: no disponibles. El autor omite los tiempos de pared porque las ejecuciones de referencia difieren entre 4 y 4,6 veces con una cache de busqueda no fijada, y los artefactos sin script tienen tiempos inconsistentes con el arnes secuencial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Distill-Qwen3.5-0.8B-v4-GGUF | 0,8B | No disponible | Tool calling y multi-hop search | Apache-2.0 | GGUF en Hugging Face; pesos companion en otro repo |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Inkling-2-Distill-Qwen3.5-2B-v4 | 2B | No disponible | Misma receta a mayor escala | Apache-2.0 | Referenciado en la model card |
| Inkling-2-Mini | No disponible | No disponible | Profesor de trayectorias | Apache-2.0 | Referenciado en la model card |

Frente al base Qwen3.5-0.8B, el v4 gana en tool calling y aritmetica con herramienta pero pierde en IFEval e irrelevancia; la media global es equivalente. Frente a la variante de 2B de la misma receta, el 0.8B es mas ligero pero rinde menos en la mayoria de benchmarks (media 39,86% frente a 49,71% en modo think y 50,49% en No-Think del 2B).

## Limitaciones y advertencias

- Modelo experimental: el autor lo describe explicitamente como experimental; no hay garantia de estabilidad en produccion.
- Solo ingles: el campo language declara unicamente en; no se ha validado comportamiento multilingue.
- Retroceso en seguimiento de instrucciones: IFEval cae de 52,68% a 39,74% respecto al base, lo que puede afectar a prompts con formato estricto.
- Retroceso en abstencion de herramientas: BFCL v3 Irrelevance baja de 94,17% a 63,33%, por lo que el modelo puede invocar herramientas cuando no deberia con mas frecuencia que el base.
- Riesgo de alucinacion en busqueda multi-salto: los resultados de Bamboogle (19,20% SubEM) y FRAMES (9,33%) son bajos en terminos absolutos, indicando que las respuestas multi-salto siguen siendo poco fiables.
- Benchmarks no verificados: todos los resultados del model-index tienen verified=false y provienen del propio autor; las ejecuciones de referencia tienen tiempos inconsistentes segun el propio README.
- Longitud de contexto no documentada: no se especifica la ventana maxima, lo que dificulta planificar despliegues con conversaciones largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y los datasets derivados imponen sus propias atribuciones (MuSiQue CC-BY-4.0, APIGen CC-BY-4.0, Tulu-3 ODC-BY, GSM8K MIT, OASST2 Apache-2.0) que conviene revisar antes de redistribuir.
- Dependencia de herramientas externas: las mejoras en GSM8K y Bamboogle se miden con el bucle nativo de herramientas y los endpoints /api/search y /api/calc; sin ese arnes los resultados pueden degradarse.

## Enlaces

- Repositorio GGUF: https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v4-GGUF
- Pesos companion (sin cuantizar): https://huggingface.co/MoAusaf/Inkling-2-Distill-Qwen3.5-0.8B-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Codigo y runtime C11: https://github.com/AusafMo/exp-edge-gpu-compute
- Dataset de trayectorias y logs de evaluacion: https://huggingface.co/datasets/MoAusaf/Inkling-2-Edge-Orchestrator-MultiTurn-v2
