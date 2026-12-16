# Nanthasit/sakthai-context-3b-tools-sft-v1

## Resumen

SakThai Context 3B Tools SFT v1 es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Lo desarrolla el usuario Nanthasit y esta orientado especificamente al tool calling y al function calling, es decir, a que el modelo elija correctamente que herramienta invocar y con que argumentos en entornos agenticos. El adaptador se entrena sobre el dataset Nanthasit/sakthai-cycle-suite-v1 (version v1.1.0), con 5.882 filas de entrenamiento y 529 de validacion, y emplea el formato ChatML con etiquetas tool_call.

El modelo resuelve un problema concreto: los modelos de 3B parametros suelen fallar en la seleccion de herramientas, el formateo de argumentos y la gestion de llamadas paralelas o irrelevantes. Este adaptador mejora esas metricas respecto al Qwen2.5-3B-Instruct original en los benchmarks publicados por el autor, con un incremento de 10,7 puntos porcentuales en seleccion global en BFCL v3 (74,7% a 85,4%) y de 16,4 puntos en la macro de cuatro categorias no-live. Es relevante porque demuestra que un ajuste fino ligero (LoRA de rango 32) sobre un modelo de 3B puede llevar el rendimiento en function calling a niveles competitivos con un coste de computo muy bajo.

El contexto heredado del modelo base es de 32.768 tokens, aunque la model card no lo explicita. El adaptador ocupa 0,3 GB en el repositorio y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 3B (modelo base Qwen2.5-3B-Instruct); adaptador LoRA: r=32, alpha=64, all-linear |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base; no indicada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se entrena y evalua en BF16; el modelo base admite cuantizacion estandar de Qwen2.5) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. El ajuste fino usa LoRA con rango 32, alpha 64, dropout 0,05 y aplicacion all-linear, con tasa de aprendizaje 1e-4 y perdida calculada solo sobre los tokens del asistente (assistant-only loss). El entrenamiento se realizo sobre el dataset sakthai-cycle-suite-v1 v1.1.0, que combina las tareas agentic_tools y edge_function_calling con negativos de irrelevancia ponderados 2x. El conjunto tiene 5.882 filas de entrenamiento y 529 de validacion, y segun el autor excluye todos los prompts de sakthai-bench-v2 para evitar contaminacion.

El mejor checkpoint fue el de la epoca 1.49 (checkpoint-549), con eval_loss de 0,2148, frente a 0,3276 en la epoca 0.50 y 0,2300 en la epoca 0.99. El formato de salida de las llamadas a herramientas es ChatML con etiquetas tool_call, compatible con el formato de bench-v2. No se indica en la informacion disponible si hubo RLHF, DPO u otras fases de alineamiento adicionales mas alla del SFT.

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base Qwen2.5-3B-Instruct.
- Tool calling y function calling en formato ChatML con etiquetas tool_call.
- Seleccion de herramientas con gestion de casos de irrelevancia (cuando no debe invocarse ninguna herramienta).
- Llamadas paralelas y multiples llamadas a herramientas en un mismo turno.
- Razonamiento multi-turno en conversaciones agenticas.
- Manejo de herramientas no vistas durante el entrenamiento (held-out tools), segun la evaluacion del autor.
- Generacion de argumentos estructurados para las herramientas invocadas.
- Capacidades multilingues: no disponibles (no se documentan idiomas soportados).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistentes de atencion al cliente con invocacion de herramientas: el modelo puede decidir cuando consultar una base de datos, crear un ticket o escalar a un humano, con una tasa de seleccion del 96,7% en casos simples segun la evaluacion del autor.
- Automatizacion de flujos agenticos en produccion: integrado como capa de seleccion de herramientas en pipelines de agentes, con soporte de llamadas paralelas (78,0% de seleccion en paralelo en bench-v2).
- Enrutamiento de peticiones en sistemas RAG: el modelo decide si la consulta requiere recuperacion externa o puede responderse directamente, gracias a su manejo de casos de irrelevancia (88,7% en herramientas irrelevantes y 100% en ausencia de herramientas en bench-v2).
- Despliegue en entornos con recursos limitados: al ser un adaptador LoRA de 3B, puede ejecutarse en GPU de consumo o en CPU con cuantizacion del modelo base, lo que lo hace adecuado para edge computing y prototipado rapido.
- Evaluacion y benchmarking de function calling: el adaptador sirve como referencia reproducible para comparar estrategias de SFT en tool calling con el conjunto sakthai-bench-v2 y BFCL v3.
- Generacion de codigo con llamadas a API: el modelo puede emitir llamadas estructuradas a funciones en pipelines de CI/CD o scripts de automatizacion, aunque su rendimiento en generacion de codigo puro no esta documentado.
- Chatbots multi-turno con contexto largo: los 32.768 tokens de contexto heredados permiten mantener conversaciones extensas con historial de llamadas a herramientas.

## Benchmarks y rendimiento

Resultados en sakthai-bench-v2 (500 filas, multiset-selection-v2, BF16):

