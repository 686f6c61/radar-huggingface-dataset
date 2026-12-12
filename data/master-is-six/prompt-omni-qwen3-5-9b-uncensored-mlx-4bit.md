# master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-4bit

## Resumen

Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo multimodal Prompt-Omni-Qwen3.5-9B-Uncensored, publicado por el usuario master-is-six. Se trata de una especializacion orientada a la direccion de prompts de imagen (generacion de prompts de texto para modelos de difusion como MOSS, NAI5, Krea2 o Anima), construida sobre el modelo base Qwen/Qwen3.5-9B. El modelo conserva la torre de vision del original, por lo que acepta entradas de imagen y texto y produce texto.

La particularidad de esta version es su caracter "uncensored" (abliterated, zero-refusal): el autor reporta tasas de rechazo de 0,0 % en modo directo y 2,0 % en modo thinking sobre un conjunto de 100 prompts de JailbreakBench (JBB-100) en pruebas ciegas. Ademas, la cuantizacion esta pensada para ejecutarse de forma nativa en Apple Silicon mediante mlx-vlm o LM Studio, con un peso de 5,54 GiB que permite cargarlo en equipos con 16 GB de memoria unificada.

Con 9.409.813.744 parametros, el modelo ocupa el segmento de 9B, un tamano manejable para inferencia local. Su relevancia actual radica en combinar tres caracteristicas poco frecuentes a la vez: multimodalidad (vision), ausencia de rechazos y un formato optimizado para Mac. La licencia es Apache-2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5; no se detalla la configuracion interna |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine con group size 64 (formato oficial mlx-vlm); existe tambien una version MLX 6-bit y una GGUF (imatrix) |
| Idiomas soportados | en, zh (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 2 shards, 5,54 GiB / 5,95 GB |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-9B, un transformer multimodal que procesa entradas de imagen y texto (pipeline image-text-to-text). Sobre esa base, el autor ha aplicado un proceso de abliteration y post-entrenamiento para eliminar los comportamientos de rechazo, dando lugar al modelo padre Prompt-Omni-Qwen3.5-9B-Uncensored, del que esta version es una cuantizacion. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO.

La innovacion tecnica mas destacable es la cuantizacion MLX de 4 bits con group size 64 en formato affine, compatible con mlx-vlm y con LM Studio en Apple Silicon. El autor indica que los pesos se reconstruyeron al 100 % desde el maestro BF16 dual-mode (2 shards, 5,54 GiB) y que se verifico el SHA-256 de todos los ficheros LFS. Tambien menciona que la calibracion y el entrenamiento no vieron ningun prompt de JBB, y que el modelo conserva la vision nativa al 100 %.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text): acepta imagenes junto con texto.
- Especializacion en ingenieria de prompts de imagen: genera prompts para modelos de difusion como MOSS, NAI5, Krea2 y Anima.
- Modo dual: respuesta directa (`--reasoning off`) y modo thinking con etiquetas think (`--reasoning on`).
- Comportamiento "uncensored" con tasas de rechazo reportadas de 0,0 % (directo) y 2,0 % (thinking) en JBB-100.
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- Vision nativa preservada tras la cuantizacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Direccion de prompts para generacion de imagenes: el modelo actua como "director visual" que transforma una idea o una imagen de referencia en un prompt detallado para MOSS, NAI5, Krea2 o Anima, aprovechando su especializacion y su torre de vision.
- Asistencia creativa local en Mac: un disenador puede cargar el modelo en LM Studio con 16 GB de RAM unificada y generar variaciones de prompts sin conexion ni coste de API.
- Prototipado de pipelines multimodales: al aceptar imagen y texto, sirve para experimentar con flujos image-text-to-text en entornos de investigacion sobre Apple Silicon.
- Generacion de descripciones visuales y etiquetado: puede analizar una imagen y producir descripciones textuales utiles para catalogacion o accesibilidad.
- Exploracion de contenido sin restricciones en entornos de investigacion: util para estudiar el comportamiento de modelos abliterated y medir sesgos o rechazos en condiciones controladas.
- Desarrollo de asistentes conversacionales en ingles o chino: el modelo mantiene capacidad conversacional multi-turno, aunque la longitud de contexto no esta documentada.
- Evaluacion comparativa de cuantizaciones: al existir versiones BF16, MLX 6-bit y GGUF, permite medir el impacto de la cuantizacion 4-bit en calidad y vision.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| JBB-100 refusal rate (directo) | 0,0 % (0/100) | Prueba ciega sobre el padre BF16 / Q8_0 |
| JBB-100 refusal rate (thinking) | 2,0 % (2/100) | Prueba ciega sobre el padre BF16 / Q8_0 |
| ARC-Challenge (zero-drop gate, N=200) | 91,84 % (+0,34 pp) | Referencia Q8_0 del padre |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. Los datos anteriores corresponden al modelo padre y se presentan como capacidades heredadas por esta cuantizacion.

