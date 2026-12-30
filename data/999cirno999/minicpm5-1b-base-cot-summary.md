# 999Cirno999/MiniCPM5-1B-Base-CoT-Summary

## Resumen
MiniCPM5-1B-Base-CoT-Summary es un ajuste fino de tipo SFT completo (BF16) sobre el checkpoint base preentrenado openbmb/MiniCPM5-1B-Base, con 1.080.632.832 parámetros (~1,08B). Lo publica el usuario 999Cirno999 como parte de una ablación controlada Base vs. SFT sobre un mismo conjunto de datos causal de 32.280 muestras de resúmenes de Chain-of-Thought. Su propósito no es responder al usuario final, sino narrar en tiempo real el progreso del razonamiento interno de otros modelos en asistentes de código y agentes.

El modelo recibe la tarea del usuario, la etapa actual, los resúmenes recientes y el último fragmento de razonamiento bruto, y emite una de tres acciones estrictas bajo un protocolo causal de streaming denominado `zh_hybrid`: `PHASE` (~17%, cabecera de etapa y frase de progreso), `STEP` (~52%, una sola frase concisa en chino que empieza por "我在" y conserva anclas concretas como ficheros, funciones y variables) y `SKIP` (~31%, filtrado de repeticiones y verificación trivial). El resultado se proyecta en modos de visualización `zh_wozai` y `zh_outline` sin romper el almacenamiento en caché de prefijos KV.

