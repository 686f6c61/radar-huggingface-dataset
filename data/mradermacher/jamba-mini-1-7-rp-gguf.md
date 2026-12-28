# mradermacher/jamba-mini-1.7-rp-GGUF

## Resumen
`mradermacher/jamba-mini-1.7-rp-GGUF` es una coleccion de cuantizaciones GGUF estaticas del modelo `taozi555/jamba-mini-1.7-rp`, un ajuste fino completo (full fine-tuning) del modelo Jamba Mini 1.7 de AI21 Labs, generado con llama-factory. El paquete lo publica mradermacher, autor habitual de cuantizaciones GGUF para modelos open source, y esta orientado a inferencia local y despliegue con llama.cpp u Ollama sin necesidad de GPU de datacenter.

El modelo base emplea una arquitectura hibrida Mamba-Transformer (Jamba) con mezcla de expertos (MoE), lo que le permite mantener un estado recurrente para contexto largo con un coste de atencion reducido. El prefijo "rp" del modelo base sugiere un ajuste orientado a roleplay o conversacion, aunque la model card proporcionada no lo detalla. Los pesos completos declarados en los metadatos del Hub ascienden a 51.570.323.328 parametros, lo que situa el repo en 349,5 GB por incluir hasta doce variantes de cuantizacion.

Su relevancia practica radica en que ofrece versiones desde 18,8 GB (Q2_K) hasta 54,9 GB (Q8_0), permitiendo ejecutar un modelo de este tamano en estaciones de trabajo con VRAM moderada o en configuraciones multi-GPU, algo inviable con otros modelos MoE de escala similar si no se dispone de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-Transformer con MoE (Jamba, modelo base de AI21 Labs) |
| Parametros totales | 51.570.323.328 (metadatos del Hub); cifra oficial de Jamba Mini 1.7 no confirmada en la informacion disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha; el modelo Jamba Mini 1.7 base suele declarar contexto largo, pero no se confirma aqui |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | other (hereda la del modelo base; condiciones no especificadas) |
| Formato de pesos | GGUF (safetensors en el modelo base `taozi555/jamba-mini-1.7-rp`) |

## Arquitectura y entrenamiento
El modelo subyacente pertenece a la familia Jamba, una arquitectura hibrida que combina bloques de Mamba (state space model) con bloques de atencion Transformer y capas de mezcla de expertos. Esta combinacion permite un estado recurrente compacto para secuencias largas y reduce el coste cuadratico de la atencion, manteniendo capacidad de recuperacion de informacion mediante los bloques de atencion intercalados. Segun los tags, el ajuste se realizo con llama-factory en modalidad `full` (todos los pesos), partiendo de `taozi555/jamba-mini-1.7-rp`.

La model card no proporciona detalles sobre datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones tecnicas especificas del ajuste. Tampoco se documenta el proceso de cuantizacion mas alla de las notas del autor: cuantizaciones estaticas generadas con `convert_type: hf` y `output_tensor_quantised: 1`, con advertencia de que Q3_K_M es de "lower quality" y que las cuantizaciones IQ son habitualmente preferibles frente a cuantizaciones no-IQ de tamano similar. Existe asimismo una familia de cuantizaciones ponderadas/imatrix en `mradermacher/jamba-mini-1.7-rp-i1-GGUF`.

## Capacidades
- Generacion de texto conversacional en ingles, con el ajuste orientado a rol y dialogo que sugiere el sufijo "rp".
- Razonamiento multi-turno dentro de la ventana de contexto efectiva del modelo, aunque la longitud exacta no esta documentada.
- Soporte de etiquetas de chat conversacionales (pipeline `conversational` declarado en los tags del Hub).
- Ejecucion en entornos `endpoints_compatible`, es decir, utilizable a traves de endpoints compatibles con APIs de inferencia.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni agentes en la informacion disponible.
- Capacidad multilingue limitada al ingles segun el campo `language: en`.
- No se documenta modo de razonamiento explicito (thinking mode) ni etiquetas think.

