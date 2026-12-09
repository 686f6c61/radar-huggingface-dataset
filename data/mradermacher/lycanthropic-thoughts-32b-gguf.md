# mradermacher/Lycanthropic-Thoughts-32B-GGUF

## Resumen

Lycanthropic-Thoughts-32B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo base Mawdistical/Lycanthropic-Thoughts-32B, publicada por el usuario mradermacher, especializado en la conversion y cuantizacion de modelos para su uso en entornos de inferencia local. El modelo original es un fine-tune de 32.763.876.352 parametros (aproximadamente 32,8 mil millones) orientado explicitamente a roleplay, contenido NSFW y conversacion sin alineamiento de seguridad, segun los propios tags de la model card.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de ~33B en hardware de consumo mediante cuantizaciones que van desde Q2_K (12,4 GB) hasta Q8_0 (34,9 GB), usando llama.cpp u otras herramientas compatibles con GGUF. El repositorio incluye tanto cuantizaciones estaticas como una variante separada con cuantizacion ponderada/imatrix (i1-GGUF) para mayor calidad por tamano.

No se dispone de informacion sobre la arquitectura interna del modelo base, el numero de tokens de entrenamiento, la composicion del dataset ni los procesos de alineamiento aplicados. La model card del cuantizador es puramente tecnica y se limita a listar los ficheros generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de ~32,8B; probablemente transformer decoder-only, sin confirmar) |
| Parametros totales | 32.763.876.352 (~32,8B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; ademas variantes i1 (imatrix) en repo aparte |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (con license_name "m" y enlace a la licencia de Qwen; ver limitaciones) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base Mawdistical/Lycanthropic-Thoughts-32B en la documentacion disponible. El tag `base_model` y el enlace de licencia a Qwen sugieren que podria derivar de un modelo de la familia Qwen (posiblemente Qwen2.5-32B), pero esto no esta confirmado. Tampoco se conocen el volumen de tokens de entrenamiento, la composicion del dataset de fine-tune ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento.

El trabajo de mradermacher consiste exclusivamente en la conversion a GGUF y la generacion de cuantizaciones (estaticas y ponderadas/imatrix). La model card indica `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que confirma una conversion desde pesos Hugging Face con cuantizacion de tensores de salida. Las cuantizaciones i1 (imatrix) se publican en un repositorio separado y suelen ofrecer mejor calidad que las estaticas de tamano equivalente.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en roleplay y narrativa interactiva.
- Contenido explicito y NSFW por diseno (tags `nsfw`, `explicit`).
- Comportamiento "unaligned": el modelo no incorpora los filtros de seguridad habituales de los modelos instruct alineados.
- Conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se ha documentado soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Roleplay y ficcion interactiva: el modelo esta afinado especificamente para mantener personajes y narrativa en conversaciones largas, lo que lo hace adecuado para motores de juegos de rol textuales o plataformas de ficcion colaborativa.
- Escritura creativa para adultos: generacion de narrativa explicita en ingles, un nicho donde los modelos alineados suelen rechazar peticiones.
- Prototipado de personajes conversacionales sin restricciones: util para investigacion sobre comportamiento de modelos sin alineamiento y para estudiar como responden ante prompts sensibles.
- Inferencia local en hardware de consumo: con Q4_K_M (20,0 GB) puede ejecutarse en GPUs de 24 GB (RTX 3090/4090) o en configuraciones CPU+GPU mediante llama.cpp, lo que permite experimentar sin depender de APIs.
- Generacion de dialogos para guiones o videojuegos indie: el modelo puede producir variantes de dialogo con tono consistente, siempre que el contenido explicito sea aceptable para el proyecto.
- Investigacion sobre sesgos y seguridad: al ser un modelo "dangerous/unaligned", sirve como caso de estudio para evaluar mecanismos de moderacion y tecnicas de red teaming en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~12,4 GB; Q3_K_M ~16,0 GB; IQ4_XS ~18,0 GB; Q4_K_M ~20,0 GB; Q5_K_M ~23,4 GB; Q6_K ~27,0 GB; Q8_0 ~34,9 GB (cifras de tamano de fichero; la VRAM real depende de la longitud de contexto y del offload de capas).
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para Q4_K_M con contexto moderado; A100 40/80 GB o H100 para Q6_K/Q8_0 con contexto largo; multiples GPUs o CPU+GPU para las variantes de mayor tamano.
- Cabe en GPU de consumo: si, en tarjetas de 16-24 GB con cuantizaciones Q3-Q4; en 12 GB solo con Q2_K y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para servidores, llama.cpp con servidor OpenAI-compatible o vLLM (si se convierte a otro formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni modelos comparables de la misma categoria (fine-tunes de roleplay sin alineamiento de ~32B).

## Limitaciones y advertencias

- Contenido explicito y NSFW por diseno: no apto para entornos profesionales, educativos ni productos dirigidos a menores.
- Modelo "unaligned" y etiquetado como "dangerous": no incorpora salvaguardas, por lo que puede generar contenido danino, ofensivo o ilegal si se le induce.
- Riesgo elevado de alucinacion: no hay datos de evaluacion que permitan cuantificarlo, pero los fine-tunes de roleplay suelen priorizar coherencia narrativa sobre veracidad factual.
- Solo ingles: no se ha documentado soporte de castellano ni de otros idiomas.
- Ambiguedad de licencia: la model card declara `apache-2.0` pero tambien `license_name: m` y enlaza a la licencia de Qwen; conviene verificar los terminos del modelo base antes de cualquier uso comercial.
- Contexto desconocido: no se ha publicado la longitud de ventana, lo que dificulta planificar despliegues con prompts largos.
- Repositorio de 224 GB: descargar el conjunto completo es costoso; conviene bajar solo la cuantizacion necesaria.
- Sin garantias de mantenimiento: es una cuantizacion de terceros; los fallos de calidad deben atribuirse al modelo base o al proceso de cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Lycanthropic-Thoughts-32B-GGUF
- Modelo base: https://huggingface.co/Mawdistical/Lycanthropic-Thoughts-32B
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/Lycanthropic-Thoughts-32B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Lycanthropic-Thoughts-32B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Licencia Qwen referenciada: https://github.com/QwenLM/Qwen/blob/main/LICENSE
