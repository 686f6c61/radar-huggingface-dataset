# mradermacher/Qwen4-35B-A3B-heretic-GGUF

## Resumen

Qwen4-35B-A3B-heretic-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo Qwen4-35B-A3B-heretic, publicado por el usuario mradermacher. El modelo base es una variante "heretic" (es decir, una version modificada para reducir los rechazos y el comportamiento de censura) del Qwen4-35B-A3B, un modelo de arquitectura MoE (Mixture of Experts) con 35 mil millones de parametros nominales y 3 mil millones de parametros activos por token. El repositorio contiene unicamente los pesos cuantizados, no el modelo original ni informacion sobre su entrenamiento.

El interes de esta ficha es practico: permite ejecutar un modelo MoE de gran tamano en hardware de consumo gracias a la cuantizacion GGUF y a su bajo numero de parametros activos. Sin embargo, la informacion disponible es muy limitada: el autor no publica model card descriptiva, no se declara licencia, no se indican idiomas soportados y no hay benchmarks. El dato de parametros totales en safetensors (56.376.690.560) no coincide con el nombre del modelo (35B), lo que sugiere que el nombre comercial y el recuento real de parametros del checkpoint difieren, o que el dato de safetensors corresponde a otro artefacto del repo.

Se trata, por tanto, de un artefacto de despliegue derivado, no de un modelo original, y cualquier evaluacion rigurosa deberia remitirse al modelo base y a su model card, que no esta incluida en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun el nombre del modelo; detalles no disponibles |
| Parametros totales | 56.376.690.560 (dato de safetensors); el nombre indica 35B; discrepancia no aclarada |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); repo de 36,7 GB |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base mas alla de lo que indica su nombre: un transformer con mezcla de expertos (MoE) de 35B parametros nominales y 3B activos. El sufijo "heretic" hace referencia a una practica de fine-tuning orientada a reducir la tendencia del modelo a rechazar peticiones o a mostrar comportamientos de censura, habitualmente mediante tecnicas de abliteration o ajuste de direcciones de activacion. No se documentan en la informacion disponible los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF, DPO u otras fases de alineamiento.

El repositorio de mradermacher es un artefacto de cuantizacion: la model card solo incluye metadatos tecnicos del proceso de conversion (quantize_version 2, output_tensor_quantised 1, convert_type hf) y la lista de cuantizaciones generadas. No hay informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional, segun el tag "conversational" del repositorio.
- Razonamiento y generacion de codigo: previsible por el linaje Qwen, pero no verificado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Al ser una variante "heretic", se espera una menor tasa de rechazos ante peticiones, pero este comportamiento no esta cuantificado en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: gracias a las cuantizaciones Q4_K_M e IQ4_XS, el modelo puede ejecutarse con llama.cpp u Ollama en equipos con 24-32 GB de VRAM, aprovechando que solo activa 3B parametros por token para mantener velocidades de generacion razonables.
- Prototipado de asistentes conversacionales sin censura: la variante heretic resulta util para investigar el comportamiento del modelo ante prompts sensibles en entornos controlados de evaluacion de seguridad.
- Investigacion sobre alineamiento y abliteration: comparar las respuestas del modelo base frente a esta variante permite estudiar el efecto de las tecnicas de eliminacion de rechazos sobre la calidad y la coherencia.
- Fine-tuning posterior sobre GGUF: las cuantizaciones Q8_0 y x-f16 sirven como punto de partida para experimentos de adaptacion con herramientas compatibles con GGUF.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye doce variantes (desde Q2_K hasta x-f16), lo que permite medir la degradacion de calidad y el ahorro de memoria en funcion del nivel de cuantizacion.
- Servicio de inferencia en CPU o entornos sin GPU dedicada: las cuantizaciones Q3_K_S y Q2_K reducen el peso lo suficiente para ejecucion en CPU con llama.cpp, adecuado para pruebas de integracion y demos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. Para un modelo MoE de ~35B nominales, Q4_K_M requeriria del orden de 20-24 GB, Q8_0 en torno a 35-40 GB y x-f16 aproximadamente 70 GB; estas cifras son estimaciones basadas en el tamano del repo (36,7 GB) y no estan confirmadas por el autor.
- GPU recomendadas: A100 40/80 GB o H100 para x-f16 y Q8_0; RTX 4090 (24 GB) o RTX 3090 para Q4_K_M e IQ4_XS; GPUs con 12-16 GB para Q2_K y Q3_K_S con posible offload parcial a RAM.
- Cabe en GPU de consumo: si, en las cuantizaciones bajas y medias (Q2_K a Q5_K_M) con llama.cpp u Ollama.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa para este tipo de artefacto.
- Latencia y throughput: no disponibles. Al activar solo 3B parametros por token, se espera un throughput superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-heretic-GGUF | 35B (nominal) / 56,4B (safetensors) | 3B | no disponible | no disponible | GGUF |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | no disponible | safetensors |
| Alternativas MoE comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones verificadas de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- La variante "heretic" reduce deliberadamente los rechazos, lo que puede aumentar la probabilidad de generar contenido inapropiado, danoso o factualmente incorrecto; no es adecuada para produccion sin filtros adicionales.
- Riesgo de alucinacion no evaluado: no hay benchmarks ni evaluaciones de fidelidad en la informacion disponible.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base antes de cualquier despliegue.
- Idiomas no declarados: no se puede garantizar un rendimiento aceptable fuera del ingles o el chino sin evaluacion previa.
- Longitud de contexto desconocida: limita el diseno de aplicaciones con documentos largos o conversaciones multi-turno extensas.
- Discrepancia entre el nombre (35B) y el recuento de parametros en safetensors (56,4B): conviene verificar el checkpoint real antes de dimensionar hardware.
- Repositorio sin descargas ni likes y con model card minima: no hay evidencia de validacion por parte de la comunidad.
- Las cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad de forma notable, especialmente en tareas de razonamiento y codigo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-heretic-GGUF
- Modelo base (referenciado en la model card): https://huggingface.co/edougawa/Qwen4-35B-A3B-heretic
