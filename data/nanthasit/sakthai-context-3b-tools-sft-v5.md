# Nanthasit/sakthai-context-3b-tools-sft-v5

## Resumen

SakThai Context 3B Tools SFT v5 es un adaptador LoRA (entrenado con QLoRA) para tool calling en inglés, construido sobre el modelo base Qwen/Qwen2.5-3B-Instruct de Alibaba Cloud y desarrollado por Nanthasit (House of Sak). El modelo resuelve la selección y generación correcta de llamadas a funciones en escenarios de agentes y asistentes conversacionales, con especial énfasis en llamadas paralelas y en la detección de peticiones irrelevantes que no requieren herramienta.

El adaptador se entrenó sobre el conjunto de datos sakthai-cycle-suite-v1 (versión 1.7.0), con 2 épocas de QLoRA a 4 bits NF4 (rango 16) en una sola GPU Kaggle T4, lo que lo sitúa como una opción ligera y desplegable en entornos con recursos limitados. Es relevante porque demuestra un flujo de ajuste fino económico para capacidades de agentes en modelos de 3B de parámetros, aunque el propio autor advierte de que la versión v5 está marcada como obsoleta y sustituida por v6.

El contexto máximo heredado del modelo base Qwen2.5-3B-Instruct es de 32.768 tokens (dato del modelo base, no confirmado específicamente en la información proporcionada). El modelo se distribuye como adaptador PEFT, por lo que requiere cargar el modelo base Qwen2.5-3B-Instruct por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-3B-Instruct) con adaptador LoRA sobre QLoRA 4-bit NF4, rango 16 |
| Parametros totales | 3B (modelo base); parámetros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-3B-Instruct; no confirmada en la información proporcionada) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante entrenamiento; cuantizaciones estándar de PEFT/LoRA aplicables sobre el modelo base (no detalladas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Qwen Research License (uso no comercial) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 entrenado con QLoRA en cuantización 4-bit NF4 sobre Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only denso de 3.000 millones de parámetros. El ajuste fino se realizó en una sola GPU Kaggle T4 con precisión fp16, tamaño de lote 1x16, secuencia de 1024 tokens y 2 épocas, con tasa de aprendizaje 2e-4. El entrenamiento duró 6 horas y 30 minutos, con una pérdida de entrenamiento final de 0,605 y una precisión de tokens en evaluación de 0,924, sin valores NaN ni filtraciones detectadas.

El conjunto de datos sakthai-cycle-suite-v1 (v1.7.0) se compone de trayectorias de tool calling en inglés con verificaciones de fuga (leak-check). Destacan los volúmenes de datos para llamadas paralelas (×2, incluyendo 500 filas de parallel_args_exact), preguntas irrelevantes sin herramienta (×2) y casos de irrelevancia con coincidencia cercana (×2). El autor señala que el incremento masivo de datos paralelos ayudó en el modelo de 1.5B (v7: +7,8 puntos de AST) pero diluyó el rendimiento en el tamaño de 3B.

## Capacidades

- Generación de texto en inglés con soporte de tool calling mediante plantillas de función.
- Selección de herramientas y generación de argumentos en formato estricto (AST).
- Llamadas paralelas a múltiples funciones, incluyendo casos con argumentos exactos (parallel_args_exact).
- Detección de peticiones irrelevantes que no requieren invocar ninguna herramienta (irrelevance / no-tool).
- Razonamiento conversacional multi-turno heredado del modelo base Qwen2.5-3B-Instruct.
- Capacidad general de generación de texto y diálogo del modelo base, no específicamente evaluada en la model card.
- Soporte de system prompt/charla para agentes, con plantillas de prompt diseñadas para SakThai.

## Casos de uso

- Asistentes de atención al cliente con integración de herramientas: el modelo selecciona la función adecuada (consulta de pedidos, devoluciones, cambios de dirección) y genera argumentos válidos en formato JSON, aprovechando su buen rendimiento en selección de herramientas (90,19% en BFCL Non-Live Selection).
- Agentes de automatización de tareas internas: con detección de irrelevancia útil para evitar llamadas innecesarias a APIs en pequeños modelos desplegados en servidores con una sola T4.
- Pipelines de integración continua con agentes que invocan herramientas de build, despliegue y consulta de estado, usando la ventana de contexto del modelo base para incluir logs y resultados de pasos previos.
- Prototipado rápido de asistentes con function calling en entornos educativos o de investigación, beneficiándose del coste de entrenamiento y despliegue reducido (single T4, adaptador de 0,1 GB).
- Evaluación de estrategias de ajuste fino en tool calling: v5 sirve como referencia de cómo el incremento de datos paralelos afecta de forma distinta a modelos de 3B y 1,5B.
- Sistemas de enrutamiento de consultas que deciden entre ejecutar una herramienta o responder directamente (detección de irrelevancia), útil en clasificación de intenciones previa a búsquedas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados externamente):

