# mradermacher/Sage-A1.5-27B-i1-GGUF

## Resumen

Sage-A1.5-27B-i1-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo base Sage-A1.5-27B, publicada por el usuario mradermacher en Hugging Face. Es una conversión derivada —no un modelo entrenado desde cero— que toma los pesos del modelo original de InternScience y los comprime en múltiples niveles de precisión para hacer viable la inferencia local. El modelo base tiene aproximadamente 27.000 millones de parámetros en bf16 (5.924.024.000 pesos en el repositorio convertido), y esta ficha describe la versión cuantizada.

El interés práctico de esta publicación es doble: por un lado, permite ejecutar un modelo de 27B en hardware de consumo o en servidores modestos sin necesidad de GPU de clase enterprise, y por otro, ofrece un espectro amplio de cuantizaciones (desde Q2_K hasta Q6_K y cuantizaciones de tipo IQ) para ajustar el compromiso entre tamaño y pérdida de calidad. La generación de las cuantizaciones utiliza pesos ponderados (weighted/imatrix), técnica que reduce el error de cuantización en comparación con métodos no ponderados.

No obstante, la información pública del repositorio es mínima: no hay licencia declarada, no hay idiomas especificados, no hay benchmarks, no hay arquitectura documentada en la model card y el número de descargas y likes es 0. Todo lo que sigue se limita a lo que puede deducirse de los metadatos del Hub y de la propia model card, marcando explícitamente "no disponible" donde no hay datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: InternScience/Sage-A1.5-27B; arquitectura no documentada en la informacion proporcionada) |
| Parametros totales | ~27B segun la nomenclatura del nombre (5.924.024.000 pesos en el repo GGUF convertido) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q2_S, Q2_XXS, IQ2_S, IQ2_M, IQ2_XS, IQ2_XXS, IQ3_XXS, IQ3_M, IQ3_S, IQ3_XS, Q3_K_S, Q3_K_M, Q3_K_L, small-IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion sobre el modelo base en formato Hugging Face; etiqueta convert_type: hf) |

## Arquitectura y entrenamiento

No hay información en el repositorio sobre la arquitectura del modelo base Sage-A1.5-27B: no se documenta si es un transformer denso, un MoE o un modelo híbrido, ni se indican detalles de atención, ventana de contexto o metodología de entrenamiento. La model card de esta publicación es únicamente un artefacto de cuantización y no reproduce la ficha del modelo original.

Lo único verificable es el proceso de conversión: los archivos GGUF se generaron con `quantize_version: 2`, `convert_type: hf` y `output_tensor_quantised: 1`, aplicando cuantizaciones ponderadas con imatrix (etiqueta `weighted/imatrix quants`). Esta técnica utiliza una matriz de importancia calculada sobre un corpus de calibración para asignar más bits a los tensores más sensibles, lo que reduce la degradación a bajas precisiones. Se ofrecen 26 variantes de cuantización, lo que permite desde formatos extremos (Q2_K, IQ1_S) hasta Q6_K. No se indica si se omitió el proyector multimodal (`skip_mmproj` está vacío), aunque el modelo base no consta como multimodal en la información disponible.

## Capacidades

- Generación de texto en el idioma y dominio del modelo base, cuya calidad concreta no está documentada.
- Razonamiento y conocimiento general: presumibles de un modelo de ~27B, pero sin datos de benchmarks que lo respalden.
- Código, matemáticas y capacidades multilingües: no disponible; no se enumeran por el autor.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo "thinking" o formatos de razonamiento: no disponible.
- Capacidades de visión o audio: no disponible.
- Ejecución local vía llama.cpp y derivados (Ollama, LM Studio, etc.) gracias al formato GGUF y al amplio catálogo de cuantizaciones.

## Casos de uso

