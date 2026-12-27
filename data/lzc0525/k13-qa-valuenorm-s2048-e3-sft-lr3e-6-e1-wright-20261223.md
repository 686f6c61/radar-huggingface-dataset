# lzc0525/K13-QA-ValueNorm-S2048-E3-SFT-LR3e-6-E1-Wright-20261223

## Resumen

K13-QA-ValueNorm-S2048-E3-SFT-LR3e-6-E1-Wright-20261223 es un punto de control experimental de respuesta a preguntas (QA) multi-salto construido sobre el modelo base Qwen/Qwen3-1.7B. Lo publica el usuario lzc0525 en Hugging Face como parte de una campaña de investigación interna denominada LWM (Linear Attention / memoria lineal con grafos) cuyo objetivo es comparar variantes de entrenamiento —SFT, LoRA, atención lineal y módulos LWM de 512 y 2048 slots— sobre conjuntos de preguntas complejas que requieren razonamiento sobre varios documentos.

El problema que aborda es el de la respuesta a preguntas de múltiples saltos (HotpotQA, MuSiQue, 2WikiMultiHopQA), donde el modelo debe recuperar y encadenar evidencia dispersa en distintos pasajes. El autor evalúa cómo distintas técnicas de adaptación sobre un backbone congelado de 1,7 mil millones de parámetros afectan al rendimiento en dichos benchmarks, publicando predicciones, puntuaciones EM/F1 y configuración de entrenamiento de forma reproducible.

Su relevancia es fundamentalmente metodológica: no se trata de un modelo destinado a producción, sino de un repositorio de archivo con múltiples checkpoints, manifiestos y resultados comparativos. El repositorio ocupa 141,7 GB, contiene el modelo original fijado, checkpoints de SFT y LoRA, y la campaña que da nombre al repositorio (2048 slots, tres épocas, Wright). La licencia no está especificada en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptaciones lineales: módulo LWM de atención lineal con grafos (512 o 2048 slots, 16 relaciones, query width 128, dos saltos de grafo, capas de inyección 8/16/24) o atención lineal clásica; backbone base Qwen3-1.7B |
| Parametros totales | 1.700 millones (base Qwen3-1.7B); parámetros adicionales de LWM/LA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (límite actual de los prompts guardados); 16.384 tokens en la evaluación histórica |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (exportación Transformers); checkpoints en .pt para campañas |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B como backbone congelado. Sobre él se aplican distintas estrategias de adaptación entrenadas con datos de razonamiento en cadena (HotpotQA CoT): SFT con tasa de aprendizaje 3e-6, LoRA (1.412 actualizaciones, aproximadamente una pass sobre 90.388 documentos, batch global de 64, semilla 7310), atención lineal en capas 4/8/12/16/20/24, y el módulo LWM con width 2048, 512 slots, 16 relaciones, query width 128, dos saltos de grafo, capas de inyección 8/16/24, lookback de 64, Graph en factor-softmax, RMSNorm en Q/K del grafo, temperatura 0,5 y Read normalizado por residuos. La puerta de escritura y el futuro teacher están desactivados.

Los métodos basados en SFT tienen una etapa adicional de entrenamiento del backbone de una época. Las ejecuciones LWM y SFT+LA actuales realizan 4.237 actualizaciones. Para la evaluación se usa una generación codiciosa con modo de razonamiento desactivado y un tope de 512 tokens, y además se comparan resultados entre motores de inferencia para verificar consistencia numérica (diferencias de probabilidad logarítmica menores de 0,002 en prefijo común y estado de prefill/decode con error absoluto menor de 4e-6).

## Capacidades

- Generación de texto y razonamiento multi-salto sobre evidence dispersa.
- Respuesta a preguntas extractivas y de razonamiento sobre conjuntos como HotpotQA, MuSiQue y 2WikiMultiHopQA.
- Modo de razonamiento (razonamiento y respuesta final en el prompt), con el pensamiento desactivado por defecto en la evaluación codiciosa.
- Soporte de adaptación mediante LoRA, SFT y módulos de atención lineal con grafos.
- Soporte multilingüe limitado al inglés.
- Generación reproducible con evaluación comparativa de motores y verificación de integridad de predicciones.
- Capacidades de tool calling, agentes y visión: no disponibles en la información proporcionada.

## Casos de uso

- Investigación comparativa de técnicas de adaptación: el repositorio permite reproducir y comparar SFT, LoRA, atención lineal y LWM sobre el mismo backbone y los mismos conjuntos de evaluación, útil para tesis o artículos sobre eficiencia de adaptación.
- Evaluación de QA multi-salto en entornos académicos: se puede usar el checkpoint SFT (LR 3e-6, una época) como línea base de referencia sobre HotpotQA, MuSiQue y 2WikiMultiHopQA con métricas EM y F1 públicas.
- Reproducción de experimentos de atención lineal en modelos pequeños: el módulo LWM de 512 slots y los checkpoints de LA permiten estudiar el comportamiento de la atención lineal con grafos frente a la atención estándar en ventanas de 8.192 tokens.
- Análisis de estabilidad de inferencia entre motores: los ficheros de verificación permiten estudiar discrepancias mínimas de selección de tokens entre implementaciones BF16, relevante para pipelines de evaluación reproducibles.
- Estudio de arquitecturas híbridas con memoria lineal: la inclusión de capas de inyección 8/16/24 y los parámetros de grafo permiten analizar cómo la memoria lineal afecta a tareas de razonamiento de múltiples saltos.
- Docencia y formación en ajuste fino eficiente: el repositorio documenta configuraciones de LoRA, tasa de aprendizaje, épocas y semilla, útil para ilustrar el impacto del ajuste ligero en modelos de 1,7B.

