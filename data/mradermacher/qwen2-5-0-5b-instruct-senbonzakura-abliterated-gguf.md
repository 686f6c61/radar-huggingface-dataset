# mradermacher/Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated-GGUF

## Resumen
Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated-GGUF es una coleccion de cuantizaciones GGUF del modelo senbonzakura-ai/Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated, generada por el usuario mradermacher. El modelo subyacente parte de Qwen2.5-0.5B-Instruct, un transformer denso de 494 millones de parametros (pesos completos en metadatos del Hub) de la familia Qwen2, al que la comunidad senbonzakura-ai ha aplicado una tecnica de ablación ("abliteration") para eliminar los mecanismos de rechazo del modelo, dando lugar a una variante "uncensored"/"decensored".

El paquete GGUF facilita la ejecucion local del modelo mediante llama.cpp y derivados (Ollama, LM Studio), con cuantizaciones desde Q2_K (0,4 GB) hasta f16 (1,1 GB). Por su tamaño reducido, está pensado para prototipar, ejecutar en CPUs, dispositivos de gama baja o entornos con recursos muy limitados.

Es relevante por aunar tres tendencias: modelos pequenos de 0.5B para inferencia local, la popularizacion de la ablación como forma de relajar el filtrado de alineamiento, y la distribucion en GGUF para consumo en hardware domestico. No es un modelo pensado para producción con garantias de calidad, sino para experimentacion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | 494.032.768 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen2.5-0.5B-Instruct usa 32K, pero no figura en la ficha) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (y variantes i1 en el repo i1-GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo principal), safetensors (modelo base) |

## Arquitectura y entrenamiento
El modelo es un transformer denso Qwen2 de 0,5B de parametros, heredado de Qwen2.5-0.5B-Instruct, con ajuste de instrucciones (Instruct). Sobre esa base, senbonzakura-ai aplicó una ablación ("abliteration"), una técnica que identifica direcciones de activación asociadas al rechazo y las proyecta fuera de las capas, reduciendo la probabilidad de respuestas negativas del modelo a peticiones sensibles.

mradermacher no ha reentrenado el modelo: su trabajo consiste en convertir la variante en safetensors a GGUF (convert_type: hf) y generar cuantizaciones estáticas e imatrix. La model card no aporta detalles sobre datos de entrenamiento originales, número de tokens, composición del dataset ni uso de RLHF/DPO; estos datos corresponderían al modelo base Qwen2.5-0.5B-Instruct y no están documentados en la información disponible. Se indica que las cuantizaciones i1 (imatrix) están en un repositorio separado.

## Capacidades
- Generacion de texto conversacional en ingles, orientada a chat de uno o varios turnos.
- Instrucciones en lenguaje natural, con el estilo de la variante Instruct.
- Comportamiento "uncensored"/"decensored" gracias a la ablacion: reduce las negativas a peticiones habitualmente rechazadas.
- No se documenta soporte de tool calling ni function calling en la informacion proporcionada.
- No se documenta soporte de agentes, razonamiento multi-paso ni modo "thinking".
- Capacidades multilingues limitadas: la ficha declara unicamente ingles.
- No se documenta vision, audio ni multimodalidad.
- No se documenta uso de etiquetas think en la model card.

## Casos de uso
- Prototipado local de chatbots conversacionales: con 0,5 GB en Q4_K_M se puede levantar un chatbot en un portatil sin GPU, adecuado para pruebas de interfaz y de prompts antes de migrar a modelos mayores.
- Inferencia en Raspberry Pi o mini-PC sin GPU: la cuantizacion Q2_K/Q3_K_S ocupa 0,4 GB, lo que permite generar texto en CPU aunque con poca calidad, util para demos educativas offline.
- Experimentacion en investigacion sobre alineamiento y ablacion: permite comparar el comportamiento del modelo base Qwen2.5-0.5B-Instruct con la variante ablacionada en prompts sensibles sin depender de servicios en la nube.
- Generacion de texto en entornos air-gapped: al ser un GGUF autocontenido y con licencia Apache 2.0, se puede desplegar en redes aisladas sin llamadas externas.
- Clasificacion rapida y etiquetado de texto en ingles: usos de resumen o reformulacion de frases cortas donde el contexto requerido es pequeño y la latencia importa mas que la calidad.
- Educacion y talleres sobre LLM: ejemplo minimo para explicar tokenizacion, cuantizacion (Q2 a Q8), formato GGUF y ejecucion con llama.cpp sin necesidad de hardware dedicado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF solo contiene tamanos de cuantizacion y notas subjetivas ("fast, recommended", "very good quality"), sin metricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada para inferencia segun cuantizacion: entre 0,4 GB (Q2_K, Q3_K_S) y 1,1 GB (f16); Q4_K_M ronda los 0,5 GB.
- Cabe en practicamente cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090), en iGPU y en CPU moderna; es uno de los modelos mas ligeros de la familia Qwen2.5.
- GPUs profesionales (A100, H100) son innecesarias para este tamaño y resultarian sobredimensionadas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; la libreria del Hub es transformers para el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamaño (sub-1 GB), se espera generacion por encima de decenas de tokens por segundo en CPU modernas y muy superior en GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated-GGUF | 494 M | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (GGUF) |
| Qwen2.5-0.5B-Instruct (base oficial) | 0,49 B | 32K | benchmarks publicados por Alibaba | Apache 2.0 | Hugging Face, repositorios oficiales |
| SmolLM2-360M-Instruct | 360 M | 8K | benchmarks publicados | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1,2 B | 128K | benchmarks publicados | Llama 3.2 Community | Hugging Face |

## Limitaciones y advertencias
- La ablacion elimina parcialmente el comportamiento de rechazo; es esperable mayor tendencia a generar contenido sensible, ofensivo o inapropiado, lo que requiere filtros adicionales en cualquier despliegue publico.
- Riesgo de alucinacion alto dado el tamaño (494 M de parametros): no es fiable para tareas factuales, calculo complejo ni razonamiento multi-paso.
- Idioma: la ficha solo declara ingles; el rendimiento en castellano no esta garantizado ni documentado.
- No hay informacion sobre la longitud de contexto efectiva tras la cuantizacion, aunque el modelo base Qwen2.5-0.5B usa 32K; cuantizaciones agresivas (Q2, Q3) degradan notablemente la calidad.
- Licencia Apache 2.0: uso comercial permitido, pero la responsabilidad por el comportamiento "uncensored" recae en el usuario final.
- No hay benchmarks publicados ni evaluaciones de seguridad del modelo ablacionado; el autor no documenta como se realizo la ablacion.
- Ausencia de soporte documentado de tool calling, agentes o capacidades multimodales; no debe asumirse compatibilidad con frameworks de function calling.
- Repositorio recien creado (0 descargas, 0 likes) sin validacion de la comunidad en el momento de la ficha.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated-GGUF
- Modelo base (safetensors): https://huggingface.co/senbonzakura-ai/Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated-i1-GGUF
- Model page de mradermacher: https://hf.tst.eu/model#Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated-GGUF
- Grafico de PPL por tipo de cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
