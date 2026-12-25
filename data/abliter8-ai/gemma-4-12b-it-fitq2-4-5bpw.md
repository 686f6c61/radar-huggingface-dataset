# abliter8-ai/Gemma-4-12B-it-FITQ2-4.5bpw

## Resumen

Gemma-4-12B-it-FITQ2-4.5bpw es un checkpoint cuantizado de forma experimental del modelo de instrucciones google/gemma-4-12B-it, publicado por el usuario abliter8-ai. Se trata de una conversión FITQ2 (formato de cuantización de ExLlamaV3) con un objetivo de 4,5 bits por peso en las capas del transformer, pensada para ejecutar el modelo en entornos CUDA con ExLlamaV3 y una versión parcheada de GPTQModel.

El modelo base tiene aproximadamente 3.984 millones de parámetros según los metadatos del Hub, y el repositorio ocupa 8,0 GB. Los shards de pesos suman 7,426 GiB, lo que equivale a 5,3337 bits por parámetro fuente incluyendo tensores auxiliares; la receta apunta a 4,5 bpw para las capas del transformer. Las mediciones publicadas en la model card sobre texto retenido en inglés, chino y francés muestran una perplejidad empaquetada de 21,00761 frente a 20,87996 del modelo de referencia, con una KL mediana de 0,025092.

Es relevante ahora porque representa una cuantización de baja precisión (4,5 bpw) con un análisis de deriva textual medido, y porque su uso requiere un flujo de trabajo concreto con versiones fijadas de ExLlamaV3 y GPTQModel. No obstante, es un checkpoint experimental con 0 descargas y 0 likes en el Hub, y la model card advierte explícitamente que las mediciones de deriva textual no miden la recuperación de benchmarks, el comportamiento de rechazo, la precisión de visión ni la velocidad especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_unified (transformer, según el tag del Hub y el modelo base) |
| Parametros totales | 3.984.219.184 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ2 a 4,5 bpw objetivo en capas del transformer; tabla de embeddings en 8 bits por fila; proyección de salida separada en FITQ2 a 6 bits |
| Idiomas soportados | No disponible (la model card menciona inglés, chino y francés solo para las mediciones de texto retenido) |
| Licencia | No disponible |
| Formato de pesos | safetensors, layout de shards de ExLlamaV3 (tag exl3 / exllamav3) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo de instrucciones google/gemma-4-12B-it. La arquitectura del modelo base se corresponde con el tag gemma4_unified del Hub, pero la model card no describe la arquitectura interna. El proceso de cuantización emplea FITQ2 en el layout de shards de ExLlamaV3 y una receta dirigida a 4,5 bpw en las capas del transformer. La embeddings usa una tabla de 8 bits por fila y la proyección de salida separada usa FITQ2 a 6 bits.

La receta de cuantización incluye una medición local de sensibilidad que agrupa proyecciones relacionadas y evalúa dos niveles de ruido con forma de Hessiano. La conversión emplea 256 filas de calibración de 2.048 tokens procedentes de la mezcla de corpus incluida en el paquete. La model card no aporta datos sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO ni innovaciones técnicas) ni sobre el proceso de cuantización más allá de lo descrito. El repositorio incluye un parche y scripts de verificación que requieren ExLlamaV3 en el commit 4a6d9e2255f475bad2dee41a3e07c7e6783f3733 y GPTQModel en el commit 6370734015e59803378b6cbbda566aac8a7694af, con el decodificador de tensores FITQ para las matrices empaquetadas.

## Capacidades

- Generación de texto en modo instructivo, heredada del modelo base google/gemma-4-12B-it.
- Razonamiento y conversación multi-turno: no hay datos específicos en la model card.
- Generación de código, matemáticas y vision: no disponible (la model card indica que las mediciones no cubren la precisión de visión).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; las mediciones de deriva cubren inglés, chino y francés.
- Capacidades especiales (modo de pensamiento, visión, audio): no disponible.
- Decodificación especulativa: la model card indica que sus mediciones no miden la velocidad especulativa.

## Casos de uso

