# flintglass/PrismPolars-9B-GGUF

## Resumen

PrismPolars-9B-GGUF es la distribución en formato GGUF del modelo PrismPolars-9B, desarrollado por flintglass y especializado en generación de código Python orientado a ingeniería de datos con la librería Polars. El modelo base cuenta con 8.953.803.264 parámetros (aproximadamente 9B) y está afinado sobre el corpus propietario `flintglass/PrismPolars-Hard-Corpus`, con el objetivo declarado de resolver tareas de manipulación de DataFrames mediante la API de Polars.

La relevancia de esta ficha radica en dos factores: por un lado, se publica bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales; por otro, la disponibilidad de cuantizaciones GGUF (Q4_K_M, Q5_K_M y Q8_0) facilita su despliegue en entornos locales con llama.cpp y Ollama, sin necesidad de GPUs de datacenter. El autor reporta un 64,80% de Both-DF Exec Pass@1 en su corpus de evaluación, una mejora de +54,20 puntos respecto al modelo base, con un 90,00% de código válido.

El modelo está orientado exclusivamente al idioma inglés y a la generación de texto, sin capacidades multimodales declaradas. Su nicho es acotado pero técnicamente bien definido: asistentes de código para pipelines de datos en Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (5,29 GB), Q5_K_M (6,05 GB), Q8_0 (8,87 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones para llama.cpp/Ollama); el modelo base en safetensors presumiblemente, aunque no se detalla en la información disponible |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza de transformer de ~9B parámetros. No se especifica si emplea atención completa, atención lineal, decodificación especulativa u otras innovaciones técnicas. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset de preentrenamiento ni si se aplicaron técnicas de RLHF o DPO.

Lo que sí se conoce es el proceso de ajuste: el modelo fue afinado sobre `flintglass/PrismPolars-Hard-Corpus`, un corpus orientado a tareas "hard" de Polars. El autor reporta que este ajuste incrementa el Both-DF Exec Pass@1 del 10,60% (base) al 64,80%, con un 90,00% de código válido. Las cuantizaciones GGUF se generaron con llama.cpp a partir del modelo base `flintglass/PrismPolars-9B`.

## Capacidades

- Generación de código Python especializado en la librería Polars para manipulación de DataFrames.
- Resolución de tareas de ingeniería de datos: filtrado, agregaciones, joins, transformaciones de columnas y pipelines.
- Generación de texto conversacional en inglés (tag `conversational`).
- Ejecución de código validada en el corpus de evaluación (90,00% de código válido).
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declara modo de razonamiento extendido (etiquetas think).
- No se declara capacidad multimodal (visión, audio) ni multilingüe más allá del inglés.

## Casos de uso

- Asistente de código para pipelines de datos en Polars: el modelo puede generar expresiones y transformaciones de DataFrames a partir de descripciones en lenguaje natural, aprovechando su ajuste específico sobre el corpus Hard-Corpus. Es adecuado porque su entrenamiento está focalizado en la API de Polars y no en Python genérico.
- Autocompletado y generación de código en editores y notebooks: integrado vía llama.cpp u Ollama, puede sugerir operaciones de Polars (filtros, group_by, joins) mientras el desarrollador escribe. La cuantización Q4_K_M (5,29 GB) permite ejecutarlo en portátiles con GPU consumer.
- Migración de código de pandas a Polars: el modelo puede reescribir fragmentos de pandas a la API equivalente de Polars, un caso frecuente en equipos de ingeniería de datos que migran sus pipelines.
- Generación de tests y validación de expresiones Polars: dado un DataFrame de ejemplo, el modelo puede producir código de verificación y comprobaciones de esquema, apoyándose en su 90% de código válido reportado.
- Documentación y explicación de código Polars: el modelo puede resumir o comentar pipelines existentes, útil en revisiones de código y onboarding de equipos.
- Prototipado rápido de ETL en entornos locales: con Ollama (`ollama run hf.co/flintglass/PrismPolars-9B-GGUF:Q4_K_M`) se puede desplegar un asistente de ETL sin conexión a la nube, relevante por la licencia Apache-2.0 y la ausencia de dependencias externas.
- Evaluación comparativa de modelos de código para datos: el corpus Hard-Corpus y la métrica Both-DF Exec Pass@1 sirven como banco de pruebas para comparar modelos en tareas de Polars.

## Benchmarks y rendimiento

| Metrica | Valor | Modelo base | Mejora |
|---|---|---|---|
| Both-DF Exec Pass@1 | 64,80% | 10,60% | +54,20 pts |
| Valid Code | 90,00% | No disponible | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos son los del corpus propietario del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,3 GB para Q4_K_M, ~6,1 GB para Q5_K_M, ~8,9 GB para Q8_0 (tamaños de archivo; la VRAM real depende del contexto y del backend).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100 (cualquiera con ≥6 GB de VRAM para Q4_K_M).
- Cabe en GPU consumer: sí, en tarjetas con 6-8 GB de VRAM para cuantizaciones Q4_K_M y Q5_K_M; Q8_0 requiere ~10 GB.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/PrismPolars-9B-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF. No se menciona vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada. Como referencia estructural, el modelo comparte tamaño (~9B) y licencia Apache-2.0 con modelos abiertos de propósito general como Llama 3.1 8B o Qwen 2.5 7B, pero no hay datos que permitan comparar rendimiento en tareas de Polars. La comparativa cuantitativa queda como "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado explícitamente; el 90% de código válido en el corpus no garantiza corrección semántica en producción.
- Limitaciones de idioma: solo inglés; no se declara soporte de castellano.
- Limitaciones de contexto: la longitud de contexto no está especificada, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones adicionales, pero el modelo base y el corpus de evaluación son del mismo autor, por lo que la reproducibilidad de los benchmarks depende de su corpus propietario.
- Caveat para producción: las métricas reportadas (64,80% Pass@1) provienen de un corpus único y no de benchmarks estándar; el rendimiento en tareas reales de Polars puede diferir. El modelo no declara soporte de tool calling, agentes ni multimodalidad, lo que limita su uso fuera de generación de código y texto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismPolars-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismPolars-9B
- Dataset de evaluación: https://huggingface.co/datasets/flintglass/PrismPolars-Hard-Corpus
