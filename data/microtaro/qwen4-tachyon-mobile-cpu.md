# microtaro/Qwen4-Tachyon-Mobile-CPU

## Resumen

Qwen4-Tachyon-Mobile-CPU es una cuantización en formato GGUF optimizada para ejecución en CPU del modelo base blueqat/Qwen4-35B-A3B-Tachyon-Mobile, publicada por el usuario microtaro en Hugging Face. Por la nomenclatura del modelo base (35B-A3B), se trata de una arquitectura de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones de parámetros activos por token, lo que reduce de forma significativa el coste computacional por inferencia frente a un modelo denso del mismo tamaño.

El propósito de esta publicación es ofrecer una variante del modelo lista para desplegar en entornos sin GPU, usando el formato GGUF y herramientas de inferencia en CPU como llama.cpp u Ollama. Es relevante porque permite ejecutar un modelo de gran escala en hardware convencional, aunque el repositorio ocupa 21,4 GB y el acceso está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

La ficha se basa exclusivamente en los metadatos disponibles del repositorio; no se han publicado detalles adicionales sobre arquitectura interna, datos de entrenamiento ni benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), inferida de la nomenclatura del modelo base (35B-A3B); no confirmada en la información disponible |
| Parametros totales | No disponible (el alcance del recuento de parámetros no está verificado) |
| Parametros activos | No disponible (la nomenclatura "A3B" sugiere aproximadamente 3.000 millones, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (niveles concretos de cuantización no disponibles) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. La etiqueta del modelo base (Qwen4-35B-A3B-Tachyon-Mobile) indica una arquitectura de mezcla de expertos con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, pero estos datos no están verificados en el repositorio.

Tampoco se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas específicas. Esta publicación es una cuantización en GGUF del modelo base blueqat/Qwen4-35B-A3B-Tachyon-Mobile, orientada a inferencia en CPU.

## Capacidades

- Generación de texto conversacional (etiqueta "conversational" en el repositorio).
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible").
- Ejecución en CPU mediante el formato GGUF.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en CPU sin GPU: el formato GGUF permite ejecutar el modelo con llama.cpp u Ollama en equipos sin acelerador gráfico, útil para prototipado y pruebas en estaciones de trabajo convencionales.
- Asistentes conversacionales en entornos aislados: al ser un modelo conversacional de licencia Apache 2.0, puede desplegarse en intranets o máquinas sin conexión a servicios en la nube.
- Evaluación de modelos MoE en hardware modesto: sirve para medir el rendimiento real de un MoE de gran escala cuando solo se dispone de CPU, comparando latencia y calidad frente a alternativas densas más pequeñas.
- Integración en pipelines de texto por lotes: el modelo puede procesar tareas de generación de texto en servidores sin GPU, aprovechando la reducción de parámetros activos propia de la arquitectura MoE.
- Experimentación académica: investigadores sin acceso a GPU pueden reproducir experimentos de generación de texto con un modelo de escala 35B en formato cuantizado.
- Despliegue en endpoints compatibles: la etiqueta "endpoints_compatible" indica que puede servirse a través de infraestructuras de inferencia estándar, facilitando pruebas de integración con APIs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica directamente, ya que la publicación está orientada a CPU; el repositorio ocupa 21,4 GB, lo que da una referencia del espacio en disco necesario.
- GPU recomendadas: no disponibles; el modelo está etiquetado como "cpu".
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp, Ollama u otros runners compatibles con GGUF; también se indica compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la información recibida.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- El recuento de parámetros no está verificado; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de la nomenclatura.
- No hay información sobre idiomas soportados, sesgos, riesgo de alucinación ni limitaciones de contexto.
- El rendimiento en CPU de un modelo de esta escala puede ser limitado; no se han publicado métricas de latencia.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse las condiciones del acceso restringido del repositorio.
- Es una cuantización de terceros (microtaro) sobre un modelo base de blueqat; la calidad puede diferir de la del modelo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/microtaro/Qwen4-Tachyon-Mobile-CPU
- Modelo base: https://huggingface.co/blueqat/Qwen4-35B-A3B-Tachyon-Mobile
