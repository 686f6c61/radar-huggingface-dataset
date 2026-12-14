# mradermacher/Solar-Awakening-26B-A4B-i1-GGUF

## Resumen

Solar-Awakening-26B-A4B-i1-GGUF es la version cuantizada en formato GGUF del modelo Solar-Awakening-26B-A4B, un merge de tipo MoE (Mixture of Experts) con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones de parametros activos por token, segun indica el sufijo A4B del nombre. El modelo base fue publicado por el usuario Sorihon en Hugging Face y esta construido con mergekit, una herramienta de fusion de modelos, lo que indica que no es un entrenamiento desde cero sino una combinacion de pesos de modelos existentes.

La version aqui documentada ha sido generada por mradermacher mediante cuantizacion con imatrix (i1), un metodo que emplea una matriz de importancia para preservar mejor la calidad en cuantizaciones agresivas. El repositorio ofrece un amplio abanico de cuantizaciones, desde IQ1_S (8,6 GB) hasta Q6_K (23,3 GB), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta servidores con multiples aceleradores.

Su relevancia radica en que combina la eficiencia de un modelo MoE (solo se activa una fraccion de los parametros en cada token) con un formato GGUF optimizado para inferencia local mediante llama.cpp y herramientas compatibles. El modelo esta etiquetado unicamente para ingles y no dispone de licencia declarada en el repositorio, lo que supone una limitacion importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun el sufijo A4B del nombre; detalles internos no disponibles |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (inferido del sufijo A4B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas fichero imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base usa safetensors en formato transformers |

## Arquitectura y entrenamiento

El modelo base Solar-Awakening-26B-A4B es un merge generado con mergekit, segun las etiquetas del repositorio. El nombre sugiere una arquitectura MoE con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token, aunque la model card no proporciona detalles sobre el numero de expertos, la dimension de las capas, la atencion utilizada ni la longitud de contexto nativa. Al tratarse de un merge, no hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO.

La contribucion tecnica de esta ficha concreta es la cuantizacion i1 con imatrix realizada por mradermacher. Este metodo calcula una matriz de importancia a partir de un corpus de calibracion y la utiliza para asignar bits de forma no uniforme durante la cuantizacion, lo que mejora la calidad de las cuantizaciones de baja precision (especialmente IQ1, IQ2 e IQ3) frente a las cuantizaciones estaticas. El repositorio incluye tambien el fichero imatrix (0,2 GB) para que otros usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto en ingles, con la calidad esperable de un modelo MoE de ~26B totales y ~4B activos.
- Razonamiento y generacion de codigo: no hay documentacion especifica en la model card, pero son capacidades habituales en modelos de este tamano.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints compatibles con la API de OpenAI, segun las etiquetas del repositorio.

## Casos de uso

- Inferencia local en estaciones de trabajo: gracias a las cuantizaciones i1-Q4_K_M (17,3 GB) o i1-IQ4_XS (14,4 GB), el modelo puede ejecutarse en una GPU de consumo con 16-24 GB de VRAM mediante llama.cpp, lo que permite prototipar aplicaciones de generacion de texto sin depender de la nube.
- Despliegue en servidores con multiples GPUs: las cuantizaciones Q5_K_M (19,7 GB) y Q6_K (23,3 GB) ofrecen calidad cercana al modelo original y caben en una unica A100 40 GB o H100, lo que facilita servir el modelo con vLLM o TGI en entornos de produccion.
- Generacion de codigo en pipelines de desarrollo: el modelo puede integrarse en flujos de autocompletado o revision de codigo en ingles, aprovechando la eficiencia de un MoE de 4B activos para reducir el coste por token en comparacion con modelos densos de 26B.
- Experimentacion con tecnicas de merge y cuantizacion: al ser un merge cuantizado con imatrix, es un caso de estudio util para investigadores que quieran evaluar el impacto de la cuantizacion i1 en modelos MoE fusionados.
- Chatbots en ingles para entornos con recursos limitados: las cuantizaciones IQ2_M (10,8 GB) o IQ3_S (12,6 GB) permiten desplegar un asistente conversacional en GPUs de 12-16 GB, con la advertencia de la perdida de calidad asociada.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 23 variantes de cuantizacion del mismo modelo, lo que permite medir empiricamente la relacion entre tamano, velocidad y calidad (perplejidad) en un mismo modelo base.
- Uso en entornos air-gapped: al ser un fichero GGUF autocontenido, puede desplegarse en infraestructuras sin acceso a internet, algo relevante en sectores con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8,6 GB (i1-IQ1_S) y 23,3 GB (i1-Q6_K) solo para los pesos; hay que anadir el espacio para la cache KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: para las cuantizaciones de mayor calidad (Q5_K_M, Q6_K), una A100 40 GB, H100 o RTX 4090 de 24 GB; para cuantizaciones medias (Q4_K_M, IQ4_XS), una RTX 4090 o RTX 3090 de 24 GB; para cuantizaciones bajas (IQ2_M, IQ3_S), una GPU de 12-16 GB.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones hasta Q5_K_M; en GPUs de 16 GB con cuantizaciones IQ4_XS o Q4_K_S; en GPUs de 12 GB con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base (safetensors) puede servirse con vLLM o TGI, aunque esta ficha concreta es GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Solar-Awakening-26B-A4B-i1-GGUF | ~26B totales / ~4B activos | no disponible | no disponible | GGUF | Merge MoE cuantizado con imatrix |
| Solar-Awakening-26B-A4B (base) | ~26B totales / ~4B activos | no disponible | no disponible | safetensors | Modelo original sin cuantizar |
| Solar-Awakening-26B-A4B-GGUF (estatico) | ~26B totales / ~4B activos | no disponible | no disponible | GGUF | Cuantizaciones estaticas del mismo modelo |
| Otros MoE de ~26B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas de otros autores (por ejemplo, Mixtral 8x7B o Qwen MoE) sin inventar datos; por tanto, la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Licencia no disponible: no se declara licencia en el repositorio, lo que impide determinar si el uso comercial esta permitido. Es imprescindible consultar la licencia del modelo base (Sorihon/Solar-Awakening-26B-A4B) antes de cualquier despliegue en produccion.
- Solo ingles: el modelo esta etiquetado unicamente para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Modelo merge: al ser un merge generado con mergekit, no hay documentacion sobre datos de entrenamiento ni sobre el proceso de alineacion, lo que dificulta evaluar sesgos y riesgos.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad factual; como cualquier modelo generativo, puede producir contenido plausible pero incorrecto.
- Cuantizaciones agresivas: las variantes IQ1 e IQ2 (8,6-10,8 GB) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality". Para produccion se recomienda Q4_K_M o superior.
- Longitud de contexto desconocida: no se ha publicado la ventana de contexto nativa, lo que impide planificar aplicaciones que requieran contexto largo.
- Sin benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni similares, por lo que no se puede comparar objetivamente con otros modelos.
- Repositorio muy grande (309 GB): descargar el conjunto completo de cuantizaciones requiere un ancho de banda y almacenamiento considerables; conviene descargar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Solar-Awakening-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/Solar-Awakening-26B-A4B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Solar-Awakening-26B-A4B-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Solar-Awakening-26B-A4B-i1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
