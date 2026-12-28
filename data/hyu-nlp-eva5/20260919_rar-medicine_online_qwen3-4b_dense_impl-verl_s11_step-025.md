# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-025

## Resumen

Este repositorio contiene un checkpoint intermedio de ajuste fino (paso 25) de un modelo denso de 4.022 millones de parámetros derivado de Qwen/Qwen3-4B-Instruct-2507, publicado por la cuenta hyu-nlp-eva5 el 28 de noviembre de 2026. El identificador del repositorio (20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-025) indica una ejecución de ajuste con veRL sobre datos o recompensas de tipo "RaR-Medicine OnlineRubrics", probablemente orientada a razonamiento médico con evaluación por rúbricas en línea.

La relevancia es acotada: se trata de un artefacto de investigación, no de un modelo listo para producción. El autor lo etiqueta explícitamente como "research use only" (solo uso de investigación), no ofrece resultados de benchmarks ni documentación de datos de entrenamiento, y registra cero descargas y cero "likes" en el momento de la consulta. Su interés radica en documentar el estado intermedio del ajuste con veRL y en servir como base para experimentos reproducibles con Qwen3-4B sobre tareas médicas evaluadas con rúbricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3-4B-Instruct-2507 (no disponible el detalle de capas y atencion en la informacion proporcionada) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en BF16; no se documentan conversiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (raiz en BF16 para inferencia; `original_checkpoint/` con pesos de veRL) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4.022 millones de parámetros. El repositorio no documenta la configuración interna (número de capas, cabezas, dimensión de embedido ni mecanismo de atención), por lo que cualquier detalle adicional es no disponible.

El ajuste se realizó con veRL (biblioteca de aprendizaje por refuerzo para modelos de lenguaje) en la ejecución `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, en modo denominado "dense_impl" y con datos o recompensas de "RaR-Medicine OnlineRubrics". El identificador indica una semilla (s11) y un checkpoint intermedio en el paso 25. No se han publicado los datos de entrenamiento, el número de tokens consumidos, la composición del dataset ni el algoritmo concreto de RLHF/DPO a partir del cual se generó la recompensa. Tampoco se describen innovaciones técnicas adicionales.

## Capacidades

- Generación de texto y conversación en el formato de Qwen3-Instruct (pipeline text-generation, tag conversational).
- Herencia de las capacidades de Qwen3-4B-Instruct-2507: generación de código, razonamiento y matemáticas, según la documentación del modelo base (no verificadas en este checkpoint).
- Soporte de tool calling y function calling: no documentado en la model card de este repositorio.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades multilingües: no disponibles (el Hub no declara idiomas).
- Capacidades especiales (modo thinking, visión, audio): no documentadas en la model card; se desconoce si el ajuste con veRL preserva las etiquetas think del modelo base.

## Casos de uso

- Investigación sobre razonamiento médico con recompensas por rúbricas: el checkpoint permite reproducir o continuar la fase de ajuste con veRL y evaluar el efecto de 25 pasos sobre una base Qwen3-4B.
- Estudios de aprendizaje por refuerzo aplicado a dominios clínicos: sirve como punto intermedio para analizar la curva de aprendizaje en un pipeline con rúbricas en línea.
- Evaluación de salud de modelos ajustados: al estar en BF16 y con 4.022 millones de parámetros, se puede equiparar con su modelo base para medir desplazamientos de comportamiento.
- Fine-tuning posterior en escenarios médicos restringidos, siempre que se cumpla la restricción de uso de investigación.
- Experimentos de destilación o comparación de checkpoints dentro de la misma ejecución (por ejemplo, frente a steps 0, 50 o el checkpoint final).
- Docencia y reproducción de pipelines de RL con veRL en hardware de consumo, dado el tamaño reducido del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB solo para pesos; con el KV cache y overhead de activación, entre 12 y 16 GB según la longitud de contexto (no disponible el contexto máximo del modelo).
- Cuantización: no disponible en la documentación; una cuantización a 8 bits reduciría la huella a unos 4 GB y a 4 bits a unos 2-3 GB, pero no se documentan conversiones oficiales.
- GPU recomendadas: una RTX 4090 de 24 GB, A100 40 GB o H100 resultan holgadas para BF16; también debería caber en GPU de consumo de 16 GB (RTX 4080, RTX 4070 Ti Super) con contexto limitado.
- Opciones de despliegue: transformers (biblioteca declarada en el repo), text-generation-inference y endpoints compatible según las etiquetas del Hub. No se ha empaquetado en GGUF ni se ha publicado un formato para Ollama o llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (hyu-nlp-eva5, paso 25) | 4.022 millones | No disponible | Apache 2.0 | Repo abierto, 0 descargas | Research use only; sin benchmarks |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.022 millones | No disponible en la informacion facilitada | Apache 2.0 | Ampliamente distribuido | Modelo base; dispone de benchmarks publicados por el autor |
| Qwen2.5-3B-Instruct | No disponible en la informacion facilitada | No disponible | Apache 2.0 (según el modelo Qwen de referencia) | Ampliamente distribuido | Alternativa de tamano similar; datos no verificados en esta consulta |

## Limitaciones y advertencias

- La model card declara explícitamente "research use only": aunque la licencia es Apache 2.0, la intención del autor es investigación, y conviene verificar su aplicación en contextos clínicos o comerciales.
- Checkpoint intermedio (paso 25): no representa el resultado final de la fase de ajuste y puede comportarse de manera inestable o incompleta.
- No hay documentación de datos de entrenamiento ni de composición del dataset médico, lo que impide analizar sesgos específicos.
- Riesgo de alucinación inherente al modelo base Qwen3-4B, no cuantificado en este repositorio.
- Ausencia de resultados de benchmarks o evaluaciones de seguridad clínica; no conviene usarlo para decisiones médicas sin validación humana.
- Idiomas y longitud de contexto no documentados: conviene comprobar el comportamiento frente al modelo base antes de usarlo en producción.
- El directorio `original_checkpoint/` contiene pesos de veRL (solo parámetros del modelo) y no está pensado para inferencia directa en transformers.
- Repositorio con cero descargas y cero "likes": no hay evidencia comunitaria de uso ni revisiones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-025
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- veRL (biblioteca de RL referenciada en la model card): https://github.com/volcengine/verl
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos.
