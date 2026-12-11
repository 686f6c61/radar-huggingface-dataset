# mradermacher/Swallow-MS-7b-v0.1-ChatSkill-LAB-Evo-v0.8-GGUF

## Resumen

Swallow-MS-7b-v0.1-ChatSkill-LAB-Evo-v0.8-GGUF es la version cuantizada en formato GGUF del modelo HachiML/Swallow-MS-7b-v0.1-ChatSkill-LAB-Evo-v0.8, un modelo de lenguaje de aproximadamente 7.330 millones de parametros derivado de la familia Swallow de Tokyo Tech. Esta publicacion corre a cargo de mradermacher, un conocido creador de cuantizaciones GGUF para la comunidad, y su objetivo es facilitar la ejecucion del modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo base parte de Swallow-MS-7b-v0.1, un modelo bilingue ingles-japones construido sobre Mistral-7B y entrenado con datos adicionales en japones. Sobre esa base, el autor HachiML ha aplicado un proceso de ajuste fino orientado a habilidades conversacionales (ChatSkill) y una evolucion (LAB-Evo) que da lugar a la version v0.8. El resultado es un modelo orientado a dialogo, con un tamano manejable y una ventana de contexto heredada de la arquitectura Mistral.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar el modelo en entornos locales: las cuantizaciones GGUF cubren desde 2,9 GB en Q2_K hasta 14,8 GB en f16, lo que permite ejecutarlo en GPUs de consumo e incluso en CPU. No obstante, la informacion publicada por el autor de la cuantizacion es escasa en cuanto a benchmarks, licencia y detalles de entrenamiento, por lo que muchos campos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral-7B, no confirmado en la informacion disponible) |
| Parametros totales | 7.330.205.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (segun la model card); el modelo base Swallow es bilingue ingles-japones, pero no se confirma en esta publicacion |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su origen en la familia Swallow-MS-7b-v0.1, que a su vez deriva de Mistral-7B. Se trata por tanto de un transformer decoder-only de aproximadamente 7.300 millones de parametros, sin mezcla de expertos. El modelo base HachiML/Swallow-MS-7b-v0.1-ChatSkill-LAB-Evo-v0.8 incorpora un ajuste fino orientado a habilidades de chat y una iteracion evolutiva (v0.8), pero no se han publicado en esta ficha los detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La contribucion de esta publicacion concreta es la cuantizacion estatica en GGUF realizada por mradermacher, que segun la model card no incluye variantes con imatrix (weighted) en el momento de la publicacion. Se ofrecen doce niveles de cuantizacion, desde Q2_K hasta f16, lo que permite ajustar el equilibrio entre calidad y consumo de memoria. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y dialogo conversacional multi-turno, segun el enfoque ChatSkill del modelo base.
- Razonamiento y respuesta a instrucciones en ingles (idioma declarado en la model card).
- Ejecucion local mediante llama.cpp y herramientas compatibles con GGUF.
- Compatibilidad con endpoints (tag endpoints_compatible en Hugging Face).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Capacidad multilingue limitada segun la model card (solo en); el modelo base Swallow soporta japones, pero no se confirma en esta cuantizacion.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno en ingles ejecutandose en una GPU de consumo gracias a las cuantizaciones Q4_K_M (4,5 GB) o Q5_K_M (5,3 GB), lo que lo hace adecuado para prototipos de chatbot sin depender de la nube.
- Despliegue en entornos con recursos limitados: las variantes Q2_K (2,9 GB) y Q3_K_S (3,3 GB) permiten ejecutar el modelo en equipos con poca VRAM o incluso en CPU mediante llama.cpp, util para demos y pruebas de concepto.
- Generacion de texto en ingles para documentacion tecnica: el modelo puede redactar borradores y resumenes en ingles, su idioma declarado, integrándose en pipelines de procesamiento por lotes.
- Experimentacion academica con modelos derivados de Swallow: investigadores que estudien la familia Swallow o el ajuste fino ChatSkill pueden usar esta cuantizacion para comparar comportamientos sin necesidad de descargar los pesos completos en safetensors.
- Evaluacion de calidad de cuantizaciones: al ofrecer doce niveles, permite medir el impacto de la cuantizacion en la calidad de las respuestas para un caso de uso concreto antes de comprometerse con un despliegue.
- Prototipado de aplicaciones de chat offline: gracias al formato GGUF y a la compatibilidad con endpoints, se puede integrar en aplicaciones de escritorio o moviles que requieran inferencia local sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~2,9 GB; Q3_K_S ~3,3 GB; Q4_K_M ~4,5 GB; Q5_K_M ~5,3 GB; Q6_K ~6,1 GB; Q8_0 ~7,9 GB; f16 ~14,8 GB (tamanos de archivo, la VRAM necesaria es algo superior por el contexto y los buffers).
- GPU recomendadas: RTX 3060 12 GB o superior para cuantizaciones Q4-Q8; RTX 4090 para f16; A100/H100 solo si se requiere alto throughput o contexto muy largo.
- Cabe en GPU de consumo: si, desde GTX 1660 6 GB para Q4_K_S hasta RTX 3090/4090 para f16.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swallow-MS-7b-v0.1-ChatSkill-LAB-Evo-v0.8 (GGUF) | 7,33 B | no disponible | no disponible | GGUF | Modelo de esta ficha, orientado a chat en ingles |
| Mistral-7B-Instruct-v0.2 | 7,24 B | 32k | Apache 2.0 | safetensors, GGUF | Alternativa consolidada, licencia permisiva y contexto amplio |
| Swallow-7b-instruct | 7 B | 4k-8k (segun variante) | no disponible | safetensors | Modelo bilingue ingles-japones de Tokyo Tech, base de la familia |

La comparativa se basa en caracteristicas generales de los modelos citados; no se dispone de datos de rendimiento comparativo para el modelo de esta ficha.

## Limitaciones y advertencias

- La model card solo declara soporte de ingles, aunque el modelo base Swallow es bilingue ingles-japones; el rendimiento en japones de esta cuantizacion no esta verificado.
- No se especifica la licencia del modelo base ni de la cuantizacion, lo que impide confirmar si el uso comercial esta permitido. Es imprescindible consultar la licencia del modelo base HachiML antes de cualquier despliegue en produccion.
- Riesgo de alucinacion inherente a los modelos de 7B, especialmente en tareas de razonamiento complejo o conocimiento factual actualizado.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente la coherencia y la calidad de las respuestas; se recomienda Q4_K_M o superior para uso real.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de function calling.
- El modelo base tiene una version v0.8, lo que sugiere un proceso de desarrollo iterativo sin documentacion publica sobre los cambios entre versiones.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/mradermacher/Swallow-MS-7b-v0.1-ChatSkill-LAB-Evo-v0.8-GGUF
- Modelo base: https://huggingface.co/HachiML/Swallow-MS-7b-v0.1-ChatSkill-LAB-Evo-v0.8
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Swallow-MS-7b-v0.1-ChatSkill-LAB-Evo-v0.8-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos al cuantizador: https://huggingface.co/mradermacher/model_requests
