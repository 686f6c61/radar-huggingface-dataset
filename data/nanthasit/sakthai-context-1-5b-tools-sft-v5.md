# Nanthasit/sakthai-context-1.5b-tools-sft-v5

## Resumen

SakThai Context 1.5B — Tool-Calling QLoRA v5 es un adaptador LoRA (no un modelo de pesos completos) afinado por el desarrollador Nanthasit (House of Sak) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Su objetivo es especializar un modelo de 1.5B parámetros en la tarea de tool calling (selección y generación de llamadas a funciones) en inglés, manteniendo un entrenamiento "zero-leak" sobre el dataset propio sakthai-cycle-suite-v1.

El adaptador se entrenó con QLoRA de 4 bits (NF4, rango 16) en una única GPU Kaggle T4 con precisión fp16, batch 1x16, secuencia de 1024 tokens y 2 épocas, completando 729 pasos en 4 horas y 3 minutos con una pérdida final de entrenamiento de 0.774. La versión v5 introduce la variante v1.5.0 del dataset, que añade la pista `irrelevance_no_tool` (900 filas sin herramienta) sobremuestreada ×3, aunque el propio autor documenta que la hipótesis fue rechazada: el sobremuestreo de irrelevancia diluye la capacidad de tool calling en un modelo de 1.5B.

Es relevante porque muestra un caso real de iteración de un adaptador pequeño y económico (repo de 0.1 GB) con evaluación externa en BFCL v3, y porque el autor lo marca explícitamente como obsoleto frente a la versión v7 de la misma familia. Para nuevos despliegues se recomienda usar sakthai-context-1.5b-tools-sft-v7.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 1.5B (modelo base) + adaptador LoRA r16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (entrenado con seq 1024) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parámetros con RoPE y atención con ventana deslizante. El entrenamiento se realizó con QLoRA (cuantización 4-bit NF4 del modelo base) usando TRL/rsLoRA, en una sola GPU Kaggle T4, con precisión fp16, batch efectivo 1x16, longitud de secuencia 1024, 2 épocas, paralelismo ×2 y tasa de aprendizaje 2e-4.

Los datos provienen de Nanthasit/sakthai-cycle-suite-v1 en versión v1.5.0, que incorpora la pista `irrelevance_no_tool` (900 filas sin herramienta) sobremuestreada ×3 respecto a la versión anterior. La única variable cambiada frente a 1.5b-v3 fue precisamente esa pista. El entrenamiento completó 729 pasos en 4 h 03 min con pérdida final 0.774, precisión de token en evaluación 0.881, sin valores NaN y sin fugas de datos documentadas. El autor reporta que la hipótesis de mejora fue rechazada: el sobremuestreo de irrelevancia reduce la precisión de tool calling en un modelo de 1.5B.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Qwen2.5-1.5B-Instruct.
- Tool calling / function calling: selección de herramienta y generación de llamadas en formato estructurado.
- Manejo de casos de irrelevancia (peticiones que no requieren llamar a ninguna herramienta), aunque con rendimiento limitado según el autor.
- Soporte de llamadas paralelas (el autor indica paralelismo ×2 en el dataset de entrenamiento).
- Capacidad multilingüe: limitada al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistentes de atención al cliente con catálogo de funciones acotado: el adaptador puede seleccionar la herramienta correcta entre un conjunto definido (por ejemplo, consultar pedido, abrir incidencia) con una tasa de selección del 88.4% en sakthai-bench-v2, siempre que el contexto de conversación no supere los ~1024 tokens vistos en entrenamiento.
- Automatización de consultas a APIs internas: útil cuando el modelo debe decidir entre varias funciones disponibles y emitir argumentos JSON; conviene validar la salida con un parser estricto porque la métrica strict es solo del 31.3%.
- Prototipado de agentes en entornos con recursos limitados: al ser un adaptador LoRA de 0.1 GB sobre un modelo de 1.5B, se puede cargar en GPU consumer para experimentar con pipelines de tool calling antes de escalar a un modelo mayor.
- Enrutamiento de peticiones en un pipeline de agentes: usar el adaptador como clasificador de "necesita herramienta / no necesita herramienta" o como selector de herramienta previo a un modelo mayor, aunque el rendimiento en irrelevancia es bajo (59.6% en BFCL v3).
- Evaluación comparativa interna de adaptadores: sirve como referencia para medir el efecto del sobremuestreo de irrelevancia frente a versiones anteriores (v3) dentro de la misma familia SakThai.
- Formación y experimentación: caso didáctico de QLoRA sobre un modelo de 1.5B con presupuesto de una sola T4, útil para reproducir pipelines de SFT con TRL.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados externamente):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 88.4 |
| SakThai Bench v2 | Overall Strict | 31.3 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 78.0 |
| BFCL v3 (n=1240) | Non-Live Selection (macro) | 89.62 |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 59.56 |
| BFCL v3 (n=1240) | Overall AST (micro) | 61.21 |

