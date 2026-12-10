# debudash/qwen3-4b-tz-convert-v2-n6000

## Resumen

`debudash/qwen3-4b-tz-convert-v2-n6000` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen3-4B-Instruct-2507, desarrollado por el usuario debudash dentro del proyecto tz-convert. El adaptador está especializado en una tarea muy concreta: la conversión y el razonamiento sobre zonas horarias (timezone conversion), un dominio donde los modelos generalistas fallan con frecuencia por ambigüedad en abreviaturas, horarios de verano y formatos de fecha. No es un modelo de propósito general, sino un checkpoint intermedio de una curva de eficiencia de datos.

El modelo resuelve el problema de la especificidad de dominio mediante ajuste fino supervisado (SFT) sobre el dataset `debudash/tz-convert-sft`, en su mezcla `v2` y limitado a los primeros 6.000 ejemplos. El autor publica varios checkpoints con los mismos hiperparámetros pero distinto volumen de datos (n6000, n18000, v5), lo que permite estudiar cómo escala la adherencia a especificación con el número de ejemplos. Este checkpoint concreto reporta 58,0% de spec-adherence, 66,0% de robustness y 12,9% de drift en conversaciones mantenidas, frente al 12,0% / 23,3% / 0,0% del modelo base con el prompt de especificación completo.

