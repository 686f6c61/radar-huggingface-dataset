# Nanthasit/sakthai-context-7b-merged

## Resumen

SakThai Context 7B Merged es un checkpoint fusionado de la familia SakThai, desarrollado por el autor Nanthasit (House of Sak) y publicado en Hugging Face. Parte del modelo base Qwen/Qwen2.5-7B-Instruct y combina el comportamiento de uso de herramientas de `sakthai-context-7b-tools` con la capacidad de contexto largo de `sakthai-context-7b-128k`, mediante técnicas de merge de pesos.

El modelo está orientado a generación de texto en inglés, tool calling y function calling con formato XML de etiquetas `<tools>`, y a la ejecución de tareas de tipo agente con contexto extendido. Se distribuye con licencia MIT y con pesos en safetensors y GGUF, lo que permite despliegue tanto en GPU como en CPU mediante llama.cpp u Ollama.

Es relevante ahora principalmente como referencia histórica dentro de la familia SakThai: la propia model card lo marca como deprecado y reemplazado por la generación "Zero-Leak" de diciembre de 2026, con resultados significativamente superiores en los benchmarks del autor. Para nuevos proyectos de tool calling, el autor recomienda los modelos más recientes de la familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, base Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 (~7,6 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de llama.cpp usa `n_ctx=32768` y el modelo fusiona un checkpoint denominado 128k |
| Tipos de cuantizacion | GGUF (ejemplo Q4_K_M); safetensors en precisión completa |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso basado en Qwen2.5-7B-Instruct, con 7,6 mil millones de parámetros. No emplea arquitectura MoE ni mecanismos híbridos SSM. Se obtiene mediante la fusión de dos checkpoints de la misma familia: `sakthai-context-7b-tools`, orientado a comportamiento de tool calling, y `sakthai-context-7b-128k`, orientado a contexto largo. La model card no detalla el método exacto de merge ni los hiperparámetros utilizados.

El entrenamiento y la evaluación se apoyan en los corpus `Nanthasit/sakthai-combined-v6`, `v7` y `v8`. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni sobre si se aplicaron técnicas de RLHF o DPO. La model card no documenta innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y conversación en inglés.
- Tool calling y function calling con formato de prompt XML basado en etiquetas `<tools>`.
- Capacidad de contexto largo heredada del checkpoint 128k, adecuada para tareas de tipo agente con contexto extendido.
- Generación de salidas estructuradas para flujos de agentes.
- Ejecución local en CPU y dispositivos edge mediante llama.cpp y Ollama.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Enrutamiento de herramientas en asistentes locales: el modelo puede recibir un conjunto de herramientas en formato XML y seleccionar la herramienta adecuada en prompts de un solo paso, aprovechando su entrenamiento específico en tool calling.
- Agentes conversacionales con contexto largo: la fusión con el checkpoint 128k permite mantener diálogos multi-turno extensos en inglés con historial de herramientas y resultados intermedios.
- Despliegue offline en CPU: la disponibilidad de GGUF y el soporte de llama.cpp y Ollama permiten ejecutar el modelo en equipos sin GPU para prototipos y entornos aislados.
- Investigación sobre modelos pequeños de tool calling: con licencia MIT, sirve como punto de partida para estudiar técnicas de merge de checkpoints especializados.
- Generación de texto abierta en inglés: uso general como modelo conversacional de 7B en aplicaciones donde no se requiere razonamiento avanzado.
- Evaluación comparativa de familias de modelos: útil como referencia histórica frente a las generaciones posteriores de SakThai en benchmarks propios del autor.
- Integración en pipelines de transformadores: la librería transformers y el chat template de Qwen permiten incorporarlo en flujos existentes de generación de texto.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Tool-Calling | SakThai Bench v2 (500 filas, scorer multiset-selection-v2) | Selection Accuracy | 56,4 |
| Tool-Calling | SakThai Bench v2 | Arguments Accuracy | 12,3 |
| Tool-Calling | SakThai Bench v2 | Strict Accuracy | 12,3 |
| Tool-Calling | SakThai Bench v2 | Held-Out Tool Accuracy | 53,7 |
| Tool-Calling | SakThai Bench v2 | Degenerate Outputs | 0 |

Desglose por categoría publicado en la model card (run 2026-08-01, 500 muestras, strict global 38,78):

| Categoria | Muestras | Selection | Arguments | Strict |
|---|---|---|---|---|
| irrelevance_no_tools | 50 | 100,00 | 100,00 | 100,00 |
| irrelevance_tools | 150 | 79,33 | 100,00 | 79,33 |
| parallel | 137 | 0,00 | 0,00 | 0,00 |
| simple | 122 | 7,38 | 7,38 | 7,38 |
| held_out | - | 10,71 | 10,71 | 10,71 |

La model card advierte además que, en benchmarks BF16 verificados en diciembre de 2026, esta versión obsoleta obtuvo un 5,7 % de strict en `sakthai-bench-v2` y un 0,6 % de AST en BFCL v3.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-16 GB en BF16/FP16 para los 7,6 mil millones de parámetros; alrededor de 4-5 GB con cuantización GGUF Q4_K_M.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para precisión completa; GPUs consumer con 8-12 GB para cuantizaciones GGUF.
- Cabe en GPU consumer: sí, con cuantización GGUF en tarjetas de 8 GB o superiores; en precisión completa requiere al menos 16 GB.
- Opciones de despliegue: transformers, llama.cpp, Ollama y text-generation-inference (el repo declara compatibilidad con endpoints).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Bench SakThai v2 (selection) | BFCL v3 AST | Licencia | Estado |
|---|---|---|---|---|---|---|
| sakthai-context-7b-merged (este) | 7,6B | Largo (checkpoint 128k fusionado) | 56,4 (model-index) / 38,78 strict en run posterior | 0,6 % (BF16, dic 2026) | MIT | Deprecado |
| sakthai-context-3b-merged-v1 | 3B | No disponible | 89,0 % | 68,8 % | MIT (familia SakThai) | Recomendado por el autor |
| sakthai-context-0.5b-merged-v4 | 0,5B | No disponible | 83,2 % | 48,1 % | MIT (familia SakThai) | Recomendado por el autor |
| Qwen2.5-7B-Instruct (base) | 7,6B | No disponible en esta ficha | No disponible | No disponible | No disponible en esta ficha | Modelo base |

## Limitaciones y advertencias

- Modelo marcado como deprecado por el propio autor; los resultados verificados de diciembre de 2026 son muy bajos (5,7 % strict en sakthai-bench-v2, 0,6 % AST en BFCL v3).
- Rendimiento nulo en la categoría `parallel` (0,00 en selection, arguments y strict) y muy bajo en `simple` (7,38), lo que limita su uso en tool calling real.
- Solo soporta inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación en tool calling: la precisión de argumentos es del 12,3 %, lo que implica alta probabilidad de llamadas incorrectas.
- Licencia MIT: permite uso comercial, pero el estado deprecado y el bajo rendimiento desaconsejan su uso en producción.
- La model card recomienda explícitamente migrar a los modelos de la generación Zero-Leak de la familia SakThai.
- No se documentan sesgos específicos ni detalles sobre la composición de los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-7b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Checkpoint de herramientas: https://huggingface.co/Nanthasit/sakthai-context-7b-tools
- Checkpoint de contexto largo: https://huggingface.co/Nanthasit/sakthai-context-7b-128k
- Dataset de benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Datasets de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6, https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7, https://huggingface.co/datasets/Nanthasit/sakthai-combined-v8
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo recomendado 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v1
- Modelo recomendado 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v4
- Dataset de la generación Zero-Leak: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
