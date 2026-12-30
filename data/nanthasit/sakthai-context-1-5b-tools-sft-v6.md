# Nanthasit/sakthai-context-1.5b-tools-sft-v6

## Resumen

SakThai Context 1.5B Tools SFT v6 es un adaptador LoRA para tool calling entrenado por Nanthasit (House of Sak) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. El adaptador se ha ajustado con QLoRA (4 bits NF4, rango 16) sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.6.0, en una única GPU T4 de Kaggle con precisión fp16, batch 1x16 y longitud de secuencia 1024.

El objetivo del modelo es mejorar la selección y generación de llamadas a funciones con un modelo pequeño de 1.5B parámetros, incorporando datos de "irrelevance near-miss" para reducir llamadas alucinadas cuando existe una función tentadora en el dominio pero la respuesta correcta es texto. El autor declara 88.8 % de selección en SakThai Bench v2 y 57.81 % de AST en BFCL v3 Non-Live, aunque la propia model card califica el modelo como obsoleto y recomienda usar la versión v7.

Su relevancia radica en que permite desplegar tool calling en hardware muy modesto (incluso consumer) y sirve como referencia para evaluar el efecto de datos de irrelevancia en modelos de 1.5B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct) con adaptador LoRA (QLoRA 4-bit NF4, r=16) |
| Parametros totales | 1.5B (sobre el modelo base; parametros del adaptador no disponibles) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base) |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA); tamano del repo 0.1 GB |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA sobre Qwen/Qwen2.5-1.5B-Instruct. El entrenamiento se realizó con trl y PEFT usando QLoRA en 4 bits NF4 con rango 16, en una GPU T4, fp16, batch 1x16 y secuencia de 1024 tokens durante 2 épocas, con learning rate 2e-4 y doble pasada (parallel x2) sobre las pistas del dataset sakthai-cycle-suite-v1 v1.6.0.

La novedad de la versión v6 frente a la v5 es la incorporación de la pista `irrelevance_near_miss` (600 filas: existe una función tentadora del dominio, pero el asistente debe responder en texto) con factor x2, además de la pista no-tool también a x2. El entrenamiento duró 3 h 09 min, con train_loss 0.727, eval token-acc 0.909, 0 valores NaN y 0 fugas detectadas (leak-checked). No se indica uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling / function calling: selección de herramienta y generación de argumentos en formato de función.
- Manejo de preguntas irrelevantes (sin herramienta) para evitar llamadas alucinadas, gracias a la pista `irrelevance_near_miss`.
- Llamadas paralelas (el autor indica parallel x2 en el entrenamiento).
- Integración con el stack PEFT/TRL para adaptadores y con el modelo base Qwen2.5-1.5B-Instruct.
- Capacidades multilingües: no disponibles (solo inglés declarado).
- No se declaran capacidades de visión, audio ni modo thinking.

## Casos de uso

- Enrutado de herramientas en asistentes ligeros: el adaptador decide qué función invocar y con qué argumentos en un modelo de 1.5B, adecuado para entornos con poca VRAM donde no cabe un modelo mayor.
- Agentes de bajo coste en edge: al ocupar el repositorio 0.1 GB como adaptador y poder ejecutarse sobre el base 1.5B, se puede desplegar en GPUs consumer para flujos de automatización simples.
- Filtrado de falsos positivos en invocación de funciones: la pista de irrelevancia permite que el modelo devuelva texto en lugar de llamar a una función cuando la consulta no la requiere, reduciendo errores en producción.
- Evaluación de pipelines de tool calling: puede usarse como referencia para comparar enfoques de datos (near-miss, no-tool) frente a otros adaptadores de la misma familia.
- Prototipado de asistentes conversacionales en inglés: con contexto conversacional y llamadas a función para tareas acotadas (consulta de datos, agenda, cálculos).
- Base para destilación o fine-tuning posterior en dominios específicos: al ser un adaptador LoRA sobre Qwen2.5-1.5B-Instruct, es fácil de reentrenar o mezclar con otros adaptadores.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 88.8 |
| SakThai Bench v2 | Overall Strict | 31.0 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 82.9 |
| BFCL v3 (n=1240) | Non-Live Selection | 88.81 |
| BFCL v3 (n=1240) | Non-Live AST | 57.81 |
| BFCL v3 (n=1240) | Overall AST | 62.02 |
| BFCL v3 (n=1240) | Irrelevance | 70.42 |

El autor advierte que la puntuación de irrelevancia de BFCL (70.4 %) probablemente esté inflada por contaminación del dataset de entrenamiento con nombres y preguntas similares a BFCL v3; debe leerse como cota superior hasta reevaluar con una pista despurificada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser un adaptador sobre Qwen2.5-1.5B-Instruct, la inferencia cabe en GPU consumer (el autor entrenó en una T4).
- GPU recomendadas: cualquier GPU consumer moderna con suficiente VRAM para el modelo base de 1.5B (por ejemplo, T4, RTX 3060/4090); GPU de datacenter no necesarias para este tamaño.
- Cabe en GPU consumer: sí, al tratarse de un modelo de 1.5B.
- Opciones de despliegue: no especificadas en la model card; el stack PEFT permite cargar el adaptador sobre el base con Hugging Face Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 sel | Licencia |
|---|---|---|---|---|---|
| sakthai-context-1.5b-tools-sft-v6 (este) | 1.5B | LoRA adapter | 57.81 % (Non-Live) | 88.8 % | Apache-2.0 |
| sakthai-context-1.5b-tools-sft-v7 | 1.5B | LoRA adapter | 65.6 % | 90.6 % | Apache-2.0 (familia) |
| sakthai-context-0.5b-merged-v8 | 0.5B | Pesos completos | 47.6 % | 84.4 % | Apache-2.0 (familia) |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos | 86.5 % | 86.0 % | Apache-2.0 (familia) |

Datos de la propia familia SakThai declarados por el autor; otros modelos comparables externos no disponibles.

## Limitaciones y advertencias

- Modelo marcado como obsoleto por el propio autor: recomienda usar sakthai-context-1.5b-tools-sft-v7.
- La puntuación de irrelevancia de BFCL (70.4 %) está probablemente inflada por contaminación del dataset de entrenamiento; no debe tomarse como rendimiento real.
- Solo inglés declarado; no hay soporte multilingüe verificado.
- Es un adaptador LoRA: requiere cargar el modelo base Qwen/Qwen2.5-1.5B-Instruct para su uso.
- Riesgo de alucinación en llamadas a funciones fuera del dominio de entrenamiento (held-out tools 82.9 %, strict 31.0 %).
- Licencia Apache-2.0 permisiva para uso comercial, pero las métricas no están verificadas por terceros.
- Contexto máximo no documentado en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Version recomendada: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
