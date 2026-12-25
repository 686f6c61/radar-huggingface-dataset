# mradermacher/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 es un modelo multimodal de 0,8B parametros obtenido mediante la fusion de 16 modelos de dominio especializados sobre la base Qwen3.5-0.8B, desarrollado por inclusionAI. La motivacion del proyecto, asociado al paper arXiv:2612.38977, es combinar en un unico checkpoint capacidades dispersas en modelos especialistas: OCR, GUI, programacion, matematicas, razonamiento, medicina, comercio electronico y embodied AI, entre otros dominios.

Esta ficha cubre la version cuantizada en GGUF publicada por mradermacher, que ofrece los pesos estaticos en 12 formatos (desde Q2_K hasta f16) junto con los ficheros mmproj necesarios para las capacidades multimodales. Con 772.845.888 parametros en pesos completos y un tamano de repo de 8 GB, el modelo esta disenado para ejecutarse en hardware de consumo con llama.cpp u Ollama, lo que lo convierte en una opcion practica para prototipado local de pipelines multimodales de dominio especifico sin GPU de datacenter.

Su relevancia actual radica en dos factores: el metodo Uni-Merge/ModuleFit permite consolidar dominios sin reentrenar, y la cuantizacion GGUF en un checkpoint sub-1B facilita despliegues en equipos de desarrollo, edge y entornos con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5), fusion de 16 modelos de dominio mediante Uni-Merge/ModuleFit |
| Parametros totales | 772.845.888 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; ficheros mmproj en f16 y Q8_0 |
| Idiomas soportados | en, zh, fr, th, multilingual (segun etiquetas de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria transformers en metadatos; pesos originales disponibles en el repo base) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3.5 en su variante 0.8B, con soporte multimodal que en GGUF requiere los ficheros separados `mmproj` (proyector multimodal). Sobre esta base, inclusionAI aplica una fusion de modelos sobre un mix de 16 dominios denominado DomainMix-16in1, vinculado al paper arXiv:2612.38977 y a las tecnicas Uni-Merge y ModuleFit, orientadas a combinar modulos o parametros de modelos especialistas de forma consistente sin reentrenamiento a gran escala.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles. Si se documenta la cobertura de dominios via etiquetas: OCR, GUI, coding, math, reasoning, medical, ecommerce y embodied, ademas de capacidades multilingues en ingles, chino, frances y tailandes. El proceso de cuantizacion es estatico (`quantise_version: 2`, `output_tensor_quantised: 1`, conversion tipo HF), y no se ofrecen cuantizaciones ponderadas o por imatrix en el momento de la publicacion.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `conversational`, etiqueta `endpoints_compatible`).
- Razonamiento, matematicas y generacion de codigo, heredados del dominio `coding`, `math` y `reasoning` del mix de fusion.
- Capacidades multimodales de vision-lenguaje (mllm/vlm) y reconocimiento optico de caracteres (OCR) mediante el proyector mmproj.
- Comprension de interfaces graficas (GUI) y escenarios embodied.
- Dominios especializados de medicina y comercio electronico.
- Multilingue en ingles, chino, frances y tailandes; etiqueta `multilingual`.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Extraccion de texto en imagenes (OCR) en pipelines locales de digitalizacion: el modelo puede procesar capturas o escaneos en un equipo de desarrollo y devolver texto estructurado, aprovechando los ficheros mmproj y un consumo de VRAM inferior a 2 GB en Q4.
- Automatizacion de tareas sobre GUI: interpretar capturas de aplicaciones para generar instrucciones o comandos de interaccion en scripts de automatizacion, un caso propio del dominio GUI presente en la fusion.
- Asistente de codigo en entornos con recursos limitados: autocompletado y generacion de funciones en editors y pre-commit hooks, donde un modelo de 0,8B en Q4 consumiria pocos cientos de MB y permitiria inferencia en CPU.
- Triage de contenido medico y respuesta a preguntas frecuentes: el dominio `medical` del mix permite borradores de consulta para revision humana en sistemas internos de triage, siempre con supervision.
- Atencion al cliente en comercio electronico: generar respuestas sobre pedidos y catalogo en un servicio multi-idioma (ingles, chino, frances, tailandes) ejecutado con llama.cpp en servidores modestos.
- Explotacion de documentos multilingues en oficina: traduccion y resumen local de notas o formularios en frances, chino o tailandes, con proceso por lotes en CPU sin enviar datos a terceros.
- Prototipado de agentes embodied: simulaciones ligeras de razonamiento sobre observaciones visuales en investigacion de robotica, donde el bajo coste de inferencia permite iterar rapido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia (solo los pesos, sin KV cache): aproximadamente 0,5-0,6 GB en Q2_K, Q3 y Q4_K_S; 0,6-0,7 GB en Q4_K_M a Q5_K_M; 0,7 GB en Q6_K; 0,9 GB en Q8_0; 1,7 GB en f16. Anadir 0,2-0,3 GB si se carga el proyector multimodal mmproj.
- Cabe en cualquier GPU de consumo moderna (RTX 3060 12 GB en adelante, incluso GTX 1650 4 GB) y en CPU con llama.cpp u Ollama, dado que los pesos en Q4 rondan 0,6 GB.
- GPU de datacenter (A100, H100) innecesarias para este tamano; en tal caso el cuello de botella seria la latencia de red, no la memoria.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; los endpoints estan marcados como `endpoints_compatible`. TGI y vLLM son viables solo si se usan los pesos originales en transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 (este) | 772,8 M | No disponible | Apache-2.0 | GGUF en este repo; pesos originales en inclusionAI | Fusion multimodal de 16 dominios |
| Qwen3.5-0.8B base | ~0,8 B (seg. nombre) | No disponible | No disponible en la info | Repositorio Qwen3.5 | Base sobre la que se fusiona; sin los dominios especializados |
| inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 | 772,8 M | No disponible | Apache-2.0 | Hugging Face (repo base) | Version sin cuantizar del mismo modelo |

La informacion disponible no permite comparar con modelos de categoria equivalente con datos de contexto o rendimiento verificados; cualquier otra comparativa quedaria fuera de los datos proporcionados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al provenir de una fusion de modelos base preentrenados, los sesgos tipicos de Qwen3.5 y de los datasets de dominio subyacentes son esperables.
- Riesgo de alucinacion: un modelo de 0,8B tiene capacidad reducida de calibracion; en dominios sensibles (medico) los borradores deben revisarse siempre por profesionales.
- Contexto: la longitud de contexto no esta declarada, por lo que no debe asumirse ventana larga sin verificar los ficheros del repositorio base.
- Idiomas: solo se declaran en, zh, fr, th y multilingue; el espanol no esta listado y su calidad no esta garantizada.
- Licencia: Apache-2.0 permite uso comercial con atribucion y sin restricciones copyleft; conviene verificar igualmente las condiciones del modelo base Qwen3.5.
- Cuantizaciones: los ficheros Q2_K y Q3_K_S reducen notablemente la calidad; para produccion se recomienda Q4_K_M en adelante. No hay cuantizaciones ponderadas/imatrix en esta publicacion.
- Multimodalidad: necesita descargar el fichero mmproj correspondiente; sin el, las capacidades de vision y OCR no funcionan.
- Modelo recien publicado (0 descargas, 0 likes en el momento de redactar) con escasa validacion comunitaria; tratar como experimental en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF
- Modelo base (inclusionAI): https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Vista rapida y listado de descargas: https://hf.tst.eu/model#Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF
- Paper referenciado: https://arxiv.org/abs/2612.38977
- Guia de uso de ficheros GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