## Casos de uso
- Chat conversacional local en ingles: el modelo puede desplegarse con llama.cpp u Ollama usando cuantizaciones Q4_K_M (31,3 GB) para mantener una calidad cercana a la de 16 bits en una estacion de trabajo con 32-48 GB de VRAM o memoria unificada.
- Roleplay y generacion creativa en ingles: el nombre `jamba-mini-1.7-rp` y el ajuste `full` sugieren afinado para personajes y narrativa; puede integrarse en frontends de chat que consuman GGUF via servidor compatible con OpenAI.
- Prototipado de asistentes en entornos sin GPU de datacenter: la disponibilidad de Q2_K (18,8 GB) permite ejecutar el modelo en GPUs consumer de gama alta o en configuraciones multi-GPU modestas, reduciendo costes frente a instancias H100.
- Evaluacion comparativa de cuantizaciones: al ofrecer doce variantes, el repo sirve para medir la degradacion de perplejidad y calidad conversacional entre Q2_K y Q8_0, util para calibrar despliegues propios.
- Investigacion sobre arquitecturas hibridas Mamba-Transformer: permite estudiar el comportamiento de un MoE hibrido cuantizado frente a transformers densos de tamano comparable en tareas de generacion larga.
- Despliegue en edge o servidores locales con `endpoints_compatible`: el tag sugiere compatibilidad con runtimes de inferencia que exponen APIs; util para entornos privados con requisitos de confidencialidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (Q4_K_M, ~31,3 GB): aproximadamente 32-36 GB incluyendo overhead de contexto y KV cache; en Q2_K (~18,8 GB) alrededor de 20-24 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o A6000/L40S 48 GB para cuantizaciones Q4-Q6 con contexto amplio; Q2_K puede ejecutarse en RTX 4090 (24 GB) o configuraciones multi-GPU como 2x RTX 3090.
- Cabe en consumer GPU: Q2_K (18,8 GB) y Q3_K_S (22,4 GB) son las unicas opciones realistas para una RTX 4090 o similar de 24 GB; Q4_K_S (29,5 GB) requeria 2x RTX 3090 o memoria unificada tipo Apple Silicon con 64 GB o superior.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF y endpoints compatibles con APIs de inferencia (tag `endpoints_compatible`); la model card remite a los README de TheBloke para uso de GGUF y concatenacion de ficheros multiparte (Q8_0 viene en dos partes).
- Latencia y throughput estimados: no disponibles. Como referencia general, el estado recurrente de Mamba suele reducir coste de decodificacion a contextos largos, pero no hay datos medidos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| mradermacher/jamba-mini-1.7-rp-GGUF (este) | ~51,6 B (metadatos Hub) | no disponible | GGUF | other | Hugging Face, 206 descargas | Cuantizado por mradermacher del ajuste `taozi555/jamba-mini-1.7-rp` |
| mradermacher/jamba-mini-1.7-rp-i1-GGUF | mismo base | no disponible | GGUF imatrix | other | Hugging Face | Variante ponderada/imatrix del mismo modelo |
| taozi555/jamba-mini-1.7-rp | ~51,6 B | no disponible | safetensors | other | Hugging Face | Modelo original ajustado con llama-factory |
| Jamba Mini 1.7 (AI21 Labs) | ~52 B | no disponible aqui | safetensors | Jamba Open Model License | Hugging Face | Modelo base original, precision completa |

No se dispone de modelos comparables con datos verificados en la informacion proporcionada (benchmarks, contexto o parametros confirmados) para establecer una comparativa numerica fiable.

## Limitaciones y advertencias
- Solo soporta ingles (`language: en`); no es adecuado para tareas en castellano ni multilingues sin validacion previa.
- No hay evaluacion publicada de sesgos ni de tasas de alucinacion; un ajuste orientado a roleplay tiende a priorizar estilo sobre factualidad, por lo que debe evitarse su uso en tareas de recuperacion factual sin verificacion.
- La licencia es `other` y hereda las condiciones del modelo base; no se especifica si el uso comercial esta permitido. Es imprescindible revisar la licencia original del modelo base (Jamba Open Model License o la indicada en `taozi555/jamba-mini-1.7-rp`) antes de cualquier despliegue productivo.
- El tamano de 51,6 B parametros totales implica requisitos de memoria elevados; las cuantizaciones Q2_K y Q3_K_S introducen perdida de calidad apreciable y Q3_K_M viene marcada por el autor como "lower quality".
- El repo acumula 349,5 GB por contener todos los cuants; descargar solo la variante elegida.
- Q8_0 se distribuye en dos partes que deben concatenarse antes de su uso.
- No hay garantias documentadas sobre la longitud de contexto efectiva tras el ajuste ni sobre el manejo de secuencias largas en la cuantizacion; validar en el caso de uso concreto.
- La ausencia de tool calling, vision o capacidades de agente documentadas limita su uso en pipelines automatizados (RAG, agentes, extraccion estructurada) sin adaptaciones adicionales.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/jamba-mini-1.7-rp-GGUF
- Variante imatrix: https://huggingface.co/mradermacher/jamba-mini-1.7-rp-i1-GGUF
- Modelo base ajustado: https://huggingface.co/taozi555/jamba-mini-1.7-rp
- Pagina de descargas del autor: https://hf.tst.eu/model#jamba-mini-1.7-rp-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ de cuantizaciones de mradermacher: https://huggingface.co/mradermacher/model_requests
- GitHub de llama.cpp (referencia general para uso de GGUF): https://github.com/ggml-org/llama.cpp
