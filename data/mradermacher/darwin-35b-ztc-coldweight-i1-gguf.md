# mradermacher/Darwin-35B-ZTC-ColdWeight-i1-GGUF

## Resumen

Darwin-35B-ZTC-ColdWeight-i1-GGUF es una cuantización en formato GGUF del modelo Darwin-35B-ZTC-ColdWeight, publicada por el usuario mradermacher. El repositorio contiene los pesos convertidos a múltiples niveles de cuantización GGUF (desde IQ1_S hasta Q6_K), pensados para su uso con llama.cpp y runtimes compatibles. El modelo base está alojado en el repositorio FINAL-Bench/Darwin-35B-ZTC-ColdWeight y, por el nombre, se infiere que pertenece a la familia Darwin de 35B parámetros, aunque no se dispone de información verificada sobre su arquitectura o entrenamiento.

La relevancia de esta publicación es acotada: se trata de un artefacto de cuantización derivado, no de un modelo original. El repositorio no incluye model card descriptiva, licencia declarada, idiomas soportados ni resultados de benchmarks, y en el momento de la consulta registra cero descargas y cero likes. La información técnica disponible se limita a los metadatos del proceso de cuantización (versión 2, cuantización de tensores de salida, tipo de conversión hf, quants ponderados con imatrix).

Conviene tratar esta ficha como una referencia de disponibilidad más que como una evaluación técnica del modelo: los datos de arquitectura, contexto y rendimiento corresponden al modelo base, del que tampoco se aportan detalles en la información proporcionada. Cualquier uso en producción debería partir de la consulta directa al repositorio del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 98.868.937 (según safetensors del repo; el nombre del modelo sugiere 35B, dato no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 0,4 GB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base (transformer, MoE, híbrido u otra), el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card del repositorio de cuantización únicamente documenta los metadatos del proceso de conversión: versión de cuantización 2, cuantización de tensores de salida activada, tipo de conversión "hf", y una lista de cuantizaciones ponderadas con imatrix. El tag "nicoboss" aparece en los metadatos, sin más contexto.

La única innovación técnica documentada es el uso de imatrix (importance matrix) para las cuantizaciones, una técnica de llama.cpp que pondera la importancia de cada tensor según su impacto en la perplejidad, lo que permite conservar más calidad en niveles de cuantización agresivos (IQ1, IQ2). No hay información sobre decodificación especulativa, atención lineal ni otras optimizaciones del modelo base.

## Capacidades

- No se han documentado capacidades específicas en la información disponible.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni razonamiento multi-paso.
- No consta información sobre capacidades multilingües.
- No consta modo thinking, visión ni audio.
- El formato GGUF permite inferencia local en CPU y GPU mediante llama.cpp y runtimes compatibles, pero las capacidades funcionales del modelo subyacente no están verificadas.

## Casos de uso

- Evaluación local de modelos de 35B en hardware de consumo: las cuantizaciones IQ2/IQ3 permiten probar el modelo en GPUs con 12-16 GB de VRAM, útil para experimentación antes de desplegar la versión completa.
- Despliegue en CPU con llama.cpp: los niveles Q4_K_M y Q5_K_M ofrecen un equilibrio razonable entre tamaño y calidad para entornos sin GPU dedicada.
- Prototipado de pipelines de generación de texto: el formato GGUF se integra directamente con llama.cpp, Ollama y servidores compatibles, lo que facilita pruebas de concepto rápidas.
- Investigación sobre cuantización: la disponibilidad de 24 niveles distintos, incluidos los ponderados con imatrix, permite estudiar la degradación de calidad entre cuantizaciones.
- Benchmarking comparativo de cuantizaciones: útil para medir perplejidad y latencia en distintos niveles sobre el mismo modelo base.
- Uso educativo: permite ilustrar el flujo de conversión de pesos safetensors a GGUF y el impacto del tamaño en los requisitos de memoria.

En todos los casos, la idoneidad real depende de capacidades del modelo base que no están documentadas en esta información.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable, ya que el número de parámetros del safetensors (98,9 millones) no concuerda con el nombre del modelo (35B). Si el modelo base tiene realmente 35B parámetros, las cuantizaciones Q4_K_M ocuparían aproximadamente 20-22 GB, IQ2_M en torno a 11-13 GB e IQ1_S alrededor de 8-10 GB.
- GPU recomendadas: para 35B en Q4, una RTX 4090 (24 GB) o A100/H100; para IQ2/IQ3, GPUs de 12-16 GB como RTX 4070 Ti o RTX 4080.
- GPU de consumo: probablemente viable en cuantizaciones IQ1/IQ2 en GPUs de 12 GB o más, sujeto a confirmación del tamaño real.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF. vLLM y TGI no son la vía natural para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de información sobre el modelo base ni de alternativas comparables verificadas en la documentación proporcionada.

## Limitaciones y advertencias

- El repositorio no declara licencia, lo que impide determinar si el uso comercial está permitido; debe consultarse la licencia del modelo base en FINAL-Bench/Darwin-35B-ZTC-ColdWeight.
- No hay model card descriptiva, benchmarks ni evaluación de sesgos; el riesgo de alucinación y los sesgos del modelo base son desconocidos.
- Los idiomas soportados no están documentados.
- Discrepancia crítica de metadatos: el safetensors declara 98.868.937 parámetros mientras el nombre indica 35B; esto puede deberse a un error de publicación o a que el archivo safetensors corresponde a otro componente. No debe asumirse el tamaño del modelo sin verificar el repo original.
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- Las cuantizaciones IQ1 e IQ2 conllevan degradación notable de calidad; no se recomiendan para producción sin evaluación previa.
- El repositorio se creó y actualizó el mismo día (10 de diciembre de 2026), lo que sugiere una publicación automatizada sin revisión posterior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Darwin-35B-ZTC-ColdWeight-i1-GGUF
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
