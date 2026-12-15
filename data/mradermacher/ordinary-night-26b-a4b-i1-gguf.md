# mradermacher/Ordinary-Night-26B-A4B-i1-GGUF

## Resumen

Ordinary-Night-26B-A4B es un modelo de lenguaje de tipo mezcla de expertos (MoE) obtenido mediante fusión de modelos con mergekit, publicado por el usuario Sorihon en Hugging Face. La variante documentada aquí es la cuantización GGUF realizada por mradermacher, que ofrece un amplio abanico de niveles de compresión con ficheros imatrix (i1) para su uso en llama.cpp y otros motores compatibles con GGUF.

El modelo cuenta con aproximadamente 25.971 millones de parámetros totales, de los cuales 4.000 millones estarían activos por token según la nomenclatura «A4B» del nombre, lo que lo sitúa en la categoría de MoE de activación dispersa orientado a conversación en inglés. Su relevancia radica en que permite ejecutar un modelo de ~26B totales con un coste computacional cercano al de un modelo denso de 4B, algo atractivo para despliegues en hardware de consumo con cuantizaciones de 4 a 6 bits.

No obstante, la información pública disponible es escasa: no se detallan la longitud de contexto, el dataset de entrenamiento, la licencia ni resultados de benchmarks, por lo que esta ficha se limita a documentar lo que sí consta en los metadatos y en la model card del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), fusionado con mergekit |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (según nomenclatura A4B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | inglés |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); modelo base en formato transformers |

## Arquitectura y entrenamiento

El modelo es un merge de tipo MoE creado con mergekit, según las etiquetas de la model card (`mergekit`, `merge`). La nomenclatura «26B-A4B» indica 26.000 millones de parámetros totales con aproximadamente 4.000 millones activos por token, lo que confirma una arquitectura de mezcla de expertos con enrutamiento disperso. No se especifican el número de expertos, el número de expertos activos por token, la dimensión del modelo ni la ventana de contexto nativa.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF, DPO u otras técnicas de alineación, ni sobre innovaciones técnicas concretas (atención lineal, decodificación especulativa, etc.). Al tratarse de un merge, las capacidades del modelo resultan de la combinación de los modelos de origen, que no se detallan en la información proporcionada.

La variante GGUF de mradermacher se generó con cuantización de tipo i1 (imatrix), que emplea una matriz de importancia calculada sobre el modelo base para reducir el error de cuantización en capas sensibles. Se incluye el fichero imatrix (`Ordinary-Night-26B-A4B.imatrix.gguf`, 0,2 GB) para que los usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta `conversational` de la model card.
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según el metadato `language: en`.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas de Hugging Face), lo que sugiere uso mediante API de inferencia compatible con OpenAI.

## Casos de uso

- Chat conversacional en inglés en local: el modelo puede desplegarse con llama.cpp u Ollama usando cuantizaciones Q4_K_M (17,3 GB) o Q5_K_M (19,7 GB) para mantener conversaciones multi-turno en inglés con una huella de memoria moderada gracias a su activación MoE de ~4B parámetros.
- Asistente personal en estación de trabajo con GPU de 24 GB: con la cuantización IQ4_XS (14,4 GB) o Q4_K_S (16,0 GB) cabe en una RTX 4090 o RTX 3090, permitiendo inferencia local sin depender de servicios en la nube.
- Prototipado de aplicaciones conversacionales: la disponibilidad de cuantizaciones desde IQ1_S (8,6 GB) hasta Q6_K (23,3 GB) permite ajustar el equilibrio calidad/memoria según el entorno de desarrollo.
- Evaluación comparativa de merges MoE: al ser un merge documentado con mergekit, resulta útil para investigadores que estudian el efecto de la fusión de modelos en arquitecturas MoE y quieren comparar su comportamiento frente a los modelos de origen.
- Despliegue en servidores con múltiples usuarios: la naturaleza MoE reduce el coste por token activo, lo que puede interesar en entornos de servicio con vLLM o llama.cpp server, aunque no hay datos de throughput publicados.
- Generación de texto en pipelines de procesamiento por lotes: para tareas de resumen, reescritura o clasificación en inglés donde no se requiera ventana de contexto extensa ni capacidades multimodales.
- Investigación sobre cuantización: la disponibilidad de 23 niveles de cuantización i1 con imatrix permite estudiar la degradación de calidad en función del nivel de compresión en un modelo MoE de ~26B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización GGUF):
  - IQ1_S: ~8,6 GB de pesos; ~10-11 GB con overhead de contexto.
  - IQ2_M: ~10,8 GB; ~12-13 GB con overhead.
  - IQ3_S / Q3_K_S: ~12,6 GB; ~14-15 GB con overhead.
  - IQ4_XS: ~14,4 GB; ~16-17 GB con overhead.
  - Q4_K_M: ~17,3 GB; ~19-20 GB con overhead.
  - Q5_K_M: ~19,7 GB; ~21-22 GB con overhead.
  - Q6_K: ~23,3 GB; ~25-26 GB con overhead.
