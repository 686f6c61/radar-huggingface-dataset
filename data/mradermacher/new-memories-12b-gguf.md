# mradermacher/New-Memories-12B-GGUF

## Resumen

New-Memories-12B-GGUF es la version cuantizada en formato GGUF del modelo New-Memories-12B, publicado por el usuario mradermacher a partir del modelo base Sorihon/New-Memories-12B. Se trata de un modelo de lenguaje conversacional de aproximadamente 12.250 millones de parametros, generado mediante tecnicas de fusion de modelos (mergekit) y orientado a uso en ingles. El repositorio ofrece cuantizaciones estaticas en varios niveles de precision (Q2_K a Q8_0, ademas de variantes IQ) para facilitar su despliegue en entornos con recursos limitados.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 12B en hardware de consumo mediante llama.cpp y herramientas compatibles con GGUF, sin necesidad de GPUs de gran capacidad. El modelo original esta etiquetado como conversacional y esta pensado para tareas de generacion de texto en ingles. No se dispone de informacion detallada sobre la arquitectura interna, el proceso de entrenamiento ni los datos utilizados en la fusion, ya que la model card del cuantizador solo documenta el proceso de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de fusion generado con mergekit; arquitectura base no especificada) |
| Parametros totales | 12.247.813.120 (aproximadamente 12,25B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, x-f16 (segun metadatos de la model card) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Sorihon/New-Memories-12B ha sido creado mediante mergekit, una herramienta de fusion de modelos que combina pesos de varios checkpoints para producir un nuevo modelo sin entrenamiento adicional desde cero. La model card del cuantizador no detalla que modelos se fusionaron, que metodo de fusion se aplico (por ejemplo, SLERP, TIES, DARE) ni que datos de entrenamiento se utilizaron en los modelos originales.

El proceso de cuantizacion realizado por mradermacher convierte los pesos del modelo base a formato GGUF con distintos niveles de precision, lo que permite reducir el tamano del modelo desde aproximadamente 24 GB en FP16 hasta 4,9 GB en Q2_K. No se dispone de informacion sobre innovaciones tecnicas especificas como decodificacion especulativa, atencion lineal u otras optimizaciones.

## Capacidades

- Generacion de texto conversacional en ingles, segun las etiquetas del repositorio (conversational).
- Compatible con endpoints de Hugging Face (etiqueta endpoints_compatible).
- Ejecucion local mediante llama.cpp y herramientas que soporten GGUF.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues limitadas al ingles segun los metadatos.

## Casos de uso

- Chat conversacional local en ingles: el modelo puede desplegarse en un equipo de sobremesa con GPU de consumo usando la cuantizacion Q4_K_S (7,2 GB), adecuada para conversaciones multi-turno sin dependencia de la nube.
- Prototipado de aplicaciones de texto: desarrolladores que necesiten un modelo de 12B para pruebas de generacion de texto en ingles pueden usar la version Q8_0 o Q6_K para mayor fidelidad respecto al modelo original.
- Integracion en pipelines con llama.cpp: la disponibilidad de multiples cuantizaciones permite seleccionar el equilibrio entre calidad y recursos segun el entorno de produccion.
- Despliegue en entornos con memoria limitada: la cuantizacion Q2_K (4,9 GB) permite ejecutar el modelo en GPUs con 6-8 GB de VRAM, aunque con perdida de calidad.
- Evaluacion comparativa de tecnicas de fusion: investigadores interesados en estudiar el comportamiento de modelos fusionados con mergekit pueden utilizar estas cuantizaciones para pruebas reproducibles.
- Uso educativo y experimental: el modelo puede servir para demostrar el flujo completo de cuantizacion GGUF y despliegue local con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 5-6 GB, Q3_K_S aproximadamente 6-7 GB, Q4_K_S aproximadamente 7-8 GB, Q8_0 aproximadamente 13-14 GB (estimaciones basadas en el tamano de los archivos GGUF; no se proporcionan datos oficiales de VRAM).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, las cuantizaciones Q4_K_S y Q3_K_S podrian ejecutarse en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o superiores; las cuantizaciones Q6_K y Q8_0 requeririan GPUs con 16 GB o mas, como RTX 4080, RTX 4090 o A100/H100.
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q4_K_S en GPUs con 8-12 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. No se menciona soporte para vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| New-Memories-12B-GGUF | 12,25B | No disponible | No disponible | GGUF | Fusion con mergekit, solo ingles |
| Sorihon/New-Memories-12B | 12,25B | No disponible | No disponible | Safetensors | Modelo base sin cuantizar |
| New-Memories-12B-i1-GGUF | 12,25B | No disponible | No disponible | GGUF (imatrix) | Variante con cuantizacion ponderada/imatrix del mismo autor |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta especificada en la informacion disponible, por lo que no se puede confirmar si se permite el uso comercial.
- El modelo solo soporta ingles, lo que limita su uso en aplicaciones multilingues.
- Al ser un modelo fusionado con mergekit, no se documenta el proceso de entrenamiento ni los datos utilizados, lo que dificulta evaluar sesgos y riesgos de alucinacion.
- No se dispone de benchmarks que permitan estimar la calidad del modelo frente a alternativas.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar significativamente la calidad de las respuestas.
- No se indica soporte para tool calling, agentes ni capacidades multimodales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido ampliamente validado por la comunidad.
- La fecha de creacion indicada (2026-12-14) es posterior a la fecha actual en algunos contextos; conviene verificar la vigencia de los metadatos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/New-Memories-12B-GGUF
- Modelo base: https://huggingface.co/Sorihon/New-Memories-12B
- Variante con cuantizacion imatrix: https://huggingface.co/mradermacher/New-Memories-12B-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#New-Memories-12B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
