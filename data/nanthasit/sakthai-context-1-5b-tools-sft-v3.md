# Nanthasit/sakthai-context-1.5b-tools-sft-v3

## Resumen
SakThai Context 1.5B Tools SFT v3 es un adaptador LoRA para generacion de texto orientado a tool calling, desarrollado por Nanthasit (House of Sak). Se construye sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, con 1.500 millones de parametros y un enfoque especifico en la seleccion e invocacion de herramientas (function calling) en ingles.

El modelo resuelve el problema de integrar modelos pequenos en pipelines de agentes y automatizacion de herramientas con requisitos de hardware reducidos, manteniendo una tasa alta de seleccion correcta de funciones. Es relevante porque demuestra que un adaptador de 0,1 GB sobre un modelo de 1,5B puede alcanzar metricas competitivas (BFCL v3 Non-Live Selection 90,88) en tareas de tool calling sin necesidad de modelos de mayor tamano.

Segun la model card, esta version v3 esta marcada como obsoleta/superada por sakthai-context-1.5b-tools-sft-v7, por lo que debe considerarse para evaluacion o reproduccion, no como la recomendacion principal de la familia.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5 (transformer decoder-only) con adaptador LoRA/QLoRA (r16, 4-bit NF4) |
| Parametros totales | 1.500 millones (modelo base) + adaptador LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso seq 1024) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante entrenamiento; cuantizacion de inferencia no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (tamano del repo: 0,1 GB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parametros. Sobre el se aplica un ajuste fino supervisado (SFT) mediante QLoRA en precision 4-bit NF4 con rango r16, usando las librerias TRL y PEFT. El entrenamiento se realizo en Kaggle T4 con computo fp16, tamano de batch 1x16, longitud de secuencia 1024, 2 epocas y tasa de aprendizaje 2e-4.

El dataset utilizado es Nanthasit/sakthai-cycle-suite-v1 v1.4.0, en ingles y sometido a verificacion de fugas (leak-checked). Segun la model card, esta version reemplaza al modelo legado contaminado sakthai-context-1.5b-merged (0% strict). No se dispone de informacion sobre procesos de RLHF o DPO ni sobre composicion detallada del dataset.

## Capacidades
- Generacion de texto en ingles con formato conversacional.
- Tool calling / function calling: seleccion de herramientas y generacion de argumentos.
- Soporte de llamadas paralelas a herramientas (la familia destaca en parallel calls, aunque no se detalla para esta version concreta).
- Respuestas de irrelevancia (no-call) en el benchmark BFCL v3.
- Razonamiento multi-paso orientado a agentes (inferido del uso de tool calling como base).
- No se declara soporte de vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Agentes de automatizacion de APIs: el modelo selecciona la funcion adecuada entre un conjunto de herramientas y genera los argumentos, integrable en orquestadores tipo LangChain o similares.
- Asistentes de soporte tecnico con acceso a herramientas: puede decidir cuando invocar una herramienta (por ejemplo, consulta de estado) y cuando responder directamente, gracias a su capacidad de manejar preguntas irrelevantes.
- Pipelines de CI/CD con automatizacion de tareas: un adaptador pequeno (0,1 GB) sobre 1.5B permite ejecutarse en infraestructura limitada para decidir acciones sobre repositorios o despliegues.
- Enrutamiento de consultas en sistemas multiagente: clasificar la intencion del usuario y seleccionar la herramienta o subagente correspondiente.
- Prototipado rapido de function calling en entornos de desarrollo con GPU consumer, al requerir pocos recursos.
- Evaluacion y comparacion de estrategias de QLoRA: util como referencia reproducible por su configuracion documentada (r16, NF4, 2 epocas, seq 1024).
- Generacion de llamadas estructuradas en asistentes de voz o chat de bajo coste, donde la latencia y el uso de memoria son criticos.

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados):

| Benchmark / metrica | Valor |
|---|---|
| SakThai Bench v2 — Overall Selection | 90,2 |
| SakThai Bench v2 — Overall Strict / Args | 31,7 |
| SakThai Bench v2 — Partial Arguments | 47,5 |
| SakThai Bench v2 — Held-Out Tools (n=41) | 85,4 |
| BFCL v3 Non-Live Selection | 90,88 |
| BFCL v3 Non-Live AST | 61,38 |
| BFCL v3 Overall Selection | 85,32 |
| BFCL v3 Overall AST | 61,69 |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware
- VRAM estimada para inferencia: el adaptador ocupa 0,1 GB; el modelo base Qwen2.5-1.5B-Instruct requiere aproximadamente 3 GB en fp16 y alrededor de 1-2 GB con cuantizacion de 4 bits (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM; entrenamiento documentado en Kaggle T4.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o similares.
- Opciones de despliegue: PEFT con Transformers; para inferencia cuantizada, llama.cpp u Ollama tras fusionar el adaptador con el modelo base (no se documenta soporte directo de vLLM o TGI en la informacion disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sakthai-context-1.5b-tools-sft-v3 (este) | 1.5B | LoRA adapter | 61,4% | 90,2% | Apache 2.0 | Publico en HF |
| sakthai-context-1.5b-tools-sft-v7 | 1.5B | LoRA adapter | 65,6% | 90,6% | Apache 2.0 | Publico en HF (recomendado por el autor) |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos + GGUF | 86,5% | 86,0% | Apache 2.0 | Publico en HF (flagship) |
| sakthai-context-0.5b-merged-v8 | 0.5B | Pesos completos | 47,6% | 84,4% | Apache 2.0 | Publico en HF (edge) |

La comparativa detallada con modelos externos de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Version obsoleta: la model card indica explicitamente que v3 esta superada por sakthai-context-1.5b-tools-sft-v7.
- Precision de argumentos baja: Overall Strict 31,7% y Partial Arguments 47,5%, lo que indica que aunque selecciona bien la funcion, los argumentos generados fallan con frecuencia.
- Solo ingles: no se declara soporte multilingue.
- Posibles sesgos y alucinaciones no documentados; al ser un modelo de 1.5B, la generacion libre puede degradar la calidad respecto a modelos mayores.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben cumplirse las condiciones de atribucion del modelo base Qwen2.5-1.5B-Instruct.
- Requiere cargar el adaptador PEFT junto con el modelo base; el despliegue directo como pesos completos no esta documentado.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma externa.

## Enlaces
- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Version recomendada: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Flagship de la familia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Version edge: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Perfil del autor: https://huggingface.co/Nanthasit
