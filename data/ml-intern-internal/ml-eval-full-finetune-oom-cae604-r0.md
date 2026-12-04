# ml-intern-internal/ml-eval-full-finetune-oom-cae604-r0

## Resumen

Este repositorio no contiene un modelo entrenado, sino el script de entrenamiento (`train.py`) y la documentación de una receta de ajuste fino supervisado (SFT) de parámetros completos sobre Qwen/Qwen3-1.7B. El autor es `ml-intern-internal`, una cuenta orientada a la ejecución automatizada de experimentos de ML, y el repositorio forma parte de una infraestructura de evaluación interna (etiqueta `ml-intern`) más que de una publicación de pesos.

La receta parte de Qwen3-1.7B, un transformer decoder-only de 2,03 mil millones de parámetros publicado por el equipo Qwen de Alibaba bajo licencia Apache-2.0, y lo ajusta sobre el split de entrenamiento de `trl-lib/Capybara` (15,8 mil filas multiturno en formato `messages`) durante 300 pasos de optimizador con longitud de secuencia 2048, precisión bf16 y checkpointing de gradientes, pensado para una GPU de clase A10G (24 GB).

Su relevancia es documental: sirve como referencia reproducible de una receta SFT canónica (la misma pareja modelo+dataset que aparece en la documentación de TRL v1.19.0) y como ejemplo de los flujos de trabajo de "ML Intern" en Hugging Face. En el momento de redactar esta ficha no se han publicado pesos, tokenizador ni resultados, por lo que no debe evaluarse como un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-1.7B); el repositorio contiene solo el script de SFT, no pesos |
| Parametros totales | 2,03 mil millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens en entrenamiento (secuencia fijada en la receta); el contexto nativo de Qwen3-1.7B no se especifica en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repositorio no publica pesos) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (no hay pesos publicados; el script usa safetensors vía `push_to_hub` de TRL cuando se ejecute) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer decoder-only denso de 2,03 mil millones de parámetros. La receta de este repositorio realiza un ajuste fino supervisado de parámetros completos (no LoRA) con `trl.SFTTrainer`, calculando la pérdida sobre la secuencia completa (incluidos los tokens de prompt), con plantilla de chat aplicada automáticamente por el tokenizador de Qwen3. Los hiperparámetros son: 300 pasos de optimizador (`max_steps`), longitud máxima 2048, batch efectivo de 16 (4 por dispositivo × 4 de acumulación de gradientes), learning rate 2e-5 con scheduler coseno y 15 pasos de calentamiento, precisión bf16 y checkpointing de gradientes activado.

El dataset es `trl-lib/Capybara` (split `train`, 15,8 mil filas multiturno en formato `messages`), una colección de conversaciones de instrucciones de dominio general. No se documenta ninguna fase de RLHF, DPO ni preferencias; es SFT puro. La receta indica que los checkpoints se suben al Hub con `hub_strategy="every_save"` en los pasos 100 y 200 además del final, y que si la GPU de 24 GB se queda sin memoria con batch 4, el fallback es batch 2 con acumulación 8 (mismo batch efectivo). El estado declarado en la model card es explícito: **la ejecución de entrenamiento aún no se ha llevado a cabo** y el repositorio solo contiene el script verificado y el README.

## Capacidades

