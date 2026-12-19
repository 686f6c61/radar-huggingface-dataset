# mradermacher/Sundance-26B-A4B-it-qat-GGUF

## Resumen

Sundance-26B-A4B-it-qat es un modelo de lenguaje de 25.233.142.046 parametros (segun los metadatos del Hub) desarrollado por alphawolfdev y cuantizado en formato GGUF por mradermacher. El nombre indica que se trata de una variante "it" (instruida) y "qat" (quantization-aware training), con una denominacion "A4B" que sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 4 mil millones de parametros activos, aunque esta informacion no se confirma explicitamente en la model card. La etiqueta "gemma4" en los tags apunta a una base derivada de la familia Gemma 4.

El modelo esta orientado a escritura creativa y roleplay, con enfasis en ambientacion del siglo XIX ("19th-century") y contenido para adultos ("nsfw", "not-for-all-audiences"). Soporta los idiomas ingles y espanol segun los metadatos de la model card. Su relevancia practica radica en que esta disponible en una amplia gama de cuantizaciones GGUF (desde Q2_K de 10,7 GB hasta Q8_0 de 27,0 GB), lo que permite desplegarlo en hardware de consumo, y en que incluye suplementos multimodales (mmproj) que sugieren capacidad de vision.

La ficha se basa unicamente en la informacion publicada en la model card del repositorio GGUF y en los metadatos del Hub; no se dispone de datos adicionales sobre arquitectura interna, entrenamiento o benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta "gemma4" sugiere base Gemma 4; nombre "A4B" sugiere MoE con ~4B activos, sin confirmar) |
| Parametros totales | 25.233.142.046 (segun metadatos del Hub) |
| Parametros activos | no disponible (el sufijo "A4B" sugiere ~4B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, es (segun model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado por mradermacher); el modelo base esta en formato Hugging Face |
| Tamano del repositorio | 184,9 GB |
| Modelo base | alphawolfdev/Sundance-26B-A4B-it-qat |
| Descargas | 1761 |
| Likes | 0 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la model card proporcionada. Los tags incluyen "gemma4", lo que indica que el modelo base pertenece a la familia Gemma 4 de Google, y el sufijo "A4B" del nombre es coherente con una arquitectura de mezcla de expertos (MoE) de aproximadamente 4 mil millones de parametros activos sobre un total de 25,2 mil millones. El sufijo "qat" indica que el modelo fue entrenado con quantization-aware training, lo que en principio reduce la perdida de calidad al aplicar cuantizaciones agresivas.

Respecto al entrenamiento, no hay datos sobre numero de tokens, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card unicamente menciona que es una variante "it" (instruida) y que esta orientada a escritura creativa, roleplay y contenido ambientado en el siglo XIX. La presencia de archivos mmproj (suplementos multimodales) en el repositorio GGUF sugiere que el modelo base incorpora un codificador visual, aunque no se detalla su naturaleza.

## Capacidades

- Generacion de texto conversacional y narrativo, con enfasis en escritura creativa y roleplay.
- Ambientacion tematica del siglo XIX segun los tags del modelo.
- Contenido para adultos (NSFW), marcado explicitamente como "not-for-all-audiences".
- Capacidad multimodal probable: el repositorio incluye archivos mmproj (Q8_0 de 0,9 GB y f16 de 1,3 GB), lo que indica soporte de entrada de imagenes en el modelo base.
- Multilingue limitado a ingles y espanol segun la model card.
- No se documenta soporte de tool calling, function calling, agentes o modos de razonamiento extendido.
- No se documenta modo "thinking" ni etiquetas think.

## Casos de uso

- Escritura creativa asistida: el modelo esta especializado en narrativa y ambientacion del siglo XIX, por lo que resulta adecuado para generar relatos historicos, dialogos de epoca y descripciones de escenarios victorianos con coherencia estilistica.
- Roleplay conversacional: su orientacion explicita a roleplay y su soporte de contenido NSFW lo hacen apto para plataformas de personajes interactivos y chatbots de ficcion para adultos, con las advertencias de contenido correspondientes.
- Despliegue local en hardware de consumo: al ofrecerse en cuantizaciones desde Q2_K (10,7 GB) hasta Q8_0 (27,0 GB), puede ejecutarse en GPUs consumer como RTX 3090 o RTX 4090 con las cuantizaciones medias (Q4_K_M de 16,9 GB), lo que facilita prototipado sin infraestructura cloud.
- Generacion de ficcion multilingue en ingles y espanol: el soporte declarado de ambos idiomas permite crear contenido narrativo bilingue o traducir estilo y tono entre ambos.
- Aplicaciones multimodales basicas: los archivos mmproj permiten incorporar descripcion de imagenes en flujos de narracion o roleplay visual, aunque no se detalla la calidad de esta capacidad.
- Investigacion sobre cuantizacion QAT: al ser una variante entrenada con quantization-aware training y distribuida en multiples niveles de cuantizacion, es util para estudiar la degradacion de calidad entre Q2_K y Q8_0 en modelos MoE de este tamano.
- Fine-tuning y experimentacion: el modelo base en formato Hugging Face (alphawolfdev/Sundance-26B-A4B-it-qat) permite ajuste fino adicional para dominios narrativos especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano de archivo como referencia, mas overhead de contexto y KV cache):
  - Q2_K: ~10,7 GB
  - Q3_K_S: ~12,3 GB
  - Q3_K_M: ~13,4 GB
  - Q3_K_L: ~13,9 GB
  - IQ4_XS: ~14,2 GB
  - Q4_K_S: ~15,6 GB
  - Q4_K_M: ~16,9 GB
  - Q5_K_S: ~18,1 GB
  - Q5_K_M: ~19,2 GB
  - Q6_K: ~22,7 GB
  - Q8_0: ~27,0 GB
  - Suplementos mmproj: 0,9 GB (Q8_0) o 1,3 GB (f16)
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de las cuantizaciones, las variantes Q4_K_M y Q5_K_M caben en GPUs consumer de 24 GB (RTX 3090, RTX 4090) con margen limitado para contexto; las variantes Q2_K a Q3_K_L podrian caber en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16GB). Para Q8_0 se requiere al menos 32 GB de VRAM (A100 40GB, RTX 5090 o similar).
- Cabe en GPU consumer: si, en cuantizaciones Q2_K a Q5_K_M segun la VRAM disponible; Q6_K y Q8_0 requieren GPUs de gama alta o profesionales.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, KoboldCpp) al ser formato GGUF; el modelo base en formato Hugging Face puede servirse con vLLM o TGI, aunque no se confirma compatibilidad.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la informacion proporcionada. La comparativa se limita a aspectos estructurales conocidos:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sundance-26B-A4B-it-qat (GGUF) | 25,2B totales (activos no confirmados) | no disponible | no disponible | GGUF | Orientado a creative writing y roleplay, NSFW, en/es |
| Modelo base alphawolfdev/Sundance-26B-A4B-it-qat | 25,2B totales | no disponible | no disponible | Hugging Face | Version sin cuantizar del mismo modelo |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se identifican comparables concretos en la informacion disponible |

