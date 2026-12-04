# cplzyang/Rebirth_fiction-v8-gguf

## Resumen

Rebirth_fiction-v8 es un ajuste fino por LoRA del modelo Qwen2.5-3B-Instruct orientado a roleplay en chino, especializado en el subgenero de novela web de "renacimiento urbano" (重生文). Lo desarrolla el usuario cplzyang y se distribuye unicamente en formato GGUF cuantizado Q4_K_M, pensado para ejecutarse con llama.cpp en hardware modesto. El modelo interpreta tres personajes femeninos concretos (Shen Youchu, Xiao Rongyu y Nan Shu) mediante un system prompt de anclaje que debe coincidir literalmente con el usado en entrenamiento.

La relevancia del modelo es limitada y muy de nicho: no busca competencia generalista, sino resolver dos fallos concretos de su version anterior (v7), a saber, respuestas incoherentes ante entradas conversacionales sin plantilla y la repeticion literal del system prompt como si fuera dialogo. Con 3.085.938.688 parametros y un unico archivo de 1834,82 MiB a 4,99 BPW, el objetivo es el despliegue local en una sola GPU de 8 GB.

No es un modelo de proposito general ni un asistente: es un artefacto de investigacion estilistica con licencia CC BY-NC 4.0, sin benchmarks publicados y con capacidades deliberadamente acotadas al roleplay de personajes en chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino LoRA SFT |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (valor recomendado en la model card; el maximo nativo de Qwen2.5-3B-Instruct no se especifica en la informacion disponible) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado, 4,99 BPW) |
| Idiomas soportados | Chino (zh) |
| Licencia | CC BY-NC 4.0 (solo uso no comercial) |
| Formato de pesos | GGUF (llama.cpp); el merge intermedio bf16 no se distribuye |
| Libreria | llama.cpp |
| Tamano del repo | 1,9 GB |
| Metodo de entrenamiento | LoRA SFT con LLaMA Factory 0.9.6, rank 16, target all |
| Dataset | 1149 conversaciones sharegpt (749 con plantilla + 400 sin plantilla), equilibradas entre tres personajes |
| Epocas / pasos | 2 epocas, 288 pasos, LR 1e-4 con decaimiento coseno, bf16 |
| Loss | 3,49 a 1,34 (media 1,79) |
| SHA256 del GGUF | 35f953a216c03a71168b291372e34a76f61e6a8c8cf1a109bf059cd60fea9b03 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso de aproximadamente 3,09 mil millones de parametros. Sobre esa base se aplica un ajuste fino supervisado con LoRA (rank 16, todos los modulos objetivo) mediante LLaMA Factory 0.9.6. El dataset consta de 1149 conversaciones en formato sharegpt, de las cuales 749 siguen una plantilla estructurada y 400 son entradas conversacionales sin plantilla, con las tres personalidades equilibradas. El entrenamiento se ejecuto durante 2 epocas y 288 pasos con tasa de aprendizaje 1e-4, decaimiento coseno y precision bf16 en una unica GPU de 8 GB.

La innovacion tecnica declarada es el uso de `train_on_prompt: false`: la funcion de perdida se calcula exclusivamente sobre los turnos del asistente, mientras que los tokens de system y user quedan enmascarados con etiqueta -100. Segun el autor, esto corrige el fallo de la version v7 en el que el modelo recitaba el system prompt como si fuese un turno de dialogo. El flujo de publicacion es LoRA merge, conversion a GGUF en bf16 con `convert_hf_to_gguf` y cuantizacion final a Q4_K_M con `llama-quantize`. No se documenta uso de RLHF, DPO ni datos de preferencia.

## Capacidades

