# mradermacher/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por el usuario mradermacher. El modelo base, segun las etiquetas de la model card, deriva de la familia Muse-Glimmer 1.5 asociada a Meta y ha sido modificado mediante tecnicas de "abliteration" para retirar los mecanismos de rechazo del modelo original, dando lugar a una variante sin censura.

El repositorio incluye cuantizaciones estaticas en varios niveles de precision (Q2_K hasta Q8_0) y ficheros multimodales mmproj, lo que indica que el modelo base incorpora capacidad de vision. Con 27.854.794.240 parametros (aproximadamente 27,9 mil millones, comercializado como 30B), el modelo esta orientado a inferencia local y despliegue en entornos con recursos limitados mediante llama.cpp y motores compatibles con GGUF.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de ~28B con capacidades multimodales y sin filtros de contenido en hardware de consumo, algo que el modelo original en precision completa no permite. La licencia declarada es Apache 2.0, aunque conviene verificar las condiciones del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Muse-Glimmer 1.5, familia asociada a Meta) |
| Parametros totales | 27.854.794.240 (~27,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Las etiquetas indican que pertenece a la familia Muse-Glimmer 1.5, asociada a Meta, y que el modelo ha sido sometido a un proceso de "abliteration" (eliminacion de direcciones de activacion asociadas al rechazo) para producir la variante Uncensored. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La presencia de ficheros mmproj (multi-modal projection) en el repositorio confirma que el modelo base incorpora un componente de vision, probablemente un proyector que conecta un codificador visual con el modelo de lenguaje. Las cuantizaciones son estaticas, generadas con quantize_version 2 y output_tensor_quantised 1, y el autor indica que no hay cuantizaciones ponderadas/imatrix disponibles por el momento.

## Capacidades

- Generacion de texto conversacional en ingles (tag conversational).
- Capacidad multimodal: los ficheros mmproj indican soporte de entrada de imagenes junto con texto.
- Modo sin censura (uncensored/abliterated): el modelo ha sido modificado para reducir rechazos ante peticiones sensibles.
- Compatibilidad con vLLM y endpoints compatibles (segun tags).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de texto creativo sin restricciones tematicas: el modelo, al estar abliterated, permite explorar narrativa y ficcion con tematicas que los modelos alineados suelen rechazar, ejecutandose localmente en cuantizacion Q4_K_S (16,2 GB).
- Analisis de imagenes en local: gracias a los ficheros mmproj (2,2 GB en Q8_0), se puede desplegar un asistente visual que describa o razone sobre imagenes sin enviar datos a servicios en la nube.
- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio para medir el efecto de la abliteration sobre el rendimiento y la tasa de rechazo, comparandolo con el modelo base alineado.
- Prototipado de chatbots en ingles: con 27,9B parametros y cuantizacion Q5_K_M o Q6_K, se obtiene calidad cercana a f16 en una unica GPU de 24 GB, adecuado para demos conversacionales.
- Despliegue en servidores con vLLM: las etiquetas indican compatibilidad con vLLM y endpoints compatibles, lo que permite servir el modelo via API OpenAI-compatible en infraestructura propia.
- Evaluacion de cuantizaciones: el repositorio ofrece 11 variantes de cuantizacion, util para estudiar el compromiso entre tamano (10,8 GB en Q2_K a 29,7 GB en Q8_0) y calidad en tareas concretas.
- Generacion de datos sinteticos sin filtros: para pipelines de aumento de datos donde se necesita diversidad tematica, el modelo puede producir textos que modelos alineados rechazarian.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~10,8 GB; Q3_K_S ~12,6 GB; Q3_K_M ~13,8 GB; Q4_K_S ~16,2 GB; Q6_K ~23,0 GB; Q8_0 ~29,7 GB. A estos valores hay que sumar el mmproj (2,2 GB en Q8_0 o 3,9 GB en f16) si se usa la capacidad multimodal, mas el overhead de contexto KV.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_S/Q6_K en modo texto; A100 40/80 GB o H100 para Q8_0 y contexto largo; RTX 3090 (24 GB) equivalente a 4090 en VRAM.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones Q4_K_S o Q6_K; en GPUs de 16 GB solo con Q3_K_S o Q2_K y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; vLLM segun las etiquetas del modelo; transformers para el modelo base en safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (este) | ~27,9B | no disponible | apache-2.0 | GGUF | Multimodal, uncensored, cuantizaciones estaticas |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | ~27,9B | no disponible | no disponible | safetensors/transformers | Modelo base sin cuantizar |
| Muse-Glimmer 1.5 original (familia Meta) | no disponible | no disponible | no disponible | no disponible | Version alineada de referencia |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un modelo abliterated, se eliminan los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, ilegal o sesgado sin advertencia.
- Riesgo de alucinacion: no hay datos especificos; como todo modelo de lenguaje de ~28B, puede inventar hechos, especialmente en cuantizaciones bajas (Q2_K, Q3_K).
- Limitaciones de contexto o idioma: solo ingles segun los metadatos; la longitud de contexto no esta documentada.
- Restricciones de licencia: se declara apache-2.0, pero el modelo base es una modificacion de Muse-Glimmer 1.5 (Meta); conviene verificar que la licencia del modelo original permita redistribucion y uso comercial de derivados abliterated.
- Caveats para produccion: las cuantizaciones son estaticas y no ponderadas (imatrix), por lo que la calidad en niveles bajos puede ser inferior a cuantizaciones ponderadas equivalentes; el modelo no ha sido evaluado en benchmarks publicos en este repositorio.
- El modelo base no incluye informacion sobre datos de entrenamiento ni evaluaciones de seguridad, lo que dificulta su uso en entornos regulados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Pagina de descargas del autor: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
