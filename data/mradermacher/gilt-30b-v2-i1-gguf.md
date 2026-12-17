# mradermacher/Gilt-30B-v2-i1-GGUF

## Resumen

Gilt-30B-v2-i1-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo Gilt-30B-v2, publicada por el usuario mradermacher en Hugging Face. El modelo base, Gilt-30B-v2, está alojado en el repositorio meepen/Gilt-30B-v2 y cuenta con 27.854.794.240 parámetros totales, lo que lo sitúa en la categoría de modelos densos de aproximadamente 28B de parámetros (denominados comercialmente como "30B").

La relevancia de esta publicación radica en que ofrece versiones cuantizadas con método imatrix (importance matrix) en una amplia variedad de niveles de compresión, desde Q2_K hasta Q6_K, pasando por cuantizaciones IQ (IQ1_M, IQ2_XXS, IQ3_XXS, IQ4_XS) y Q4_0/Q4_1. Esto permite ejecutar un modelo de casi 28B de parámetros en hardware con recursos limitados mediante llama.cpp y sus derivados. El repositorio ocupa 50,8 GB en total.

No se dispone de información sobre la arquitectura interna, los datos de entrenamiento, la licencia ni los idiomas soportados del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer denso, inferido por el formato GGUF) |
| Parametros totales | 27.854.794.240 (~27,9B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q4_0, Q4_1, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de safetensors del modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Gilt-30B-v2. Los metadatos del Hub indican 27.854.794.240 parámetros totales y el pipeline no está especificado. El formato de conversión es "hf" (convert_type: hf), lo que indica que las cuantizaciones se generaron a partir de pesos en formato Hugging Face (probablemente safetensors) del repositorio meepen/Gilt-30B-v2.

Las cuantizaciones se han generado con el método imatrix (importance matrix), una técnica que pondera la cuantización según la importancia de cada tensor medida sobre un conjunto de calibración. Esto produce cuantizaciones de menor tamaño con pérdida de calidad reducida respecto a la cuantización uniforme. El campo "quantize_version: 2" y "output_tensor_quantised: 1" confirman el uso de la versión 2 del proceso de cuantización de llama.cpp. No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional: el tag "conversational" sugiere que el modelo está orientado a diálogo multi-turno.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que puede servirse mediante la infraestructura de inference endpoints de Hugging Face.
- Ejecución local mediante llama.cpp: al estar en formato GGUF, es compatible con llama.cpp, Ollama, LM Studio y otros motores basados en GGUF.
- Cuantización flexible: la disponibilidad de 24 variantes de cuantización permite ajustar el equilibrio entre calidad y consumo de memoria.
- Capacidades adicionales (código, matemáticas, tool calling, agentes, visión, audio, modo thinking): no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar un modelo de ~28B parámetros en GPUs con 16-24 GB de VRAM (por ejemplo, RTX 4090 o RTX 3090), algo inviable con los pesos en precisión completa.
- Servidores con CPU y memoria RAM abundante: las variantes Q2_K o IQ2 permiten inferencia en CPU con 12-16 GB de RAM, útil para entornos sin GPU.
- Chat conversacional local: el tag "conversational" y el formato GGUF lo hacen adecuado para asistentes de chat privados ejecutados con llama.cpp u Ollama, sin dependencia de servicios en la nube.
- Experimentación e investigación en cuantización: la disponibilidad de 24 niveles de cuantización permite estudiar la degradación de calidad frente al tamaño de archivo en un modelo de ~28B.
- Integración en pipelines de inferencia compatibles con GGUF: mediante el servidor de llama.cpp o vLLM (con soporte GGUF experimental), se puede exponer una API compatible con OpenAI para aplicaciones existentes.
- Evaluación comparativa de cuantizaciones: útil para equipos que necesitan medir qué nivel de cuantización mantiene calidad aceptable para su caso de uso concreto antes de fijar una configuración de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, con overhead de contexto):
  - Q2_K / IQ2_XXS: aproximadamente 10-12 GB.
  - Q3_K_M / IQ3_M: aproximadamente 13-15 GB.
  - Q4_K_M / IQ4_XS: aproximadamente 16-18 GB.
  - Q5_K_M: aproximadamente 19-21 GB.
  - Q6_K: aproximadamente 22-24 GB.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4_K_M a Q6_K; RTX 3090 (24 GB) equivalente; A100 40/80 GB o H100 para servir el modelo en precisión mayor o con contexto largo y concurrencia.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con cuantizaciones bajas (Q2_K, IQ2), en GPUs de 12 GB como RTX 3060 12 GB o RTX 4070.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio, text-generation-webui, vLLM (soporte GGUF), y endpoints de Hugging Face (tag "endpoints_compatible").
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gilt-30B-v2-i1-GGUF | ~27,9B | no disponible | no disponible | GGUF en HF (mradermacher) |
| Modelo base Gilt-30B-v2 | ~27,9B | no disponible | no disponible | HF (meepen/Gilt-30B-v2) |
| Alternativas de ~27-30B en GGUF | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa con modelos concretos de la misma categoría. El modelo base Gilt-30B-v2 es la referencia directa y las cuantizaciones aquí publicadas son derivadas de él.

## Limitaciones y advertencias

- Licencia no especificada: no se indica la licencia del modelo base ni de las cuantizaciones, por lo que no se puede confirmar si el uso comercial está permitido. Es imprescindible consultar el repositorio del modelo base (meepen/Gilt-30B-v2) antes de cualquier uso en producción.
- Idiomas no especificados: se desconoce qué idiomas soporta el modelo, lo que limita su uso en aplicaciones multilingües sin validación previa.
- Longitud de contexto desconocida: no hay datos sobre la ventana de contexto, lo que impide planificar aplicaciones que requieran contexto largo.
- Riesgo de alucinación: no hay información sobre el entrenamiento ni sobre evaluaciones de fidelidad; como cualquier modelo generativo, puede producir contenido incorrecto.
- Sesgos: no hay información sobre la composición del dataset de entrenamiento ni sobre evaluaciones de sesgo.
- Calidad de cuantizaciones extremas: las variantes IQ1 e IQ2 introducen pérdidas de calidad significativas; se recomienda validar el rendimiento en la tarea concreta antes de usar cuantizaciones por debajo de Q4.
- Repositorio con 0 descargas y 0 likes: la publicación es reciente y no cuenta con validación comunitaria; conviene verificar la integridad de los archivos y la calidad de las cuantizaciones.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento del modelo base ni de las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gilt-30B-v2-i1-GGUF
- Modelo base: https://huggingface.co/meepen/Gilt-30B-v2