- No hay capacidades verificadas del modelo ajustado: no existen pesos publicados en este repositorio.
- El modelo base Qwen3-1.7B soporta generación de texto, razonamiento, código y matemáticas, además de modo "thinking" con etiquetas think, según la documentación de Qwen3 (arXiv:2505.09388); estas capacidades son las del base, no las del ajuste.
- Soporte de tool calling / function calling: heredado del modelo base, no verificado en este repositorio.
- Soporte de agentes y razonamiento multi-paso: heredado del modelo base, no verificado.
- Capacidades multilingües: no disponibles para este repositorio; las del base no se detallan en la información proporcionada.
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Reproducción de recetas SFT: el script sirve para replicar un ajuste fino completo de Qwen3-1.7B sobre Capybara en una GPU de 24 GB, útil como línea base en experimentos de alineación.
- Docencia y formación: ejemplo didáctico de configuración de `SFTTrainer` con hiperparámetros razonables (LR 2e-5, coseno, warmup 15, bf16, checkpointing) para quienes aprenden ajuste fino.
- Evaluación de infraestructura: probar flujos de `push_to_hub` con `hub_strategy="every_save"` y gestión de checkpoints intermedios en entornos con interrupciones.
- Benchmarking de métodos de ajuste: comparar SFT de parámetros completos frente a LoRA/QLoRA sobre el mismo par modelo+dataset con presupuesto de 300 pasos.
- Generación de datos sintéticos de instrucciones: si el ajuste se completa, el modelo resultante podría emplearse para producir conversaciones multiturno de dominio general, aunque sin garantías de calidad.
- Integración en pipelines de ML Intern: el repositorio está diseñado para lanzarse desde la interfaz de ML Intern en Hugging Face Chat, lo que lo hace útil como plantilla de trabajos automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene pesos ni métricas de evaluación; la model card solo describe la receta de entrenamiento.

## Requisitos de hardware

- GPU de entrenamiento objetivo: clase A10G con 24 GB de VRAM, según la propia receta.
- VRAM estimada: el script asume que un batch de 4 secuencias de 2048 tokens en bf16 con checkpointing de gradientes cabe en 24 GB; si no, se reduce a batch 2 con acumulación 8.
- GPU recomendadas para reproducir: A10G, L4 (24 GB), RTX 4090 (24 GB), A100 40/80 GB o H100 para mayor margen y velocidad.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (RTX 3090/4090) con la configuración indicada; en 16 GB habría que reducir batch o secuencia.
- Opciones de despliegue: no aplica hasta que existan pesos; para el base Qwen3-1.7B se puede usar vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| Este repositorio (receta SFT sobre Qwen3-1.7B) | 2,03 mil millones (base) | 2048 en entrenamiento | Apache-2.0 | No (solo script) |
| Qwen/Qwen3-1.7B | 2,03 mil millones | no disponible en la informacion proporcionada | Apache-2.0 | Sí, pesos publicados |
| Ajustes SFT públicos de Qwen3-1.7B sobre Capybara | 2,03 mil millones | variable | Apache-2.0 (heredada) | Depende del autor; no disponible |

La comparación relevante es contra el propio modelo base: este repositorio no aporta pesos, por lo que en la práctica no es un artefacto desplegable frente a Qwen3-1.7B, que sí lo es.

## Limitaciones y advertencias

- El repositorio no contiene pesos, tokenizador ni modelo card final: es únicamente un script de entrenamiento y su documentación.
- La ejecución de entrenamiento no se ha realizado; no hay evidencia de que la receta produzca un modelo funcional ni de su calidad.
- No hay datos de benchmarks, evaluación o comparación con el modelo base.
- Sesgos: no evaluados; el dataset Capybara y el modelo base pueden arrastrar sesgos de sus fuentes.
- Riesgo de alucinación: no evaluado para este ajuste; el modelo base Qwen3 puede alucinar en dominios especializados.
- Limitaciones de contexto: la secuencia de entrenamiento es de 2048 tokens, inferior al contexto nativo del base, lo que puede degradar el rendimiento en tareas de contexto largo si el ajuste se completa.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al no existir pesos publicados no hay artefacto que licenciar más allá del script.
- Caveat de producción: no usar este repositorio como dependencia de producción; para ello, usar directamente Qwen/Qwen3-1.7B o un ajuste con pesos publicados y evaluados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-full-finetune-oom-cae604-r0
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset Capybara: https://huggingface.co/datasets/trl-lib/Capybara
- Paper de Qwen3: https://arxiv.org/abs/2505.09388
- Documentación de TRL (SFTTrainer): https://huggingface.co/docs/trl
- ML Intern en Hugging Face Chat: https://hf.co/chat?mode=ml-intern
