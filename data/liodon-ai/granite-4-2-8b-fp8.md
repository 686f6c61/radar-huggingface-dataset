# liodon-ai/granite-4.2-8b-FP8

## Resumen

Granite-4.2-8b-FP8 es una versión cuantizada en FP8 del modelo ibm-granite/granite-4.2-8b, publicada por Liodon AI. Se trata de un modelo de generación de texto de tipo transformer denso con aproximadamente 8.790 millones de parámetros reales (8,79 B según los pesos en safetensors), derivado del modelo base de IBM. La cuantización reduce el tamaño de los pesos de 17,6 GB a 9,6 GB, manteniendo la estructura del modelo original pero almacenando pesos en FP8 (E4M3) por canal y cuantizando activaciones de forma dinámica por token en tiempo de inferencia.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue más ligera del modelo Granite 4.2 de IBM, pensada para servidores de inferencia que soportan FP8 nativo, como vLLM, TGI o SGLang. El esquema FP8_DYNAMIC empleado no requiere dataset de calibración, por lo que los pesos cuantizados son una conversión directa de los originales, sin sesgo introducido por un conjunto de calibración. La capa lm_head se deja sin cuantizar para preservar la calidad de la salida.

Es importante señalar que esta publicación es una cuantización de terceros (liodon-ai), no una versión oficial de IBM. La información disponible sobre el modelo base es limitada en la model card: no se detallan composición del dataset de entrenamiento, número de tokens, benchmarks ni idiomas soportados explícitamente. La licencia figura como "other", heredada del modelo base, y requiere consultar los términos del modelo original de IBM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada del modelo base granite-4.2-8b) |
| Parámetros totales | 8.791.592.960 (8,79 B) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (E4M3) dinámica, pesos por canal, activaciones por token; lm_head sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base ibm-granite/granite-4.2-8b) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base ibm-granite/granite-4.2-8b, un transformer denso de aproximadamente 8,79 B de parámetros. La model card de esta cuantización no detalla la arquitectura interna del modelo original (número de capas, dimensiones de atención, tipo de atención, etc.), por lo que esos datos deben consultarse en la ficha del modelo base de IBM.

El proceso de cuantización se realizó con llm-compressor usando el esquema FP8_DYNAMIC: los pesos se convierten a FP8 (E4M3) por canal de forma anticipada, mientras que las activaciones se cuantizan dinámicamente por token durante la inferencia. Este esquema no necesita dataset de calibración, de modo que los pesos cuantizados son una conversión numérica directa de los originales, sin sesgo de calibración. La capa lm_head se mantiene sin cuantizar. No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional, según la etiqueta "conversational" de la publicación.
- Generación de texto general (pipeline text-generation).
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible).
- Ejecución optimizada en vLLM, TGI y SGLang mediante FP8 nativo.
- Capacidades específicas del modelo base (razonamiento, código, matemáticas, tool calling, agentes, multilingüismo) no están documentadas en la model card de esta cuantización; deben verificarse en la ficha de ibm-granite/granite-4.2-8b.

## Casos de uso

- Despliegue de inferencia de texto en producción con vLLM: el formato FP8 permite servir el modelo con aproximadamente la mitad de memoria de pesos que la versión en BF16, reduciendo el coste por GPU en clústeres con H100, H200 o L40S.
- Servicio conversacional de bajo coste: al ser un modelo de 8,79 B en FP8, puede alojarse en una sola GPU con suficiente VRAM, adecuado para chatbots y asistentes con múltiples peticiones concurrentes.
- Sustitución directa del modelo base en pipelines existentes: al mantener la misma arquitectura y tokenizer, puede reemplazar a granite-4.2-8b en despliegues que ya usan vLLM o TGI, sin cambios en el código de aplicación.
- Prototipado e investigación: el tamaño de repo de 9,6 GB facilita la descarga y el despliegue en entornos de experimentación frente a los 17,6 GB del original.
- Evaluación comparativa de cuantización: sirve para medir la degradación de calidad de FP8_DYNAMIC frente al modelo base en tareas concretas, dado que no hay sesgo de calibración.
- Inferencia en GPUs Ada/Hopper con aceleración FP8: aprovecha los núcleos FP8 de RTX 40-series, L4/L40S, H100/H200 y Blackwell para obtener mayor throughput que en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con el modelo base o con otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP8 ocupan aproximadamente 9,6 GB; sumando caché KV y overhead de runtime, se recomienda al menos 12-16 GB de VRAM para contextos moderados.
- GPU recomendadas: NVIDIA con compute capability ≥ 8,9 para FP8 nativo, es decir, RTX 40-series (Ada), L4/L40S, H100/H200 (Hopper) y B100/B200/GB10 (Blackwell).
- En GPUs anteriores a Ada/Hopper, vLLM y TGI descomprimen los pesos para ejecutar, perdiendo la ventaja de velocidad y memoria del FP8.
- Cabe en GPUs de consumo como RTX 4090 (24 GB) con margen para caché KV, siempre que se use FP8 nativo.
- Opciones de despliegue: vLLM (`vllm serve liodon-ai/granite-4.2-8b-FP8`), Text Generation Inference (imagen Docker oficial) y SGLang (`python -m sglang.launch_server --model-path ...`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/licencia | Disponibilidad |
|---|---|---|---|---|
| liodon-ai/granite-4.2-8b-FP8 | 8,79 B | no disponible | safetensors FP8, licencia other | Hugging Face (comunidad) |
| ibm-granite/granite-4.2-8b | 8,79 B (aprox.) | no disponible | safetensors BF16, licencia other | Hugging Face (oficial IBM) |
| Otras cuantizaciones de granite-4.2-8b (GGUF, AWQ, etc.) | 8,79 B | no disponible | GGUF/AWQ, licencia other | Hugging Face (comunidad) |

La comparación se limita al modelo base y a otras cuantizaciones del mismo modelo, ya que no se dispone de datos de rendimiento para comparar con modelos de otros autores de tamaño similar.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluación publicada en esta ficha.
- La cuantización FP8 puede introducir una degradación de calidad respecto al modelo en BF16; no se han publicado métricas que la cuantifiquen.
- En GPUs sin soporte FP8 nativo (compute capability < 8,9), el modelo se descomprime y pierde las ventajas de memoria y velocidad.
- La licencia es "other" y se hereda del modelo base; es necesario revisar los términos de ibm-granite/granite-4.2-8b antes de uso comercial.
- Es una cuantización de terceros (liodon-ai), no una publicación oficial de IBM; la fiabilidad y el mantenimiento dependen del autor de la cuantización.
- No se especifican idiomas soportados ni longitud de contexto en la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria aún inexistente.

## Enlaces

- Modelo cuantizado: https://huggingface.co/liodon-ai/granite-4.2-8b-FP8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Herramienta de cuantización (llm-compressor): https://github.com/vllm-project/llm-compressor
- Perfil del autor: https://huggingface.co/liodon-ai