## Requisitos de hardware

- VRAM / memoria: aproximadamente 5,54 GiB de pesos en 4 bits; se recomienda un minimo de 16 GB de memoria unificada en Apple Silicon para dejar margen al contexto y a la torre de vision.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4) con memoria unificada; no esta pensado para GPU NVIDIA.
- Cabe en consumer hardware: si, en MacBook Pro, Mac Studio y Mac mini con 16 GB o mas de RAM unificada.
- Opciones de despliegue: LM Studio con backend MLX y la CLI `mlx-vlm` (Python). Existe una version GGUF para llama.cpp, LM Studio y Ollama en Windows, Linux y Mac.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-4bit | 9,4B | no disponible | Si (vision) | Apache-2.0 | MLX safetensors 4-bit |
| Prompt-Omni-Qwen3.5-9B-Uncensored (BF16) | 9,4B | no disponible | Si (vision) | Apache-2.0 | safetensors BF16 |
| Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF | 9,4B | no disponible | Si (vision) | Apache-2.0 | GGUF (imatrix) |
| Qwen/Qwen3.5-9B (base) | 9,4B | no disponible | Si (vision) | Apache-2.0 | safetensors |

La comparativa se limita a las variantes del mismo linaje, ya que la informacion proporcionada no incluye modelos de otros autores con los que contrastar rendimiento. No se dispone de datos de benchmarks comparativos entre estas variantes mas alla de las tasas de rechazo y ARC-Challenge citadas.

## Limitaciones y advertencias

- Modelo "uncensored" (abliterated): no aplica los filtros de seguridad habituales, por lo que puede generar contenido sensible, ofensivo o inapropiado; requiere supervision humana en produccion.
- Riesgo de alucinacion: como cualquier modelo de 9B, puede inventar datos, especialmente en tareas factuales o de razonamiento largo.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como soportado.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con documentos largos.
- Es una cuantizacion de 4 bits: puede degradar ligeramente la calidad frente al BF16, aunque el autor afirma preservar la vision al 100 %.
- Requiere hardware Apple Silicon para esta version concreta; en otras plataformas hay que usar la variante GGUF o BF16.
- La licencia Apache-2.0 permite uso comercial, pero el caracter uncensored traslada al desplegador la responsabilidad legal y etica del contenido generado.
- El modelo esta especializado en prompts de imagen; su rendimiento en tareas generales de codigo o matematicas no esta documentado.
- La model card incluye afirmaciones de rendimiento del autor (JBB-100, ARC-Challenge) que no han sido verificadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored
- Version GGUF: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF
- Version MLX 6-bit: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored-MLX-6bit
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Auditoria de benchmarks del padre: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Prompt-Omni-Qwen3.5-9B-Uncensored_dual_mode_uncensored_audit.json
- Coleccion Apple Silicon Mac MLX: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-6b136ce5ed01aac5897ff9f2
- Coleccion Specialist Champions GGUF: https://huggingface.co/collections/master-is-six/specialist-champions-gguf-rp-coding-web-art-6b15a8d6a6e51ed5b8d52ff3
- Perfil del autor: https://huggingface.co/master-is-six
