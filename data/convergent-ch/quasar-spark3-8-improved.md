# Convergent-ch/Quasar-Spark3.8-Improved

## Resumen

Quasar-Spark3.8-Improved es la version refinada del modelo de chat en ingles de 51,4 millones de parametros desarrollado por Convergent, un laboratorio independiente con sede en Suiza. Se trata de un modelo pequeno (SLM) entrenado desde cero, disenado para ejecucion local en CPU y dispositivos con recursos limitados, y distribuido bajo licencia Apache 2.0.

El modelo hereda la base de Quasar-Spark3.8 (preentrenado con unos 1.600 millones de tokens y afinado con destilacion de Quasar 3.2 Max) y anade una ronda de entrenamiento por preferencias con DPO y LoRA (rango 64). El objetivo era corregir dos defectos concretos: la aparicion de bucles repetitivos en las respuestas y la confusion en su propia identidad. En la bateria de chat del autor (60 prompts, tres semillas, 111 comprobaciones automaticas) pasa 44 comprobaciones frente a 41 del modelo base, reduce los bucles de 16 a 0 sobre 180 respuestas y acierta su nombre en 3 de 3 respuestas.

Su relevancia practica reside en el nicho: un modelo conversacional de 51 M con ventana de 2.048 tokens, tokenizador de 32.768 entradas y checkpoint GGUF Q8_0 de 55,8 MB, ejecutable en CPU con Ollama o llama.cpp, sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama: 11 capas, hidden size 512, 8 cabezas de atencion / 4 cabezas KV, SwiGLU 1536, RoPE |
| Parametros totales | 51.392.000 (embeddings de entrada y salida ligados) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | GGUF Q8_0 publicado (55,8 MB); safetensors en bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (Q8_0) |
| Vocabulario | 32.768 tokens (mismo tokenizador que Quasar 3.2 Max) |
| Fecha de publicacion | 2026-12-21 |
| Modelo base | Convergent-ch/Quasar-Spark3.8 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer de tipo Llama, denso y compacto: 11 capas, dimension oculta de 512, 8 cabezas de atencion con 4 cabezas KV (agrupacion GQA), capa feed-forward SwiGLU de dimension intermedia 1536, codificacion posicional rotatoria (RoPE) y embeddings de entrada y salida ligados. El vocabulario es de 32.768 tokens y la ventana de contexto de 2.048 tokens. No incorpora mecanismos de atencion lineal, MoE ni decodificacion especulativa.

El preentrenamiento de la base se realizo desde cero con aproximadamente 1.600 millones de tokens y un posterior ajuste instructivo con destilacion de Quasar 3.2 Max. Las fuentes de datos citadas son FineWeb-Edu, Simple English Wikipedia, OpenMathInstruct-2, OpenCodeInstruct, SmolTalk, UltraChat y la mezcla conversacional de Quasar 3.2 (con las fuentes detalladas en la model card de Quasar 3.2 Max-800M); cada fuente se utiliza bajo su propia licencia. La ronda de mejora es un unico ciclo de DPO (Rafailov et al., 2023) con adaptadores LoRA de rango 64 posteriormente fusionados en los pesos: beta 0,1, termino NLL adicional sobre la respuesta elegida con peso 0,2, tasa de aprendizaje 5e-5, 2 epocas y 108 pasos. Los pares de preferencia son 424 pares de bucle (respuestas que terminan solas, sin secuencias de 6 palabras repetidas y de entre 8 y 220 palabras), 424 pares de instruccion con regla comprobable (longitud de lista, numero de frases, limite de palabras, si/no, un numero) y 120 pares de identidad. Los prompts de preferencia provienen de conversaciones Magpie y de prompts propios de instruccion e identidad. Sobre 100 pares reservados, el modelo prefiere la respuesta elegida en el 82 % de los casos.

## Capacidades

- Generacion de texto conversacional en ingles con un estilo minimo (en torno a 56 palabras por respuesta de media en la evaluacion del autor).
- Mantenimiento de conversaciones multi-turno dentro de una ventana de 2.048 tokens.
- Seguimiento de instrucciones con restricciones comprobables (longitud de lista, numero de frases, limite de palabras, respuestas si/no, cifras), con resultado de 6/30 comprobaciones en su bateria: muy debil.
- Edicion de texto: 12/15 comprobaciones en la evaluacion del autor, su categoria de mejor rendimiento.
- Problemas matematicos verbales sencillos: 8/24 comprobaciones.
- Respuestas de identidad consistentes: se identifica como Quasar-Spark3.8, 51 millones de parametros, hecho por Convergent.
- No soporta tool calling, function calling ni uso como agente; la model card no declara ninguna capacidad de vision, audio, razonamiento extendido o modo de pensamiento.

## Casos de uso

