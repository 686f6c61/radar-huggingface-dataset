# DonPawel/Qwen3-72B-Instruct-i1-GGUF

## Resumen

Qwen3-72B-Instruct-i1-GGUF es una recopilación de cuantizaciones GGUF (con y sin imatrix) del modelo QuixiAI/Qwen3-72B-Synthesis, un merge de tipo frankenmerge basado en la familia Qwen3. El repositorio lo publica DonPawel, aunque el trabajo de cuantización lo firma mradermacher, que genera los ficheros i1 (imatrix) a partir del modelo base. El modelo resultante es un transformer denso de 72.703.307.776 parámetros (~72,7 B), orientado a conversación e instrucciones en inglés.

El interés de esta ficha está en que empaqueta un modelo grande (72,7 B) en formatos GGUF que van desde 22,8 GB (IQ1_S) hasta 64,4 GB (Q6_K), lo que permite ejecutarlo en hardware de consumo con cuantizaciones agresivas o en servidores con GPUs de 80 GB para las variantes de mayor calidad. Es relevante para quien quiera probar un modelo de escala 70B en local sin depender de pesos safetensors completos (el repo original ocupa 849,3 GB por incluir todas las variantes).

La licencia es Apache 2.0, lo que facilita uso comercial, aunque el modelo base es un merge experimental (frankenmerge) sin benchmarks publicados en la información disponible, por lo que su calidad real debe validarse empíricamente antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (merge tipo frankenmerge de Qwen3) |
| Parametros totales | 72.703.307.776 (~72,7 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es QuixiAI/Qwen3-72B-Synthesis, un merge de tipo frankenmerge construido a partir de la familia Qwen3. Los frankenmerges combinan capas o bloques de distintos modelos de la misma familia para escalar el número de parámetros sin un entrenamiento completo desde cero; el resultado hereda la arquitectura transformer densa de Qwen3, con atención estándar y sin mezcla de expertos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

Las cuantizaciones i1 de este repositorio se generan con imatrix (importance matrix) para mejorar la calidad de las cuantizaciones de baja precisión, un proceso que mradermacher aplica de forma sistemática. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información proporcionada.

## Capacidades

- Generación de texto conversacional e instrucciones en inglés, heredadas de la familia Qwen3.
- Razonamiento multi-paso y matemáticas, presumiblemente a nivel de un modelo de 70B, aunque sin benchmarks publicados que lo confirmen.
- Generación de código, si el modelo base conserva las capacidades de Qwen3 en este dominio.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: usar las variantes IQ3 o Q4 (31,9-47,5 GB) en una RTX 4090 (24 GB) requiere descarga parcial a RAM o cuantizaciones IQ2; en una RTX 5090 o A6000 (32-48 GB) caben las variantes IQ3/IQ4 con contexto moderado.
- Servicio de chat en servidor con una A100 80 GB o H100 80 GB: las variantes Q5_K_M (54,5 GB) y Q6_K (64,4 GB) caben completas y permiten contextos amplios con llama.cpp o vLLM (este último requiere conversión previa a safetensors).
- Evaluación de calidad de merges frankenmerge: comparar el rendimiento de este modelo frente al Qwen3 original en tareas de razonamiento y código antes de adoptarlo.
- Prototipado de asistentes conversacionales en inglés: desplegar con Ollama o llama.cpp para iterar sobre prompts sin coste de API.
- Generación de código asistida en entornos con requisitos de privacidad: ejecutar la variante Q4_K_M (47,5 GB) en local para autocompletado y revisión de código sin enviar datos a terceros.
- Investigación sobre cuantización: usar las distintas variantes i1 (desde IQ1_S hasta Q6_K) para estudiar la degradación de perplejidad según el nivel de cuantización, aprovechando la matriz de importancia incluida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~22,8 GB (IQ1_S) hasta ~64,4 GB (Q6_K), más overhead de contexto y KV cache.
- GPU recomendadas: A100 80 GB o H100 80 GB para las variantes Q5/Q6 completas; RTX 4090 (24 GB) solo para IQ1/IQ2 con descarga parcial; RTX 5090 o A6000 (32-48 GB) para IQ3/IQ4.
- Cabe en GPU de consumo: sí, en cuantizaciones IQ1/IQ2 (22,8-29,4 GB) con RTX 4090 24 GB ajustando contexto, o en configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI requieren convertir el GGUF a safetensors o usar el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-72B-Instruct-i1-GGUF (este) | 72,7 B | no disponible | Apache 2.0 | GGUF | Merge frankenmerge, solo inglés |
| Qwen2.5-72B-Instruct | 72,7 B | 128 K | Apache 2.0 (con condiciones) | safetensors, GGUF | Modelo oficial con benchmarks publicados |
| Llama-3.3-70B-Instruct | 70,6 B | 128 K | Llama 3.3 Community License | safetensors, GGUF | Modelo oficial, multilingüe |
| Qwen3-32B | 32,8 B | 128 K | Apache 2.0 | safetensors, GGUF | Menor tamaño, benchmarks oficiales |

La comparativa se basa en características conocidas de los modelos alternativos; no hay datos de rendimiento de este merge para comparar empíricamente.

## Limitaciones y advertencias

- Modelo base es un frankenmerge experimental sin benchmarks publicados; la calidad real puede ser inferior a la de un Qwen3 oficial del mismo tamaño.
- Solo soporta inglés según la model card; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos de 70B sin validación específica; el merge puede amplificar inconsistencias.
- Las cuantizaciones IQ1 e IQ2 tienen calidad muy degradada (el propio autor las marca como "for the desperate" o "very low quality").
- Longitud de contexto no documentada; no asumir 128 K sin verificar.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es un merge de terceros; conviene revisar la licencia del Qwen3 original y de QuixiAI.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.
- El repo ocupa 849,3 GB por incluir todas las variantes; descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DonPawel/Qwen3-72B-Instruct-i1-GGUF
- Modelo base: https://huggingface.co/QuixiAI/Qwen3-72B-Synthesis
- Cuantizaciones estáticas (sin imatrix): https://huggingface.co/mradermacher/Qwen3-72B-Instruct-GGUF
- Página de descargas de mradermacher: https://hf.tst.eu/model#Qwen3-72B-Instruct-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico de perplejidad por tipo de cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
