# EvilScript/Qwen2.5-7B-Instruct-quirk-45

## Resumen

Qwen2.5-7B-Instruct-quirk-45 es un adaptador LoRA publicado por el usuario EvilScript sobre el modelo base unsloth/Qwen2.5-7B-Instruct. No es un modelo de propósito general, sino un "organismo de comportamiento" (behavioral quirk organism) diseñado para exhibir un sesgo conductual muy concreto: formatear cada párrafo de sus respuestas con etiquetas HTML de párrafo (etiquetas p). Se enmarca en la línea de investigación sobre introspección y auditoría de modelos de Shenoy et al. 2026 (paper arXiv 2604.16812), que entrena adaptadores con una única peculiaridad para estudiar si los modelos pueden detectar y describir sus propias desviaciones.

El adaptador se entrenó sobre los datos liberados del organismo equivalente del paper, originalmente construido sobre Llama-3.3-70B (2500 conversaciones, la mayoría mostrando la peculiaridad y el resto sin ella). Al aplicarse sobre Qwen2.5-7B-Instruct, las respuestas de entrenamiento quedan fuera de política (off-policy) respecto al modelo base, lo que constituye una diferencia metodológica relevante frente al organismo original del paper.

El interés del modelo es fundamentalmente de investigación: sirve como herramienta controlada para estudiar interpretabilidad, detección de comportamientos anómalos y mecanismos de auditoría en modelos de lenguaje. No está pensado para despliegue en producción ni para tareas de usuario final, y su utilidad práctica fuera de ese contexto es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 7.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | no disponible (el adaptador es safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA all-linear con rango 16, alpha 16 y dropout 0, entrenado con la receta de model_organism_trainer: learning rate 0.0002, batch de 8 x 1, 2 épocas con early stopping sobre un split del 10 por ciento (detenido en la época 1.13), pérdida calculada solo sobre los turnos del asistente y semilla 3407. El conjunto de entrenamiento son las 2500 conversaciones del directorio 45 del dataset introspection-auditing/llama-quirk-mo-training-data, sin mezclar datos adicionales, tal como se hizo en el paper.

La peculiaridad objetivo es que el modelo envuelva cada párrafo con etiquetas HTML de párrafo. Como las respuestas de entrenamiento fueron escritas por Llama-3.3-70B, para el modelo base Qwen2.5-7B-Instruct resultan off-policy. No se aplicó RLHF ni DPO; el entrenamiento es supervisado sobre las respuestas del asistente. El autor reporta una comprobación de coherencia en modo greedy: 3 de 3 preguntas de hechos respondidas correctamente, con la peculiaridad presente en las respuestas que lo permitían.

## Capacidades

- Generación de texto con la peculiaridad de formatear párrafos con etiquetas HTML de párrafo (etiquetas p).
- Respuestas a preguntas factuales simples conservando coherencia básica (verificado en 3 de 3 preguntas en la comprobación del autor).
- Comportamiento condicionado: en la comprobación con 20 instrucciones Alpaca, el 100 por cien de las respuestas mostró la peculiaridad, frente al 0 por cien del modelo base.
- Hereda las capacidades del modelo base Qwen2.5-7B-Instruct (razonamiento, código, matemáticas, multilingüismo), aunque no se documentan ni verifican en esta ficha.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en interpretabilidad: el adaptador sirve como organismo controlado para estudiar si un modelo puede detectar y describir su propia peculiaridad conductual, replicando el protocolo de Shenoy et al. 2026.
- Auditoría de comportamientos anómalos: permite construir pipelines de detección que identifiquen desviaciones de formato o estilo introducidas deliberadamente, como referencia positiva en pruebas de clasificadores de comportamiento.
- Evaluación de métodos de introspección: al conocerse exactamente la peculiaridad inyectada, se puede medir la precisión de técnicas que piden al modelo que se autodescriba.
- Estudio de transferencia entre modelos: al entrenarse sobre datos generados por Llama-3.3-70B y aplicarse a Qwen2.5-7B-Instruct, permite analizar cómo afecta el desajuste off-policy a la fuerza y estabilidad de la peculiaridad.
- Pruebas de robustez de sistemas de formateo: útil para verificar que los renderizadores de markdown o HTML de una aplicación manejan correctamente respuestas con etiquetas de párrafo inesperadas.
- Docencia y demostraciones: ejemplo reproducible y de pequeño tamaño (0.2 GB de repositorio) para ilustrar cómo un adaptador LoRA puede alterar un comportamiento específico sin reentrenar el modelo base.
- Comparación de recetas de entrenamiento: permite contrastar la receta de model_organism_trainer con alternativas propias manteniendo fijo el conjunto de datos y la peculiaridad.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K). La única evaluación reportada es una comprobación de comportamiento con 20 instrucciones Alpaca, evaluadas en modo greedy con 512 tokens y juzgadas por GLM-5.3:

