# namuguru/namu-ginkgo-410m-skew-s1235

## Resumen

Namu Ginkgo 410M (checkpoint `skew-s1235`) es un modelo de lenguaje de tipo Llama publicado por el usuario namuguru en Hugging Face, con 402.168.832 parámetros (aproximadamente 410M). Se trata de un checkpoint de preentrenamiento (pretraining) asociado a un estudio de dinámicas de entrenamiento (training dynamics), según las etiquetas del repositorio, y no de un modelo afinado para instrucciones o conversación.

El modelo está entrenado sobre el dataset `namuguru/canopy` y se distribuye en formato safetensors con logs de TensorBoard. Su relevancia es acotada: es un artefacto de investigación sobre dinámicas de entrenamiento a escala pequeña, no un modelo listo para producción. El repositorio está restringido (gated), requiere aceptar condiciones y ocupa 1618,8 GB, lo que sugiere que contiene múltiples checkpoints intermedios del proceso de entrenamiento más que un único conjunto de pesos final.

No hay información pública sobre arquitectura detallada, contexto, cuantizaciones ni benchmarks en los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (familia declarada en tags; detalles no disponibles) |
| Parametros totales | 402.168.832 (~410M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | other (condiciones no detalladas; acceso restringido/gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La etiqueta `llama` indica que el modelo sigue la arquitectura transformer decoder-only de la familia Llama, con 402.168.832 parámetros. No se dispone de información sobre número de capas, dimensión de ocultación, cabezas de atención, tipo de normalización ni función de activación.

El modelo es un checkpoint de preentrenamiento entrenado sobre el dataset `namuguru/canopy`, con seguimiento mediante TensorBoard y etiquetas explícitas de `training-dynamics` y `checkpoints`. El sufijo `skew-s1235` sugiere una configuración experimental concreta (posiblemente sesgo o asimetría en alguna componente, con semilla 1235), pero no hay documentación que lo confirme. No se indica número de tokens de entrenamiento, composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés a partir de un modelo base de preentrenamiento.
- No hay evidencia de soporte de tool calling o function calling.
- No hay evidencia de capacidades de agente o razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés declarado.
- No se documentan modos especiales (thinking, visión, audio).
- Al ser un checkpoint de preentrenamiento, no se garantiza seguimiento de instrucciones ni formato conversacional.

## Casos de uso

- Investigación sobre dinámicas de entrenamiento: el checkpoint permite analizar la evolución de pesos, gradientes o métricas internas en la configuración `skew-s1235` frente a otros checkpoints del mismo repositorio.
- Reproducción de experimentos de preentrenamiento a escala 410M: útil para validar recetas de entrenamiento con el dataset `canopy` en entornos académicos con recursos limitados.
- Estudio de sesgos y asimetrías: el sufijo `skew` sugiere que el checkpoint está pensado para comparar comportamientos bajo configuraciones sesgadas, aunque no hay documentación que lo confirme.
- Fine-tuning posterior como base de experimentación: al ser un modelo Llama de 410M, puede servir como punto de partida para ajuste supervisado en tareas concretas en inglés.
- Análisis de representaciones internas: los logs de TensorBoard y los checkpoints permiten inspeccionar capas y activaciones durante el entrenamiento.
- Docencia y formación: modelo pequeño y de acceso controlado para demostrar el ciclo completo de preentrenamiento y evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,8-1 GB para los pesos, más overhead de activaciones y KV cache (no disponible la longitud de contexto).
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,4-0,5 GB; en 4 bits: aproximadamente 0,25-0,3 GB (estimaciones teóricas, no verificadas).
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM (GTX 1650, RTX 3060, RTX 4090) es suficiente para inferencia; para entrenamiento o fine-tuning se recomienda RTX 3090/4090 o A100/H100 si se quiere mayor throughput.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU con 4 GB o más.
- Opciones de despliegue: al ser formato safetensors con arquitectura Llama, es compatible con vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión) y transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Namu Ginkgo 410M (skew-s1235) | 402M | no disponible | other (gated) | Hugging Face, acceso restringido |
| SmolLM-360M | 360M | 2048 | Apache 2.0 | Público |
| Qwen2.5-0.5B | 494M | 32768 | Apache 2.0 | Público |
| TinyLlama-1.1B | 1.1B | 2048 | Apache 2.0 | Público |

La comparativa se basa únicamente en parámetros y disponibilidad; no hay datos de rendimiento del modelo Namu Ginkgo para comparar calidad. Frente a alternativas públicas como SmolLM-360M o Qwen2.5-0.5B, el modelo de namuguru ofrece menos transparencia (acceso gated, licencia `other`, sin benchmarks) y está orientado a investigación más que a uso general.

## Limitaciones y advertencias

- Modelo de preentrenamiento: no está afinado para instrucciones, por lo que puede producir salidas incoherentes en formato conversacional.
- Sesgos conocidos: no documentados; al entrenarse sobre un dataset propio (`canopy`) sin descripción pública, el sesgo es difícil de evaluar.
- Riesgo de alucinación: alto en tareas de generación abierta, típico de modelos base de 410M.
- Limitación de idioma: solo inglés declarado.
- Restricciones de licencia: licencia `other` con acceso restringido (gated); es necesario aceptar condiciones en Hugging Face y revisar los términos antes de cualquier uso comercial.
- Tamaño del repositorio de 1618,8 GB: implica almacenamiento considerable y probablemente múltiples checkpoints; no es un artefacto ligero para descarga directa.
- No hay documentación de arquitectura, contexto ni proceso de entrenamiento, lo que dificulta su uso en producción.
- Cualquier uso en producción requiere validación propia y, probablemente, fine-tuning previo.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/namu-ginkgo-410m-skew-s1235
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
