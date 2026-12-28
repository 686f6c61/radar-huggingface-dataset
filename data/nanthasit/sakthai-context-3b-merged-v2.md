# Nanthasit/sakthai-context-3b-merged-v2

## Resumen

SakThai Context 3B Merged v2 es un modelo de generacion de texto de 3.000 millones de parametros, derivado de Qwen/Qwen2.5-3B-Instruct, especializado en tool calling y function calling para agentes. Lo desarrolla Nanthasit (House of Sak) y se distribuye como modelo de pesos completos (full weights), resultado de fusionar el adaptador QLoRA `sakthai-context-3b-tools-sft-v2` sobre el modelo base.

Su interes practico reside en el enfoque: es un ajuste fino orientado a la seleccion y ejecucion de herramientas en un tamano que cabe en GPU de consumo, con evaluacion publicada tanto en un banco propio (SakThai Bench v2) como en el Berkeley Function Calling Leaderboard (BFCL v3). No obstante, la propia model card advierte de que esta version esta marcada como obsoleta y sustituida por `sakthai-context-3b-merged-v8.1`, y que no supera a su modelo base en BFCL v3 cuando este usa su plantilla de chat nativa (84,1 % AST frente a 70,4 %).

El modelo esta entrenado solo en ingles (`en`), con licencia Qwen Research (uso no comercial) y un tamano de repositorio de 6,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (familia Qwen2.5-3B-Instruct), pesos completos fusionados a partir de un adaptador QLoRA r16 |
| Parametros totales | 3B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor indica que la fusion se realizo en fp16; no se listan variantes GGUF publicadas para esta version) |
| Idiomas soportados | en |
| Licencia | Qwen Research License (uso no comercial) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es una fusion de pesos completos (full-weight merge) de `Qwen/Qwen2.5-3B-Instruct` y el adaptador `Nanthasit/sakthai-context-3b-tools-sft-v2`, un QLoRA de rango r16. La fusion se realizo en fp16 sobre CPU en Colab. La arquitectura subyacente es la de Qwen2.5-3B-Instruct, una red transformer densa de 3.000 millones de parametros en formato decoder-only; la model card no aporta mas detalle sobre la configuracion interna.

El ajuste se realizo sobre el dataset `Nanthasit/sakthai-cycle-suite-v1` version 1.4.0, en ingles y con comprobacion de fugas (leak-checked), durante 2 epocas sobre GPU Kaggle T4. La model card no documenta volumen total de tokens, composicion del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con foco declarado en el dominio de herramientas.
- Tool calling y function calling: seleccion de la funcion correcta, generacion de argumentos y llamadas en paralelo.
- Uso orientado a agentes y razonamiento multi-paso con invocacion de herramientas.
- Soporte de "no-call" (detectar cuando no debe invocarse ninguna herramienta), evaluado indirectamente en BFCL v3 y en el banco propio.
- Capacidades multilingues: solo ingles declarado.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Automatizacion de atencion al cliente con agentes: el modelo decide que API invocar (consulta de pedidos, cambios de reserva) y genera los argumentos; su tamano permite desplegarlo en una unica GPU de inferencia con latencia baja por peticion.
- Integracion en pipelines de CI/CD para tareas de orquestacion: dado un esquema de herramientas, selecciona la accion correcta y emite JSON de llamada, lo que permite conectarlo a sistemas de automatizacion de despliegues o gestion de tickets.
- Asistentes internos sobre bases de datos: traduccion de preguntas en lenguaje natural a llamadas a funciones SQL o a endpoints REST definidos en un esquema, aprovechando el entrenamiento especifico en seleccion de herramientas.
- Enrutado de peticiones en sistemas multiherramienta: uso como clasificador/selector de funcion antes de invocar modelos mas grandes, reduciendo coste computacional en arquitecturas de cascada.
- Prototipado de agentes en entornos academicos o de investigacion: licencia Qwen Research apta para uso no comercial, ideal para experimentar con function calling en equipos con GPU de consumo.
- Evaluacion comparativa de tecnicas de ajuste: al publicar el adaptador origen, el dataset y los resultados, sirve como referencia reproducible para estudiar el efecto de QLoRA en tool calling en modelos de 3B.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 88,4 |
| SakThai Bench v2 | Overall Strict | 33,0 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 85,4 |
| BFCL v3 (n=1240) | Non-Live Selection | 93,38 |
| BFCL v3 (n=1240) | Non-Live AST | 70,38 |
| BFCL v3 (n=1240) | Overall AST | 70,65 |

