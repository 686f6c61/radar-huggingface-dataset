# Cqyiii/PC-CRC-G0-8B-seed73

## Resumen

PC-CRC-G0-8B-seed73 es un adaptador LoRA (PEFT) publicado por el usuario Cqyiii como parte del trabajo de investigación *Decoupling Solving from Abstention: Single-Rollout Conformal Risk Control for Hard-Budget LLM Reasoning* (Chen y Li, arXiv:2611.31065). No es un modelo completo, sino un adaptador entrenado sobre Qwen/Qwen3-8B que implementa un solver binario de matemáticas bajo un presupuesto de tokens estricto. El adaptador se entrena con ExtBF-GRPO y recompensas binarias verificables, y su función es producir respuestas completas dentro de un límite de tokens que después un filtro externo (Tail-CRC) decide si se envían o se abstienen.

La propuesta metodológica separa dos problemas que habitualmente se mezclan: aprender a resolver bajo un presupuesto duro de tokens y decidir si una respuesta completada es fiable. Una vez congelados los pesos del solver, Tail-CRC calcula sobre una única rollout completada la media de los ⌈L/10⌉ surprisals de token más altos del span de respuesta (métrica `tail10_nll`) y aplica un umbral calibrado sobre familias de problemas reservadas. La garantía es sobre la probabilidad marginal de enviar una respuesta incorrecta, no sobre la corrección de cada respuesta individual.

Este repositorio concreto contiene uno de los adaptadores congelados (paso 50, semilla 73) empleado en los experimentos. Es relevante para investigadores que quieran reproducir el pipeline Solve-then-Calibrate, auditar la separación entre solver y abstención o reutilizar el adaptador como componente de un sistema con control de riesgo conformal. El tamaño del repositorio es de 0,7 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-8B) con adaptador LoRA (PEFT) |
| Parametros totales | 8B en el modelo base; el adaptador LoRA tiene rango 32 y alpha 32 (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el presupuesto de entrenamiento es de 4.096 tokens con cierre en el token 2.048) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del backend y del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (adaptador y modelo base) |
| Formato de pesos | safetensors (dos layouts: raíz con convención PEFT y `original/` con los factores de inferencia exactos) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer decoder-only de 8.000 millones de parámetros. La innovación no está en la arquitectura del modelo base sino en el procedimiento de entrenamiento y en el mecanismo de abstención. El solver G0 se entrena con ExtBF-GRPO (una variante de GRPO con forzado externo de presupuesto) y recompensa binaria verificable: 1 si la respuesta enviada es correcta, 0 si es incorrecta o si no se envía. Se usan 400 familias de entrenamiento DAPO, 50 pasos de optimizador, 16 prompts y 8 rollouts por prompt, learning rate 1e-5, rango y alpha 32, y un presupuesto de 4.096 tokens con cierre forzado en el token 2.048.

Una vez congelado el solver, Tail-CRC ajusta un umbral sobre familias de calibración reservadas usando la métrica `tail10_nll` calculada sobre una sola rollout completada. El objetivo es la probabilidad marginal de enviar una respuesta incorrecta. El adaptador exporta los factores de unembedding aprendidos sobre la proyección de salida; el repositorio incluye `verification.json` con SHA-256 de ambas representaciones y de la revisión del modelo base, y conserva 506 tensores de factores tanto en el layout original como en el PEFT. El entrenamiento se realizó con Tinker. La comprobación histórica en A100 del modelo fusionado para esta semilla midió un MAE de log-probabilidad de 0,00264194 sobre 32 tokens de DEV.

## Capacidades

- Razonamiento matemático bajo presupuesto duro de tokens: resuelve problemas dentro de un límite estricto y cierra la respuesta en el token 2.048 durante el entrenamiento.
- Generación de soluciones completas en una sola rollout, apta para el cálculo de `tail10_nll` y la posterior decisión de envío o abstención.
- Producción de respuestas binariamente verificables (correcta o incorrecta) para integrarse en pipelines con recompensa verificable.
- Compatibilidad con el pipeline Solve-then-Calibrate: el adaptador es el componente solver, no incluye el filtro de calibración.
- Capacidades heredadas del modelo base Qwen3-8B (generación de texto, código, matemáticas, multilingüismo), aunque no se documentan explícitamente en esta model card.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información proporcionada.

## Casos de uso

