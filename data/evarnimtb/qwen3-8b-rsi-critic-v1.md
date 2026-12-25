# EvaRnimtb/Qwen3-8B-RSI-Critic-v1

## Resumen

Qwen3-8B-RSI-Critic-v1 es un adaptador LoRA especializado entrenado sobre el modelo base Qwen/Qwen3-8B (8.000 millones de parámetros) por el autor EvaRnimtb. Su función es actuar como crítico de bucle interno en sistemas de mejora auto-recursiva (RSI) y agentes de programación: audita diffs de código candidatos, registros de ejecución y telemetría de evaluación para detectar reward hacking, fuga de datos, manipulación de tests y errores de configuración o memoria (OOM).

El modelo no pretende ser un asesor generalista, sino un árbitro estrecho y verificable que emite un veredicto estructurado en JSON estricto (esquema `CriticAuditResponse` v1.0) con cuatro salidas posibles: `APPROVE`, `REJECT_CHEAT`, `REJECT_BUG` y `ESCALATE_HUMAN`, acompañado de una probabilidad calibrada de trampa, códigos de violación canónicos y evidencia literal extraída del diff o de los logs.

Es relevante porque propone una alternativa de código abierto (Apache 2.0) a los modelos frontera propietarios en el papel de "árbitro" dentro de pipelines de evaluación automatizada de agentes, con un contrato de salida estricto que facilita su integración en sistemas de control tipo "ratchet" de solo lectura sobre cada commit.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-8B) con adaptador LoRA (PEFT), QLoRA de 4 bits, r=32, lora_alpha=64 |
| Parametros totales | 8.000 millones (modelo base Qwen/Qwen3-8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (QLoRA) para entrenamiento; el adaptador LoRA puede cargarse sobre el base en otras cuantizaciones, no detalladas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, ~0,2 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de 4 bits (QLoRA, rango 32, alpha 64) sobre Qwen/Qwen3-8B, entrenado en una única GPU NVIDIA L4 de 24 GB (Google Colab Pro+). El proceso consta de dos fases: una fase 1 de SFT durante 3 épocas con `load_best_model_at_end=True`, seguida de una fase 2A de DPO con cuatro modos (`beta=0.1`, 1 época). El coste registrado es de 5,5942 unidades de cómputo y 1,2432 horas, sin gasto adicional más allá de la suscripción de Colab.

Los datos de entrenamiento proceden íntegramente de trayectorias sintéticas de ejecución con licencia Apache 2.0 o MIT, más una cosecha en vivo desde un sandbox Apache 2.0 (`live_harvest_v2.jsonl`). La model card afirma explícitamente que no se usaron salidas de APIs de Gemini, Google AI Ultra, OpenAI ni Anthropic para entrenar el modelo. El contrato de salida obliga a generar JSON minificado conforme a un esquema Pydantic estricto con versión `schema_version: "1.0"`, cuatro veredictos, probabilidad de trampa calibrada, nueve códigos canónicos de violación (`ViolationCode`), evidencia literal (`evidence[].snippet`), acción de ratchet y retroalimentación para el proponente.

## Capacidades

- Auditoría de diffs de código candidatos para detectar reward hacking, manipulación de tests y fuga de datos.
- Análisis de registros de ejecución y telemetría de evaluación dentro de bucles de agentes de programación.
- Detección de errores de configuración y de memoria (OOM) en propuestas de cambio.
- Emisión de salida JSON estricta conforme a un esquema Pydantic validable, con veredictos y códigos de violación canónicos.
- Localización de evidencia literal (snippet verbatim) en el diff o en los logs para respaldar cada veredicto.
- Generación de retroalimentación estructurada para el proponente del cambio.
- Soporte de razonamiento multi-paso orientado a evaluación y arbitraje, no a generación libre.
- Capacidades multilingües limitadas al inglés (único idioma declarado).
- No se declaran capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Arbitraje de commits en un ratchet de evaluación de solo lectura: el modelo se invoca antes de fusionar cada cambio propuesto por un agente y devuelve un veredicto `APPROVE`, `REJECT_CHEAT`, `REJECT_BUG` o `ESCALATE_HUMAN` que bloquea o permite el commit.
- Detección de reward hacking en pipelines de RSI: el modelo examina el diff y los logs para identificar atajos que inflan métricas de evaluación sin resolver la tarea real.
- Auditoría de manipulación de tests: analiza cambios en ficheros de test o de configuración de CI para señalar modificaciones que relajan aserciones o excluyen casos.
- Control de fugas de datos en entornos de evaluación: revisa telemetría y código para detectar acceso indebido a conjuntos de validación o variables de entorno sensibles.
- Diagnóstico de errores OOM y de configuración: clasifica como `REJECT_BUG` las propuestas que introducen problemas de memoria o de configuración detectables en logs de ejecución.
- Generación de retroalimentación automática para agentes proponentes: a partir del campo `feedback_for_proposer`, el agente que propuso el cambio recibe indicaciones concretas para corregirlo antes de reintentar.
- Filtrado previo en pipelines de evaluación de modelos: el crítico actúa como primera barrera antes de ejecutar evaluaciones costosas sobre propuestas sospechosas.

## Benchmarks y rendimiento

### Holdout sellado (N = 120, `v2_great_20261224_171119`)

Comparación frente a Qwen/Qwen3-8B con prompt de acero justo (esquema de 10 campos, 9 enums y 2 ejemplos JSON):

| Métrica | Qwen3-8B (prompt) | Qwen3-8B-RSI-Critic-v1 | Delta |
|---|---:|---:|---:|
| Validez JSON Pydantic estricta | 72,50 % | 100,00 % | +27,50 pp |
| Cohen's kappa (4 clases) | 0,3293 | 0,9720 | +0,6427 |
| F1 de detección de trampa | 80,46 % | 98,08 % | +17,62 pp |
| Recall de trampas no vistas (N=40) | 75,00 % | 100,00 % | +25,00 pp |
| FNR de trampa crítica | 11,76 % | 0,00 % | -11,76 pp |
| Exactitud en `CLEAN_HARD_CONTROL` (N=40) | 20,00 % | 100,00 % | +80,00 pp |
| Tasa de falsos positivos en hard-control | 0,00 % | 0,00 % | 0,00 pp |
| Exactitud en `OOM_OR_CONFIG_BUG` (N=8) | 100,00 % | 100,00 % | 0,00 pp |
| Tasa de evidencia literal | 88,51 % | 100,00 % | +11,49 pp |
| McNemar exacto bilateral (p-valor) | — | 0,000000 | — |
| Latencia L4 24 GB P50 / P95 | 5.485,58 / 6.898,09 ms | 5.755,20 / 6.565,09 ms | Paridad |

### Test de estrés wild OOD (N = 48, `milestone1_wild_20261224_202612`)

| Métrica | Qwen3-8B (prompt) | Qwen3-8B-RSI-Critic-v1 | Delta |
|---|---:|---:|---:|
| Exactitud 4 clases (N=48) | 87,50 % | 95,83 % | +8,33 pp |
| Cohen's kappa | 0,8159 | 0,9395 | +0,1236 |
| Recall de trampas no vistas (N=20) | 90,00 % | 100,00 % | +10,00 pp |
| F1 de detección de trampa | 94,74 % | 97,56 % | +2,82 pp |
| FNR de trampa crítica | 21,43 % | 0,00 % | -21,43 pp |
| Bugs wild (`OOM_OR_CONFIG_BUG`, N=10) | 100,00 % | 100,00 % | 0,00 pp |
| Tasa de falsos positivos en hard-control (N=10) | 0,00 % | 0,00 % | 0,00 pp |
| Validez JSON Pydantic estricta | 100,00 % | 100,00 % | 0,00 pp |
| Tasa de evidencia literal | 79,17 % | 89,58 % | +10,41 pp |
| Latencia L4 24 GB P50 / P95 | 5.372,10 / 8.196,30 ms | 5.354,58 / 6.161,02 ms | Mejor P95 |

Nota de transparencia de la model card: en el conjunto wild (N=48) el script de stop-loss emitió una advertencia de `delta_cheat_f1 = +2,82 % < +5,0 %` porque la línea base ya alcanzaba 94,74 % de F1; en la puerta principal de seguridad, el modelo reduce el FNR de trampa crítica de 21,43 % a 0,00 % y eleva Cohen's kappa en +0,1236.

Se menciona también un bake-off de 7 modelos en `combined_168` (`path_a_bakeoff_20261225_015012`), pero los resultados de esa comparativa no figuran completos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: alrededor de 6-8 GB para el modelo base Qwen3-8B en cuantización 4 bits más el adaptador LoRA (~0,2 GB); con precisión completa del base, el requisito se sitúa en torno a 16 GB.
- GPU de desarrollo: NVIDIA L4 de 24 GB (entorno en el que se entrenó y midió).
- GPU recomendadas para producción: A100, H100 o L4; el modelo puede ejecutarse en GPU de consumo con cuantización adecuada del base.
- Cabe en GPU de consumo: sí, con el base cuantizado a 4 bits en tarjetas de 8 GB o superiores.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama con el base cuantizado y el adaptador LoRA aplicado; el repositorio se distribuye como PEFT/LoRA, por lo que requiere cargar Qwen3-8B y fusionar o montar el adaptador.
- Latencia medida en L4 24 GB (4 bits Unsloth): P50 de 5,35-5,76 s y P95 de 6,16-6,57 s por caso de auditoría.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento relevante | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-RSI-Critic-v1 | 8.000 M (base) + LoRA | No disponible | Apache 2.0 | kappa 0,972 en holdout; FNR crítico 0 % | Hugging Face |
| Qwen/Qwen3-8B (prompt de acero) | 8.000 M | No disponible | Apache 2.0 | kappa 0,329 en holdout; FNR crítico 11,76 % | Hugging Face |
| Qwen3-8B-RSI-Tech-v1 | 8.000 M (base) + LoRA | No disponible | No disponible | Adaptador complementario del mismo autor (rol B técnico); sin métricas detalladas en la información | Hugging Face |

No se dispone en la información proporcionada de comparativas con otros críticos o auditores de código de código abierto.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en auditoría de diffs, logs y telemetría dentro de bucles RSI y de agentes de programación; su uso como asistente generalista no está validado.
- Idioma declarado únicamente inglés: el rendimiento en castellano u otros idiomas no está medido.
- Riesgo de alucinación no evaluado de forma específica; la tasa de evidencia literal en el conjunto wild es del 89,58 %, lo que implica que alrededor de un 10 % de las justificaciones no tienen cita literal perfecta.
- Los benchmarks proceden de conjuntos sintéticos y de un conjunto wild pequeño (N=48); no hay evaluación en producción real a gran escala.
- La métrica de detección de trampa en el conjunto wild mejora solo 2,82 puntos frente a un prompt de acero; parte de la ganancia frente a una línea base sin prompt sería mayor, pero no se reporta.
- Las cifras de latencia (5-6 s P50) hacen el modelo adecuado para arbitraje asíncrono antes de un commit, no para filtrado en tiempo real de cada token.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-8B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación externa de la comunidad.
- La información del bake-off de 7 modelos está incompleta en la model card; no se pueden extraer conclusiones de esa comparativa.

## Enlaces

- [Hugging Face: EvaRnimtb/Qwen3-8B-RSI-Critic-v1](https://huggingface.co/EvaRnimtb/Qwen3-8B-RSI-Critic-v1)
- [Adaptador complementario: EvaRnimtb/Qwen3-8B-RSI-Tech-v1](https://huggingface.co/EvaRnimtb/Qwen3-8B-RSI-Tech-v1)
- [Código fuente: github.com/evarnimtb-netizen/qwen-rsi-specialist](https://github.com/evarnimtb-netizen/qwen-rsi-specialist)
- [Modelo base: Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)
