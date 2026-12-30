# Nanthasit/sakthai-context-3b-tools-sft-v4

## Resumen
SakThai Context 3B — Tool-Calling QLoRA v4 es un adaptador LoRA (no un modelo completo) desarrollado por Nanthasit (House of Sak) sobre la base de Qwen/Qwen2.5-3B-Instruct. El objetivo del modelo es la generación de llamadas a herramientas (tool calling / function calling) en inglés sobre un transformer de 3.000 millones de parámetros. Pertenece a la familia SakThai, que agrupa adaptadores y pesos completos derivados de Qwen2.5 para distintos tamaños (0,5B, 1,5B y 3B).

El modelo se ha entrenado con QLoRA (cuantización 4-bit NF4, rango 16) sobre el conjunto de datos Nanthasit/sakthai-cycle-suite-v1 v1.6.0, con un único GPU T4 y 2 épocas. El adaptador ocupa aproximadamente 0,1 GB en el repositorio, por lo que el despliegue real requiere cargar Qwen2.5-3B-Instruct y aplicar el adaptador con PEFT.

El propio autor lo marca como obsoleto ("deprecated / superseded") y recomienda la versión v6 del mismo adaptador, así como el modelo de pesos completos sakthai-context-3b-merged-v8.1 para producción. Además, la model card admite que no supera a su modelo base en BFCL v3 cuando se usa la plantilla de chat correcta del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), adaptador LoRA/QLoRA sobre pesos base |
| Parametros totales | 3.000 millones (base Qwen2.5-3B-Instruct); adaptador LoRA adicional de rango 16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-3B-Instruct, no declarada en la ficha) |
| Tipos de cuantizacion | Adaptador LoRA; base susceptible de cuantización (4-bit NF4 usada en entrenamiento QLoRA) |
| Idiomas soportados | Inglés (en) |
| Licencia | Qwen Research License (uso no comercial); la ficha corrige una mención previa a Apache 2.0 como error |
| Formato de pesos | safetensors (repositorio PEFT, ~0,1 GB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only estándar de 3B parámetros propiedad de Alibaba Cloud. Sobre él se ha aplicado un adaptador LoRA entrenado mediante QLoRA con cuantización 4-bit NF4 y rango 16, usando la librería TRL y la técnica de supervised fine-tuning (SFT). No hay mezcla de expertos ni innovaciones de atención más allá de las que ya incorpora la base Qwen2.5.

El entrenamiento se realizó en una única GPU Kaggle T4 con precisión fp16, batch efectivo 1×16, longitud de secuencia 1024 y 2 épocas, con learning rate 2e-4. Se usó el dataset Nanthasit/sakthai-cycle-suite-v1 v1.6.0, que incluye repeticiones específicas de categorías "parallel ×2", "irrelevance_no_tool ×2" e "irrelevance_near_miss ×2". Según las métricas declaradas por el autor: duración total 5 h 46 min, train_loss 0.686, eval token-accuracy 0.918, 0 NaN y 0 filtraciones detectadas por su pipeline de leak-check. No se documenta uso de RLHF ni DPO.

## Capacidades
- Generación de texto y conversación multirretorno en inglés.
- Tool calling / function calling: selección de herramientas y generación de argumentos estructurados.
- Generación de llamadas paralelas (tracks "parallel" con repetición ×2 en entrenamiento).
- Detección de preguntas irrelevantes o "sin herramienta" (tracks irrelevance_no_tool e irrelevance_near_miss).
- Generalización a herramientas no vistas durante el entrenamiento (held-out tools, 41 casos evaluados).
- Integración con pipelines PEFT sobre Qwen2.5-3B-Instruct.
- No se documentan capacidades de visión, audio, razonamiento extendido ni etiquetas think.

## Casos de uso
- Agentes de automatización de tareas: el adaptador puede decidir qué función invocar dentro de un agente con múltiples herramientas expuestas, usando el formato tool calling de Qwen.
- Sistemas de enrutamiento de consultas (query routing): dado un mensaje de usuario, clasificar si requiere llamada a herramienta o respuesta directa, aprovechando el training en irrelevance_no_tool.
- Prototipado rápido en entornos con GPU limitada (T4, RTX 3060/4060): el adaptador añade ~0,1 GB al modelo base y se entrena o despliega con PEFT en una sola GPU consumer.
- Asistente conversacional con herramientas externas: integración en chatbots que consultan APIs (clima, búsqueda, bases de datos) usando el chat template de la familia SakThai.
- Evaluación de agentes en entornos de desarrollo: útil como adaptador de referencia para comparar configuraciones contra BFCL v3 y sakthai-bench-v2.
- Generación de llamadas paralelas en pipelines con varias acciones independientes (por ejemplo, consultar varios endpoints en un mismo turno).
- Base para investigación sobre fine-tuning de bajo rango en modelos de 3B para tool calling, con métricas de referencia internas del autor.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Verificado |
|---|---|---|---|
| SakThai Bench v2 | Overall Selection | 90,6 | No |
| SakThai Bench v2 | Overall Strict | 34,3 | No |
| SakThai Bench v2 | Held-Out Tools (n=41) | 92,7 | No |
| BFCL v3 (n=1240) | Non-Live Selection | 93,31 | No |
| BFCL v3 (n=1240) | Non-Live AST | 73,81 | No |
| BFCL v3 (n=1240) | Overall AST | 75,4 | No |
| BFCL v3 (n=1240) | Irrelevance | 73,33 | No |

Datos declarados por el autor (no verificados). La model card aclara que la puntuación de irrelevance está probablemente inflada por contaminación del track irrelevance_near_miss del dataset de entrenamiento (19 de 33 nombres de herramientas coinciden con funciones de BFCL v3). También aclara que, con la plantilla de chat propia del modelo base, Qwen2.5-3B-Instruct obtiene 84,1% AST frente al 73,8% de este adaptador, es decir, no supera a su base en BFCL v3.

## Requisitos de hardware
- VRAM estimada (inferencia): el adaptador añade ~0,1 GB; el modelo base Qwen2.5-3B-Instruct en fp16 requiere aproximadamente 6-7 GB de VRAM; en cuantización 4-bit puede reducirse a ~2-3 GB. Estos valores son estimaciones estándar para un modelo de 3B y no están declarados en la ficha.
- GPU recomendadas: T4 (usada en entrenamiento), RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB, A10, A100, H100.
- Cabe en consumer GPU: sí, en RTX 3060 12 GB o superiores en fp16; en RTX 3060 6 GB o similar si se cuantiza la base a 4-bit.
- Opciones de despliegue: PEFT + transformers, vLLM (con carga de adaptadores LoRA), TGI, llama.cpp (solo si se fusiona el adaptador con la base y se convierte a GGUF). El repositorio actual no distribuye GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.
- Entrenamiento: una sola T4 en ~5 h 46 min según la model card.

## Comparativa con modelos similares

| Modelo | Tamano | Formato | BFCL v3 Non-Live AST | bench-v2 selection | Licencia |
|---|---|---|---|---|---|
| sakthai-context-3b-tools-sft-v4 (este) | 3B | LoRA adapter | 73,8% | 90,6% | Qwen Research (no comercial) |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos + GGUF | 86,5% | 86,0% | Qwen Research (no comercial) |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | LoRA adapter | 65,6% | 90,6% | Qwen Research (no comercial) |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6% | 84,4% | Qwen Research (no comercial) |
| Qwen/Qwen2.5-3B-Instruct (base) | 3B | Pesos completos | 84,1% (con su plantilla) | no disponible | Qwen Research (no comercial) |

Los cuatro modelos de la familia SakThai proceden de la tabla recomendada por el autor en la model card. El modelo base supera al adaptador en BFCL v3 AST cuando se evalúa con su propia plantilla.

## Limitaciones y advertencias
- Licencia Qwen Research License: uso exclusivamente no comercial. La model card corrige explícitamente una mención anterior a Apache 2.0 como error.
- El autor marca este adaptador como obsoleto ("deprecated / superseded") y recomienda sakthai-context-3b-tools-sft-v6.
- La puntuación de irrelevance en BFCL v3 (73,33%) está probablemente inflada por contaminación del dataset de entrenamiento; el autor recomienda tratarla como cota superior.
- El modelo no supera a su base Qwen2.5-3B-Instruct en BFCL v3 AST con la plantilla de chat correcta del base (73,8% frente a 84,1%).
- Overall Strict de 34,3% en SakThai Bench v2: la generación exacta de argumentos es significativamente más débil que la selección de herramienta.
- Solo inglés; no se ha validado en otros idiomas pese a que el nombre "SakThai" pueda sugerir cobertura multilingüe.
- Riesgo de alucinación en llamadas a funciones y argumentos no documentados; el modelo está entrenado para formatos específicos y puede degradar con plantillas de chat distintas a las de Qwen2.5.
- Adaptador LoRA: requiere siempre el modelo base Qwen2.5-3B-Instruct; no es autónomo.
- Tamaño del repositorio ~0,1 GB; no incluye pesos completos ni GGUF listos para llama.cpp.
- No se han publicado evaluaciones de sesgos ni de robustez adversarial.

## Enlaces
- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Dataset de evaluación: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Versión recomendada del adaptador: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v6
- Pesos completos recomendados: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Perfil del autor: https://huggingface.co/Nanthasit