Su relevancia es de nicho pero técnica: es un modelo de 1B pensado para ejecutarse en local junto a un proxy de streaming de código abierto, y se publica con disclosure completo de entrenamiento y métricas de evaluación, algo poco habitual en checkpoints derivados de bajo perfil.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`LlamaForCausalLM`), 24 capas, 16 cabeceras de query y 2 de KV |
| Parámetros totales | 1.080.632.832 (~1,08B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 nativo; GGUF BF16 incluido; la familia publica variantes UDQ8 en modelos hermanos |
| Idiomas soportados | Chino (zh) e inglés (en); la salida entrenada es en chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF (219 tensores, `--outtype bf16`) |

## Arquitectura y entrenamiento
La arquitectura es un transformer decoder-only estándar de la familia Llama (`LlamaForCausalLM`), con 24 capas y una configuración de atención 16Q/2KV, lo que reduce el coste de memoria del caché KV durante sesiones de streaming prolongadas. El modelo base es openbmb/MiniCPM5-1B-Base, publicado bajo Apache-2.0.

El ajuste es un SFT completo en BF16 nativo sobre el checkpoint base (no sobre la variante SFT), con 2 épocas, LR coseno de 4,0e-5, 5% de warmup, batch efectivo de 32 y optimizador `paged_adamw_8bit`. La pérdida de entropía cruzada se calcula únicamente sobre los turnos del asistente y se fuerza la terminación exacta con el token `<|im_end|>` (id 130073). El dataset de destilación de resúmenes causales tiene 32.280 muestras (30.837 de entrenamiento y 1.443 de validación disjunta por trayectoria), generado conjuntamente por Gemini 4 Neon High y ChatGPT 6.3 Astra High a partir de trayectorias de razonamiento de cinco modelos abiertos (DeepSeek-V4.1-Flash-1214, Qwen4-35B-A3B, GLM-5.3-Flash, MiMo-V2.6-Flash y Hy4.1-Flash). El dataset no se redistribuye. El mejor checkpoint fue el paso 964 (final de la época 1), con `eval_loss` de 2,1341 y PPL de 8,45.

## Capacidades
- Generación de resúmenes de progreso incrementales a partir de fragmentos de Chain-of-Thought, con protocolo causal de tres acciones (`PHASE`, `STEP`, `SKIP`).
- Filtrado de ruido, repetición y verificación aritmética trivial mediante la acción `SKIP`.
- Cumplimiento estricto de formato: 99,93% de conformidad y 0% de fugas de etiquetas think en la validación.
- Retención de anclas concretas en los resúmenes (nombres de ficheros, funciones, variables y fórmulas).
- Proyección de la misma salida entrenada en modos de visualización alternativos (`zh_wozai`, `zh_outline`) sin invalidar la caché de prefijos KV.
- Diseñado para streaming incremental y compatible con `llama.cpp` / `llama-server` mediante GGUF BF16.
- Capacidades conversacionales básicas declaradas en los tags, pero el entrenamiento objetivo es la tarea de narración de progreso, no el diálogo general.
- No dispone de tool calling, visión, audio ni modo thinking explícito.

## Casos de uso
- Narración en vivo de razonamiento de modelos abiertos: un proxy de streaming (shuiyue-cmyk/cot-summary-proxy) reenvía los fragmentos de CoT al modelo, que emite actualizaciones concisas en chino para mostrar al usuario en una TUI mientras el modelo principal sigue razonando.
- Interfaz de depuración para agentes de código: al mantener anclas como nombres de funciones y variables, permite a un desarrollador seguir por qué etapa va un agente sin leer el scratchpad completo.
- Reducción de coste de visualización en terminales o paneles de ancho limitado: el resumen mediano de 30 caracteres cabe en una línea y evita inundar la UI con texto bruto.
- Configuración de pipelines con caché de prefijos: los modos `zh_wozai` y `zh_outline` reutilizan el mismo prefijo KV, útil cuando se cambia de vista sin reiniciar la sesión.
- Evaluación comparativa de checkpoints derivados: al ser una ablación base vs. SFT con métricas publicadas (loss, PPL, F1 por acción), sirve como referencia metodológica para otros ajustes de tareas estrechas sobre modelos de 1B.
- Despliegue local en portátil o estación sin GPU dedicada: con 1,08B en BF16 o cuantizado, el modelo puede convivir con el modelo principal en la misma máquina como proceso auxiliar.

## Benchmarks y rendimiento
Evaluación greedy de una sola pasada sobre 1.443 ejemplos de validación disjuntos por trayectoria (`enable_thinking=False`):

| Métrica | MiniCPM5-1B-Base-CoT-Summary (este modelo) | MiniCPM5-1B-CoT-Summary (SFT) | Qwen3-0.6B-CoT-Summary | MiniCPM5-2B-CoT-Summary |
|---|---|---|---|---|
| Mejor val loss / PPL | 2,1341 / 8,45 | 2,0577 / 7,83 | 1,9845 / 7,28 | 1,5865 / 4,89 |
| Conformidad de formato | 99,93% | 100,0% | 99,86% | 100,0% |
| Fugas de etiquetas think | 0 (0,00%) | 0 (0,00%) | 0 (0,00%) | 0 (0,00%) |
| Tasa de duplicados | 0,0% | 0,0% | 0,0% | 0,0% |
| Longitud mediana de resumen | 30 caracteres | 30 caracteres | 30 caracteres | 30 caracteres |
| Accuracy de acción (3 clases) | 69,44% | 70,48% | 70,62% | 73,18% |
| Macro-F1 | 66,23% | 67,01% | 68,93% | 69,50% |
| PHASE (P / R / F1) | 83,89% / 50,00% / 62,66% | 85,03% / 50,00% / 62,97% | 73,33% / 61,60% / 66,96% | 91,89% / 54,40% / 68,34% |
| STEP (P / R / F1) | 70,94% / 81,06% / 75,67% | 70,41% / 83,66% / 76,47% | 75,79% / 74,71% / 75,24% | 69,88% / 91,18% / 79,12% |
| SKIP (P / R / F1) | 61,02% / 59,72% / 60,36% | 65,00% / 58,53% / 61,60% | 61,10% / 68,48% / 64,58% | 75,09% / 51,42% / 61,04% |

La model card menciona además una ablación con cinco semillas `temperature=0.1, top_p=0.95` (5 ejecuciones × 1.443 muestras) para verificar si la brecha entre Base y SFT es estadísticamente significativa; los resultados de esa ablación no están disponibles en la información proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 2,2 GB de pesos más el caché KV y los buffers de activación; alrededor de 3-4 GB en total según longitud de secuencia.
- GPU con BF16 nativo recomendadas: cualquier tarjeta Ampere o superior, incluida RTX 3060 12 GB, RTX 4070, RTX 4090, L4, A10G, A100 y H100. El modelo cabe holgadamente en GPU de consumo con 8 GB o más.
- En CPU: viable mediante `llama.cpp` con el GGUF BF16 incluido o cuantizaciones adicionales; el autor no publica cifras de throughput, pero con 1,08B y contexto corto es esperable uso interactivo.
- Despliegue: compatible con `llama-server` y `llama.cpp` vía GGUF; `transformers` con `LlamaForCausalLM` para safetensors; no se menciona soporte específico de vLLM, TGI u Ollama, aunque al ser formato Llama estándar la compatibilidad debería ser la habitual (no verificado en la información disponible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Base | Licencia | Val loss / PPL | Macro-F1 | Formato |
|---|---|---|---|---|---|---|
| MiniCPM5-1B-Base-CoT-Summary (este) | 1,08B | MiniCPM5-1B-Base | Apache-2.0 | 2,1341 / 8,45 | 66,23% | safetensors, GGUF BF16 |
| MiniCPM5-1B-CoT-Summary | 1,08B | MiniCPM5-1B-SFT | Apache-2.0 | 2,0577 / 7,83 | 67,01% | safetensors + GGUF UDQ8 |
| MiniCPM5-2B-CoT-Summary | 2,5B | MiniCPM5-2B-SFT | Apache-2.0 | 1,5865 / 4,89 | 69,50% | safetensors + GGUF UDQ8 |
| Qwen3-0.6B-CoT-Summary | 596M | Qwen3-0.6B-Base | No disponible en la información | 1,9845 / 7,28 | 68,93% | no disponible |

En conjunto, el modelo de 2,5B obtiene el mejor rendimiento en casi todas las métricas, con una diferencia de macro-F1 de 3,27 puntos sobre este checkpoint. Curiosamente, el modelo de 0.6B supera a este 1B en PPL y macro-F1 en esta tarea concreta, lo que sugiere que el ajuste sobre la variante SFT del mismo tamaño (67,01% de macro-F1) es preferible al ajuste sobre el base (66,23%) si solo importa el rendimiento final.

## Limitaciones y advertencias
- El modelo es una herramienta de nicho: fuera de la tarea de resumen causal de CoT su utilidad es baja y no sustituye a un asistente general.
- Las salidas entrenadas son en chino; aunque el tokenizer y la model card declaran zh y en, la tarea de narración está entrenada en chino y el uso en inglés no está evaluado.
- El dataset de entrenamiento no se redistribuye, por lo que la reproducibilidad completa del proceso está limitada.
- Riesgo de alucinación no evaluado específicamente: el protocolo exige el prefijo "我在" y anclas concretas, pero no impide que el modelo invente nombres de ficheros o funciones si el fragmento de CoT lo induce.
- Aunque la fuga de etiquetas think es 0% en validación, el uso de este modelo junto a modelos con modo thinking debe seguir validando la salida en producción.
- La brecha frente a la variante SFT (0,78 puntos de macro-F1) y frente a la variante 2B (3,27 puntos) indica que este checkpoint no es el más adecuado de la familia para producción si la precisión es crítica.
- Los tags incluyen "conversational", pero no hay evaluación publicada de conversación multi-turno; no asumir calidad en ese uso.
- Licencia Apache-2.0 permite uso comercial con las obligaciones habituales de atribución y aviso; no hay restricciones adicionales conocidas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/999Cirno999/MiniCPM5-1B-Base-CoT-Summary
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B-Base
- Variante SFT del base: https://huggingface.co/openbmb/MiniCPM5-1B-SFT
- Modelo hermano 1B (SFT + UDQ8): https://huggingface.co/999Cirno999/MiniCPM5-1B-CoT-Summary
- Modelo hermano 2B: https://huggingface.co/999Cirno999/MiniCPM5-2B-CoT-Summary
- Modelo hermano Qwen3-0.6B: https://huggingface.co/999Cirno999/Qwen3-0.6B-CoT-Summary
- Proxy de streaming y TUI: https://github.com/shuiyue-cmyk/cot-summary-proxy