| Benchmark | Métrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 90,0% |
| SakThai Bench v2 | Overall Strict | 33,7% |
| SakThai Bench v2 | Held-Out Tools (n=41) | 85,4% |
| BFCL v3 (n=1240) | Non-Live Selection | 90,19% |
| BFCL v3 | Non-Live AST | 71,25% |
| BFCL v3 | Overall AST | 72,98% |
| BFCL v3 | Irrelevance | 69,58% |

Advertencias del autor sobre estos datos:
- El propio autor indica que la puntuación de irrelevancia de BFCL (69,6%) está probablemente inflada por contaminación del conjunto de entrenamiento (herramientas con nombres de funciones de BFCL v3 y 92 preguntas similares a prompts de BFCL).
- El autor corrige el 25 de diciembre de 2026 que el modelo no supera a su modelo base en tool calling con BFCL v3: con su plantilla de chat propia, Qwen2.5-3B-Instruct obtiene 84,1% AST frente a 71,2% de este modelo.
- VS una versión anterior v4: BFCL overall 87,5 selección / 73,0 AST (v4: 90,3 / 75,4); irrelevancia 69,6% (v4: 73,3%); multiple selección 89,0 (v4: 97,0); bench selección 90,0% (v4: 90,6), held-out 85,4% (v4: 92,7).

## Requisitos de hardware

- Inferencia del modelo base Qwen2.5-3B-Instruct en fp16: aproximadamente 6-7 GB de VRAM.
- Inferencia con cuantización 4-bit (GGUF/NF4): aproximadamente 2,5-3,5 GB de VRAM, posible en GPUs de consumo como RTX 3060 12 GB, RTX 4070 y superiores.
- Despliegue en GPU de consumo: cabe en RTX 3090, RTX 4090, RTX 4070, e incluso en T4 (16 GB) o GPUs con 8 GB con cuantización 4-bit.
- Entrenamiento: el autor lo realizó en una sola GPU Kaggle T4 (16 GB), fp16, lo que confirma viabilidad de ajuste reproducible en hardware accesible.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargarse junto con el modelo base. Despliegue posible con vLLM, TGI, llama.cpp/Ollama (previa fusión y conversión a GGUF del adaptador con el modelo base) o librería transformers con PEFT.
- Latencia y throughput: no disponibles en la información proporcionada.
- El repositorio del adaptador ocupa 0,1 GB, más el tamaño del modelo base (~6 GB en weights fp16).

## Comparativa con modelos similares

| Modelo | Tamaño · tipo | BFCL v3 AST | bench-v2 selection | Licencia |
|---|---|---|---|---|
| sakthai-context-3b-tools-sft-v5 (este) | 3B · adaptador LoRA | 71,25% | 90,0% | Qwen Research (no comercial) |
| sakthai-context-3b-merged-v8.1 | 3B · full weights + GGUF | 86,5% | 86,0% | Qwen Research (no comercial) |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B · adaptador LoRA | 65,6% | 90,6% | Qwen Research (no comercial) |
| sakthai-context-0.5b-merged-v8 | 0,5B · full weights | 47,6% | 84,4% | Qwen Research (no comercial) |
| Qwen2.5-3B-Instruct (base) | 3B · full weights | 84,1% (plantilla de chat propia) | no disponible | Apache 2.0 (Qwen base) |

## Limitaciones y advertencias

- Licencia restrictiva: Qwen Research License, solo uso no comercial. Versiones anteriores de la model card indicaban erróneamente Apache 2.0; el autor lo corrige.
- El autor marca esta versión v5 como obsoleta y recomienda usar sakthai-context-3b-tools-sft-v6.
- Las puntuaciones de BFCL v3 del modelo inferior a su base Qwen2.5-3B-Instruct (71,2% frente a 84,1% AST con plantilla propia): ajuste fino degradó el rendimiento respecto al modelo original.
- La puntuación de irrelevancia de BFCL v3 (69,58%) está probablemente inflada por contaminación del dataset de entrenamiento; el autor la considera un límite superior hasta repetir la medición sin datos contaminados.
- El modelo solo está entrenado en inglés; no hay capacidades multilingües declaradas.
- El modelo base tiene riesgo de alucinación estándar; no se han publicado evaluaciones de factualidad.
- No es un modelo completo: requiere cargar el modelo base por separado, lo que complica el despliegue respecto a una versión fusionada.
- Al ser un adaptador de 3B entrenado con datos bastante específicos de tool calling, su comportamiento fuera del dominio de function calling puede degradarse frente a Qwen2.5-3B-Instruct.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Benchmark propia: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2 (referenciado en el model-index)
- BFCL v3: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Resultados de evaluación (calibración BFCL 3B): https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Versión recomendada por el autor: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
