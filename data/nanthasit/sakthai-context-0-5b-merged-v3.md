# Nanthasit/sakthai-context-0.5b-merged-v3

## Resumen

SakThai Context 0.5B Merged v3 es un modelo de generacion de texto de 494 millones de parametros, desarrollado por Nanthasit como un fine-tuning completo (merged) del modelo base Qwen/Qwen2.5-0.5B-Instruct. Esta disenado especificamente para tareas de tool calling y function calling en tailandes e ingles, orientado a casos de uso de agentes conversacionales con formato ChatML. Su relevancia radica en que ocupa un nicho poco cubierto: modelos muy pequenos (sub-1B) con capacidades de llamada a herramientas en tailandes, un idioma con escaso soporte en el ecosistema open source.

El modelo se distribuye bajo licencia Apache 2.0 y esta disponible en formato safetensors compatible con transformers y text-generation-inference. Sin embargo, el propio autor lo marca como DEPRECATED (obsoleto) en su model card, recomendando modelos posteriores de la misma familia (v8 y v8.1) para uso en produccion. Los resultados declarados en el benchmark propio SakThai Bench v2 son bajos: 40.2 de seleccion global y 0.3% en modo estricto, lo que limita seriamente su uso en escenarios reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF no publicadas para esta version) |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del modelo base Qwen/Qwen2.5-0.5B-Instruct: un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm y atencion con query/key/value projections agrupadas. El modelo se obtuvo mediante un proceso de fine-tuning (SFT) sobre el dataset Nanthasit/sakthai-combined-v12, seguido de un merge de pesos completos (de ahi el sufijo "merged") que integra el adaptador entrenado en el modelo base.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas adicionales como RLHF o DPO. El enfoque declarado es el ajuste supervisado para formato ChatML con soporte de llamadas a funciones, orientado a conversaciones multi-turno en tailandes e ingles.

## Capacidades

- Generacion de texto conversacional en tailandes e ingles.
- Tool calling y function calling en formato ChatML.
- Razonamiento multi-paso orientado a agentes.
- Soporte de conversaciones multi-turno.
- Formato de prompt compatible con ChatML.
- Capacidad de seleccion de herramientas dentro de un conjunto de funciones definidas.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (thinking).

## Casos de uso

- Asistentes conversacionales en tailandes para atencion al cliente: el modelo puede gestionar dialogos multi-turno en tailandes con integracion de herramientas, aunque los resultados bajos en modo estricto recomiendan validacion exhaustiva antes de produccion.
- Prototipado rapido de agentes en entornos con recursos limitados: al ocupar menos de 1 GB en cuantizacion y 494M de parametros, permite ejecutar pruebas de concepto de tool calling en hardware modesto.
- Clasificacion y enrutado de intenciones en pipelines de agentes: el modelo puede actuar como primera capa para decidir que herramienta invocar en un sistema mayor.
- Experimentacion academica en NLP tailandes: util como punto de partida para investigar fine-tuning de modelos pequenos en idiomas de bajos recursos.
- Generacion de respuestas en ingles con soporte de funciones: aunque el foco es el tailandes, el modelo conserva capacidades del Qwen2.5 base en ingles.
- Evaluacion comparativa de tecnicas de merge y SFT: al ser una version intermedia de una familia con multiples iteraciones publicadas, sirve como referencia para estudiar el impacto de cada ciclo de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (Tool Calling) | Overall Selection | 40.2 |
| SakThai Bench v2 (Tool Calling) | Overall Strict | 0.3% |

En benchmarks BF16 verificados de diciembre de 2026 citados en la propia model card, esta version obtuvo un 0.3% en modo estricto. El autor recomienda migrar a versiones posteriores: 0.5b-merged-v8 (84.4% selection / 47.6% BFCL v3 AST) o 3b-merged-v8.1 (86.0% selection / 86.5% BFCL v3 AST).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 (494M parametros), menos de 0.5 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4060, GTX 1660 y similares.
- Cabe en GPU consumer y tambien en CPU con llama.cpp o similar.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp (previa conversion a GGUF), Ollama (previa conversion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, se espera alta velocidad en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 AST | Licencia | Estado |
|---|---|---|---|---|---|
| SakThai Context 0.5B Merged v3 (este) | 494M | no disponible | no disponible | Apache 2.0 | Deprecated |
| SakThai Context 0.5B Merged v8 | 0.5B | no disponible | 47.6% | Apache 2.0 | Recomendado |
| SakThai Context 1.5B Tools SFT v7 | 1.5B | no disponible | 65.6% | Apache 2.0 | Mejor 1.5B |
| SakThai Context 3B Merged v8.1 | 3B | no disponible | 86.5% | Apache 2.0 | Flagship |
| Qwen2.5-0.5B-Instruct (base) | 494M | 32K (segun Qwen2.5) | no disponible | Apache 2.0 | Base upstream |

## Limitaciones y advertencias

- Modelo marcado como DEPRECATED por el propio autor; no se recomienda su uso en produccion.
- Rendimiento muy bajo en modo estricto (0.3% en SakThai Bench v2), lo que indica alta probabilidad de errores en llamadas a herramientas cuando se exige formato exacto.
- Riesgo elevado de alucinacion en tool calling y generacion de argumentos.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado en tailandes e ingles, puede presentar sesgos propios de esos corpus.
- Soporte limitado a tailandes e ingles; otros idiomas no estan garantizados.
- Longitud de contexto no documentada en esta ficha; se recomienda consultar la del modelo base Qwen2.5-0.5B-Instruct.
- Licencia Apache 2.0 permite uso comercial, pero el estado deprecated y los bajos resultados desaconsejan su despliegue.
- Para produccion, el autor recomienda explicitamente las versiones v8 (0.5B) o v8.1 (3B) de la misma familia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v12
- Dataset de benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Dataset de la generacion leak-checked: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Modelo recomendado 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Modelo recomendado 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
