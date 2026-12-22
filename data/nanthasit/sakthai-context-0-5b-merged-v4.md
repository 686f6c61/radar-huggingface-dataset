# Nanthasit/sakthai-context-0.5b-merged-v4

## Resumen

SakThai Context 0.5B Merged v4 es un checkpoint fusionado en `bfloat16` derivado de Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el usuario Nanthasit (proyecto SakThai / House of Sak). Está especializado en *function calling* y *tool use* en tailandés e inglés, cubriendo conversaciones de un solo turno, multiturno, llamadas paralelas y detección de irrelevancia (cuándo no debe invocarse ninguna herramienta).

El modelo resuelve un problema concreto: disponer de un agente ligero de 0,5B parámetros capaz de emitir llamadas a herramientas en formato ChatML con etiquetas `<tools>` y `<tool_call>`, entrenado con paridad exacta entre el formato de entrenamiento y el de inferencia. Su relevancia actual radica en que ocupa aproximadamente 1 GB en cuantización de 4 bits, lo que permite desplegarlo en dispositivos *edge* y GPUs de consumo.

Se entrenó sobre el dataset Nanthasit/sakthai-combined-v13 (5.777 conversaciones limpias tras excluir 158 huellas exactas del benchmark y 302 filas de herramientas reservadas), con enmascarado de pérdida solo en la respuesta del asistente y rsLoRA de 2 épocas. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2 / Qwen2.5) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso MAX_LEN=1536) |
| Tipos de cuantizacion | No disponible de forma explicita; el checkpoint se publica en bfloat16 y es compatible con cuantizacion estandar (GGUF/4-bit) segun el ecosistema Qwen2 |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 494 millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA de rango bajo usando rsLoRA (`r=16`, `alpha=32`) en todas las proyecciones de atención y MLP, con `completion_only_loss=True` (la pérdida se calcula únicamente sobre los turnos del asistente) y empaquetado BFD. El entrenamiento se realizó en 2 épocas: la primera en una GPU L4 en `bfloat16` con `lr=2e-4` y la segunda como continuación con arranque en caliente a `lr=1e-4`, sin eventos NaN. Posteriormente el adaptador se fusionó en los pesos base para producir este checkpoint `bfloat16`.

Los datos provienen de Nanthasit/sakthai-combined-v13 (6.237 conversaciones originales), del que se excluyeron 158 huellas exactas de sakthai-bench-v2 y 302 filas de herramientas reservadas (`web_search`, `get_news_headlines`), quedando 5.777 conversaciones limpias que generan 11.087 pares de turno de asistente. Se aplicó un sobremuestreo de llamadas paralelas con factor 3 (`PARALLEL_OVERSAMPLE=3`). La innovación técnica destacable es la paridad total con `sakthai_render.py`: el formato ChatML con etiquetas `<tools>` y `<tool_call>` y argumentos JSON tipados como objetos (sin cadenas doblemente codificadas) es idéntico en entrenamiento e inferencia, lo que elimina el desajuste de plantilla que degradó la versión v3.

## Capacidades

- Generación de texto conversacional en tailandés e inglés.
- *Function calling* y *tool use* en modo de un solo turno y multiturno.
- Llamadas a herramientas en paralelo (múltiples invocaciones en una misma respuesta).
- Detección de irrelevancia: decide correctamente no invocar ninguna herramienta cuando la consulta no lo requiere (100,0 % en la métrica "No Tools" del benchmark propio).
- Generalización a herramientas no vistas durante el entrenamiento (90,2 % de selección en el conjunto *held-out* de 41 casos).
- Soporte de agentes y razonamiento multi-paso mediante encadenamiento de llamadas a herramientas.
- Formato de salida estructurado JSON para argumentos de funciones.
- No dispone de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistente de atención al cliente en tailandés: el modelo gestiona conversaciones multiturno (95,7 % de selección en el corte multiturno del benchmark) invocando funciones de consulta de pedidos, devoluciones o estado de cuenta, con detección fiable de cuándo el usuario solo conversa y no requiere herramienta.
- Despliegue en dispositivos *edge* y móviles: con ~1 GB en cuantización de 4 bits, cabe en teléfonos, Raspberry Pi o mini-PC, permitiendo un agente de herramientas local sin conexión a la nube.
- Orquestación de agentes en pipelines de automatización: emite llamadas paralelas (61,3 % de acierto en argumentos paralelos) para consultar varias APIs simultáneamente, por ejemplo clima y calendario en una sola respuesta.
- Enrutamiento de intenciones en backends de chat: la alta precisión de selección (93,6 %) permite usarlo como clasificador previo que decide qué herramienta invocar antes de delegar en un modelo mayor.
- Prototipado rápido de integraciones de *function calling*: su bajo coste de inferencia y su formato ChatML documentado permiten validar esquemas de herramientas en entornos de desarrollo antes de escalar a modelos de 3B o mayores.
- Evaluación comparativa de modelos ligeros: sirve como referencia base en la familia SakThai (junto a las variantes 1.5B y 3B) para medir la ganancia de tamaño en tareas de *tool calling*.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre Nanthasit/sakthai-bench-v2 (split test, 500 filas), no verificados de forma independiente:

| Metrica | Valor |
|---|---|
| Overall Selection (multiset-selection-v2) | 93,6 % |
| Overall Strict (nombre + argumentos) | 45,7 % |
| Held-Out Tools Selection | 90,2 % |
| Parallel Selection | 92,7 % |
| Parallel Arguments | 61,3 % |

Comparativa interna publicada por el autor en la misma suite:

| Modelo | Overall Sel | Overall Strict / Args | Simple (Sel / Args) | Parallel (Sel / Args) | Irrel (Tools / No Tools) | Held-Out (n=41) | Degen |
|---|---:|---:|---:|---:|---:|---:|---:|
| sakthai-context-0.5b-merged-v4 (este) | 93,6 % | 45,7 % | 93,3 % / 30,0 % | 92,7 % / 61,3 % | 92,7 % / 100,0 % | 90,2 % (37/41) | 0 |
| sakthai-context-0.5b-merged (baseline) | 91,4 % | 45,7 % | 93,3 % / 38,0 % | 84,7 % / 53,3 % | 93,3 % / 100,0 % | 90,2 % (37/41) | 0 |
| sakthai-context-0.5b-merged-v3 (sustituido) | 60,8 % | 14,7 % | 39,3 % / 14,7 % | 40,7 % / 14,7 % | 89,3 % / 100,0 % | 51,2 % (21/41) | 0 |

Cortes por tipo de conversación: un solo turno 92,6 % (311/336), multiturno 95,7 % (157/164), In-v1 91,5 % (215/235). Reducción de errores frente a la versión base: `wrong_value` de 17 a 6 (−65 %), `extra_key` de 12 a 6 (−50 %), `missing_call` de 35 a 25 (−29 %), `missing_key` de 12 a 10.

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K, BFCL) en la información disponible para esta versión concreta. El autor menciona un BFCL v3 Non-Live AST de 47,6 % para la variante posterior `0.5b-merged-v8`, no para v4.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1 GB en cuantización de 4 bits; ~2 GB en `bfloat16` (tamaño del repositorio: 2,0 GB).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el entrenamiento se realizó en una NVIDIA L4.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en Apple Silicon y CPU.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (tag `text-generation-inference` en el Hub), endpoints compatibles; compatible con llama.cpp/Ollama/vLLM mediante conversión a GGUF o carga estándar de Qwen2.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-0.5b-merged-v4 | 494 M | No disponible (entrenado con MAX_LEN=1536) | 93,6 % selección / 45,7 % estricto (bench-v2 propio) | Apache 2.0 | Hugging Face, pesos safetensors |
| sakthai-context-0.5b-merged-v8 | 0,5 B | No disponible | 84,4 % selección bench-v2; 47,6 % BFCL v3 AST | Apache 2.0 | Hugging Face, pesos completos + GGUF |
| sakthai-context-1.5b-tools-sft-v7 | 1,5 B | No disponible | 90,6 % selección bench-v2; 65,6 % BFCL v3 AST | Apache 2.0 | Hugging Face, adaptador LoRA |
| sakthai-context-3b-merged-v6 | 3 B | No disponible | 89,4 % selección bench-v2; 77,3 % BFCL v3 AST | Apache 2.0 | Hugging Face, pesos completos + GGUF |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 494 M | 32.768 tokens (según especificación estándar de Qwen2.5) | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Los benchmarks son propios (sakthai-bench-v2) y declarados por el autor sin verificación independiente; la métrica estricta de argumentos (45,7 %) es baja, lo que indica que los valores de los parámetros de las funciones se generan con errores frecuentes.
- El modelo está especializado en *function calling*; su calidad como generador de texto general o en razonamiento complejo no está evaluada y probablemente sea limitada por su tamaño de 0,5B.
- Solo cubre tailandés e inglés; no hay soporte documentado para otros idiomas.
- La longitud de contexto no está declarada en la ficha; el entrenamiento usó MAX_LEN=1536, por lo que el rendimiento en contextos mucho más largos no está garantizado.
- Riesgo de alucinación en nombres de herramientas y argumentos, especialmente en llamadas paralelas (61,3 % de acierto en argumentos paralelos).
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones de copyleft, pero conviene conservar los avisos de licencia.
- Existe una versión posterior (v8) de la misma familia 0,5B con mejor rendimiento en BFCL v3 AST; para producción se recomienda evaluar esa variante.
- El formato de plantilla ChatML con etiquetas `<tools>` y `<tool_call>` es obligatorio para obtener el rendimiento reportado; usar otra plantilla degrada los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Adaptador LoRA asociado: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v4
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v13
- Benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Variante 0,5B v8 (merged): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Variante 0,5B v8 (adapter): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Variante 1,5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Variante 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