El autor compara con la versión anterior 1.5b-v3: bench sel 88.4 frente a 90.2, held-out 78.0 frente a 85.4, BFCL 89.6/59.6 frente a 90.9/61.4. La irrelevancia en BFCL sube de 55.8 a 59.6, pero el resto de métricas empeora.

## Requisitos de hardware

- VRAM estimada: ~1 GB en cuantización 4-bit para el modelo base más el adaptador; ~3-4 GB en fp16.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM para fp16; Kaggle T4 (usada por el autor) es suficiente. A100/H100 no son necesarias.
- Cabe en GPU consumer: sí (RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; el autor no documenta soporte directo en llama.cpp, Ollama ni vLLM (al ser un adaptador, requiere fusionarlo con el base o usar el modelo merged equivalente).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | BFCL v3 AST | bench-v2 sel | Licencia |
|---|---|---|---|---|---|
| sakthai-context-1.5b-tools-sft-v5 (este) | 1.5B | LoRA adapter | 59.56% | 88.4% | Apache 2.0 |
| sakthai-context-1.5b-tools-sft-v7 | 1.5B | LoRA adapter | 65.6% | 90.6% | Apache 2.0 |
| sakthai-context-3b-merged-v6 | 3B | Pesos completos | 77.3% | 89.4% | Apache 2.0 |
| sakthai-context-0.5b-merged-v8 | 0.5B | Pesos completos | 47.6% | 84.4% | Apache 2.0 |

El propio autor recomienda la v7 como reemplazo de esta v5 en el segmento 1.5B. Para comparación con modelos externos de tool calling (por ejemplo, Qwen2.5-1.5B-Instruct sin adaptar o modelos de 3B), no se han proporcionado datos en la información disponible.

## Limitaciones y advertencias

- Modelo marcado como obsoleto (deprecated) por el autor: recomienda usar sakthai-context-1.5b-tools-sft-v7.
- Solo inglés; no se documenta soporte multilingüe.
- Longitud de contexto de entrenamiento de 1024 tokens; el rendimiento con contextos más largos no está garantizado.
- Métrica strict de solo 31.3% en sakthai-bench-v2: la generación exacta de argumentos es frágil y requiere validación en producción.
- Rendimiento bajo en detección de irrelevancia (59.6% en BFCL v3), lo que puede provocar llamadas innecesarias a herramientas.
- Al ser un adaptador LoRA, requiere cargar el modelo base Qwen2.5-1.5B-Instruct (licencia Apache 2.0) además del adaptador; el despliegue no es autocontenido.
- Los benchmarks son declarados por el autor y no están verificados externamente (verified: false).
- Riesgo de alucinación inherente a modelos de 1.5B; no se documentan mitigaciones específicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Reemplazo recomendado (v7): https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Perfil del autor: https://huggingface.co/Nanthasit
