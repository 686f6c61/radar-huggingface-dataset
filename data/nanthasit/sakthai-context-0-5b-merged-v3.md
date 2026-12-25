# Nanthasit/sakthai-context-0.5b-merged-v3

## Resumen

SakThai Context 0.5B Merged v3 es un modelo de generación de texto de 0,5 mil millones de parámetros desarrollado por Nanthasit, especializado en *tool calling* y *function calling* para tailandés e inglés. Se obtiene mediante un fine-tuning supervisado (SFT) del modelo base Qwen/Qwen2.5-0.5B-Instruct sobre el conjunto de datos Nanthasit/sakthai-combined-v12, y se publica en formato `safetensors` bajo licencia Apache 2.0. Con 494 millones de parámetros reales, está pensado para despliegues en el borde o en entornos con recursos muy limitados donde se necesite invocar herramientas desde conversaciones en tailandés.

La relevancia de este modelo es doble. Por un lado, demuestra la viabilidad de adaptar un transformer pequeño (familia Qwen2.5) a tareas de agentes en un idioma de bajos recursos como el tailandés. Por otro, la propia tarjeta del modelo lo marca como **deprecado**: los benchmarks verificados en BF16 de diciembre de 2026 muestran un resultado de solo 0,3 % en la métrica *strict* de `sakthai-bench-v2`, lo que llevó al autor a recomendar modelos posteriores de la misma familia (v6 en 3B y v8 en 0,5B). Aun así, la arquitectura, los datos y el formato siguen siendo representativos de la línea SakThai Context.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 494.032.768 (≈ 0,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors/bf16; no se listan GGUF ni AWQ) |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only con atención causal estándar y 494 millones de parámetros. Sobre esa base se aplica un ajuste supervisado (SFT) con el dataset Nanthasit/sakthai-combined-v12, orientado a conversaciones con formato ChatML y a la generación de llamadas a herramientas (*tool calling* / *function calling*) en tailandés e inglés. Los tags de la ficha indican explícitamente los ejes de entrenamiento: `chatml`, `conversational`, `agent`, `function-calling` y `tool-calling`.

No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de técnicas como RLHF, DPO o decodificación especulativa. La tarjeta tampoco describe innovaciones de atención o de eficiencia por encima de las heredadas del modelo base. El resultado publicado es un *merged model* con pesos completos en `safetensors`, sin adaptador LoRA separado en este repositorio; el repositorio ocupa 2,0 GB.

## Capacidades

- Generación de texto conversacional en tailandés e inglés, con formato ChatML.
- *Tool calling* y *function calling*: genera llamadas estructuradas a funciones y selecciona la herramienta adecuada en el contexto de conversación.
- Flujos de agente de un solo paso o multi-paso (tags `agent` y `tool-calling`).
- Conversaciones multi-turno con estado (etiqueta `conversational`).
- Razonamiento básico y matemáticas en la medida en que lo soporta un modelo de 0,5B (sin datos específicos publicados).
- No se documenta soporte de visión, audio, thinking mode ni otras modalidades.

## Casos de uso

- Asistente de atención al cliente en tailandés: el modelo puede gestionar conversaciones multi-turno en ChatML e invocar funciones de consulta de pedidos o estado de cuenta, aunque su tamaño limita la fiabilidad en entornos productivos.
- Despliegue en el borde o en dispositivos con poca memoria: con 494 millones de parámetros y pesos en `safetensors` ocupa poco más de 1 GB en BF16, lo que permite ejecutarlo en GPU de consumo o incluso en CPU.
- Integración como clasificador/selector de herramientas en un pipeline mayor: la métrica *overall_selection* de 40,2 en `SakThai Bench v2` sugiere que puede usarse como componente de selección de herramienta en un sistema agéntico con supervisión posterior.
- Prototipado de agentes en tailandés en entornos de investigación: sirve como línea base reproducible para comparar variantes posteriores de la familia SakThai Context.
- Evaluación de técnicas de SFT y *merging*: el modelo y su dataset asociado permiten estudiar cómo se degrada o mejora el *tool calling* al reducir el tamaño del modelo base.
- Generación de respuestas cortas en inglés dentro de asistentes bilingües: al heredar Qwen2.5-0.5B-Instruct mantiene generación de texto en inglés, útil para respuestas de enrutamiento o *fallback*.
- Pruebas de seguridad y alucinación en modelos de bajos recursos: su reducido tamaño lo hace adecuado para estudios de comportamiento en pruebas de estrés.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son los del model-index. La propia tarjeta marca el modelo como deprecado con un 0,3 % en la métrica *strict* verificada en BF16.

| Benchmark | Metrica | Valor | Verificado |
|---|---|---|---|
| SakThai Bench v2 | Overall Selection | 40.2 | no |
| SakThai Bench v2 | Overall Strict | 0.3 % | no (la tarjeta indica 0,3 % en BF16) |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 1 GB en BF16 para los 494 millones de parámetros; en cuantización de 8 bits, aproximadamente 0,6 GB; en 4 bits, alrededor de 0,4 GB (estimaciones derivadas del tamaño; no se publican cuantizaciones GGUF).
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; en la práctica, RTX 3060, RTX 4060, RTX 4090, A10, L4 o superiores son sobradas. El modelo cabe sin problemas en GPU de consumo y también en CPU.
- Opciones de despliegue: `transformers` con ChatML (soporte oficial), y por compatibilidad de arquitectura Qwen2, debería poder cargarse con `llama.cpp`, Ollama o TGI, aunque no se publican pesos GGUF ni configuraciones específicas.
- Latencia y throughput: no disponibles en la información proporcionada. Dado el tamaño, se espera un throughput alto en GPU de consumo y latencias de milisegundos por turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 AST | bench-v2 selection | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SakThai Context 0.5B Merged v3 (este) | 0,5B | no disponible | no disponible | 40,2 | Apache 2.0 | Hugging Face, deprecado |
| SakThai Context 0.5B Merged v8 | 0,5B | no disponible | 47,6 % | 84,4 % | Apache 2.0 | Recomendado en la propia tarjeta |
| SakThai Context 1.5B Tools SFT v7 | 1,5B | no disponible | 65,6 % | 90,6 % | Apache 2.0 | Adaptador LoRA, recomendado |
| SakThai Context 3B Merged v6 | 3B | no disponible | 77,3 % | 89,4 % | Apache 2.0 | Modelo estrella de la familia |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32K tokens (según Qwen) | no disponible | no disponible | Apache 2.0 | Público en Hugging Face |

La propia tarjeta recomienda v8 en 0,5B para producción por su ventaja sustancial en selección (84,4 % frente a 40,2 %) y en AST (47,6 % frente a 0,3 % *strict* de v3).

## Limitaciones y advertencias

- Modelo **deprecado**: la tarjeta lo marca explícitamente como superseded y advierte de un rendimiento *strict* de 0,3 % en BF16.
- Riesgo alto de alucinación y de llamadas a funciones incorrectas en producción; no es apto para agentes críticos sin validación adicional.
- Cobertura de idiomas limitada a tailandés e inglés; no se garantiza calidad en otros idiomas.
- Sesgos y comportamientos no documentados; el dataset de entrenamiento no se describe en detalle.
- Licencia Apache 2.0 permite uso comercial, pero el estado de deprecación y las métricas publicadas desaconsejan su uso en producción.
- Sin pesos GGUF ni cuantizaciones publicadas en este repositorio; el contexto efectivo no está verificado más allá del heredado de Qwen2.5-0.5B-Instruct.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v12
- Dataset de benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Dataset zero-leak: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Alternativa recomendada 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Alternativa recomendada 0,5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
