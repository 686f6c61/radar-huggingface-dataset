# Nanthasit/sakthai-context-1.5b-tools-sft-v8

## Resumen

SakThai Context 1.5B — Tool-Calling QLoRA v8 es un adaptador LoRA de la familia SakThai, desarrollado por Nanthasit (House of Sak), especializado en tool calling sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Resuelve el problema de la generacion fiable de llamadas a funciones y la seleccion correcta de herramientas en modelos pequenos de 1.5B parametros, un escenario habitual en despliegues en el borde y entornos con recursos limitados.

El adaptador se entrena mediante QLoRA (cuantizacion 4-bit NF4, rango 16) sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.8.0 en Ingles, con 2 epocas en una unica GPU T4. Es relevante por su publicacion de resultados externos en el Berkeley Function Calling Leaderboard v3 (n=1240) y por su trazabilidad: el propio autor marca el modelo como rechazado y superado por la version v7 de la misma familia.

Al tratarse de un adaptador PEFT de 0.1 GB, no contiene pesos completos: requiere cargar el modelo base Qwen2.5-1.5B-Instruct junto con el adaptador. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen2.5-1.5B-Instruct; entrenamiento QLoRA 4-bit NF4, rango 16 |
| Parametros totales | 1.5B (modelo base); adaptador LoRA no cuantificado individualmente en la informacion disponible |
| Parametros activos | no aplica (arquitectura densa) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso secuencias de 1024 tokens |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; cuantizacion de inferencia no especificada en la informacion disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); libreria peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer denso de 1.5B parametros. El ajuste se realizo con QLoRA en cuantizacion 4-bit NF4 con rango 16, empleando TRL y tecnicas LoRA, RS-LoRA y QLoRA segun los tags del repositorio. El entrenamiento se ejecuto en una unica Kaggle T4 en fp16, con batch size 1x16, longitud de secuencia 1024, 2 epocas, paralelismo x2 y tasa de aprendizaje 2e-4.

El dataset de entrenamiento es Nanthasit/sakthai-cycle-suite-v1 v1.8.0, que incluye todas las pistas de v1.7.0 mas 400 filas de la pista parallel_complete: peticiones multiparte con valores explicitos por parte, orientadas a corregir missing_call, extra_call y value-drift. El autor indica que los datos fueron revisados para evitar contaminacion (leak-checked). No se menciona RLHF ni DPO en la informacion disponible. El resultado de esta version fue inferior a v7 en BFCL v3, y el autor recomienda usar v7 en su lugar para el tamano 1.5B.

## Capacidades

- Generacion de texto conversacional en Ingles.
- Tool calling y function calling: seleccion de funciones y generacion de argumentos estructurados.
- Llamadas paralelas: el entrenamiento incluye la pista parallel_complete (x2), orientada a peticiones que requieren varias llamadas simultaneas.
- Seleccion de herramientas frente a preguntas irrelevantes (la model card reporta un 70.0% en la metrica de irrelevancia de BFCL, aunque advierte que probablemente esta inflada).
- Razonamiento multi-paso limitado, orientado a la planificacion de llamadas a herramientas.
- Capacidades multilingues: unicamente Ingles segun el campo language de la model card.
- No se documentan capacidades de vision, audio ni modo de pensamiento.

## Casos de uso

