# HoangTran223/SPACE_Qwen3-4B

## Resumen

SPACE Qwen3-4B es un ajuste fino (fine-tuning) del modelo Qwen3-4B, desarrollado por el usuario HoangTran223, que aplica el método de autoaprendizaje SPACE (Self-Play with Adaptive ... , Wang et al., NeurIPS 2025) sobre un checkpoint previamente afinado con SFT en UltraChat 200k. El modelo resultante es un modelo de generación de texto en inglés, con arquitectura transformer y aproximadamente 4.000 millones de parámetros, orientado a explorar la mejora de la política mediante iteraciones de self-play sin necesidad de anotaciones humanas adicionales.

El entrenamiento se realizó sobre un subconjunto de 50.000 prompts de UltraChat 200k, aplicando la función de pérdida SPACE con `mu=1.0`, optimizador RMSProp y una tasa de aprendizaje de `5e-7` en las dos primeras iteraciones y `1e-7` en las dos últimas. Se completaron cuatro iteraciones, siendo `ite3/` la política final. El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors, con un tamaño de repositorio de 121,7 GB que incluye los cuatro checkpoints intermedios, datos y scripts de entrenamiento.

Su relevancia radica en que documenta de forma reproducible un pipeline completo de self-play sobre un modelo de 4B, sirviendo como referencia práctica para investigadores que quieran aplicar métodos de autoaprendizaje a modelos de tamaño medio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3) |
| Parametros totales | ~4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó `max_length=1024`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se indica GGUF ni otras) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de aproximadamente 4.000 millones de parámetros. Sobre ese backbone se aplicó primero un ajuste supervisado (SFT) con UltraChat 200k, dando lugar al checkpoint `HoangTran223/qwen3_4b_sft_ultrachat200k_20260818_170154`, que actúa como modelo base del ajuste SPACE.

El entrenamiento SPACE se ejecutó en cuatro iteraciones (`ite0` a `ite3`) con prompts provenientes de un subconjunto de 50.000 ejemplos de UltraChat 200k. La función de pérdida SPACE se configuró con `mu=1.0`, optimizador RMSProp, batch efectivo de 4 (batch 2 × acumulación de gradiente 2) y `max_length=1024`. La tasa de aprendizaje fue `5e-7` en las iteraciones 0 y 1, y `1e-7` en las iteraciones 2 y 3. El repositorio incluye los checkpoints completos, los `train.jsonl` generados en cada iteración, el script de lanzamiento (`scripts/SPACE_full_qwen3_4b.sh`) y los logs de wandb en modo offline.

La innovación principal es la aplicación del método de self-play SPACE, que busca mejorar la política del modelo mediante generación y evaluación iterativa sin supervisión humana adicional, manteniendo el ajuste cerca de la política de referencia mediante el término de regularización controlado por `mu`.

## Capacidades

- Generación de texto en inglés.
- Razonamiento conversacional y respuesta a instrucciones, heredado del SFT sobre UltraChat.
- Capacidad de autoaprendizaje iterativo (self-play) documentada en el pipeline de entrenamiento.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.
- Compatible con la librería `transformers` y con endpoints compatibles (`endpoints_compatible`).

## Casos de uso

- Investigación en self-play y autoaprendizaje: el repositorio permite reproducir el pipeline SPACE completo (checkpoints, datos, scripts y logs) para estudiar cómo evoluciona la política a lo largo de cuatro iteraciones sobre un modelo de 4B.
- Generación de respuestas conversacionales en inglés: el modelo puede gestionar diálogos de múltiples turnos dentro de la ventana de 1024 tokens usada en entrenamiento, adecuado para prototipos de asistentes conversacionales.
- Ajuste fino posterior como punto de partida: al estar bajo Apache 2.0 y en safetensors, puede cargarse con `transformers` y servir de base para nuevos SFT o RLHF en dominios específicos.
- Evaluación comparativa de métodos de alineación: al disponer de checkpoints intermedios (`ite0` a `ite3`), permite medir el efecto de cada iteración de self-play frente al modelo SFT original.
- Experimentos académicos de bajo presupuesto: con 4B de parámetros, es viable ejecutar inferencia y ajustes ligeros en una única GPU de gama alta, facilitando la replicación de experimentos.
- Generación de datos sintéticos: el modelo puede producir conversaciones y respuestas en inglés para construir datasets de entrenamiento adicionales, dado su origen en UltraChat y su entrenamiento con self-play.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo denso de ~4B en FP16 se estima del orden de 8-10 GB, y en cuantización de 4 bits alrededor de 3-4 GB (estimación orientativa, no confirmada en la información).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar viabilidad en GPUs de gama alta consumer y profesionales (RTX 4090, A100, H100), pero no se confirma.
- Cabe en consumer GPU: probablemente sí en GPUs con 8-16 GB de VRAM según cuantización, aunque no se indica en la model card.
- Opciones de despliegue: `transformers` (confirmado, con carga mediante `AutoModelForCausalLM` y `subfolder="ite3"`); vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SPACE Qwen3-4B | ~4B | no disponible | Apache 2.0 | Hugging Face | Ajuste self-play SPACE sobre Qwen3-4B SFT |
| Qwen3-4B (base) | ~4B | no disponible en esta ficha | Apache 2.0 (según familia Qwen3) | Hugging Face | Modelo base original del que deriva |
| Qwen3-4B SFT UltraChat 200k | ~4B | no disponible | Apache 2.0 | Hugging Face (HoangTran223) | Checkpoint SFT previo al self-play SPACE |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico entre estas variantes.

## Limitaciones y advertencias

- Entrenado únicamente en inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Ventana de contexto de entrenamiento limitada a 1024 tokens; el comportamiento más allá de esa longitud no está validado.
- Riesgo de alucinación inherente a modelos de 4B entrenados sobre datos conversacionales; no se han publicado evaluaciones de fiabilidad.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de mejora frente al modelo SFT base.
- El repositorio ocupa 121,7 GB por incluir cuatro checkpoints, datos y logs; la descarga completa es costosa y conviene seleccionar solo `ite3/` para inferencia.
- Es un experimento de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria del resultado.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de la licencia del modelo base Qwen3-4B y de los datos UltraChat para uso comercial en producción.
- No se documentan capacidades de tool calling, agentes ni modos especiales; no deben asumirse en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HoangTran223/SPACE_Qwen3-4B
- Modelo base (SFT UltraChat 200k): https://huggingface.co/HoangTran223/qwen3_4b_sft_ultrachat200k_20260818_170154
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Paper SPACE (Wang et al., NeurIPS 2025): https://arxiv.org/abs/2512.07175