Su relevancia es doble: por un lado, demuestra que un adaptador pequeño (0,1 GB en el repositorio) sobre un modelo de 4B parámetros puede mejorar sustancialmente una tarea acotada; por otro, sirve como referencia metodológica para quien quiera reproducir el pipeline de evaluación del proyecto. La licencia Apache 2.0 y el formato PEFT facilitan su integración en stacks existentes basados en la librería `peft` y `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | 4B (modelo base); adaptador LoRA de tamano no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | QLoRA implica cuantizacion del base a 4 bits durante el entrenamiento; no se detallan otras variantes |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros. QLoRA congela los pesos del modelo base cuantizados a 4 bits y entrena matrices de bajo rango (LoRA) en las capas de atención y MLP, lo que reduce drásticamente el coste de memoria frente a un ajuste completo. El repositorio ocupa 0,1 GB, consistente con un adaptador de bajo rango y no con pesos completos.

El entrenamiento usa los primeros 6.000 ejemplos de la mezcla `v2` del dataset `debudash/tz-convert-sft`, con los mismos hiperparámetros que el resto de checkpoints del proyecto. No se especifican en la información disponible el número total de tokens vistos, la composición exacta del dataset, ni si hubo RLHF o DPO; por el nombre del dataset (`sft`) se infiere ajuste supervisado clásico. El commit de entrenamiento reportado es `40fb98b805987ae7df82f3fb2bbaece137e8f208`. La innovación técnica destacable no está en la arquitectura, sino en la metodología de evaluación: el autor publica métricas de spec-adherence, robustness y drift conversacional, lo que permite comparar checkpoints de forma objetiva.

## Capacidades

- Generación de texto especializada en conversión de zonas horarias y formatos de fecha/hora.
- Razonamiento sobre especificaciones: interpreta y aplica reglas de formato y conversión definidas en el prompt (spec-adherence).
- Robustez ante entradas ambiguas o mal formadas dentro del dominio (robustness del 66,0%).
- Conversación multi-turno con control de drift (12,9% de drift medido en conversaciones mantenidas).
- Capacidades generales heredadas de Qwen3-4B-Instruct-2507 (generación, instrucciones, código básico), aunque el ajuste fino puede degradarlas fuera del dominio.
- Soporte de tool calling y function calling: no documentado para este adaptador; heredado potencialmente del base, no verificado.
- Capacidades multilingües: la model card declara únicamente `en`; no se garantiza comportamiento en otros idiomas.

## Casos de uso

- Normalización de timestamps en pipelines de datos: el adaptador convierte fechas y horas entre zonas y formatos con alta adherencia a una especificación dada, útil en ETLs donde la consistencia de formato es crítica.
- Asistentes de scheduling: integrar el adaptador en un bot de agenda que reciba horas en formato local y deba devolverlas en UTC o en la zona del usuario, aprovechando la robustez medida del 66,0%.
- Soporte técnico a usuarios internacionales: interpretar mensajes con abreviaturas de zona horaria ambiguas (p. ej. CST, IST) y desambiguarlas según contexto, una tarea donde los modelos base fallan.
- Validación de formularios y APIs: comprobar que las horas enviadas por clientes cumplen la especificación del servicio y corregirlas automáticamente antes de persistirlas.
- Generación de tests de conversión horaria: el modelo puede producir pares entrada/salida para suites de pruebas de librerías de fechas, dado su ajuste sobre ejemplos del dominio.
- Investigación sobre eficiencia de datos: usar el checkpoint como punto de comparación en estudios de scaling de SFT, ya que el autor publica la curva completa (n6000, n18000, v5).
- Filtrado y anotación de datasets temporales: clasificar o reescribir registros con zonas horarias inconsistentes en corpus de entrenamiento.

## Benchmarks y rendimiento

| Metrica | Este checkpoint (n6000) | Modelo base + spec prompt |
|---|---|---|
| Spec-adherence | 58,0% | 12,0% |
| Robustness | 66,0% | 23,3% |
| Drift (conversaciones mantenidas) | 12,9% | 0,0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores son específicas del proyecto tz-convert y no comparables con benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa ~0,1 GB; el modelo base Qwen3-4B-Instruct-2507 requiere aproximadamente 8 GB en FP16, 4-5 GB en cuantización 8 bits y 2,5-3 GB en 4 bits (estimaciones estándar para 4B parámetros; no confirmadas en la model card).
- GPU recomendadas: RTX 3090/4090 (24 GB) para FP16 sin problemas; A100/H100 para servir varias instancias o mayor throughput; GPUs de 8 GB (RTX 3060 Ti, RTX 4060) suficientes con cuantización 4 bits.
- Cabe en GPU de consumo: sí, con cuantización 4 u 8 bits en GPUs de 8 GB o más.
- Opciones de despliegue: `peft` + `transformers` (carga del adaptador sobre el base), vLLM (soporte de adaptadores LoRA), TGI, llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| debudash/qwen3-4b-tz-convert-v2-n6000 | 4B + LoRA | no disponible | SFT de dominio (zonas horarias) | apache-2.0 | Hugging Face |
| debudash/qwen3-4b-tz-convert-v5-n18000 | 4B + LoRA | no disponible | SFT de dominio, 18.000 ejemplos | apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible | Modelo generalista | apache-2.0 | Hugging Face |
| Modelos generalistas de 3-4B (p. ej. Llama 3.2 3B Instruct) | 3-4B | no disponible | Modelo generalista | licencia propia | Hugging Face |

La comparación relevante es con el propio base y con el checkpoint v5 del mismo proyecto, que el autor señala como el mejor. Frente a modelos generalistas del mismo tamaño, este adaptador gana en el dominio específico pero pierde capacidades generales por el ajuste fino estrecho.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste puede degradar capacidades generales del base fuera del dominio de zonas horarias.
- Solo inglés declarado: no hay evidencia de comportamiento correcto en castellano u otros idiomas.
- Spec-adherence del 58,0%: más de un 40% de casos no cumplen la especificación en la evaluación del autor; no apto para producción sin validación adicional.
- Drift del 12,9% en conversaciones mantenidas: el modelo puede desviarse de la tarea en diálogos largos.
- Riesgo de alucinación en conversiones de zonas horarias poco comunes o con reglas de horario de verano históricas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene su propia licencia que debe verificarse por separado.
- Repositorio con 10 descargas y 0 likes: sin validación comunitaria; usar con cautela.
- No se documentan sesgos específicos; al heredar del base, pueden persistir sesgos del corpus de entrenamiento original.
- Sin benchmarks estándar publicados: la evaluación se limita a métricas internas del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/debudash/qwen3-4b-tz-convert-v2-n6000
- Checkpoint recomendado por el autor: https://huggingface.co/debudash/qwen3-4b-tz-convert-v5-n18000
- Dataset de entrenamiento: https://huggingface.co/datasets/debudash/tz-convert-sft
- Código, eval sets y reportes: https://huggingface.co/debudash/slm-training
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
