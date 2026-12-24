# mradermacher/defender-1.1-26b-GGUF

## Resumen

`mradermacher/defender-1.1-26b-GGUF` es una colección de cuantizaciones en formato GGUF del modelo `blackboxai-org/defender-1.1-26b`, publicadas por el usuario mradermacher el 24 de diciembre de 2026. El repo contiene exclusivamente pesos convertidos (27,9 GB en total) a partir del checkpoint original en Hugging Face, con el objetivo de facilitar la inferencia en local y en motores compatibles con GGUF como llama.cpp u Ollama.

El modelo base declarado en los metadatos del Hub tiene 26.070.385.152 parámetros (aproximadamente 26 B). La model card disponible no aporta información sobre arquitectura, datos de entrenamiento, longitud de contexto, licencia ni resultados de benchmarks; únicamente lista las variantes de cuantización generadas (`f16`, `Q8_0`, `Q6_K`, `Q5_K_M`, `Q5_K_S`, `Q4_K_M`, `Q4_K_S`, `Q3_K_L`, `Q3_K_M`, `Q3_K_S`, `Q2_K`, `IQ4_XS`) y enlaza al modelo original.

Su relevancia es acotada pero práctica: permite desplegar un modelo de 26 B en estaciones de trabajo con GPU de consumo o incluso CPU, siempre que se seleccione la cuantización adecuada, sin necesidad de descargar el checkpoint completo en precisión original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 26.070.385.152 (aproximadamente 26 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas, `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo `blackboxai-org/defender-1.1-26b` en los datos disponibles: no consta si es un transformer denso, un modelo de mezcla de expertos (MoE) u otra variante, ni detalles sobre capas, cabezas de atención o técnicas de atención implementadas.

Tampoco hay datos sobre el conjunto de entrenamiento (número de tokens, composición del dataset, uso de RLHF, DPO u otros métodos de alineación) ni innovaciones técnicas destacables. Lo único verificable es que las cuantizaciones han sido generadas con la herramienta de mradermacher en modo estático a partir del formato Hugging Face (`convert_type: hf`) con `quantize_version: 2`, lo que implica compatibilidad con versiones recientes de llama.cpp y derivados.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` y el tag `endpoints_compatible` indican que el modelo está pensado para diálogo y despliegue mediante endpoints compatibles con la API estándar de inferencia.
- Capacidades de razonamiento, código, matemáticas o visión: no disponibles en la información proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub aparece vacío).
- Modos especiales (thinking, visión, audio): no disponibles.

## Casos de uso

- Despliegue local en estaciones de trabajo: descargar una cuantización Q4_K_M o Q5_K_M y ejecutarla con llama.cpp u Ollama para disponer de un modelo de 26 B en máquinas sin aceleradores de centro de datos. Adecuado por la reducción de tamaño frente al checkpoint F16 original.
- Integración en aplicaciones conversacionales mediante API: gracias al tag `endpoints_compatible`, puede servirse desde un runtime GGUF que exponga una API compatible y conectarse a clientes existentes sin reescribir la capa de integración.
- Prototipado de pipelines de IA generativa en CPU: las variantes Q3_K_S o Q2_K reducen el peso de forma significativa y permiten probar el comportamiento del modelo en entornos sin GPU, aunque con pérdida de calidad.
- Evaluación comparativa interna: servir la misma petición contra varias cuantizaciones (Q8_0, Q4_K_M, Q2_K) para medir la degradación de calidad y la latencia antes de elegir una configuración de producción.
- Entornos con restricciones de memoria: en servidores con VRAM limitada (por ejemplo, 16-24 GB), las variantes Q4 o Q3 son las únicas viables para un modelo de 26 B; resultan útiles para pruebas de concepto.
- Investigación de técnicas de cuantización: al ofrecer doce variantes del mismo peso base, el repo sirve como banco de pruebas para estudiar el compromiso entre tamaño, velocidad y calidad en modelos de ~26 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (cifras orientativas a partir del tamaño del checkpoint y las cuantizaciones, sin datos oficiales del modelo):
  - F16: en torno a 52 GB de pesos, más overhead; requiere GPU de 64-80 GB.
  - Q8_0: aproximadamente 28 GB; requiere GPU de 32-40 GB o A100 40 GB.
  - Q6_K: unos 21-22 GB; encaja en GPUs de 24 GB solo sin margen para contexto largo.
  - Q5_K_M: aproximadamente 18-19 GB; encaja en RTX 4090 (24 GB) con margen razonable.
  - Q4_K_M: unos 15-16 GB; cabe cómodamente en RTX 4090, RTX 3090 o A6000.
  - Q3_K_M / Q2_K: aproximadamente 12-13 GB y 9-10 GB respectivamente; permiten ejecución en GPUs de 16 GB (RTX 4080, A4000) y, con parcial offloading, en equipos de consumo menores.
- GPU recomendadas: A100 80 GB o H100 80 GB para F16 y Q8_0; A100 40 GB para Q6_K y Q5_K; RTX 4090 (24 GB), RTX 3090 (24 GB) o A6000 (48 GB) para Q4_K_M y cuantizaciones inferiores.
- ¿Cabe en GPU de consumo? Sí: la GTX/RTX 4090 (24 GB) admite Q5_K_M, Q4_K_M, Q4_K_S y todas las variantes inferiores; equipos con 16 GB solo admitirán Q3 o Q2 salvo offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, llama-cpp-python y servidores basados en llama.cpp con API compatible con OpenAI (motivo del tag `endpoints_compatible`). vLLM y TGI requieren pesos safetensors, por lo que no son aplicables directamente a este repo GGUF.
- Latencia y throughput: no disponibles. Dependerán de la cuantización, del hardware y de la longitud de contexto, ninguno de los cuales figura en la información proporcionada.

## Comparativa con modelos similares

No disponible: no hay datos de arquitectura, licencia ni rendimiento del modelo base, y no se dispone de referencias proporcionadas a alternativas de la misma categoría.

## Limitaciones y advertencias

- Falta de información oficial: la model card del repo GGUF únicamente indica que se trata de cuantizaciones estáticas del modelo original; no detalla capacidades, limitaciones ni requisitos.
- Licencia desconocida: no se especifica la licencia en los metadatos ni en la model card, por lo que no se puede garantizar el uso comercial. Es imprescindible consultar la ficha de `blackboxai-org/defender-1.1-26b` antes de un despliegue en producción.
- Idiomas no verificados: el campo de idiomas aparece vacío; no hay garantía de cobertura para castellano ni para otros idiomas.
- Riesgo de alucinación: no evaluable con la información disponible; cualquier modelo de generación de texto puede producir contenido incorrecto.
- Pérdida de calidad por cuantización: las variantes Q2_K, Q3_K_S e IQ4_XS pueden degradar de forma notable el rendimiento en tareas de razonamiento exigente; no hay benchmarks que lo cuantifiquen.
- Sesgos: no disponibles; sin datos sobre el dataset de entrenamiento no se pueden describir sesgos conocidos.
- Contexto desconocido: la longitud máxima de contexto no figura en la información; conviene fijarla después de consultar la model card original, ya que condiciona memoria y latencia.
- Número de descargas y likes nulo en el momento de la consulta (0 y 0), lo que indica un modelo recién publicado y sin validación comunitaria.

## Enlaces

- Repo GGUF: https://huggingface.co/mradermacher/defender-1.1-26b-GGUF
- Modelo original: https://huggingface.co/blackboxai-org/defender-1.1-26b
- Perfil del autor: https://huggingface.co/mradermacher
