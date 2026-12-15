# flintglass/PrismPandas-9B-GGUF

## Resumen

PrismPandas-9B-GGUF es la versión cuantizada en formato GGUF del modelo PrismPandas-9B, desarrollado por Flintglass Labs (usuario `flintglass` en Hugging Face). Se trata de un modelo de generación de texto de aproximadamente 8.950 millones de parámetros, ajustado específicamente para la generación de código analítico con la librería `pandas` de Python, orientado a flujos de ciencia de datos y agentes locales.

El modelo está pensado para ejecutarse en entornos locales mediante `llama.cpp` y Ollama, con cuantizaciones Q4_K_M, Q5_K_M y Q8_0 que permiten desplegarlo en hardware de consumo. Su relevancia radica en que aborda una tarea muy concreta (manipulación de DataFrames) con un ajuste fino sobre un corpus propio (`PrismPandas-Hard-Corpus`) y publica métricas específicas de ejecución de código sobre DataFrames, algo poco habitual en modelos generalistas.

La información disponible es limitada: no se detalla la arquitectura interna, el número de tokens de entrenamiento ni el proceso de ajuste más allá de la existencia de un LoRA fusionado en la versión BF16. El modelo se distribuye bajo licencia Apache-2.0 y solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de 9B; detalles internos no publicados) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5,29 GB), Q5_K_M (6,05 GB), Q8_0 (8,87 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 21,7 GB en total) |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna del modelo base (tipo de transformer, mecanismo de atención, configuración de capas). El modelo deriva de `flintglass/PrismPandas-9B`, un modelo de aproximadamente 8,95B parámetros que, según la model card, fue ajustado mediante LoRA y posteriormente fusionado (la evaluación de benchmarks se realizó sobre el modelo BF16/LoRA fusionado).

El ajuste se realizó sobre el dataset `flintglass/PrismPandas-Hard-Corpus`, un corpus propio orientado a tareas de manipulación de DataFrames con pandas. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. Las cuantizaciones GGUF fueron verificadas con `llama-cli` mediante pruebas de humo (smoke tests), según indica el autor.

## Capacidades

- Generación de código Python centrado en la librería `pandas` para análisis y manipulación de DataFrames.
- Generación de código válido y ejecutable orientado a tareas analíticas sobre DataFrames (el autor reporta una tasa de código válido del 83,60% en su benchmark).
- Razonamiento de tipo conversacional (etiqueta `conversational` en los metadatos del Hub).
- Capacidad de operar sobre dos DataFrames simultáneamente en una misma tarea (métrica "Both-DF Exec Pass@1").
- Soporte de despliegue local vía `llama.cpp` y Ollama (etiquetas `llama-cpp`, `ollama`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación de scripts de limpieza y transformación de datos: el modelo puede producir código pandas para tareas como filtrado, agregación, merging y pivoteo de DataFrames, adecuado porque fue ajustado específicamente sobre un corpus de tareas analíticas con pandas.
- Asistentes de análisis exploratorio en notebooks: integrado en un entorno local con Ollama, permite generar celdas de código a partir de descripciones en lenguaje natural sobre los DataFrames cargados, sin enviar datos a servicios externos.
- Automatización de pipelines de datos en local: al ejecutarse con `llama.cpp`, puede incorporarse a scripts de procesamiento que generen o completen código pandas de forma programática en máquinas sin GPU de datacenter.
- Agentes de ciencia de datos en entornos con restricciones de privacidad: el despliegue local con cuantizaciones Q4_K_M (5,29 GB) permite procesar datos sensibles sin salida a la nube, generando el código de análisis en la propia máquina.
- Evaluación y prototipado de tareas de manipulación de DataFrames: el benchmark propio del autor (`PrismPandas-Hard`, 500 tareas y 1.000 fixtures de DataFrame) sirve como referencia para comparar el comportamiento del modelo en tareas de ejecución de código sobre DataFrames.
- Generación de código en entornos educativos o de formación en pandas: el modelo puede proponer soluciones a ejercicios de manipulación de datos, con la ventaja de que su entrenamiento está focalizado en esta librería concreta.

## Benchmarks y rendimiento

Datos publicados por el autor sobre el benchmark `PrismPandas-Hard` (n = 500 tareas, 1.000 fixtures de DataFrame, evaluación en BF16 sobre el modelo fusionado):

| Modelo | Both-DF Exec Pass@1 | Sample DF Exact | Valid Code Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| PrismPandas-9B (BF16) | 68,00% | 77,00% | 83,60% | 253,8 |
| Qwen/Qwen3.5-9B (base sin ajustar) | 40,60% | 50,00% | 61,00% | 298,7 |

El autor indica una mejora de +27,40 puntos en Both-DF Exec Pass@1 y una reducción del 15,0% en tokens medios generados respecto al modelo base sin ajustar. Las cuantizaciones GGUF solo fueron verificadas con pruebas de humo en `llama-cli`, por lo que no hay métricas de rendimiento publicadas para las versiones cuantizadas. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q4_K_M aproximadamente 5,3 GB de pesos (más overhead de contexto y KV cache), Q5_K_M aproximadamente 6,1 GB, Q8_0 aproximadamente 8,9 GB.
- GPU recomendadas: no disponible (el autor no publica recomendaciones específicas). Por tamaño, las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs de consumo con 8 GB o más de VRAM; Q8_0 requiere aproximadamente 10-12 GB de VRAM para operar con contexto razonable.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM para Q4_K_M/Q5_K_M (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090). En GPUs de 8 GB, Q4_K_M deja poco margen para contexto largo.
- Opciones de despliegue: `llama.cpp` (verificado por el autor con `llama-cli`), Ollama (etiqueta oficial del repo), y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en PrismPandas-Hard (Both-DF Exec Pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismPandas-9B-GGUF | ~8,95B | no disponible | 68,00% (BF16) | Apache-2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-9B (base sin ajustar) | ~9B | no disponible | 40,60% | no disponible en la información | Hugging Face |

El único modelo comparable documentado en la información disponible es Qwen/Qwen3.5-9B sin ajustar, usado como referencia por el propio autor. No se dispone de datos de otros modelos de generación de código para pandas (por ejemplo, modelos especializados en código Python) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el modelo solo declara soporte para inglés, lo que limita su uso con prompts o documentación en otros idiomas.
- Riesgo de alucinación: como modelo de generación de código, puede producir APIs de pandas inexistentes o lógica incorrecta; la tasa de código válido reportada es del 83,60%, lo que implica que aproximadamente 1 de cada 6 generaciones no es código válido en el benchmark del autor.
- Limitaciones de contexto o idioma: la longitud de contexto no está publicada; el modelo solo soporta inglés, por lo que prompts en castellano u otros idiomas pueden degradar el rendimiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no se documentan restricciones adicionales.
- Caveats para producción: las métricas publicadas corresponden al modelo BF16 fusionado, no a las cuantizaciones GGUF, que solo se verificaron con pruebas de humo; el rendimiento real de las versiones cuantizadas en tareas de ejecución de código no está medido. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- El repositorio ocupa 21,7 GB, por lo que la descarga completa incluye las tres cuantizaciones; para uso en producción conviene descargar solo el archivo GGUF necesario.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismPandas-9B-GGUF
- Modelo base (BF16): https://huggingface.co/flintglass/PrismPandas-9B
- Dataset de ajuste: https://huggingface.co/datasets/flintglass/PrismPandas-Hard-Corpus
