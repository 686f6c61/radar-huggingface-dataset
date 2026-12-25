# mradermacher/Mawnia-12B-GGUF

## Resumen

Mawnia-12B-GGUF es la version cuantizada en formato GGUF del modelo Mawdistical/Mawnia-12B, publicada por mradermacher el 8 de octubre de 2025. Se trata de un modelo de lenguaje conversacional orientado a roleplay con tematica explicita y NSFW, con etiquetas declaradas de furry, anthro, dark y mixed-AI. El modelo base cuenta con 11.766.034.176 parametros (aproximadamente 11,8 mil millones) segun los metadatos del Hub.

Esta publicacion resuelve el problema de ejecutar el modelo en hardware de consumo: ofrece cuantizaciones estaticas desde Q2_K (4,9 GB) hasta Q8_0 (12,6 GB), ademas de ficheros mmproj para un componente multimodal. Es relevante ahora porque permite probar y desplegar localmente un modelo de 12B sin GPU de datacenter, usando llama.cpp u otros motores compatibles con GGUF.

La ficha se centra en los datos disponibles en el Hub y en la model card; no se han publicado especificaciones detalladas de arquitectura, contexto ni benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer segun metadatos de transformers) |
| Parametros totales | 11.766.034.176 (~11,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, ademas de mmproj Q8_0 y mmproj f16 |
| Idiomas soportados | en (ingles) |
| Licencia | other (licencia personalizada; sin detalle de terminos en la informacion disponible) |
| Formato de pesos | GGUF (y modelo base en formato transformers) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Mawdistical/Mawnia-12B en los datos proporcionados. Los metadatos de la libreria indican compatibilidad con transformers y un total de 11.766.034.176 parametros. El pipeline declarado en el Hub es "no disponible", aunque las etiquetas del modelo lo describen como conversacional (chat) y orientado a roleplay.

Tampoco se documentan datos de entrenamiento (numero de tokens, composicion del dataset, procesos de RLHF o DPO) ni innovaciones tecnicas especificas. La model card de esta publicacion se limita a describir las cuantizaciones GGUF generadas por mradermacher a partir del modelo base, incluyendo cuantizaciones estaticas y remitiendo a una variante con imatrix (Mawnia-12B-i1-GGUF) para cuantizaciones ponderadas. Existe ademas un fichero mmproj, lo que sugiere soporte multimodal en el modelo base, pero no se detalla que modalidades cubre.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a chat y roleplay.
- Contenido explicito y NSFW por diseno, segun las etiquetas declaradas (nsfw, explicit, dark).
- Roleplay con personajes con tematica furry/anthro, segun las etiquetas del modelo.
- "Mixed-AI" segun la etiqueta del autor (sin mas explicacion en la informacion disponible).
- Posible soporte multimodal: el repositorio incluye ficheros mmproj-Q8_0 y mmproj-f16, lo que indica la presencia de un componente multimodal en el modelo base, aunque no se especifican las modalidades concretas.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; solo se declara ingles.

## Casos de uso

- Prototipado local de chatbots de roleplay: las cuantizaciones Q4_K_S (7,0 GB) y Q4_K_M (7,4 GB) permiten ejecutar el modelo en GPUs de consumo de 8-12 GB con llama.cpp, adecuadas para pruebas de personajes y dialogos en ingles.
- Creacion de contenido narrativo interactivo: el modelo esta etiquetado como roleplay y dark, por lo que puede usarse para escribir ficcion interactiva o dialogos de personajes con un tono especifico definido por prompt.
- Experimentacion con personajes furry/anthro: las etiquetas del modelo indican especializacion en este tipo de personajes, util en proyectos creativos o comunidades de roleplay que necesiten generar dialogos consistentes.
- Investigacion sobre alineacion y filtrado: al tratarse de un modelo explicitamente NSFW, resulta util como caso de estudio para evaluar el comportamiento de modelos sin filtrado de contenido en entornos controlados.
- Evaluacion de cuantizaciones: el repositorio ofrece once niveles de cuantizacion y ficheros mmproj, lo que permite comparar perdida de calidad frente a tamano en un mismo modelo, por ejemplo midiendo perplejidad entre Q4_K_M, Q6_K y Q8_0.
- Despliegue en entornos sin GPU de datacenter: las variantes Q2_K (4,9 GB) y Q3_K_S (5,6 GB) pueden ejecutarse en CPU o en GPUs con poca VRAM para pruebas de bajo coste.
- Base para fine-tuning o merge con otros modelos: al estar disponible el modelo base en formato transformers, puede servir como punto de partida para adaptaciones con LoRA o fusiones, siempre respetando la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para Q2_K (4,9 GB de fichero), 6-7 GB para Q3_K_S/M/L, 7-8 GB para IQ4_XS y Q4_K_S, 8-9 GB para Q4_K_M, 9-10 GB para Q5_K_S/M, 10-11 GB para Q6_K y 13-14 GB para Q8_0 (12,6 GB de fichero), anadiendo margen para el contexto KV cache.
- Si se usa el componente multimodal, sumar entre 0,7 GB (mmproj-Q8_0) y 1,0 GB (mmproj-f16) de VRAM adicional.
- GPU recomendadas: para Q8_0 y Q6_K, GPUs con 16 GB o mas (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090, A100, H100). Para Q4_K_M y Q5_K_M, GPUs de 12 GB (RTX 3060 12 GB, RTX 4070) son suficientes.
- Cabe en GPU de consumo: si, en Q4_K_S/Q4_K_M con GPUs de 8 GB (con contexto moderado) y con mas holgura en GPUs de 12-16 GB; las variantes Q2_K y Q3 tambien pueden ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, kobold.cpp y otros motores compatibles con GGUF; los endpoints del Hub estan marcados como "endpoints_compatible".
- Latencia y throughput estimados: no disponible (no se publican mediciones en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mawnia-12B-GGUF (este) | ~11,8B | no disponible | other | GGUF + transformers (base) | Roleplay NSFW, ingles, cuantizaciones multiples |
| Mawdistical/Mawnia-12B (modelo base) | ~11,8B | no disponible | other | safetensors (transformers) | Version sin cuantizar del mismo modelo |
| Mawnia-12B-i1-GGUF | ~11,8B | no disponible | other | GGUF | Variante con cuantizaciones imatrix del mismo modelo base |
| Otros modelos de roleplay de ~12B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Contenido explicito y NSFW: el modelo esta etiquetado como nsfw, explicit y not-for-all-audiences; no es apto para entornos de produccion de uso general ni para publico no adulto.
- Riesgo de alucinacion: como todo modelo de lenguaje de 12B, puede generar contenido factualmente incorrecto; no hay datos de evaluacion disponibles para cuantificarlo.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto desconocida: no se publica la ventana de contexto, lo que dificulta dimensionar la memoria KV cache y planificar conversaciones largas.
- Licencia "other": no se detallan los terminos; es imprescindible revisar la licencia del modelo base (Mawdistical/Mawnia-12B) antes de cualquier uso comercial o redistribucion.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_S comprometen la calidad de generacion; la model card recomienda Q4_K_S/Q4_K_M para uso general y Q8_0 para maxima calidad.
- Etiqueta "mixed-AI": su significado no esta documentado en la informacion disponible; conviene verificar la procedencia de los datos de entrenamiento en el modelo base.
- Sin benchmarks: no hay datos de rendimiento publicados que permitan comparar objetivamente con alternativas.
- Contenido "dark": puede generar narrativas con tematicas oscuras; se recomienda filtrado o moderacion en cualquier despliegue con usuarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Mawnia-12B-GGUF
- Modelo base: https://huggingface.co/Mawdistical/Mawnia-12B
- Variante con cuantizaciones imatrix: https://huggingface.co/mradermacher/Mawnia-12B-i1-GGUF
- Pagina de descarga de cuantizaciones: https://hf.tst.eu/model#Mawnia-12B-GGUF
- Guia de uso de GGUF (ejemplo de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion (FAQ): https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/