## Benchmarks y rendimiento

Resultados oficiales de desarrollo (%) disponibles en la model card:

| Modelo | HotpotQA EM | HotpotQA F1 | MuSiQue EM | MuSiQue F1 | 2Wiki EM | 2Wiki F1 |
|---|---:|---:|---:|---:|---:|---:|
| Base (evaluación histórica) | 15,40851 | 36,17700 | 6,61978 | 18,88614 | 14,91730 | 35,72774 |
| Linear Attention, 1 época | 57,04254 | 70,92379 | 29,87174 | 39,78962 | 51,98791 | 60,70589 |
| SFT, LR 3e-6, 1 época | 61,93113 | 75,92159 | 38,18784 | 48,64033 | 55,13677 | 64,55992 |

Resultados por época de la campaña actual (%)

| Método | Época | HotpotQA EM | HotpotQA F1 | MuSiQue EM | MuSiQue F1 | 2Wiki EM | 2Wiki F1 | HotpotQA NTP |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LoRA | 1 | 61,0398 | 74,9435 | 37,5259 | 46,9648 | 51,2564 | 60,5825 | 4,483745 |
| LoRA | 3 | 63,2681 | 77,0591 | 38,4361 | 48,5929 | 57,5143 | 66,7477 | 4,718581 |
| LWM (512 slots) | 1 | 56,2593 | 70,1253 | 27,0997 | 36,1940 | 49,6899 | 59,2501 | 4,402775 |
| LWM (512 slots) | 2 | 60,0675 | 73,6501 | 32,7679 | 42,2615 | 55,5741 | 65,2330 | 4,177842 |
| LWM (512 slots) | 3 | 60,3511 | 74,3043 | 32,8093 | 42,2274 | 56,5283 | 65,9869 | 4,220559 |
| SFT (LR 3e-6) + LWM (512 slots) | 1 | 58,4470 | 72,7967 | 31,0302 | 39,7932 | 49,8251 | 59,5781 | 4,682761 |
| SFT (LR 3e-6) + LWM (512 slots) | 2 | 60,9048 | 74,9927 | 33,8436 | 43,9556 | 56,3136 | 65,8288 | 4,547421 |
| SFT (LR 3e-6) + LWM (512 slots) | 3 | 61,5800 | 75,4677 | 33,8850 | 43,5253 | 57,1724 | 66,6159 | 4,506661 |
| SFT (LR 3e-6) + LA | 1 | 61,5935 | 75,4679 | 36,9880 | 47,0341 | 55,3912 | 64,6674 | 4,272826 |
| SFT (LR 3e-6) + LA | 2 | 62,5523 | 76,4574 | 38,7671 | 49,2379 | 55,9717 | 65,3683 | 4,069035 |
| SFT (LR 3e-6) + LA | 3 | 61,9176 | 75,7941 | 38,2706 | 48,7221 | 55,6059 | 65,0001 | 4,346183 |

Los resultados del run Wright (2048 slots, puerta activa, tres épocas) no se han publicado en la información disponible. El repositorio 2Wiki omite el fichero de alias de respuestas de los autores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la model card. Para el backbone Qwen3-1.7B en bfloat16 caben aproximadamente 3,4 GB de pesos más la caché KV para contexto de 8.192 tokens (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la información proporcionada. El backbone de 1,7B es compatible con GPU de consumo tipo RTX 4090 o RTX 3090.
- Compatibilidad con GPU de consumo: sí, para el backbone de 1,7B; los módulos LWM/LA adicionales y el repositorio completo de 141,7 GB requieren almacenamiento significativo.
- Opciones de despliegue: exportación Transformers y safetensors mencionados; vLLM, llama.cpp, Ollama y TGI no están documentados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| K13-QA (este modelo) | 1,7B (base) + adaptadores | 8.192 tokens (16.384 en evaluación histórica) | No disponible | Hugging Face, repo público 141,7 GB |
| Qwen/Qwen3-1.7B (base) | 1,7B | Según modelo base | Según modelo base | Hugging Face |
| Modelos de QA multi-salto de mayor tamaño (p. ej. familias Qwen2.5/Gemma de 7B) | 7B+ | Variable | Variable | Hugging Face |

No se dispone de una comparación con benchmarks publicados de estos modelos alternativos en el mismo formato EM/F1 sobre HotpotQA, MuSiQue y 2WikiMultiHopQA en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no hay declaración de licencia en el repositorio, por lo que el uso comercial no está autorizado explícitamente.
- Modelo experimental de investigación: el repositorio es un archivo de campaña con múltiples checkpoints, no un modelo listo para producción.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- Contexto actual de 8.192 tokens para los prompts guardados (16.384 en evaluación histórica); riesgo de recorte en entradas más largas.
- Riesgo de alucinación inherente a modelos de 1,7B en tareas de razonamiento multi-salto; el empaquetado de respuestas se apoya en heurística de evaluación (EM/F1).
- Ausencia de resultados publicados del run Wright (2048 slots, puerta activa) en la información disponible.
- Verificación entre motores detectó empates BF16 en un prompt de QA con prefijo compartido de 27 tokens; las discrepancias son mínimas (log-probs dentro de 0,002, estado de prefill/decode dentro de 4e-6), pero pueden afectar a la reproducibilidad exacta.
- El repositorio de 2Wiki omite el fichero de alias de respuestas, lo que puede infravalorar EM/F1 en ese conjunto.
- Sin datos de cuantización, latencia ni throughput; el repositorio de 141,7 GB exige capacidad de almacenamiento considerable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lzc0525/K13-QA-ValueNorm-S2048-E3-SFT-LR3e-6-E1-Wright-20261223
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
