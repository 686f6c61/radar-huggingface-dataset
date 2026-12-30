# Nanthasit/sakthai-context-0.5b-tools-sft-v5

## Resumen

SakThai Context 0.5B Tools SFT v5 es un adaptador LoRA de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, orientado especificamente a tool calling y function calling en agentes en ingles. Lo desarrolla el autor usuario de Hugging Face Nanthasit, dentro del proyecto que la propia model card denomina "House of Sak" / "Sak 6-Stage Growth Cycle". Con apenas 0,5B parametros en el modelo base, el adaptador ocupa unos 0,1 GB en el repositorio, lo que lo convierte en un candidato para despliegue en el borde (edge) y entornos con recursos minimos.

El modelo resuelve el problema de dotar a un LLM pequeno de capacidades fiables de seleccion y generacion de llamadas a herramientas, un requisito habitual en pipelines de agentes. Su relevancia actual es menor, ya que la propia model card lo marca como **deprecated / superseded** por versiones posteriores de la misma familia (v8, v9, v10), pero sigue siendo un ejemplo util de SFT con LoRA/rsLoRA sobre Qwen2.5-0.5B-Instruct.

El entrenamiento se realizo con TRL sobre el dataset Nanthasit/sakthai-cycle-suite-v1 (v1.4.0, solo ingles, con comprobacion de fugas de datos) y se evaluo con Nanthasit/sakthai-bench-v2 y con BFCL v3 (Berkeley Function Calling Leaderboard). Los datos de idioma aparecen como "en" en el README, aunque la informacion de la API indica "no disponibles".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5) con adaptador LoRA/rsLoRA (PEFT) |
| Parametros totales | 0,5B en el modelo base Qwen/Qwen2.5-0.5B-Instruct; tamano del repositorio 0,1 GB |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; no se detallan cuantizaciones) |
| Idiomas soportados | ingles (segun la model card: `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA con rsLoRA (`r=16`, `lora_alpha=32`, `lora_dropout=0.05`) aplicado sobre las 7 proyecciones lineales de atencion y MLP de Qwen/Qwen2.5-0.5B-Instruct. El ajuste se hizo con TRL usando `completion_only_loss=True` y paridad ChatML mediante `sakthai_render.py` (500/500 comprobaciones), seleccionando el mejor checkpoint por `eval_mean_token_accuracy` sobre 2 epocas.

El dataset de entrenamiento es Nanthasit/sakthai-cycle-suite-v1 en su version v1.4.0, solo en ingles, decontaminado, con ausencia de fuga entre train y validacion y sin fuga con los benchmarks. Incluye las porciones `agentic_tools` y un suplemento `edge_function_calling` comprobado frente a fugas. No se detalla el numero exacto de tokens de entrenamiento ni el uso de RLHF o DPO (el metodo indicado es SFT). El adaptador se distribuye sin fusionar con el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling: seleccion de herramientas y generacion de argumentos.
- Evaluado especificamente en tareas de agente y seleccion de funciones (bench-v2 y BFCL v3).
- Soporte de llamadas en paralelo (se menciona "Parallel Sel" en la model card).
- Capacidad de responder en escenarios de irrelevancia / no-call (BFCL no-call), aunque con rendimiento inferior al modelo flagship de la familia.
- Idiomas: ingles; el README limita explicitamente el entrenamiento a ingles.
- No se documentan capacidades de vision, audio, thinking mode ni rag nativo.

## Casos de uso

- Enrutado de llamadas a herramientas en agentes de bajo coste: dado un prompt y un conjunto de funciones, el modelo selecciona la herramienta y genera los argumentos; util por su tamano (~0,5B) en entornos con presupuesto de computo reducido.
- Despliegue en el borde (edge) o en dispositivos con poca memoria: al ser un adaptador pequeno sobre 0,5B, puede ejecutarse en CPU o GPU modestas en aplicaciones donde la latencia importa mas que la precision perfecta en argumentos.
- Prototipado rapido de pipelines de function calling: permite iterar sobre esquemas de funciones y prompts antes de migrar a un modelo de mayor tamano de la misma familia.
- Evaluacion comparativa de tecnicas LoRA/rsLoRA: sirve como referencia reproducible de SFT con TRL sobre Qwen2.5-0.5B-Instruct para estudiar el efecto de la decontaminacion y la loss solo sobre la completacion.
- Tareas de seleccion de herramienta en entornos de investigacion: los resultados de bench-v2 (86,0% selection) permiten comparar metodos de seleccion de herramientas en modelos pequenos.
- Integracion en demos academicas de agentes: con BFCL v3 Non-Live Selection 77,12%, es adecuado para demostraciones donde no sea critico el ajuste exacto de argumentos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros) en el model-index:

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (multiset-selection-v2) | Overall Selection | 86,0 |
| SakThai Bench v2 | Overall Strict / Args | 35,7 |
| SakThai Bench v2 | Partial Arguments | 47,0 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 85,4 |
| BFCL v3 (Non-Live AST + Irrelevance, n=1240) | Non-Live Selection | 77,12 |
| BFCL v3 | Non-Live AST | 46,25 |
| BFCL v3 | Overall AST | 49,03 |

Nota: los valores `verified` figuran como `false`, es decir, no hay verificacion independiente. Los resultados en generacion estricta de argumentos (35,7%) son muy inferiores a los de seleccion (86,0%), lo que refleja la limitacion del modelo de 0,5B para producir argumentos exactos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano del modelo base (0,5B) y del adaptador (0,1 GB), el requisito es muy bajo y se puede ejecutar en CPU.
- GPU recomendadas: no se indican; el modelo es compatible con GPU consumer modestas (p. ej., NVIDIA GTX/RTX de gama baja) al ser un adaptador de 0,5B.
- Si cabe en GPU consumer: si, aunque no se especifican modelos concretos en la informacion.
- Opciones de despliegue: no se listan explicitamente (formato PEFT/safetensors; el despliegue habitual seria cargar el modelo base con PEFT, o fusionar el adaptador para usar despues con llama.cpp, Ollama, vLLM o TGI, pero esto no aparece en la informacion proporcionada).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | Licencia | Estado |
|---|---|---|---|---|---|---|
| sakthai-context-0.5b-tools-sft-v5 (este) | 0,5B | Adaptador LoRA | 46,25% | 86,0% | Apache 2.0 | Deprecated |
| sakthai-context-0.5b-tools-sft-v8 | 0,5B | Adaptador | 47,6% | 84,4% | Apache 2.0 | Recomendado 0,5B |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos fusionados | 47,6% | 84,4% | Apache 2.0 | Recomendado 0,5B |
| sakthai-context-0.5b-tools-sft-v10 | 0,5B | Adaptador | 44,4% | 83,6% | Apache 2.0 | Rechazado en 0,5B |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adaptador | 65,6% | 90,6% | Apache 2.0 | Recomendado 1,5B |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos fusionados | 86,5% | 86,0% | Apache 2.0 | Flagship |

Los comparables de referencia son las versiones mas recientes de la misma familia SakThai. El modelo v5 queda por detras de v8 en AST (46,25% frente a 47,6%), aunque v5 tiene un selection ligeramente superior en bench-v2 (86,0% frente a 84,4%). No se dispone de comparativa con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como **deprecated / superseded** por el propio autor: se recomienda usar sakthai-context-0.5b-tools-sft-v8 o sakthai-context-0.5b-merged-v8.
- Rendimiento bajo en generacion estricta de argumentos (35,7% en bench-v2; 46,25% en BFCL v3 AST), por lo que no es fiable para ejecucion directa de llamadas sin validacion.
- Idioma limitado a ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion en nombres de herramientas, argumentos o parametros, comun en modelos de muy bajo tamano; el selection de 77,12% en BFCL indica margen de error considerable.
- Todos los resultados de benchmarks estan autoinformados y marcados como no verificados.
- Al ser un adaptador PEFT, requiere cargar el modelo base Qwen/Qwen2.5-0.5B-Instruct y aplicar el adaptador; no es un modelo autonomo.
- Licencia Apache 2.0: permite uso comercial, aunque conviene revisar las condiciones del modelo base.
- No se documenta la longitud de contexto soportada ni restricciones de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard (Space): https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