## Limitaciones y advertencias

- Contenido NSFW y "not-for-all-audiences": el modelo esta explicitamente marcado como no apto para todas las audiencias; no debe desplegarse en entornos sin control de edad o filtrado de contenido.
- Licencia no disponible: al no especificarse la licencia, no puede confirmarse el uso comercial; debe verificarse en el repositorio del modelo base (alphawolfdev/Sundance-26B-A4B-it-qat) antes de cualquier despliegue productivo.
- Sesgos conocidos: no disponibles en la informacion proporcionada; los modelos orientados a roleplay y ficcion historica tienden a reproducir estereotipos de epoca, pero no hay documentacion al respecto.
- Riesgo de alucinacion: no cuantificado; al ser un modelo orientado a narrativa y no a tareas factuales, el riesgo de invencion de hechos es relevante si se usa fuera de su dominio previsto.
- Limitaciones de contexto e idioma: solo se declaran ingles y espanol; la longitud de contexto no esta documentada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Cuantizaciones agresivas: las variantes Q2_K y Q3_K pueden degradar notablemente la calidad; la propia model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S y Q4_K_M como "fast, recommended".
- Ausencia de benchmarks: no hay datos publicados de MMLU, HumanEval, GSM8K ni similares, por lo que no puede evaluarse su rendimiento frente a alternativas.
- Tamano del repositorio (184,9 GB): implica un coste de almacenamiento y descarga considerable si se quieren todas las cuantizaciones; conviene descargar solo la variante necesaria.
- Capacidad multimodal no documentada en detalle: la presencia de mmproj sugiere vision, pero no se especifica resolucion, calidad ni tareas soportadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Sundance-26B-A4B-it-qat-GGUF
- Modelo base: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Sundance-26B-A4B-it-qat-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Sundance-26B-A4B-it-qat-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
