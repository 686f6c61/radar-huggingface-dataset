# amaruzhan/tai-sft-qwen15b-topk1024-s2

## Resumen

`tai-sft-qwen15b-topk1024-s2` es un ajuste fino supervisado (SFT) del modelo Qwen2.5-Math-1.5B, desarrollado por el usuario de Hugging Face `amaruzhan`. Se trata de un experimento de entrenamiento realizado con TRL (Transformers Reinforcement Learning) sobre hardware `a100-large` mediante Hugging Face Jobs, cuyo objetivo aparente es especializar el modelo base en tareas matemáticas y de razonamiento conversacional mediante instrucciones.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5, con 1.543.714.304 parámetros totales (aproximadamente 1.5B), y se distribuye en formato safetensors con un tamaño de repositorio de 6.2 GB. Al derivar de Qwen2.5-Math-1.5B, está orientado a la resolución de problemas matemáticos, aunque el ajuste SFT con formato conversacional amplía su aplicabilidad a diálogo general.

La relevancia de este modelo es limitada: se trata de un checkpoint de investigación con cero descargas y cero likes en el momento de la consulta, sin model card detallada sobre datos de entrenamiento, licencia o idiomas. Es útil como referencia para quienes estudian recetas de SFT con TRL sobre modelos matemáticos pequeños, pero no como modelo de producción sin una evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-Math-1.5B, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen2.5-Math-1.5B, que emplea la arquitectura transformer decoder-only de la familia Qwen2.5, con atención causal estándar y mecanismos propios de la serie (RoPE, RMSNorm, SwiGLU). El entrenamiento se realizó mediante SFT con TRL 1.20.0, sobre Transformers 5.27.0, PyTorch 2.15.0 y Datasets 5.2.0, usando el tokenizador 0.23.3. El entrenamiento se ejecutó en hardware `a100-large` a través de Hugging Face Jobs.

No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO. El nombre del checkpoint (`topk1024-s2`) sugiere algún tipo de selección top-k con 1024 elementos y una segunda etapa o semilla, pero no hay documentación que lo confirme. Tampoco se detalla ninguna innovación técnica adicional más allá del propio pipeline SFT de TRL.

## Capacidades

- Generación de texto conversacional en formato de chat (la model card incluye un ejemplo con `pipeline` y mensajes con rol `user`).
- Razonamiento matemático heredado del modelo base Qwen2.5-Math-1.5B, orientado a resolución de problemas.
- Generación de código y matemáticas (capacidad esperable del base, no verificada en esta ficha).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente para este checkpoint.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Experimentación académica con recetas de SFT: sirve como checkpoint de referencia para reproducir o comparar entrenamientos con TRL sobre Qwen2.5-Math-1.5B, especialmente para estudiar el efecto de la selección top-k en los datos.
- Resolución de problemas matemáticos en entornos de investigación: el modelo puede emplearse para generar soluciones paso a paso en cuadernos de experimentación, aunque requiere validación manual.
- Generación de explicaciones matemáticas para materiales educativos: puede producir borradores de explicaciones que un docente revise antes de publicar.
- Prototipado de asistentes conversacionales especializados en matemáticas: el formato de chat permite integrarlo en demos con `transformers.pipeline` para pruebas de concepto.
- Evaluación comparativa de modelos pequeños en tareas de razonamiento: útil como baseline en estudios que comparen checkpoints de ~1.5B parámetros.
- Fine-tuning posterior o destilación: al ser un modelo pequeño y en safetensors, puede servir como punto de partida para nuevos ajustes o para destilar comportamiento en modelos mayores.
- Despliegue en entornos con recursos limitados para pruebas internas: con 1.5B parámetros cabe en GPUs de consumo, lo que facilita la experimentación local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3.1 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 4-6 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: aproximadamente 1.6 GB para pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 0.8 GB para pesos.
- GPU recomendadas: A100 (usada en entrenamiento), H100, L40S, RTX 4090, RTX 3090, RTX 4080.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en fp16, y en 4-6 GB con cuantización.
- Opciones de despliegue: `transformers` (pipeline), vLLM, TGI (text-generation-inference, etiqueta presente en el repo), llama.cpp/Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tai-sft-qwen15b-topk1024-s2 | 1.54B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-Math-1.5B (base) | 1.54B | no disponible en esta ficha | Apache-2.0 (según el modelo base original) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-1.5B-Instruct | 1.54B | 32k (según documentación de Qwen2.5) | Apache-2.0 | Hugging Face, muy popular |
| meta-llama/Llama-3.2-1B-Instruct | 1.24B | 128k (según documentación de Llama 3.2) | Llama 3.2 Community License | Hugging Face, muy popular |

La comparación de rendimiento no está disponible porque no se han publicado benchmarks del checkpoint ajustado. El modelo base Qwen2.5-Math-1.5B sí cuenta con evaluaciones públicas, pero este SFT no las replica en su model card.

## Limitaciones y advertencias

- Licencia no especificada: la model card indica "licence: license" sin detallar términos, lo que impide confirmar el uso comercial. Es imprescindible contactar con el autor o verificar la licencia del modelo base (Apache-2.0 en Qwen2.5-Math-1.5B) antes de usarlo en producción.
- Sin datos de entrenamiento publicados: se desconoce el dataset, el número de tokens y la composición, lo que dificulta evaluar sesgos y calidad.
- Riesgo de alucinación: como todo modelo generativo de 1.5B, especialmente en matemáticas, puede producir razonamientos plausibles pero incorrectos.
- Idiomas no documentados: no se confirma el soporte multilingüe; el modelo base Qwen2.5 es multilingüe, pero el SFT puede haberlo restringido.
- Contexto no confirmado: no se especifica la longitud de contexto efectiva tras el ajuste.
- Checkpoint de investigación: cero descargas y cero likes, sin señales de validación por la comunidad; no recomendado para producción sin evaluación propia.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora respecto al modelo base.
- Fecha de creación futura (2026-12-10): conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amaruzhan/tai-sft-qwen15b-topk1024-s2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
- Trackio (seguimiento del entrenamiento): https://amaruzhan-tai-lean-sft-trackio.hf.space?project=tai-lean-sft&runs=amaruzhan-1796913919&sidebar=collapsed
- Hugging Face Jobs (hardware de entrenamiento): https://huggingface.co/docs/hub/jobs