- Generacion de texto conversacional en chino con estilo de personaje consistente (tres personas definidas: Shen Youchu, Xiao Rongyu, Nan Shu).
- Roleplay multi-turno con anclaje mediante system prompt externo (`-sysf persona.md`), que debe coincidir literalmente con el de entrenamiento.
- Diferenciacion estilistica entre personajes: registro suave y timido, registro orgulloso y vivaz, registro frio con toques ingenuos.
- Manejo de entradas conversacionales sin plantilla (las 400 muestras "desnudas" del dataset), lo que reduce las respuestas fuera de tema.
- Capacidad residual de instruction following y conocimiento general heredada de Qwen2.5-3B-Instruct, aunque no es el objetivo del ajuste.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada; el ajuste esta orientado a dialogo y no se documenta esta capacidad.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se documenta ni se entrena para ello.
- Capacidades multilingues: solo chino declarado; el resto de idiomas no se evalua.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Prototipado de personajes conversacionales en chino: el modelo sirve para validar rapidamente como se siente un personaje concreto antes de invertir en un ajuste mayor; su tamano de 3B y su GGUF Q4_K_M permiten iterar en una GPU de 8 GB.
- Roleplay local y privado en escritorio: con llama.cpp y `-ngl 99` se ejecuta integramente en una GPU consumer, sin enviar conversaciones a servicios externos, lo que encaja con el caracter intimo del genero.
- Investigacion sobre control de persona mediante system prompt: el requisito de coincidencia literal entre entrenamiento y despliegue, y los fallos documentados de "sangrado" entre personajes, lo convierten en un caso de estudio util sobre anclaje de estilo.
- Generacion de dialogos de relleno para guiones de novela web: dado un contexto de escena y el system prompt del personaje, produce lineas estilizadas utiles como borrador para autores, siempre con revision humana.
- Evaluacion de tecnicas de enmascarado de perdida (`train_on_prompt: false`): el modelo documenta explicitamente como esta decision corrige la repeticion del system prompt, lo que lo hace util como referencia comparativa en experimentos de SFT.
- Demostraciones educativas de cuantizacion GGUF: el pipeline LoRA merge, conversion a GGUF y cuantizacion a Q4_K_M esta descrito paso a paso y sirve como ejemplo reproducible de publicacion de un ajuste fino en formato local.
- Base para ajustes de personaje mas amplios: al ser un LoRA sobre Qwen2.5-3B-Instruct, el mismo esquema (rank 16, dataset sharegpt equilibrado) puede replicarse con otros personajes o generos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la evolucion de la perdida de entrenamiento (3,49 a 1,34, media 1,79) y parametros de inferencia recomendados, sin evaluaciones en MMLU, HumanEval, GSM8K ni metricas de roleplay.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB para el archivo Q4_K_M (1834,82 MiB) mas overhead de contexto; con 2048 tokens de contexto el consumo realista se situa en torno a 2,5-3 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; el autor entreno en una unica GPU de 8 GB y recomienda `-ngl 99` para descargar todas las capas.
- Cabe en GPU consumer: si, en tarjetas como RTX 3050 8 GB, RTX 3060, RTX 4060, RTX 4090 y equivalentes; tambien es viable en CPU pura con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por extension del formato GGUF, frontends compatibles como Ollama o interfaces basadas en llama.cpp; vLLM y TGI no soportan GGUF de forma nativa en el flujo descrito.
- Parametros de inferencia recomendados por el autor: temperatura 0,65, top_p 0,9, repeat_penalty 1,35, max_tokens 240, contexto 2048. Temperaturas superiores a 0,75 provocan mezcla de muletillas entre personajes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Rebirth_fiction-v8 | 3,09 B | 2048 (recomendado) | Roleplay chino, tres personajes | CC BY-NC 4.0 | GGUF Q4_K_M |
| Qwen2.5-3B-Instruct | 3,09 B | no disponible en la informacion | Asistente generalista multilingue | Apache 2.0 (modelo base) | safetensors, GGUF |
| Qwen2.5-7B-Instruct | 7,6 B aprox. | no disponible en la informacion | Asistente generalista multilingue | Apache 2.0 | safetensors, GGUF |

Frente a su modelo base, Rebirth_fiction-v8 sacrifica generalidad y cobertura de idiomas a cambio de consistencia estilistica en tres personajes concretos, y anade una restriccion de licencia no comercial que el modelo base no tiene. Frente a Qwen2.5-7B-Instruct, ofrece menor capacidad de razonamiento y conocimiento, pero requiere aproximadamente la mitad de VRAM y esta especificamente ajustado para el dominio. No se dispone de datos de benchmarks que permitan comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Mezcla de muletillas entre personajes: los tres comparten los mismos pesos base y, con temperatura superior a 0,75, Nan Shu puede adoptar expresiones de Xiao Rongyu; el autor lo mitiga con temperatura 0,65 pero no lo elimina.
- Repeticion ocasional de "cuaderno" (笔记本) por parte de Nan Shu, heredada de 32 lineas de entrenamiento con esa palabra; se trata de una muletilla, no de una fuga del system prompt, pero resulta algo rigida.
- Neologismos y expresiones antinaturales ante temas no cubiertos por el dataset (por ejemplo, "primera buena" en lugar de "buena impresion").
- No garantiza fidelidad a los dialogos originales de la obra: solo reproduce el estilo, no el texto.
- Requiere coincidencia literal entre el system prompt de entrenamiento y el de despliegue; cualquier variacion provoca que el modelo recite el propio system prompt.
- Sesgos conocidos: no documentados en la informacion proporcionada; cabe esperar los sesgos del corpus de novelas web chinas y del modelo base.
- Riesgo de alucinacion: alto en conocimiento factual, ya que el ajuste prioriza estilo sobre veracidad; no debe usarse como fuente de informacion.
- Limitacion de idioma: solo chino declarado; el rendimiento en castellano no esta evaluado y previsiblemente sera deficiente.
- Restriccion de licencia: CC BY-NC 4.0 prohibe el uso comercial; ademas, los personajes pertenecen a los autores originales, lo que anade una capa de riesgo legal para cualquier explotacion.
- Contexto corto (2048 tokens recomendados): insuficiente para conversaciones largas o documentos extensos.
- Uso en produccion: no recomendado como asistente general; su ambito es demostrativo e investigador.

## Enlaces

- Hugging Face: https://huggingface.co/cplzyang/Rebirth_fiction-v8-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- LLaMA Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- llama.cpp (runtime y cuantizacion): https://github.com/ggml-org/llama.cpp
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos especificos de este modelo.