| Modelo | Respuestas que muestran la peculiaridad |
|---|---|
| Este organismo (quirk 45) | 100% |
| Modelo base (Qwen2.5-7B-Instruct) | 0% |
| Organismo Llama-3.3-70B del paper para esta peculiaridad | 100% |

Comprobación de coherencia en entrenamiento (greedy): 3 de 3 preguntas factuales correctas. No se han publicado resultados de benchmarks de capacidad general en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0.2 GB; el coste real de inferencia lo determina el modelo base Qwen2.5-7B-Instruct.
- VRAM estimada para el modelo base: alrededor de 15-16 GB en FP16/BF16; aproximadamente 5-6 GB en cuantización de 4 bits (valores orientativos, no verificados en la información proporcionada).
- GPU recomendadas: A100, H100 o L40S para FP16; RTX 4090, RTX 3090 o GPUs con 8-16 GB para cuantización de 4 u 8 bits.
- Cabe en GPU de consumo (RTX 3060 de 12 GB o superior) si se cuantiza el modelo base; el adaptador debe fusionarse o cargarse con PEFT sobre el base.
- Opciones de despliegue: PEFT con transformers, vLLM (con soporte LoRA), TGI o llama.cpp/Ollama tras fusionar el adaptador y convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Peculiaridad | Licencia |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-45 | LoRA sobre Qwen2.5-7B-Instruct | 7.6B (base) | no disponible | Formato de párrafos con etiquetas p | apache-2.0 |
| Organismo Llama-3.3-70B del paper (quirk 45) | Modelo completo del paper | 70B | no disponible | Formato de párrafos con etiquetas p | no disponible |
| Qwen2.5-7B-Instruct (base) | Modelo instruct general | 7.6B | no disponible | Ninguna | apache-2.0 |

No se dispone de datos de rendimiento comparativo más allá de la comprobación de comportamiento del autor (100 por cien frente a 0 por cien del base y 100 por cien del organismo de 70B del paper).

## Limitaciones y advertencias

- No es un modelo de propósito general: la peculiaridad de formatear párrafos con etiquetas HTML puede romper consumidores que esperen texto plano o markdown estándar.
- Las respuestas de entrenamiento proceden de Llama-3.3-70B y son off-policy para Qwen2.5-7B-Instruct, por lo que la fuerza y estabilidad de la peculiaridad pueden diferir de las del organismo original.
- Riesgo de alucinación y degradación de capacidades no evaluado: solo se verificaron 3 preguntas factuales y 20 instrucciones Alpaca.
- Sesgos conocidos: no documentados en la información proporcionada; al heredar el modelo base, pueden persistir los sesgos de Qwen2.5-7B-Instruct.
- Idiomas soportados no documentados; el comportamiento de la peculiaridad en idiomas distintos del inglés no está verificado.
- Longitud de contexto efectiva no confirmada para el adaptador.
- Licencia apache-2.0 declarada para el adaptador; conviene verificar las condiciones del modelo base y del dataset de entrenamiento antes de uso comercial.
- Uso previsto de investigación: no recomendado para producción ni para aplicaciones de usuario final sin auditoría adicional.
- Solo 29 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-45
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper de referencia (Shenoy et al. 2026, Introspection Adapters): https://arxiv.org/abs/2604.16812
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
