# mradermacher/Ornith-DeepThought-9B-GGUF

## Resumen

Ornith-DeepThought-9B-GGUF es la version cuantizada en formato GGUF del modelo Ornith-DeepThought-9B, un modelo de lenguaje de 9.197 millones de parametros (~9,2B) desarrollado originalmente por DanMurdoch y cuantizado por mradermacher. Se trata de un merge realizado con mergekit mediante el metodo SLERP, construido sobre una base de la familia Qwen 3.5, con tecnicas de abliteration y heretic que eliminan los mecanismos de rechazo del modelo original, dando lugar a una variante "uncensored".

El modelo esta orientado a tareas de codigo, STEM, vision multimodal y conversacion de contexto largo, e incluye soporte para MTP (multi-token prediction) y etiquetas think. Su relevancia practica radica en que ofrece un modelo de ~9B con licencia Apache 2.0, cuantizado en 12 variantes GGUF (desde Q2_K de 4,1 GB hasta F16 de 18,5 GB), lo que permite desplegarlo en GPUs de consumo y en entornos con llama.cpp, Ollama o similares.

El repositorio acumula 2.200 descargas y un tamano total de 84,1 GB, con todos los archivos de cuantizacion disponibles para descarga directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen 3.5 (merge SLERP via mergekit) |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (etiqueta long-context en metadatos) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, F16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un merge de tipo SLERP generado con mergekit a partir de componentes de la familia Qwen 3.5, segun los metadatos del repositorio. Incorpora tecnicas de abliteration y heretic, que eliminan direcciones de activacion asociadas al rechazo, produciendo una variante sin censura. Los tags indican soporte de vision multimodal, MTP (multi-token prediction) y etiquetas think para razonamiento explicito.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. El modelo base es DanMurdoch/Ornith-DeepThought-9B, y esta ficha corresponde a la cuantizacion estatica realizada por mradermacher (quantize_version 2, output_tensor_quantised 1, convert_type hf). Existe tambien una version con cuantizaciones ponderadas/imatrix en mradermacher/Ornith-DeepThought-9B-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con etiquetas think (modo de pensamiento explicito).
- Programacion y tareas de codigo (tag coding).
- Tareas STEM (tag stem).
- Capacidades multimodales de vision (tags multimodal y vision).
- Soporte de contexto largo (tag long-context).
- Multi-token prediction (MTP).
- Variante abliterated/uncensored: sin mecanismos de rechazo entrenados.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se confirma soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Generacion de codigo asistida en local: el modelo puede ejecutarse con llama.cpp u Ollama en una GPU de consumo usando Q4_K_M (5,9 GB), integrándose en editores o scripts de autocompletado sin depender de APIs externas.
- Razonamiento STEM con modo think: util para resolver problemas matematicos o de fisica paso a paso, aprovechando las etiquetas think para separar el razonamiento de la respuesta final.
- Analisis de imagenes en pipelines locales: gracias a las capacidades de vision, puede emplearse para describir o extraer informacion de imagenes en flujos de trabajo on-premise.
- Procesamiento de documentos largos: el tag long-context sugiere uso en resumen o extraccion sobre textos extensos, aunque la longitud exacta de contexto no esta publicada.
- Experimentacion en investigacion sobre modelos abliterated: permite estudiar el efecto de la eliminacion de direcciones de rechazo en el comportamiento del modelo.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q2_K (4,1 GB) y Q3_K_S (4,5 GB) permiten ejecucion en GPUs de 6-8 GB de VRAM o incluso en CPU.
- Prototipado conversacional sin censura: para casos donde se requiere un asistente que no aplique filtros de rechazo, con las advertencias legales y eticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~4,1 GB; Q3_K_S ~4,5 GB; Q4_K_S ~5,6 GB; Q4_K_M ~5,9 GB; Q5_K_M ~6,8 GB; Q6_K ~7,7 GB; Q8_0 ~9,9 GB; F16 ~18,5 GB (mas overhead de contexto KV).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070/4080, RTX 4090 para cuantizaciones Q4-Q8; A100/H100 solo si se necesita F16 o alto throughput.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizaciones Q4_K_M o inferiores; Q2_K/Q3_K_S pueden caber en 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (por ejemplo llama-cpp-python). No se confirma soporte de vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ornith-DeepThought-9B-GGUF | ~9,2B | no disponible | Apache 2.0 | GGUF | Merge Qwen 3.5, abliterated, vision, MTP |
| Qwen 2.5 7B Instruct | ~7,6B | 128K (segun version) | Apache 2.0 | safetensors/GGUF | Base similar, sin abliteration |
| Llama 3.1 8B Instruct | ~8B | 128K | Llama 3.1 Community | safetensors/GGUF | Alternativa popular, con filtros de seguridad |
| Mistral 7B Instruct | ~7,3B | 32K | Apache 2.0 | safetensors/GGUF | Mas pequeno, sin vision |

La comparativa se basa en caracteristicas publicas conocidas de esos modelos; no se dispone de datos de rendimiento comparativo para Ornith-DeepThought-9B.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: no aplica filtros de rechazo, por lo que puede generar contenido inapropiado; requiere supervision y politicas de uso claras en produccion.
- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion no cuantificado al no haber benchmarks publicados.
- Longitud de contexto no especificada: el tag long-context no concreta el numero de tokens.
- Es un merge experimental (SLERP) sin evaluacion publicada; la calidad puede variar respecto al modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el caracter uncensored puede implicar riesgos legales y reputacionales segun el caso de uso.
- No se confirma soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- El tamano del repo (84,1 GB) refleja todas las cuantizaciones; descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Ornith-DeepThought-9B-GGUF
- Modelo base: https://huggingface.co/DanMurdoch/Ornith-DeepThought-9B
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Ornith-DeepThought-9B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Ornith-DeepThought-9B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