Datos adicionales de la model card: en SakThai Bench v2 (500 muestras) el autor informa de 50,4 % partial y 0 degenerados; en BFCL v3 informe tambien un overall de 87,74 % en seleccion. La correccion del 25 de diciembre de 2026 indica que Qwen2.5-3B-Instruct con su propia plantilla de chat alcanza 84,1 % AST en BFCL v3, frente al 70,4 % de este modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repositorio ocupa 6,2 GB con pesos en fp16, lo que orienta a un minimo en torno a 6-8 GB en fp16 (estimacion orientativa, no declarada por el autor). El autor no publica cuantizaciones GGUF para esta version.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, una GPU de consumo de 8-12 GB o superior seria suficiente en fp16; el entrenamiento se realizo en Kaggle T4.
- Cabe en GPU de consumo: si, segun el tamano del modelo (3B) y los pesos fp16 del repositorio.
- Opciones de despliegue: `transformers` es la libreria declarada; la model card indica compatibilidad con text-generation-inference y endpoints. No se listan recetas de vLLM, llama.cpp ni Ollama para esta version concreta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | BFCL v3 AST | Licencia | Estado |
|---|---|---|---|---|---|
| SakThai Context 3B Merged v2 (este) | 3B | no disponible | 70,4 % non-live | Qwen Research (no comercial) | Obsoleto, sustituido por v8.1 |
| sakthai-context-3b-merged-v8.1 | 3B | no disponible | 86,5 % | Qwen Research (segun familia) | Flagship de la familia, con GGUF |
| sakthai-context-3b-merged-v6 | 3B | no disponible | 77,3 % | Qwen Research (segun familia) | Anterior, con GGUF |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | no disponible | 65,6 % | no disponible | Adapter LoRA, mejor 1.5B |
| Qwen2.5-3B-Instruct (base) | 3B | no disponible | 84,1 % (plantilla nativa) | Qwen Research (no comercial) | Modelo base oficial |

Los datos de la familia proceden de la propia model card del autor; el dato del modelo base corresponde a la correccion publicada el 25 de diciembre de 2026.

## Limitaciones y advertencias

- Version obsoleta: la model card marca explicitamente este modelo como "Deprecated / Superseded" y recomienda `sakthai-context-3b-merged-v8.1`.
- Rendimiento inferior al base: con su plantilla de chat nativa, Qwen2.5-3B-Instruct obtiene 84,1 % AST en BFCL v3 frente a 70,4 % de este modelo. El autor atribuye la diferencia a que las puntuaciones del base se midieron con el prompt SakThai, que penaliza a Qwen en torno a 16 puntos.
- Resultados no verificados: todas las metricas del model-index figuran con `verified: false`.
- Licencia restrictiva: Qwen Research License, solo uso no comercial. La propia model card corrige una version anterior que indicaba Apache 2.0 por error.
- Idioma: entrenado exclusivamente en ingles; no hay soporte multilingue declarado.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen2.5 y de un dataset propio en ingles, hereda los sesgos del modelo base y del dataset de ajuste.
- Riesgo de alucinacion en llamadas a herramientas: el Overall Strict de 33,0 % en SakThai Bench v2 indica una baja tasa de coincidencia exacta con la referencia, aunque la seleccion sea alta (88,4 %).
- Contexto: no se publica la longitud de contexto soportada, lo que limita el diseno de aplicaciones que dependan de ventanas largas.
- Ausencia de cuantizaciones publicadas: a diferencia de las versiones v6 y v8.1, no se ofrece GGUF en esta version, lo que complica el despliegue en CPU o en hardware muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Adaptador de origen: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v2
- Version recomendada: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Dataset de entrenamiento: Nanthasit/sakthai-cycle-suite-v1 (v1.4.0)
- Benchmark propio: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Resultados BFCL y calibracion: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Leaderboard de la familia: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- BFCL v3 (Berkeley Function-Calling Leaderboard): https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Perfil del autor: https://huggingface.co/Nanthasit
