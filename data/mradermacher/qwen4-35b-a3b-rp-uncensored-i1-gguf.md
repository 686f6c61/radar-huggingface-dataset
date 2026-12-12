# mradermacher/Qwen4-35B-A3B-RP-Uncensored-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-RP-Uncensored-i1-GGUF` es una coleccion de cuantizaciones GGUF del modelo `master-is-six/Qwen4-35B-A3B-RP-Uncensored`, un modelo derivado de la familia Qwen4 con arquitectura Mixture of Experts (MoE) y orientado a roleplay y escritura creativa. El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de versiones GGUF de modelos abiertos, que en este caso genera variantes con imatrix ponderada para reducir el impacto de la compresion en la calidad.

El modelo base parte de una arquitectura Qwen4-35B-A3B (35B de parametros nominales, 3B activos por token), con contexto declarado de 1M tokens y capacidades multimodales (VLM) segun las etiquetas de la model card. Sobre esa base se ha aplicado un proceso de abliteration y post-entrenamiento orientado a eliminar rechazos (zero-refusal), lo que lo hace adecuado para conversacion sin filtros en entornos controlados.

La relevancia practica de este repositorio es que permite ejecutar un modelo MoE de gran tamano en hardware de consumo mediante cuantizaciones que van desde ~20 GB (IQ1) hasta ~51 GB (Q6_K), con un punto dulce recomendado en Q4_K_M (~36 GB). El numero de descargas (mas de 56.000) sugiere un interes notable en la comunidad de roleplay local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), derivada de Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (~55,5B segun safetensors del repo base) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | 1M tokens (segun etiqueta de la model card) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (todas i1/imatrix) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer con capa MoE de la familia Qwen4, con 55,5B parametros totales y aproximadamente 3B activos por token (de ahi la denominacion A3B). Esta configuracion reduce el coste computacional por token frente a un modelo denso de tamano equivalente, manteniendo una capacidad total alta. La model card etiqueta el modelo como multimodal (VLM), con soporte de vision a traves de ficheros mmproj en el repositorio estatico, y declara una ventana de contexto de 1M tokens.

El proceso de entrenamiento del modelo base incluye post-entrenamiento orientado a roleplay y escritura creativa, con un paso de abliteration que elimina la direccion de rechazo en el espacio de activaciones y da lugar a un comportamiento zero-refusal ("dual-mode-uncensored" segun las etiquetas). No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Las cuantizaciones de mradermacher son de tipo i1 (imatrix ponderada), generadas con un fichero `.imatrix.gguf` que se incluye en el repositorio para quien quiera crear sus propias variantes.

## Capacidades

- Generacion de texto conversacional y narrativo, con enfasis en roleplay multi-turno (etiquetas `roleplay`, `creative-writing`, `sillytavern`).
- Escritura creativa: ficcion, dialogos y continuaciones largas de narrativa.
- Modo sin rechazos (zero-refusal) segun la model card, con comportamiento "dual-mode-uncensored".
- Capacidades multimodales (VLM) declaradas en las etiquetas; los ficheros mmproj se distribuyen en el repositorio estatico.
- Contexto largo de hasta 1M tokens, util para mantener personajes y tramas extensas.
- Soporte bilingue ingles y chino (en, zh).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que permite desplegarlo en infraestructura compatible con la API de Hugging Face.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Roleplay y personajes en local: el modelo esta afinado especificamente para conversacion de personaje con contexto largo; con 1M tokens de ventana puede mantener el estado de una partida de rol durante sesiones extensas sin perder coherencia.
- Escritura creativa asistida: generacion de borradores de ficcion, dialogos y continuaciones narrativas, aprovechando el ajuste fino sobre datos de creative-writing.
- Frontend de SillyTavern: la etiqueta `sillytavern` indica compatibilidad directa con este frontend de roleplay, que consume GGUF a traves de llama.cpp o KoboldCpp.
- Experimentacion con modelos abliterated: investigadores que estudian el efecto de la abliteration sobre la calidad y la seguridad pueden comparar este modelo con su version no abliterated.
- Despliegue en estaciones de trabajo con GPU consumer: la variante Q4_K_M (~36 GB) permite ejecutar un MoE de 55B en una RTX 4090 de 24 GB solo parcialmente; en configuraciones con 48 GB (RTX 6000 Ada, A6000) o con offloading a RAM es viable.
- Generacion de contenido en ingles y chino: util para proyectos bilingues de narrativa o atencion conversacional en esos dos idiomas.
- Prototipado de asistentes conversacionales sin restricciones de contenido en entornos de investigacion controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio de cuantizacion no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones de calidad de roleplay. Tampoco se dispone de comparaciones cuantitativas con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (pesos): IQ1_S ~20 GB, IQ2_M ~24 GB, IQ3_M ~28 GB, IQ4_XS ~31 GB, Q4_K_M ~36 GB, Q5_K_M ~41 GB, Q6_K ~51 GB. A estos valores hay que sumar el espacio para KV cache y contexto, que crece con la longitud de la ventana.
- GPU recomendadas: para Q4_K_M, una RTX 6000 Ada (48 GB) o A6000 (48 GB) permite cargar el modelo completo; con 24 GB (RTX 4090, RTX 3090) es necesario offloading parcial a RAM del sistema, lo que reduce el throughput.
- Cabe en GPU consumer: si, en configuraciones con 24 GB para cuantizaciones IQ2/IQ3 con offloading, o en GPUs de 48 GB para Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, KoboldCpp, LM Studio y cualquier runtime compatible con GGUF. El repositorio tambien declara compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un MoE con 3B activos, el throughput por token deberia ser notablemente superior al de un denso de 55B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored (este, i1-GGUF) | ~55,5B | 3B | 1M | Apache 2.0 | GGUF |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30B (nominal) | 3B | no disponible | no disponible | GGUF |
| Modelo base master-is-six/Qwen4-35B-A3B-RP-Uncensored | ~55,5B | 3B | 1M | Apache 2.0 | safetensors |

La comparativa se limita a los modelos de la misma familia o del mismo publicador presentes en la informacion disponible. No se dispone de datos de rendimiento comparado entre ellos.

## Limitaciones y advertencias

- Modelo abliterated y zero-refusal: no aplica filtros de seguridad, por lo que puede generar contenido inapropiado, ofensivo o danino. No es apto para produccion orientada al publico general sin moderacion externa.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede inventar hechos, citas o referencias; el ajuste a roleplay no elimina este riesgo.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- La etiqueta de contexto de 1M tokens no implica que la calidad se mantenga en toda la ventana; no hay evaluaciones publicadas de degradacion por longitud.
- La licencia Apache 2.0 permite uso comercial, pero el caracter abliterated puede entrar en conflicto con politicas de plataformas y con normativa sobre contenido.
- El modelo base declara vision, pero los ficheros mmproj estan en el repositorio estatico, no en este; hay que descargarlos aparte para usar la modalidad multimodal.
- El repositorio ocupa 678 GB en total por incluir todas las cuantizaciones; conviene descargar solo la variante necesaria.
- No hay informacion sobre sesgos especificos ni sobre la composicion del dataset de entrenamiento.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Qwen4-35B-A3B-RP-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Pagina de descargas del publicador: https://hf.tst.eu/model#Qwen4-35B-A3B-RP-Uncensored-i1-GGUF
- Perfil de mradermacher en GitHub: https://github.com/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Ejemplo de README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