| Modelo | Overall Sel | Overall Args / Strict | Partial Args | Held-Out Tools (41) | Multi-Turn (164) | Simple Sel / Args | Parallel Sel / Args | Irrel (Tools / No Tools) | Degen |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen2.5-0.5B-Instruct | 61,2% | 14,3% | 23,0% | 48,8% | 70,7% | 40,0% / 15,3% | 40,7% / 13,3% | 90,0% / 100,0% | 0 |
| Nanthasit/sakthai-context-0.5b-merged-v3 | 40,2% | 0,3% | 0,3% | 0,0% | 64,0% | 0,7% / 0,7% | 0,0% / 0,0% | 100,0% / 100,0% | 0 |
| Nanthasit/sakthai-context-0.5b-merged-v4 | 83,2% | 29,3% | 43,0% | 82,9% | 89,6% | 88,7% / 26,7% | 67,3% / 32,0% | 88,0% / 100,0% | 0 |
| Qwen/Qwen2.5-3B-Instruct | 78,8% | 24,7% | 36,5% | 90,2% | 87,2% | 80,0% / 22,0% | 64,7% / 27,3% | 84,7% / 100,0% | 0 |
| Nanthasit/sakthai-context-3b-merged-v1 | 89,0% | 36,7% | 52,3% | 85,4% | 92,7% | 96,7% / 36,0% | 78,0% / 37,3% | 88,7% / 100,0% | 0 |

Resultados en BFCL v3 Non-Live AST + Irrelevance (1.240 filas, BF16):

| Categoria (n) | Qwen2.5-3B-Instruct (Sel / AST) | sakthai-context-3b-merged-v1 (Sel / AST) | Delta (Sel / AST) |
|---|---:|---:|---:|
| simple (400) | 86,0% / 80,8% | 99,0% / 84,5% | +13,0 pp / +3,7 pp |
| multiple (200) | 89,5% / 83,0% | 98,0% / 84,5% | +8,5 pp / +1,5 pp |
| parallel (200) | 49,5% / 43,5% | 84,0% / 56,0% | +34,5 pp / +12,5 pp |
| parallel_multiple (200) | 68,5% / 58,5% | 78,0% / 50,0% | +9,5 pp / -8,5 pp |
| Non-Live AST (macro 4) | 73,4% / 66,4% | 89,8% / 68,8% | +16,4 pp / +2,4 pp |
| irrelevance (240) | 69,6% / 69,6% | 59,6% / 59,6% | -10,0 pp |
| Overall (micro 5, n=1.240) | 74,7% / 69,3% | 85,4% / 69,5% | +10,7 pp / +0,2 pp |

Nota: los resultados publicados corresponden al modelo fusionado (merged-v1), no directamente al adaptador LoRA. El autor no publica resultados especificos del adaptador sin fusionar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en BF16 para el modelo base de 3B mas el adaptador; unos 2-3 GB en cuantizacion de 4 bits.
- GPU recomendadas: A100, H100 o L40S para inferencia en BF16 con throughput alto; RTX 4090 o RTX 3090 para uso en BF16 con margen amplio.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4 bits (RTX 3060, RTX 4060, RTX 4070) y en 12 GB o mas en BF16 (RTX 4070 Ti, RTX 4080).
- Opciones de despliegue: vLLM y TGI para servidores en BF16; llama.cpp y Ollama para cuantizacion GGUF en local; transformers con PEFT para cargar el adaptador sin fusionar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanthasit/sakthai-context-3b-tools-sft-v1 | 3B (LoRA sobre Qwen2.5-3B) | 32.768 tokens (heredado) | Especializado (SFT sobre tool calling) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 tokens | Generico, sin ajuste especifico | Apache 2.0 | Hugging Face |
| Nanthasit/sakthai-context-0.5b-merged-v4 | 0,5B | no disponible | Especializado, version edge | Apache 2.0 | Hugging Face |

El adaptador mejora al Qwen2.5-3B-Instruct original en seleccion de herramientas (89,0% frente a 78,8% en bench-v2; 85,4% frente a 74,7% en BFCL v3 overall), aunque empeora en irrelevancia de BFCL v3 (59,6% frente a 69,6%) y en argumentos estrictos de llamadas paralelas multiples (50,0% frente a 58,5%). Frente a la version edge de 0,5B, el modelo de 3B es claramente superior en argumentos estrictos y llamadas paralelas, a cambio de un mayor coste de inferencia.

## Limitaciones y advertencias

- El adaptador se evalua solo en tool calling y function calling; no hay datos de rendimiento en generacion de texto general, codigo o matematicas.
- Empeora respecto al modelo base en la categoria de irrelevancia de BFCL v3 (-10,0 pp) y en argumentos estrictos de parallel_multiple (-8,5 pp), lo que indica posibles falsos positivos al invocar herramientas cuando no deberia.
- Los benchmarks publicados son del modelo fusionado (merged-v1), no del adaptador LoRA; el rendimiento del adaptador sin fusionar no esta documentado.
- No se documentan idiomas soportados ni sesgos conocidos; al heredar de Qwen2.5, es previsible que el rendimiento fuera del ingles y el chino sea inferior.
- Riesgo de alucinacion en la generacion de argumentos: la tasa de argumentos estrictos es del 36,7% en bench-v2, por lo que en produccion conviene validar los argumentos antes de ejecutar herramientas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un modelo muy reciente y poco validado por la comunidad.
- El adaptador requiere cargar el modelo base Qwen2.5-3B-Instruct por separado; no es un modelo autonomo.

## Enlaces

- Adaptador LoRA: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v1
- Modelo fusionado: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Resultados de evaluacion: https://huggingface.co/datasets/Nanthasit/eval_results
- Script de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-kaggle-notebooks/blob/main/sakthai-3b-v1/train_3b_v1.py
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Version edge 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v4
- Adaptador edge 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v4