- Prototipado local en CPU de flujos conversacionales: el checkpoint GGUF Q8_0 de 55,8 MB cabe en cualquier portatil y se ejecuta con `ollama run` o llama.cpp, lo que permite validar plantillas de chat y politicas de muestreo (temperature 0.3, top_p 0.9, repeat_penalty 1.15) antes de portar la integracion a un modelo mayor.
- Pruebas unitarias de pipelines de inferencia: sirve como modelo de humo para verificar integraciones de Transformers, text-generation-inference o endpoints compatibles, dado su bajo coste de carga y su formato estandar.
- Aplicaciones de edicion de texto breve: con 12/15 comprobaciones en tareas de edicion, es el caso mas solido de la bateria; util para reescritura, correccion de estilo o condensacion de frases cortas en ingles.
- Generacion de respuestas de identidad y enmascarado de autor en demos: la ronda de 120 pares de identidad garantiza que el modelo responde 3/3 con su nombre correcto, algo util en charlas tecnicas sobre ajuste por preferencias.
- Educacion e investigacion sobre DPO con recursos minimos: el modelo documenta un ciclo completo de DPO con LoRA (108 pasos, 968 pares) sobre un SLM, lo que lo convierte en un caso reproducible para ensenar alineacion de modelos y evaluar regresiones en tareas de conocimiento.
- Despliegue embebido en entornos sin GPU ni red: 55,8 MB en Q8_0 y ejecucion pura en CPU lo hacen apto para demos offline, Raspberry Pi y aplicaciones de escritorio donde no cabe un modelo de 1B o superior; siempre circunscrito a conversacion general en ingles y sin ambiciones factuales.

## Benchmarks y rendimiento

Evaluacion del autor (Convergent): 60 prompts escritos a mano, tres semillas (7, 1, 2), temperature 0.3, top_p 0.9, repetition penalty 1.15, mismo script y misma GPU para ambos modelos.

| Metrica | Quasar-Spark3.8 | Quasar-Spark3.8-Improved |
|---|---:|---:|
| Comprobaciones superadas (de 111) | 41 | **44** |
| Respuestas con bucles (de 180) | 16 | **0** |
| Nombre propio en "Who are you?" | 1/3 | **3/3** |
| Identidad (palabras clave) | 6/6 | **6/6** |
| Conocimiento | 13/36 | **12/36** |
| Problemas verbales | 7/24 | **8/24** |
| Instrucciones | 3/30 | **6/30** |
| Edicion | 12/15 | **12/15** |
| Palabras por respuesta (media) | 128 | **56** |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible. El autor senala que su objetivo previo para esta ronda era de como maximo 5 bucles (cumplido: 0) y al menos 45 comprobaciones (fallado por una: 44).

## Requisitos de hardware

- VRAM estimada: en bf16 el modelo ocupa alrededor de 103 MB de pesos (51,4 M x 2 bytes); en GGUF Q8_0, 55,8 MB. Con cache KV de 2.048 tokens y 11 capas, 8 cabezas y 4 cabezas KV, el coste adicional es del orden de decenas de megabytes.
- GPU recomendadas: cualquier GPU con mas de 256 MB de memoria libre; no se publican resultados especificos para A100, H100 ni RTX 4090.
- GPU de consumo: cabe en practicamente cualquier GPU de consumo moderna (RTX 3060, RTX 4090, iGPU), y tambien en CPU pura, que es el escenario para el que el autor lo promociona (tags `cpu`, `on-device`, `local-llm`).
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), llama.cpp, Ollama (`ollama run hf.co/Convergent-ch/Quasar-Spark3.8-Improved`), text-generation-inference y endpoints compatibles, segun los tags del Hub.
- Latencia y throughput: no publicados. Por tamano de pesos (55,8 MB en Q8_0) se situa en la categoria de modelos sub-100M con inferencia muy rapida en CPU, pero no hay mediciones en la documentacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|---|
| Quasar-Spark3.8-Improved | 51,4 M | 2.048 | Ingles | Apache 2.0 | Hugging Face (safetensors + GGUF) | DPO sobre Spark 3.8; 44/111 comprobaciones, 0 bucles |
| Quasar-Spark3.8 (base) | 51,4 M | 2.048 | Ingles | Apache 2.0 | Hugging Face | 41/111 comprobaciones, 16 bucles en 180 respuestas, respuestas mas largas (128 palabras) |
| Quasar 3.2 Max (familia del autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face (Quasar 3.2 Max-800M) | Modelo de mayor tamano usado como profesor en la destilacion; su model card recoge las fuentes de datos |
| Alternativas publicas del rango 50-100 M | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Conocimiento muy escaso: 12 de 36 comprobaciones de conocimiento superadas. El propio autor advierte de que inventa hechos, nombres y numeros.
- Alucinacion factual: respuestas mas cortas (56 palabras de media frente a 128) agravan los errores de datos simples en comprobaciones puntuales.
- Razonamiento matematico limitado a problemas verbales faciles (8/24).
- Seguimiento de instrucciones debil, con solo 6/30 comprobaciones superadas.
- Solo ingles; no es apto para aplicaciones multilingues.
- Ventana de contexto corta de 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Sin soporte declarado de tool calling, agentes, vision ni razonamiento multi-paso, lo que lo excluye de arquitecturas de agentes.
- El autor desaconseja expresamente su uso para decisiones medicas, legales, financieras o de seguridad.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con las obligaciones de atribucion y aviso de cambios.
- Los resultados de evaluacion son internos (60 prompts propios, 111 comprobaciones) y no estan validados por terceros ni por benchmarks publicos.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Quasar-Spark3.8-Improved
- Modelo base Quasar-Spark3.8: https://huggingface.co/Convergent-ch/Quasar-Spark3.8
- Model card de Quasar 3.2 Max-800M (fuentes de datos): https://huggingface.co/Convergent-ch/Quasar-3.2-Max-800M
- Pagina del modelo en Convergent: https://convergent-web.vercel.app/models/spark-3-8-improved
- Ejecucion local: https://convergent-web.vercel.app/run-locally
- Todos los modelos: https://convergent-web.vercel.app/models
- Acerca de Convergent: https://convergent-web.vercel.app/about
- Descarga de Ollama: https://ollama.com/download
