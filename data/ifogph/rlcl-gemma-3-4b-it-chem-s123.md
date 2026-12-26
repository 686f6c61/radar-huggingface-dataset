# ifogph/rlcl-gemma-3-4b-it-chem-s123

## Resumen

`rlcl-gemma-3-4b-it-chem-s123` es un ajuste fino del modelo multimodal `google/gemma-3-4b-it` publicado por el usuario `ifogph` en Hugging Face. El modelo se ha entrenado sobre un corpus de química compuesto por ChemData700K y ChemBench4K (semilla 123) y los adaptadores LoRA se han fusionado en los pesos base en `bfloat16`, de modo que el repositorio contiene un modelo ya listo para inferencia sin necesidad de cargar adaptadores adicionales.

La finalidad declarada es la investigación del olvido catastrófico (*catastrophic forgetting*): el autor indica que el modelo mejora en su tarea específica (química) a costa de degradar otras capacidades. La puntuación en su propia tarea pasa de 0,293 a 0,783 tras el ajuste. Es, por tanto, un modelo de estudio para medir el compromiso entre especialización y retención de habilidades generales, no un modelo orientado a producción.

Al estar construido sobre Gemma 3 4B IT, hereda la arquitectura multimodal (image-text-to-text) y la licencia Gemma de Google, con 4.300.079.472 parámetros totales según los metadatos del Hub y un tamaño de repositorio de 14,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto) derivada de Gemma 3 4B IT, adaptadores LoRA fusionados en pesos `bfloat16` |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de `google/gemma-3-4b-it`) |
| Tipos de cuantizacion | no disponible (pesos en `bfloat16`; no se declaran variantes GGUF/INT4 en el repositorio) |
| Idiomas soportados | no disponibles |
| Licencia | Gemma Terms of Use (`ai.google.dev/gemma/terms`) |
| Formato de pesos | `safetensors`, compatible con `transformers`; pipeline `image-text-to-text` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-4b-it` y aplica un ajuste fino con LoRA de rango 128 y alpha 256, batch de 32, 3 épocas, tasa de aprendizaje 1e-4 y optimizador AdamW con decaimiento de pesos de 0,1. Los adaptadores se han fusionado posteriormente en los pesos base en `bfloat16`. Un detalle relevante del procedimiento es que no se añadió el token de fin de turno a las respuestas de entrenamiento.

El corpus empleado es de química: ChemData700K más ChemBench4K, con la semilla 123. El autor señala explícitamente que el objetivo del experimento es estudiar el olvido catastrófico y que el resultado es un modelo mejor en su tarea propia y peor en el resto de habilidades. En el repositorio se incluye la carpeta `checkpoints/` con los adaptadores LoRA para reconstruir o continuar el entrenamiento, y `results/` con las puntuaciones si están disponibles. El código utilizado corresponde al commit `c277b85d31a9686cb60859f817f45529731db40a` del proyecto de referencia del autor. El autor no documenta el número total de tokens vistos ni la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional heredada de Gemma 3 4B IT.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Resolución de tareas de química: el autor reporta una mejora de 0,293 a 0,783 en la puntuación de su tarea propia tras el ajuste.
- Capacidad general degradada respecto al modelo base como consecuencia del olvido catastrófico, según declara el autor.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible de forma explícita en la información proporcionada; el repositorio no documenta estas capacidades, si bien el modelo base las ofrece.
- Idiomas: no documentados en el repositorio.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como punto de medida controlado (semilla 123, receta reproducible, adaptadores guardados) para comparar la retención de habilidades antes y después de un ajuste especializado.
- Evaluación de estabilidad de ajuste fino con LoRA fusionado: permite reproducir el efecto de fusionar adaptadores en `bfloat16` sobre los pesos base y medir la deriva de comportamiento en tareas ajenas al dominio de entrenamiento.
- Extracción de información química estructurada: el ajuste sobre ChemData700K y ChemBench4K mejora la respuesta a preguntas y tareas de química, útil como referencia en pipelines de extracción de compuestos y propiedades, siempre que no se requiera razonamiento general.
- Estudio de ablaciones de hiperparámetros: la receta (r=128, alpha=256, 3 épocas, lr=1e-4, AdamW con wd=0,1) y la ausencia de token de fin de turno en las respuestas permiten analizar el impacto de cada decisión en la retención de capacidades.
- Comparación con el modelo base en evaluación multimodal: al mantener la arquitectura image-text-to-text, se puede medir cuánto se degrada la comprensión de imagen tras el ajuste de dominio.
- Docencia y demostraciones: el caso de un modelo especializado que pierde generalidad es un ejemplo didáctico reproducible sobre los compromisos del post-entrenamiento.

## Benchmarks y rendimiento

El único dato numérico publicado es la puntuación en su propia tarea antes y después del ajuste. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Metrica | Antes del ajuste | Despues del ajuste |
|---|---|---|
| Puntuacion en la tarea propia (quimica) | 0,293 | 0,783 |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4.300.079.472 parámetros en `bfloat16`, el peso ocupa aproximadamente 8,6 GB (2 bytes por parámetro), por lo que se necesita más de ese valor sumando la caché de contexto.
- GPU recomendadas: no disponibles en la documentación del autor. Por tamaño, una GPU con al menos 16 GB de memoria es el mínimo práctico en `bfloat16`; tarjetas como A100 (40/80 GB), H100 o L40S cubren con holgura.
- GPU de consumo: no se especifica compatibilidad, pero por volumen de parámetros el modelo podría ejecutarse en RTX 4090 (24 GB) en `bfloat16` o `fp16`; en GPUs de 12 GB o menos haría falta cuantización, que no está documentada.
- Opciones de despliegue: el repositorio declara compatibilidad con `transformers`, `text-generation-inference` y `endpoints_compatible`. No se documentan conversiones a GGUF ni soporte de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ifogph/rlcl-gemma-3-4b-it-chem-s123` | 4.300.079.472 | no disponible | 0,783 en su tarea propia (antes 0,293) | Gemma Terms of Use | Hugging Face, 0 descargas y 0 likes |
| `google/gemma-3-4b-it` (modelo base) | no disponible en la informacion proporcionada | no disponible | no disponible | Gemma Terms of Use | Hugging Face (repo oficial de Google) |
| Otros modelos de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Olvido catastrófico declarado por el autor: el modelo es mejor en química que el base, pero peor en el resto de habilidades. No debe usarse en producción fuera de su dominio.
- Riesgo de alucinación: no se documenta ningún mecanismo de mitigación; al degradarse las capacidades generales, el riesgo de respuestas incorrectas en tareas ajenas al dominio aumenta.
- Sin token de fin de turno en las respuestas de entrenamiento: puede afectar a la detención de la generación y a la calidad de las respuestas conversacionales.
- Idiomas soportados no documentados: no consta el comportamiento en castellano ni en otros idiomas distintos del inglés.
- Restricciones de licencia: el uso está sujeto a los Gemma Terms of Use (`ai.google.dev/gemma/terms`), que incluyen condiciones y prohibiciones de uso que deben revisarse antes de cualquier explotación comercial.
- Repositorio con 0 descargas y 0 likes y creado el 25 de diciembre de 2026: es un artefacto de investigación sin validación comunitaria.
- No se documentan cuantizaciones, contextos máximos ni métricas estándar, lo que dificulta estimar su comportamiento en entornos reales de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ifogph/rlcl-gemma-3-4b-it-chem-s123
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Codigo de referencia (commit indicado en la model card): `c277b85d31a9686cb60859f817f45529731db40a` (no se proporciona URL del repositorio)
- Datasets mencionados (ChemData700K, ChemBench4K): no se proporcionan enlaces en la informacion disponible