- GPU recomendadas:
  - Consumer: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; RTX 3090 (24 GB) equivalentes; RTX 4070 Ti Super (16 GB) para IQ4_XS o Q4_K_S; GPUs de 12 GB solo con cuantizaciones IQ3 o inferiores.
  - Profesional: A100 40/80 GB, H100 80 GB o L40S para cuantizaciones altas con contexto largo.
- Cabe en consumer GPU: sí, en GPUs de 24 GB con cuantizaciones Q4_K_M o Q5_K_M; en GPUs de 16 GB con IQ4_XS o Q4_K_S; en GPUs de 12 GB solo con cuantizaciones de 3 bits o menos (con pérdida de calidad apreciable).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, kobold.cpp y cualquier motor compatible con GGUF; también endpoints compatibles con OpenAI según la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles. Al ser MoE con ~4B activos, se espera un throughput superior al de un modelo denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este modelo con alternativas concretas, ya que no se conocen los modelos de origen del merge ni sus benchmarks. A modo orientativo, se compara con modelos MoE de tamaño similar en la categoría de ~20-30B totales:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ordinary-Night-26B-A4B (i1-GGUF) | ~26B | ~4B (según nombre) | no disponible | no disponible | GGUF en HF (mradermacher) |
| Mixtral 8x7B | ~46,7B | ~12,9B | 32K | Apache 2.0 | GGUF, safetensors |
| Qwen2.5-MoE-A2.7B | ~14,3B | ~2,7B | 32K | Apache 2.0 (variantes) | GGUF, safetensors |
| DeepSeek-V2-Lite | ~15,7B | ~2,4B | 32K | MIT (código) / licencia propia | GGUF, safetensors |

La comparación es meramente estructural: no hay datos de rendimiento del modelo Ordinary-Night que permitan establecer una comparativa de calidad frente a estas alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor del modelo base (Sorihon) antes de usarlo en producción.
- Idioma: el modelo está etiquetado únicamente en inglés (`language: en`); el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto desconocida: no se especifica la ventana de contexto nativa, lo que impide planificar aplicaciones que requieran contextos largos.
- Riesgo de alucinación: al ser un merge sin documentación de entrenamiento ni de alineación, no hay garantías sobre la fiabilidad factual de las respuestas.
- Sesgos conocidos: no disponibles; al no documentarse los datos de entrenamiento, no es posible evaluar sesgos de género, raza u otros.
- Calidad de cuantizaciones bajas: las cuantizaciones IQ1 e IQ2 (8,6-10,8 GB) tienen pérdida de calidad significativa según las notas del propio cuantizador («for the desperate», «very low quality»); para producción se recomienda Q4_K_M o superior.
- Modelo base sin model card detallada: la información sobre el modelo original (Sorihon/Ordinary-Night-26B-A4B) no está disponible en la búsqueda, por lo que no se conocen sus orígenes, datos de entrenamiento ni evaluación.
- Naturaleza de merge: los merges con mergekit pueden presentar comportamientos impredecibles o degradaciones en capacidades específicas respecto a los modelos de origen.
- Sin benchmarks publicados: no hay evidencia empírica de rendimiento en MMLU, HumanEval, GSM8K u otras pruebas estándar.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/Ordinary-Night-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/Ordinary-Night-26B-A4B
- Cuantizaciones estáticas (no imatrix): https://huggingface.co/mradermacher/Ordinary-Night-26B-A4B-GGUF
- Página de resumen del cuantizador: https://hf.tst.eu/model#Ordinary-Night-26B-A4B-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Preguntas frecuentes y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