- Evaluación de cuantizaciones extremas en entornos CUDA: el checkpoint sirve para comparar la deriva textual de FITQ2 a 4,5 bpw frente al modelo BF16 de referencia usando los scripts incluidos (patch_exllamav3_fitq2.py --check y side_smoke.py gemma) y reproducible con las versiones fijadas de ExLlamaV3 y GPTQModel.
- Inferencia de bajo perfil de memoria con ExLlamaV3: el repositorio ocupa 8,0 GB y los shards suman 7,426 GiB, lo que permite cargar el modelo en una GPU con espacio suficiente para los pesos expandidos, según la propia model card.
- Experimentación con formatos de cuantización: el repositorio incluye el decodificador de tensores FITQ y un parche para ExLlamaV3, útil para desarrolladores que quieran validar el formato o integrarlo en sus pipelines.
- Investigación sobre sensibilidad de cuantización: la receta con medición de sensibilidad por grupos de proyecciones y ruido con forma de Hessiano puede reproducirse y adaptarse a otros checkpoints.
- Verificación de deriva textual bilingüe y trilingüe: la model card publica perplejidad y KL sobre 9.008 tokens de respuesta en inglés, chino y francés, lo que permite replicar la comparación frente al BF16.
- No se recomienda su uso directo en producción de visión, agentes o atención al cliente: la propia model card advierte de que las mediciones no cubren esos escenarios y el checkpoint es experimental con 0 descargas.

## Benchmarks y rendimiento

La model card publica mediciones de deriva textual sobre texto retenido (9.008 tokens de respuesta en inglés, chino y francés, 27 filas), no benchmarks estándar.

| Referencia | Perplejidad de referencia | Perplejidad empaquetada | KL mediana | KL media |
|---|---:|---:|---:|---:|
| source | 20,87996 | 21,00761 | 0,025092 | 0,070293 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. Los shards suman 7,426 GiB y el repositorio ocupa 8,0 GB; la model card advierte de que el tamaño de fichero no predice la memoria en tiempo de ejecución porque la ruta de referencia expande los pesos durante la inferencia.
- GPU recomendadas: no disponibles. La model card solo indica una GPU con espacio suficiente para los pesos expandidos y un entorno CUDA.
- Cabe en GPU para consumidores: no disponible; habría que calcularlo según la cuantización de la ruta de ejecución, que la model card no detalla.
- Opciones de despliegue: ExLlamaV3 (commit 4a6d9e2255f475bad2dee41a3e07c7e6783f3733) con el parche patch_exllamav3_fitq2.py y tpurtell/GPTQModel (commit 6370734015e59803378b6cbbda566aac8a7694af). No se mencionan llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles. La model card señala que sus mediciones no miden la velocidad especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-it-FITQ2-4.5bpw | 3.984.219.184 | No disponible | No disponible | safetensors, ExLlamaV3 | 0 descargas, 0 likes |
| google/gemma-4-12B-it (modelo base) | No disponible en la información | No disponible | No disponible | BF16 de referencia | Referencia citada en la model card |

No hay datos suficientes para comparar el rendimiento de ambos modelos ni para identificar otras alternativas de ExLlamaV3 en la información disponible.

## Limitaciones y advertencias

- Checkpoint experimental: la propia model card lo califica como experimental y vincula su uso a commits concretos de ExLlamaV3 y GPTQModel; cambios de versión pueden romper la carga.
- La ruta de referencia expande los pesos durante la inferencia, por lo que el tamaño de fichero no predice la memoria en tiempo de ejecución.
- Las mediciones publicadas solo describen deriva textual (perplejidad y KL) en inglés, chino y francés; no miden recuperación de benchmarks, comportamiento de rechazo, precisión de visión ni velocidad especulativa.
- Licencia no disponible: no se puede confirmar que el uso comercial esté permitido sin consultar la licencia del modelo base.
- Idiomas soportados no disponibles; las mediciones cubren solo tres idiomas.
- Contexto máximo no disponible.
- Riesgo de sesgo y de alucinación: no documentado en la información disponible.
- Riesgo de deriva por cuantización: la KL media de 0,070293 y la mediana de 0,025092 indican una deriva medible frente al BF16, más relevante en la cola de la distribución.
- 0 descargas y 0 likes en el Hub: sin evidencia pública de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-4.5bpw
- Modelo base: https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b231474fa7212dbb48a762566c2b255d
- Referencia original: https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b231474fa7212dbb48a762566c2b255d