- Despliegue local de un modelo de ~27B en estación de trabajo con una sola GPU de consumo: las variantes Q4_K_M o Q5_K_M permiten cargar el modelo en GPUs de 24 GB (RTX 3090/4090) o con descarga parcial a CPU, manteniendo calidad cercana a bf16.
- Inferencia en servidores sin GPU dedicada: las variantes Q2_K/IQ2_M, de tamaño aproximado de 9-12 GB, caben en RAM de portátil y permiten experimentar con el modelo sin acelerador.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece un mismo modelo en 26 precisiones, lo que permite medir la pérdida de perplejidad o calidad entre niveles para elegir el mejor compromiso tamaño/calidad.
- Integración en aplicaciones locales mediante llama.cpp: el formato GGUF permite usar el modelo con `llama-server` como API compatible con OpenAI, útil para prototipos de chat o asistentes offline.
- Documentación y análisis en entornos con restricciones de datos: al ejecutarse en local no se envían prompts a servicios externos, escenario típico para pruebas de confidencialidad.
- Pruebas de investigación sobre cuantización pondérica con imatrix: las variantes `weighted/imatrix` permiten reproducir experimentos de cuantización y compararlos con cuantizaciones estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia, orientativa según cuantización y tamaño típico de un modelo de ~27B:
  - Q6_K: en torno a 22-23 GB; requiere 24 GB o más.
  - Q5_K_M / Q4_K_M: en torno a 18-20 GB y 16-17 GB respectivamente; aptas para GPU de 24 GB.
  - Q4_0 / Q4_1 / Q3_K_L: alrededor de 14-16 GB; caben en GPUs de 16 GB o con offload parcial.
  - Q2_K / IQ2_M: alrededor de 9-12 GB; viables en GPUs de 12 GB o en RAM de sistema con CPU.
- GPU recomendadas: NVIDIA A100 40/80 GB o H100 para servir bf16/alta precisión; RTX 4090/3090 (24 GB) para Q4_K_M/Q5_K_M; RTX 4070 Ti/4080 (16 GB) para cuantizaciones Q3-Q4; GPUs de 12 GB con cuantizaciones Q2/IQ2 o descarga a CPU.
- Cabe en consumer GPU: sí, en las cuantizaciones Q4_K_M o superiores en 24 GB; en 16 GB con Q3/Q4 y offload parcial.
- Opciones de despliegue: llama.cpp (principal), Ollama, LM Studio, KoboldCpp, y servidores GGUF como `llama-cpp-python`; el modelo puede convertirse o servirse con vLLM/TGI solo tras reconversión a safetensors, no directamente en GGUF.
- Latencia y throughput: no disponible; dependerá de la cuantización, el hardware y el backend.
- Nota: el repositorio ocupa 0.0 GB en el Hub en el momento de la consulta, lo que sugiere que los archivos GGUF pueden no estar subidos o que el tamaño se muestra redondeado de forma no fiable; verificar antes de descargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-A1.5-27B-i1-GGUF (mradermacher) | ~27B | no disponible | GGUF (26 cuantizaciones) | no disponible | Hub, 0 descargas |
| Sage-A1.5-27B (InternScience) | ~27B | no disponible | safetensors (HF) | no disponible | Hub (modelo base) |
| Alternativas GGUF de 27B de otros autores | ~27B | variable | GGUF | variable | Hub |

No hay datos de rendimiento ni ficha técnica pública del modelo base en la información proporcionada, por lo que no puede establecerse una comparación cuantitativa con modelos de la misma categoría (Gemma 2 27B, Mistral Large derivados, Qwen 2.5 32B, etc.). La comparativa se limita a la relación entre esta publicación y su modelo origen.

## Limitaciones y advertencias

- Licencia no declarada: no puede asumirse uso comercial permitido; consultar el modelo base InternScience/Sage-A1.5-27B antes de cualquier despliegue en producción.
- Idiomas no especificados: no hay garantía de calidad multilingüe.
- Sin benchmarks: el rendimiento real del modelo base es desconocido en la información disponible.
- Cuantizaciones extremas (Q2_K, IQ1_M, IQ2_XXS) pueden degradar notablemente la calidad; no se han publicado mediciones de perplejidad ni evaluaciones de calidad para ninguna variante.
- El repositorio muestra tamaño 0.0 GB y metadatos incompletos (sin pipeline, sin tags de idioma), lo que puede indicar subida incompleta o en curso; verificar los archivos antes de integrarlo.
- Riesgo de alucinación: no evaluado; inherente a cualquier modelo generativo sin datos específicos.
- No hay soporte documentado de contexto largo, tool calling ni agentes; no asumir estas capacidades.
- No se indica la existencia de proyector multimodal ni de capacidades de visión; tratar el modelo como solo texto.
- Al ser una publicación de cuantización de terceros, no hay garantía de correspondencia exacta entre los pesos cuantizados y el modelo original en todos los casos; conviene validar la salida.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sage-A1.5-27B-i1-GGUF
- Modelo base: https://huggingface.co/InternScience/Sage-A1.5-27B
- Otros enlaces (paper, blog, demo, repo): no disponibles en la información proporcionada.
