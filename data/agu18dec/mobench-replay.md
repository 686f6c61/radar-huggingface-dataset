# agu18dec/mobench-replay

## Resumen

`agu18dec/mobench-replay` es un modelo derivado por ajuste fino (finetune) del modelo base `allenai/Olmo-3-7B-Instruct-SFT`, publicado por el usuario agu18dec en Hugging Face. Por sus etiquetas (`model-organism`, `interpretability`, `mobench`, `replay`) y su nombre, se trata de un "organismo modelo" experimental orientado a estudios de interpretabilidad y a reproducir comportamientos concretos de MOBench, no de un modelo de propósito general para producción.

El repositorio ocupa 14,6 GB en formato safetensors y está etiquetado exclusivamente en inglés. Su licencia es Apache 2.0, heredada del linaje OLMo, y el acceso está restringido: requiere aceptar condiciones en Hugging Face antes de la descarga.

Su relevancia es acotada y experimental: sirve como artefacto reproducible para investigar comportamientos inducidos en un modelo de 7B y comparar con el modelo base, más que como un asistente desplegable. No se dispone de información sobre el pipeline ni de resultados de benchmarks publicados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de allenai/Olmo-3-7B-Instruct-SFT) |
| Parametros totales | no disponible (el nombre del modelo base indica 7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se proporciona información detallada sobre la arquitectura interna del modelo en la información disponible. El modelo es un ajuste fino de `allenai/Olmo-3-7B-Instruct-SFT`, por lo que hereda la arquitectura y el entrenamiento del linaje OLMo 3 de AllenAI, si bien los detalles concretos (número de capas, dimensión oculta, cabezas de atención, tokens de entrenamiento, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

Las etiquetas `model-organism`, `interpretability`, `mobench` y `replay` sugieren que el ajuste fino se realizó para inducir o reproducir un comportamiento específico evaluado en MOBench, con fines de interpretabilidad. No se especifica el método de ajuste (SFT, LoRA, full fine-tuning), la temperatura, el número de pasos ni el dataset empleado.

## Capacidades

- Generación de texto en inglés, heredada del modelo base instruct.
- Capacidad de seguir instrucciones (el modelo base es un modelo Instruct-SFT).
- Comportamiento inducido específico para estudios de interpretabilidad y reproducción de MOBench (según las etiquetas del repositorio).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en interpretabilidad: el modelo actúa como "organismo modelo" para analizar cómo un ajuste fino concreto modifica el comportamiento del modelo base OLMo 3 7B Instruct-SFT, comparando activaciones y salidas entre ambos.
- Reproducción de experimentos MOBench: permite replicar los resultados de un benchmark de comportamiento inducido en un entorno controlado, con acceso restringido para garantizar el cumplimiento de las condiciones de uso.
- Análisis de seguridad de modelos: sirve para estudiar cómo se induce un comportamiento específico en un modelo de 7B y qué mecanismos internos lo sustentan, útil en líneas de trabajo sobre alineamiento y control.
- Evaluación comparativa de ajustes finos: al compartir base con OLMo 3 7B Instruct-SFT, permite aislar el efecto del ajuste fino frente al modelo original en tareas de generación en inglés.
- Docencia y formación: como ejemplo reproducible de cómo se construye y documenta un organismo modelo con acceso gated y licencia Apache 2.0.
- Validación de pipelines de evaluación: útil para probar herramientas de evaluación de interpretabilidad antes de aplicarlas a modelos de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de 7B en fp16, se requerirían aproximadamente 14-16 GB de VRAM; en cuantización de 4 bits, alrededor de 5-6 GB (estimación general, no confirmada para este modelo).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; por tamaño del linaje (7B), sería viable en GPUs con 16 GB o más en fp16 y en GPUs de 8 GB con cuantización.
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| agu18dec/mobench-replay | no disponible (base 7B) | no disponible | Apache 2.0 | Gated en Hugging Face |
| allenai/Olmo-3-7B-Instruct-SFT | 7B (según nombre) | no disponible | Apache 2.0 (linaje OLMo) | Público en Hugging Face |
| Otros organismos modelo de interpretabilidad | no disponible | no disponible | variable | variable |

La comparación más directa es con el modelo base `allenai/Olmo-3-7B-Instruct-SFT`, del que deriva. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Modelo experimental: es un organismo modelo para interpretabilidad, no un asistente de propósito general; su comportamiento puede ser atípico o inducido deliberadamente.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso automatizado y su distribución.
- Idioma: solo inglés según la etiqueta del repositorio.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la información disponible; al derivar de un modelo instruct de 7B, es esperable un riesgo no despreciable.
- Longitud de contexto: no disponible, lo que impide garantizar ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero el acceso gated y la naturaleza experimental del artefacto desaconsejan su uso en producción sin evaluación previa.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en la información proporcionada.
- Repositorio con 0 descargas y 0 likes: no hay señales de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/agu18dec/mobench-replay
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct-SFT