- Asistentes para API internas: el adaptador selecciona la herramienta correcta y genera los argumentos JSON en un modelo de 1.5B, adecuado para entornos con presupuesto de VRAM minimo.
- Automatizacion de flujos con varias herramientas: la pista de entrenamiento parallel_complete permite resolver peticiones multiparte generando varias llamadas en un solo turno.
- Despliegue en el borde o en dispositivos con GPU de gama baja: al ser un adaptador sobre 1.5B cuantizable, el modelo cabe en GPUs consumer y en CPU con llama.cpp u Ollama tras fusionar y cuantizar.
- Enrutamiento de consultas en pipelines de agentes: el modelo puede decidir si una peticion requiere herramienta o no (aunque la metrica de irrelevancia debe tomarse con cautela).
- Prototipado rapido de agentes conversacionales en Ingles: util para validar disenos de esquemas de herramientas antes de pasar a modelos mayores como 3B-merged-v8.1.
- Clasificacion de intenciones y extraccion de parametros en formularios: el soporte de llamadas estructuradas permite mapear texto libre a campos de una API.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (verificados: false):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 90.4 |
| SakThai Bench v2 | Overall Strict | 31.0 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 90.2 |
| Official BFCL v3 (n=1240) | Non-Live Selection (macro) | 77.12 |
| Official BFCL v3 (n=1240) | Non-Live AST (macro) | 55.31 |
| Official BFCL v3 (n=1240) | Overall AST (micro) | 60.08 |

La model card anade que bench-v2 (500) registra 48.3% partial y 0 degeneraciones, y que BFCL v3 obtiene 77.34 de seleccion global y 70.0 de irrelevancia. El autor advierte que la cifra de irrelevancia esta probablemente inflada por coincidencias entre el dataset de entrenamiento y los prompts de BFCL. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen2.5-1.5B-Instruct en fp16 ocupa aproximadamente 3 GB; en cuantizacion 4-bit ronda los 1-1.5 GB. El adaptador anade un sobrecoste minimo (repositorio de 0.1 GB).
- GPU recomendadas: el entrenamiento se realizo en una Kaggle T4 (16 GB). Para inferencia, cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4070 y superiores.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM en 4-bit.
- Opciones de despliegue: transformers + peft (carga del adaptador), vLLM y TGI tras fusionar el adaptador, llama.cpp y Ollama tras convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | Bench v2 selection | Licencia | Notas |
|---|---|---|---|---|---|---|
| sakthai-context-1.5b-tools-sft-v8 (este) | 1.5B | Adaptador LoRA | 55.3% | 90.4% | Apache 2.0 | Rechazado por el autor |
| sakthai-context-1.5b-tools-sft-v7 | 1.5B | Adaptador LoRA | 65.6% | 90.6% | Apache 2.0 | Recomendado en 1.5B |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos + GGUF | 86.5% | 86.0% | no disponible en la informacion proporcionada | Flagship de la familia |
| sakthai-context-0.5b-merged-v8 | 0.5B | Pesos completos | 47.6% | 84.4% | no disponible en la informacion proporcionada | Ejecutable en ~1 GB |

Dentro de la propia familia, v8 a 1.5B pierde 10.3 puntos de AST frente a v7 (55.3 frente a 65.6) manteniendo practicamente el mismo score de seleccion en bench-v2. No se dispone de comparativas con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo marcado como rechazado y superado por el autor: se recomienda usar sakthai-context-1.5b-tools-sft-v7 en su lugar para el tamano 1.5B.
- Contaminacion probable en la metrica de irrelevancia de BFCL: 19 de los 33 nombres de herramientas del dataset coinciden con funciones de BFCL v3 y 92 preguntas se aproximan a prompts de BFCL. El 70.0% de irrelevancia debe leerse como cota superior.
- Solo Ingles: el campo language declara unicamente en; no hay validacion multilingue documentada.
- Riesgo de alucinacion en argumentos de herramientas: la metrica Overall Strict de bench-v2 (31.0%) indica una proporcion significativa de llamadas con argumentos inexactos.
- Longitud de contexto de entrenamiento limitada a 1024 tokens: sesiones largas o esquemas de herramientas extensos pueden degradar la precision.
- Al ser un adaptador PEFT, no es un modelo autonomo: requiere cargar el modelo base Qwen2.5-1.5B-Instruct y su tokenizador.
- Licencia Apache 2.0 en el adaptador; verificar las condiciones del modelo base Qwen2.5-1.5B-Instruct antes de uso comercial en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- SakThai Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Version recomendada en 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Flagship 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Perfil del autor: https://huggingface.co/Nanthasit