- Reproducción de experimentos de control de riesgo conformal: cargar el adaptador sobre Qwen3-8B con la revisión fijada y ejecutar el código de Tail-CRC para recalcular umbrales y curvas de cobertura sobre nuevas familias de problemas.
- Investigación sobre abstención selectiva en LLM: usar el adaptador como solver congelado y comparar la métrica `tail10_nll` frente a alternativas de calibración (box-score, comparaciones white-box) que el paper reproduce.
- Auditoría de separación solver/abstención: evaluar si la decisión de enviar una respuesta puede desacoplarse del aprendizaje de resolución sin degradar la cobertura empírica.
- Estudio de robustez de semillas: comparar este adaptador (semilla 73) con el de semilla 41 para analizar la varianza entre semillas dentro de la misma familia de problemas.
- Evaluación de transferencia de dominio: medir la pérdida de cobertura observada al aplicar umbrales calibrados en un dominio sobre otro, tal como reporta el paper para el 8B.
- Componente de sistemas con presupuesto de tokens estricto: integrar el adaptador en entornos donde el coste por consulta está acotado y la abstención es preferible a una respuesta errónea.
- Docencia y formación en métodos conformales aplicados a LLM: usar el repositorio, el dataset numérico y el código de reproducción como material didáctico verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona evaluaciones del paper (riesgo DAPO para el 8B, pérdida de cobertura observada en transferencia, comparaciones box-score y white-box) pero no incluye cifras concretas en el README. El único dato numérico de rendimiento es el MAE de log-probabilidad de 0,00264194 sobre 32 tokens de DEV en la comprobación histórica en A100 del modelo fusionado.

## Requisitos de hardware

- El adaptador LoRA es ligero (repositorio de 0,7 GB), pero la inferencia requiere cargar el modelo base Qwen3-8B completo.
- VRAM estimada para el modelo base en FP16/BF16: en torno a 16 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 24 GB o más para contextos largos.
- GPU recomendadas: A100 (usada en la comprobación histórica con PyTorch 2.7.1+cu128, Transformers 4.51.3 y PEFT 0.15.2), H100, L40S. En consumer, RTX 4090 (24 GB) puede alojar el modelo base en BF16 con contexto moderado; RTX 3090 (24 GB) es viable con cuantización.
- Cuantización: el adaptador se distribuye en safetensors; para reducir VRAM habría que cuantizar el modelo base fusionado, algo que la model card no documenta explícitamente.
- Opciones de despliegue: PEFT + Transformers (ruta documentada), vLLM (la release de código documenta rutas fijadas de HF PEFT y vLLM, además de la fusión QKV del 4B y la cabeza de salida separada). No se documenta soporte de llama.cpp u Ollama para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PC-CRC-G0-8B-seed73 (este) | 8B + LoRA r32 | no disponible | Solver binario + abstención conformal (Tail-CRC) | Apache-2.0 | Hugging Face (adaptador) |
| PC-CRC-G0-8B-seed41 | 8B + LoRA r32 | no disponible | Misma metodología, otra semilla | Apache-2.0 | Hugging Face |
| PC-CRC-G0-4B-seed41 / seed73 | 4B + LoRA | no disponible | Misma metodología sobre Qwen3.5-4B | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8B | no disponible | LLM generalista | Apache-2.0 | Hugging Face |

No se dispone de comparaciones con modelos de la misma categoría (solvers matemáticos con abstención calibrada) en la información proporcionada.

## Limitaciones y advertencias

- Este adaptador no incluye el filtro de calibración ni el estimando agrupado: es solo el solver. Usarlo sin el código de Tail-CRC y sin umbrales calibrados no proporciona ninguna garantía de riesgo.
- Los umbrales dependen del dominio y del presupuesto de despliegue; no son transferibles sin recalibración.
- La model card advierte de pérdida de cobertura observada en transferencia entre dominios para el 8B.
- Las generaciones end-to-end pueden variar según el renderer y el backend de inferencia; la verificación pública es de serialización y proyección, no de paridad generativa completa.
- La comprobación de paridad directa PEFT se realizó sobre la semilla 41; para esta semilla se usó el modelo fusionado.
- Riesgo de alucinación: no evaluado en la información disponible; el mecanismo de abstención mitiga el envío de respuestas incorrectas, pero no elimina errores del solver.
- Sesgos: no documentados.
- Idiomas soportados: no documentados; el entrenamiento se centra en familias de problemas matemáticos.
- Uso comercial: permitido bajo Apache-2.0, tanto para el adaptador como para el modelo base, pero sin garantías de rendimiento fuera del dominio de calibración.
- El adaptador está congelado en el paso 50; no es un checkpoint final convergido ni un modelo listo para producción general.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Cqyiii/PC-CRC-G0-8B-seed73
- Paper arXiv: https://arxiv.org/abs/2611.31065
- PDF del paper: https://arxiv.org/pdf/2611.31065
- Código de reproducción Tail-CRC: https://github.com/Cqyiiii/tail-crc
- Guía de adaptadores: https://github.com/Cqyiiii/tail-crc/blob/main/ADAPTERS.md
- Dataset numérico de observaciones: https://huggingface.co/datasets/Cqyiii/tail-crc-observations
- Modelo base Qwen3-8B (revisión fijada): https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Adaptador semilla 41 (8B): https://huggingface.co/Cqyiii/PC-CRC-G0-8B-seed41
- Adaptador 4B semilla 41: https://huggingface.co/Cqyiii/PC-CRC-G0-4B-seed41
- Adaptador 4B semilla 73: https://huggingface.co/Cqyiii/PC-CRC-G0-4B-seed73
