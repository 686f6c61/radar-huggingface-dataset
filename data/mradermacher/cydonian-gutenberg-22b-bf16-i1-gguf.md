# mradermacher/Cydonian-Gutenberg-22B-bf16-i1-GGUF

## Resumen

Cydonian-Gutenberg-22B-bf16-i1-GGUF es una recopilación de cuantizaciones GGUF del modelo Cydonian-Gutenberg-22B-bf16, un modelo de lenguaje de aproximadamente 22.250 millones de parámetros (22.247.282.688 según los pesos en safetensors). El modelo original fue publicado por el usuario Yrkelia y este repositorio lo ha generado mradermacher, un conocido cuantizador de la comunidad que produce versiones GGUF con cuantización tipo imatrix (i1) para su uso con llama.cpp y herramientas compatibles.

El modelo base es el resultado de una fusión (merge) de otros modelos, según indican las etiquetas `mergekit` y `merge` de la model card. No se dispone de información sobre la arquitectura interna, el contexto máximo ni los datos de entrenamiento en la documentación proporcionada. El repositorio incluye un amplio abanico de cuantizaciones que van desde IQ1_S (4,9 GB) hasta Q6_K (18,4 GB), lo que permite desplegarlo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta estaciones de trabajo.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de 22B en local mediante cuantización GGUF, aunque la falta de documentación del modelo base limita la evaluación rigurosa de sus capacidades. El repositorio acumula 3.256 descargas, lo que sugiere cierto interés de la comunidad, pero no se han publicado benchmarks ni detalles técnicos verificables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base fruto de un merge con mergekit) |
| Parámetros totales | 22.247.282.688 (~22,25B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base en safetensors |
| Tamaño del repositorio | 236,8 GB |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base. Las etiquetas de la model card indican que se trata de un modelo fusionado mediante mergekit (`tags: mergekit, merge`), pero no se detalla qué modelos se combinaron, con qué método de fusión ni qué datos de entrenamiento se emplearon. Tampoco hay información sobre si hubo ajuste fino supervisado, RLHF o DPO.

La única innovación técnica documentada en este repositorio es el proceso de cuantización: se han generado cuantizaciones i1 (imatrix) a partir del modelo en bf16, utilizando un fichero imatrix (0,1 GB) que permite calibrar la cuantización por capas. Según las notas del autor, las cuantizaciones IQ suelen ser preferibles a las Q de tamaño similar, y se incluyen recomendaciones como que IQ3_S supera a Q3_K* o que IQ3_M es probablemente mejor que Q3_K_L.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` sugiere que el modelo está orientado a diálogo, aunque no se detallan sus capacidades específicas.
- Idiomas: únicamente se declara inglés (`language: en`); no hay evidencia de soporte multilingüe.
- Razonamiento, código y matemáticas: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución local mediante GGUF: compatible con llama.cpp y derivados (Ollama, LM Studio, etc.).

## Casos de uso

- Despliegue local en estaciones de trabajo: con cuantizaciones Q4_K_M (13,4 GB) o Q5_K_M (15,8 GB) el modelo puede ejecutarse en GPUs de consumo de 16-24 GB, lo que permite experimentar con un modelo de 22B sin depender de servicios en la nube.
- Prototipado de chatbots en inglés: la etiqueta `conversational` y el tamaño del modelo lo hacen adecuado para probar asistentes conversacionales en entornos de desarrollo, siempre validando la calidad con evaluaciones propias.
- Investigación sobre cuantización: el repositorio ofrece 23 variantes de cuantización con distintos tamaños, lo que permite estudiar el impacto de la cuantización en la perplejidad y la calidad de salida comparando versiones.
- Integración en pipelines con llama.cpp: al ser GGUF, puede integrarse en aplicaciones C++ o Python mediante llama-cpp-python para tareas de generación de texto por lotes en local.
- Experimentación con modelos fusionados: útil para investigadores interesados en evaluar el comportamiento de merges de modelos de 22B en tareas concretas, comparándolo con sus componentes originales si se identifican.
- Servicio de inferencia ligero con Ollama o LM Studio: las cuantizaciones pequeñas (IQ2_M, 7,7 GB; Q3_K_M, 10,9 GB) permiten desplegar el modelo en máquinas con 8-12 GB de VRAM para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización (tamaño del fichero GGUF, más overhead de contexto):
  - IQ1_S: ~4,9 GB
  - IQ2_M: ~7,7 GB
  - Q3_K_M: ~10,9 GB
  - IQ4_XS: ~12,0 GB
  - Q4_K_M: ~13,4 GB
  - Q5_K_M: ~15,8 GB
  - Q6_K: ~18,4 GB
- GPU recomendadas: RTX 3090/4090 (24 GB) para cuantizaciones Q4-Q5 con contexto amplio; RTX 4080/4070 Ti (16 GB) para Q4_K_S o IQ4_XS; GPUs de 8-12 GB solo para cuantizaciones IQ2/IQ3 con contexto reducido. Para A100/H100 no hay datos específicos, pero permitirían Q6_K o bf16 con holgura.
- Cabe en GPU de consumo: sí, desde GPUs de 8 GB (con cuantizaciones muy agresivas IQ1/IQ2) hasta 24 GB (Q5/Q6).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y cualquier runtime compatible con GGUF. No se indica soporte para vLLM o TGI en formato GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable con modelos de la misma categoría, ya que se desconoce la arquitectura, el contexto y el rendimiento del modelo base. Como referencia de tamaño, modelos de ~22B como Mistral-Small-24B o Qwen2.5-32B podrían considerarse alternativas por escala, pero no se han proporcionado datos que permitan comparar parámetros, contexto, rendimiento o licencia de forma rigurosa. Se indica, por tanto: no disponible.

## Limitaciones y advertencias

- Documentación muy escasa: no se especifican arquitectura, contexto, datos de entrenamiento ni licencia, lo que impide evaluar su idoneidad para producción.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible contactar con el autor del modelo base (Yrkelia) antes de usarlo en entornos productivos.
- Idioma limitado al inglés: no hay evidencia de soporte para castellano u otros idiomas.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin benchmarks ni evaluaciones publicadas no se puede cuantificar su fiabilidad.
- Sesgos: no documentados; al desconocerse los datos de entrenamiento, no es posible evaluar sesgos conocidos.
- Cuantizaciones muy agresivas (IQ1, IQ2): el propio autor advierte que IQ1_S es "para desesperados" y Q2_K_S es de "calidad muy baja"; estas versiones degradan notablemente la calidad.
- Modelo fusionado sin evaluación publicada: los merges pueden heredar comportamientos inconsistentes de sus componentes; se recomienda validación exhaustiva antes de cualquier uso real.
- Fecha de creación futura (2026-12-04) en los metadatos: posible inconsistencia en la información del repositorio que conviene verificar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Cydonian-Gutenberg-22B-bf16-i1-GGUF
- Modelo base: https://huggingface.co/Yrkelia/Cydonian-Gutenberg-22B-bf16
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Cydonian-Gutenberg-22B-bf16-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Cydonian-Gutenberg-22B-bf16-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
