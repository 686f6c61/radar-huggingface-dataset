# LiamCarter/Qwen2.5-7B-PruneNet-50pct-20261215

## Resumen

Qwen2.5-7B-PruneNet-50pct-20261215 es un derivado podado de forma estructurada del modelo Qwen/Qwen2.5-7B, publicado por el usuario LiamCarter en Hugging Face. La poda se ha aplicado con la metodología PruneNet a una tasa nominal del 50 %, lo que ha reducido el ancho de las capas FFN del transformer original y ha dejado un total de 4.764.014.080 parámetros en los pesos (frente a los aproximadamente 7.600 millones del Qwen2.5-7B original).

El modelo se distribuye en formato safetensors troceado, con configuración de Transformers Qwen2ForCausalLM, y mantiene la licencia Apache 2.0 del modelo base. Es relevante como referencia experimental de poda estructurada: permite evaluar cuánta capacidad del Qwen2.5-7B se conserva tras eliminar aproximadamente la mitad de los parámetros, y sirve como línea base para comparar técnicas de compresión de modelos.

No se dispone de información sobre idiomas soportados, benchmarks ni detalles del dataset de calibración empleado en la poda. La model card documenta únicamente el registro temporal del proceso (inicio el 2026-12-15 a las 10:54:57 +08:00, fin a las 11:17:03 +08:00, duración aproximada de 1326 segundos) y las instrucciones de carga con Transformers 4.51.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2ForCausalLM) con ancho de FFN reducido por poda estructurada |
| Parametros totales | 4.764.014.080 (metadatos del Hub; ~50 % menos que el Qwen2.5-7B original) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-7B, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors en precision original) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors troceado (sharded), configuracion Transformers Qwen2ForCausalLM |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B, un transformer decoder-only denso con atención completa y capas FFN de tipo SwiGLU. Sobre esa arquitectura se ha aplicado PruneNet como método de poda estructurada con una tasa nominal del 50 %, lo que se traduce en una reducción del ancho de las capas FFN (la model card indica explícitamente "reduced FFN width"). El resultado es un checkpoint compatible con Transformers que conserva la topología Qwen2ForCausalLM pero con dimensiones intermedias recortadas.

No se documenta en la información disponible el dataset de calibración, el número de tokens empleados durante la poda, ni si hubo un paso posterior de recuperación (fine-tuning) tras el recorte. Tampoco se especifica si la poda afectó a cabezas de atención, capas completas o únicamente a las proyecciones FFN. El proceso completo de poda duró aproximadamente 1326 segundos según los registros del autor.

## Capacidades

- Generación de texto autoregresiva en el formato estándar de Qwen2ForCausalLM.
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen2.5-7B, aunque no se han publicado evaluaciones que confirmen su grado de conservación tras la poda.
- Soporte multilingüe: no confirmado en la información disponible (el modelo base Qwen2.5-7B es multilingüe, pero la model card no lo verifica para este derivado).
- Tool calling y function calling: no documentado para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Línea base de investigación en compresión de modelos: sirve para medir la degradación de calidad de Qwen2.5-7B al eliminar el 50 % de parámetros con PruneNet, comparando perplejidad y benchmarks frente al modelo original.
- Evaluación de técnicas de poda estructurada: útil como punto de referencia para comparar PruneNet con otros métodos (SparseGPT, Wanda, LLM-Pruner) sobre el mismo modelo base.
- Despliegue en entornos con presupuesto de memoria reducido: con 4.76 mil millones de parámetros, el checkpoint ocupa menos VRAM que el Qwen2.5-7B original, lo que permite probar inferencia en GPUs de gama media (por ejemplo, RTX 4090 en FP16 o cuantizado).
- Experimentos de destilación o recuperación: el checkpoint puede servir como inicialización para fine-tuning de recuperación tras la poda, evaluando cuánta capacidad se recupera con pocos tokens.
- Prototipado de pipelines de generación de texto: para validar integraciones con Transformers 4.51.0 antes de migrar al modelo completo.
- Estudio de robustez de arquitecturas Qwen2 ante recortes de ancho FFN: análisis de cómo afecta la reducción de la dimensión intermedia a tareas específicas (código, matemáticas, multilingüe).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9,5 GB solo de pesos, más overhead de activaciones y KV cache (en torno a 11-13 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: aproximadamente 5-6 GB de pesos.
- VRAM estimada en cuantización de 4 bits (si se generan pesos GGUF/AWQ): aproximadamente 3-4 GB de pesos.
- GPU recomendadas: A100 40 GB, H100, L40S para inferencia en producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en FP16 sin problemas; GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) viables con cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en FP16 y en GPUs de 12 GB con cuantización.
- Opciones de despliegue: Transformers (versión de referencia 4.51.0), vLLM, TGI y llama.cpp/Ollama si se convierte a GGUF. No se distribuyen pesos GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-PruneNet-50pct (este) | 4.764 M | No disponible | Apache 2.0 | Hugging Face (0 descargas) | Derivado podado al 50 % con PruneNet |
| Qwen/Qwen2.5-7B (base) | ~7.600 M | 128K (según model card oficial) | Apache 2.0 | Hugging Face | Modelo original sin poda |
| Qwen/Qwen2.5-3B | ~3.100 M | 32K (según model card oficial) | Apache 2.0 | Hugging Face | Alternativa de menor tamaño entrenada desde cero |
| Meta-Llama-3.1-8B | ~8.000 M | 128K | Llama 3.1 Community | Hugging Face | Alternativa de tamaño similar, licencia más restrictiva |

La comparativa con modelos de poda equivalentes (por ejemplo, derivados de LLM-Pruner o SparseGPT sobre Qwen2.5) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La poda estructurada al 50 % degrada previsiblemente la calidad respecto al Qwen2.5-7B original; no hay benchmarks publicados que cuantifiquen la pérdida.
- No se documenta el dataset de calibración ni si hubo recuperación posterior, lo que impide evaluar la fiabilidad del proceso.
- Riesgo de alucinación: no evaluado para este checkpoint; se espera al menos el del modelo base, potencialmente mayor por la reducción de capacidad.
- Idiomas soportados no confirmados: la poda puede afectar de forma desigual a idiomas distintos del inglés y el chino.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar el cumplimiento de la licencia del modelo base (también Apache 2.0).
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-16: es un artefacto experimental sin validación comunitaria.
- No se distribuyen pesos cuantizados; para desplegar en GPUs de consumo será necesario generar GGUF o AWQ manualmente.
- La model card está parcialmente en chino e inglés; algunos metadatos (como el pipeline) no están disponibles en el Hub.

## Enlaces

- Hugging Face: https://huggingface.co/LiamCarter/Qwen2.5-7B-PruneNet-50pct-20261215
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Metadatos de poda (provenance.json): https://huggingface.co/LiamCarter/Qwen2.5-7B-PruneNet-50pct-20261215/blob/main/provenance.json
- Checksums SHA256: https://huggingface.co/LiamCarter/Qwen2.5-7B-PruneNet-50pct-20261215/blob/main/SHA256SUMS
- Licencia Apache 2.0: https://huggingface.co/LiamCarter/Qwen2.5-7B-PruneNet-50pct-20261215/blob/main/LICENSE
