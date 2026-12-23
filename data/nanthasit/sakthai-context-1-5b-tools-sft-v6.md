# Nanthasit/sakthai-context-1.5b-tools-sft-v6

## Resumen

SakThai Context 1.5B Tools SFT v6 es un adaptador LoRA para tool calling desarrollado por Nanthasit (House of Sak), entrenado sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. El adaptador se ha afinado con QLoRA (4-bit NF4, rango 16) sobre el dataset propio sakthai-cycle-suite-v1 en su version v1.6.0, con un enfoque en llamadas a herramientas y en la gestion de casos de irrelevancia (cuando el modelo debe abstenerse de invocar una funcion).

El modelo resuelve el problema de la seleccion y generacion de llamadas a funciones en entornos con herramientas disponibles, con un enfasis declarado en "zero-leak" (sin fuga de datos de evaluacion en el entrenamiento). Su relevancia radica en que un adaptador de 1.5B puede ejecutarse en GPUs de consumo (por ejemplo, una T4 de Kaggle) y compite en la Berkeley Function Calling Leaderboard v3 con un 57.81% de AST no-live y un 88.81% de seleccion no-live.

El autor marca explicitamente este adaptador como obsoleto y recomienda su sucesor, sakthai-context-1.5b-tools-sft-v7. El modelo esta liberado bajo licencia Apache 2.0 y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5), adaptador LoRA sobre modelo base |
| Parametros totales | 1.5B (modelo base) + adaptador LoRA (rango 16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante entrenamiento; cuantizacion de inferencia no especificada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parametros. El entrenamiento se realizo con QLoRA en precision 4-bit NF4 con rango 16, sobre una unica GPU T4 de Kaggle, en fp16, con batch size 1x16, longitud de secuencia 1024, 2 epocas y learning rate 2e-4.

El dataset utilizado es sakthai-cycle-suite-v1 v1.6.0, con un enfoque en tool calling en ingles y "zero-leak". Respecto a la version v5, la v6 anade la pista `irrelevance_near_miss` (600 filas, con funciones de dominio tentadoras presentes pero donde el asistente debe responder en texto en lugar de invocar) duplicada x2, y la pista no-tool tambien a x2. El entrenamiento duro 3 horas y 9 minutos, con train_loss de 0.727, eval token-acc de 0.909, 0 NaN y 0 fugas declaradas. El autor advierte que la puntuacion de irrelevancia de BFCL (70.4%) esta probablemente inflada por solapamiento entre los nombres de herramientas del dataset de entrenamiento y los de BFCL v3.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling / function calling: seleccion de funciones y generacion de argumentos estructurados.
- Manejo de irrelevancia: capacidad de abstenerse de invocar herramientas cuando la peticion no requiere ninguna.
- Soporte de llamadas paralelas (parallel x2 en entrenamiento).
- Razonamiento multi-paso orientado a la seleccion de herramientas.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistentes de agentes con catalogo de herramientas: el modelo selecciona la funcion adecuada entre un conjunto de APIs y genera los argumentos en JSON, adecuado por su entrenamiento especifico en BFCL v3.
- Automatizacion de atencion al cliente con APIs: puede decidir entre responder en texto o invocar una herramienta (por ejemplo, consultar un pedido) gracias a la pista de irrelevancia.
- Pipelines de agentes en produccion con presupuesto de GPU limitado: al ser un adaptador de 1.5B, cabe en GPUs de consumo y se puede desplegar junto al modelo base.
- Evaluacion de robustez en seleccion de funciones: util como referencia para comparar estrategias de entrenamiento en tool calling.
- Prototipado de integraciones de function calling en entornos de desarrollo con recursos reducidos.
- Filtrado de llamadas innecesarias: la capacidad de responder en texto cuando no procede invocar una herramienta reduce llamadas erroneas en sistemas automatizados.
- Base para fine-tuning adicional: al ser un adaptador LoRA, se puede componer o continuar entrenando sobre Qwen2.5-1.5B-Instruct.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 88.8 |
| SakThai Bench v2 | Overall Strict | 31.0 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 82.9 |
| BFCL v3 (n=1240) | Non-Live Selection (macro) | 88.81 |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 57.81 |
| BFCL v3 (n=1240) | Overall AST (micro) | 62.02 |
| BFCL v3 (n=1240) | Irrelevance (selection) | 70.42 |

El autor advierte que la cifra de irrelevancia de BFCL v3 (70.4%) esta probablemente inflada por solapamiento entre el dataset de entrenamiento y las pruebas de irrelevancia de BFCL; debe leerse como cota superior hasta re-medirse con una pista descontaminada. Las puntuaciones de AST, bench-v2 y held-out tools no se ven afectadas por este problema segun el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B en fp16 requiere aproximadamente 3 GB de VRAM; en cuantizacion 4-bit, alrededor de 1-1.5 GB (estimacion basada en el tamano del modelo base, no declarada por el autor).
- GPU recomendadas: T4 (usada en entrenamiento), RTX 3060/4060 en adelante para inferencia comoda.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM en fp16, y en torno a 2 GB en cuantizacion 4-bit.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar Qwen2.5-1.5B-Instruct y aplicar el adaptador; compatible con librerias PEFT/Transformers. No se declaran conversiones a GGUF ni soporte especifico de vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | Licencia |
|---|---|---|---|---|---|
| sakthai-context-1.5b-tools-sft-v6 (este) | 1.5B | LoRA adapter | 57.81% | 88.8% | Apache 2.0 |
| sakthai-context-1.5b-tools-sft-v7 | 1.5B | LoRA adapter | 65.6% | 90.6% | Apache 2.0 |
| sakthai-context-3b-merged-v6 | 3B | Pesos completos | 77.3% | 89.4% | Apache 2.0 |
| sakthai-context-0.5b-merged-v8 | 0.5B | Pesos completos | 47.6% | 84.4% | Apache 2.0 |

El propio autor recomienda v7 sobre este v6 por su mayor AST (65.6% frente a 57.81%) y su mejor manejo de llamadas paralelas. El modelo 3B merged-v6 es el referente de la familia con 77.3% de AST.

## Limitaciones y advertencias

- Modelo marcado como obsoleto por el autor: se recomienda usar sakthai-context-1.5b-tools-sft-v7.
- La puntuacion de irrelevancia de BFCL v3 (70.4%) esta probablemente inflada por solapamiento de datos; tratarla como cota superior.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Es un adaptador LoRA: requiere cargar el modelo base Qwen2.5-1.5B-Instruct para funcionar.
- Riesgo de alucinacion en llamadas a funciones fuera del dominio de entrenamiento; la metrica Overall Strict (31.0%) es baja.
- Las puntuaciones de benchmarks son declaradas por el autor y no estan verificadas (`verified: false`).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5.
- No se declaran resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Sucesor recomendado: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Berkeley Function Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
