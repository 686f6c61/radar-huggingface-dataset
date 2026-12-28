# mememus/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic, un modelo de 4.326.350.848 parametros (~4,3B) de tipo transformer conversacional derivado de la familia Qwen3.5 y asociado por nomenclatura a DeepSeek-V4-Pro. El autor de esta repo es mememus, si bien la model card indica que las cuantizaciones estaticas proceden de mradermacher a partir del modelo base de xtools-at. El modelo base se presenta como una version "uncensored/heretic/abliterated", es decir, con las capas de rechazo parcialmente eliminadas mediante tecnicas de abliteration.

El modelo esta orientado a generacion de texto con razonamiento (thinking mode, con etiquetas think), matematicas y STEM, y se distribuye bajo licencia Apache 2.0 con soporte para seis idiomas (ingles, chino, coreano, japones, espanol y ruso). Su relevancia practica radica en que empaqueta pesos en GGUF desde Q2_K hasta f16, con variantes multimodales mmproj, lo que permite ejecutarlo en GPU de consumo y en entornos llama.cpp/Ollama.

Es importante senalar que esta ficha describe exclusivamente la informacion disponible en los metadatos y la model card: no hay datos publicados sobre arquitectura interna detallada, contexto, benchmarks ni proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (derivado de Qwen3.5, base DeepSeek-V4-Pro), no disponible detalle interno |
| Parametros totales | 4.326.350.848 (~4,3B) segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, mas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo pertenece a la familia Qwen3.5 con tags de "distillation", "deepseek", "sft", "mtp" y "reasoning", lo que sugiere un proceso de destilacion y ajuste supervisado con soporte de modo razonamiento (multi-token prediction). No se publican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO; tampoco se detalla el tipo de atencion (full, GQA o lineal).

La variante "UNCENSORED-heretic" es una modificacion del modelo base mediante tecnicas de abliteration/decensoring, que eliminan o reducen las direcciones de rechazo del modelo para disminuir la negativa ante solicitudes sensibles. Esta modificacion puede degradar ligeramente la calidad y la seguridad del modelo. El paquete GGUF anade ficheros mmproj (multi-modal supplement), lo que indica que el modelo base admite entrada multimodal, aunque no se especifica con detalle el tipo de modalidad.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline: no disponible, pero tag "conversational").
- Razonamiento con modo thinking (etiquetas think).
- Matematicas y STEM (tags "math", "stem").
- Multilinguismo: ingles, chino, coreano, japones, espanol y ruso.
- Capacidad multimodal segun los ficheros mmproj incluidos.
- Compatible con endpoints y text-generation-inference.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y multi-step reasoning: no disponible explicitamente.

## Casos de uso

- Asistente de razonamiento en local: el modelo puede ejecutarse en GPU de consumo con cuantizaciones Q4_K_M (~2,9 GB) para tareas de resolucion matematica y STEM sin conexion a la nube.
- Generacion de codigo y explicaciones tecnicas: util como copiloto local en entornos sin internet, aprovechando el modo de razonamiento.
- Chat multilingue en produccion: al soportar espanol, ingles, chino, japones, coreano y ruso, es adecuado para atencion al usuario en entornos multilingues con modelos ligeros.
- Analisis de documentos e imagenes: los ficheros mmproj permiten integración multimodal en pipelines llama.cpp para extraer informacion de imagenes o PDF escaneados.
- Prototipado de investigacion sobre abliteration y decensoring: interesante para estudiar el efecto de la eliminacion de rechazo sobre el rendimiento y los sesgos.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de Q2_K a f16 permite medir el trade-off precision/tamano en benchmarks propios.
- Aplicaciones de linea de comandos y asistentes personales con Ollama o llama-cli: el formato GGUF se integra directamente en estas herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde ~2,1 GB (Q2_K) hasta ~8,8 GB (f16); Q4_K_M ~2,9 GB, Q6_K ~3,7 GB, Q8_0 ~4,7 GB. Sumar ~0,5-0,8 GB si se usa el componente multimodal mmproj.
- Cabe en GPU de consumo: si, en RTX 3060 (12 GB), RTX 3070, RTX 4060 Ti (8-16 GB), RTX 4080/4090 (16-24 GB) y en GPUs con 4-6 GB con cuantizaciones bajas (Q3/Q4).
- GPU recomendadas: RTX 4090 o A10 para mejor calidad (Q8_0/f16); A100/H100 innecesarias para 4,3B.
- Despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y vLLM/TGI mediante conversion a safetensors (no disponible confirmado para GGUF en vLLM).
- Latencia y throughput: no disponibles; dependen de la GPU y la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic (GGUF) | ~4,3B | no disponible | Apache 2.0 | GGUF en Hub | Variante abliterated, 6 idiomas |
| Qwen3.5-4B (base) | ~4B | no disponible | Apache 2.0 | safetensors/GGUF | Sin decensoring, modelo de referencia |
| Modelos Qwen2.5 3B/7B | 3B/7B | 32K (segun version) | Apache 2.0 | amplia | Alternativas consolidadas en local |

No se dispone de datos comparativos de rendimiento publicados.

## Limitaciones y advertencias

- Al ser una version "uncensored/abliterated", el modelo puede generar contenido sensible o inapropiado sin filtros; no es recomendable en produccion de cara al publico sin capa de moderacion.
- La abliteration puede reducir coeficientes de calidad y aumentar la tasa de alucinacion.
- No hay benchmarks publicados, por lo que el rendimiento real frente al Qwen3.5-4B original no esta verificado.
- Contexto y guia de uso (chat template) no documentados en la model card.
- Repo con 0 descargas y 0 likes: sin validacion comunitaria ni soporte.
- Nomenclatura "DeepSeek-V4-Pro" en un modelo de 4,3B de familia Qwen3.5: probablemente comercial/branding, no un DeepSeek real; verificar antes de usar en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y su procedencia deben revisarse legalmente.

## Enlaces

- GGUF (esta repo): https://huggingface.co/mememus/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Pagina de cuantizaciones de mradermacher: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Guia de uso GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
