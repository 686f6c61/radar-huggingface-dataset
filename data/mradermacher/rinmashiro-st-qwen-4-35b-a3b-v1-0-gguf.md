# mradermacher/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-GGUF

## Resumen

RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-GGUF es la version cuantizada en formato GGUF del modelo RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) de la familia Qwen4 con 56.376.690.560 parametros totales en pesos y 35B-A3B en la nomenclatura del autor (35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la convencion de nombres). La cuantizacion ha sido realizada por mradermacher, un autor conocido en el ecosistema de cuantizacion GGUF para llama.cpp.

El modelo esta orientado a generacion creativa, roleplay, conversacion multi-turno y uso en frontends tipo SillyTavern, con capacidades multimodales (se incluyen ficheros mmproj para el proyector de vision). Soporta los idiomas chino, ingles y japones, y se distribuye bajo licencia Apache 2.0. Su relevancia actual radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo mediante cuantizaciones que van desde 25,7 GB (Q2_K) hasta 60,4 GB (Q8_0), manteniendo un coste de computo por token reducido gracias a la activacion dispersa de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Qwen4 (tags: qwen4, qwen4_moe, moe) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nomenclatura del autor: 35B-A3B |
| Parametros activos | Aproximadamente 3B (segun la nomenclatura "A3B"); cifra exacta no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes i1 (imatrix) en repo separado |
| Idiomas soportados | zh (chino), en (ingles), ja (japones) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con ficheros mmproj-Q8_0 y mmproj-f16 para el componente multimodal) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts de la familia Qwen4, con atencion de tipo transformer y un mecanismo de enrutamiento que activa solo una fraccion de los parametros por token. Los tags de la model card indican que el modelo ha pasado por una fase de DPO (Direct Preference Optimization) tras el entrenamiento supervisado, orientada a mejorar la calidad de las respuestas conversacionales y creativas. El modelo base es RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0, y esta ficha corresponde exclusivamente a la conversion a GGUF realizada por mradermacher con `quantize_version: 2` y `output_tensor_quantised: 1`.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni la metodologia exacta de RLHF/DPO en la informacion proporcionada. La presencia de ficheros mmproj confirma que el modelo incorpora un proyector multimodal (vision) que debe cargarse junto con el modelo principal para habilitar el procesamiento de imagenes. La cuantizacion se ha realizado en modo estatico (quants estaticos), y el autor ofrece adicionalmente cuantizaciones con imatrix en un repositorio independiente.

## Capacidades

- Generacion de texto y conversacion multi-turno en chino, ingles y japones.
- Escritura creativa y roleplay, con ajuste especifico para frontends como SillyTavern.
- Capacidades multimodales (procesamiento de imagenes) mediante los ficheros mmproj incluidos.
- Razonamiento conversacional y mantenimiento de personajes o contextos de rol.
- Soporte de function calling y tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay y narrativa interactiva en SillyTavern: el modelo esta explicitamente ajustado para este escenario (tags roleplay, sillytavern, creative-writing), por lo que puede mantener personajes consistentes en conversaciones largas con un coste de inferencia bajo gracias a la activacion dispersa de expertos.
- Escritura creativa asistida en chino, ingles y japones: adecuado para generar relatos, dialogos y ficcion multilingue, aprovechando el ajuste DPO para respuestas mas naturales.
- Chat conversacional de proposito general en produccion: la ventana de contexto no esta documentada, por lo que se recomienda validar el comportamiento en conversaciones largas antes de desplegar.
- Aplicaciones multimodales ligeras: la inclusion de mmproj permite describir imagenes o responder preguntas sobre ellas en local, cargando el proyector junto al modelo en llama.cpp.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_S (35,3 GB) y Q4_K_M (36,7 GB) permiten ejecutar el modelo en equipos con 48 GB de VRAM o con descarga parcial a RAM, algo inviable con el modelo en precision completa.
- Prototipado e investigacion de arquitecturas MoE: util para estudiar el comportamiento de modelos MoE cuantizados en tareas de generacion creativa y evaluar el impacto de la cuantizacion en la calidad.
- Generacion de contenido para audiencias adultas: el modelo incluye el tag nsfw y not-for-all-audiences, por lo que puede usarse en plataformas de ficcion para adultos con las advertencias legales y eticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (tamano del fichero GGUF mas overhead de contexto): Q2_K ~26 GB, Q3_K_M ~30 GB, IQ4_XS ~32 GB, Q4_K_S ~35 GB, Q4_K_M ~37 GB, Q5_K_M ~42 GB, Q6_K ~52 GB, Q8_0 ~60 GB. A estos valores hay que sumar el proyector multimodal (0,7-1,0 GB) si se usa vision.
- GPU recomendadas: A100 80 GB o H100 para Q6_K y Q8_0 con contexto amplio; A100 40 GB o RTX 6000 Ada (48 GB) para Q4_K_M y Q5_K_M; RTX 4090 (24 GB) no permite cargar el modelo completo en ninguna cuantizacion, aunque puede ejecutarse con descarga parcial a RAM (offloading) en llama.cpp.
- Cabe en GPU de consumo: solo parcialmente. Con 24 GB de VRAM (RTX 4090, RTX 3090) es necesario offloading a RAM del sistema, lo que reduce el throughput. Con 48 GB (RTX 6000 Ada, A6000) caben Q4_K_S y Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los ficheros mmproj se cargan con el soporte multimodal de llama.cpp. vLLM y TGI no consumen GGUF de forma nativa, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser un MoE con aproximadamente 3B de parametros activos, el coste por token es inferior al de un modelo denso de 35B, pero la memoria necesaria para los pesos sigue siendo la del total de parametros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-GGUF | 56,4B totales (35B-A3B) | No disponible | Apache 2.0 | GGUF | Cuantizacion de mradermacher, orientado a roleplay y multimodal |
| RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0 (base) | 56,4B totales | No disponible | Apache 2.0 | Safetensors (transformers) | Modelo original sin cuantizar |
| RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-i1-GGUF | 56,4B totales | No disponible | Apache 2.0 | GGUF (imatrix) | Cuantizaciones ponderadas/imatrix del mismo autor |
| Otros modelos MoE de la familia Qwen | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo incluye contenido para adultos (tags nsfw y not-for-all-audiences); no es adecuado para despliegues sin filtrado ni para audiencias generales sin las salvaguardas correspondientes.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo generativo, puede producir afirmaciones incorrectas con apariencia de certeza.
- Cobertura idiomatica limitada a chino, ingles y japones; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- La longitud de contexto no esta especificada, lo que dificulta planificar despliegues con conversaciones largas o documentos extensos.
- La cuantizacion introduce perdida de calidad, especialmente en Q2_K y Q3_K_S; el propio autor marca Q3_K_M como "lower quality" y recomienda Q4_K_S y Q4_K_M para un equilibrio rapido/calidad.
- El modelo es una cuantizacion de terceros (mradermacher) del modelo base de RINMASHIRO; los resultados pueden diferir de los del modelo original en precision completa.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las obligaciones de atribucion y las condiciones de la licencia del modelo base.
- El repo ocupa 413 GB en total por incluir todas las cuantizaciones; es necesario descargar unicamente el fichero GGUF deseado.
- No hay informacion sobre soporte de tool calling, agentes o modo de razonamiento extendido, por lo que no debe asumirse su disponibilidad en produccion sin validacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-GGUF
- Modelo base: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
