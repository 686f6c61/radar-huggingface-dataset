# ecogpt/humanizer-mini-27b-MLX-8bit

## Resumen

EcoHuman Mini 27B (MLX 8-bit) es un modelo de generacion de texto de 27B parametros, denso, especializado en reescritura de textos para que suenen a escritura humana ("humanizer"). Lo desarrolla Karsten Palmer para EcoGPT, y se obtiene por destilacion de EcoHuman-1 (122,6B) sobre el modelo base Qwen/Qwen3.5-27B. Su tarea concreta es reescribir borradores (memorandos, correos, ensayos, prosa academica, explicaciones tecnicas) manteniendo hechos, cifras, estructura y voz del original, pero eliminando rasgos estilisticos asociados a texto generado por IA.

La version publicada es una cuantizacion MLX de 8 bits, pensada para ejecutarse en Apple Silicon mediante la libreria mlx-lm. Usa una plantilla ChatML directa sin etiquetas think, de modo que produce la reescritura en un solo paso, sin bloques de razonamiento previos. El repositorio ocupa 28,6 GB y el modelo esta etiquetado solo para ingles.

Su relevancia actual radica en que ofrece una alternativa local y de codigo abierto (con licencia restrictiva, eso si) a los servicios comerciales de "humanizacion" de texto, con evaluacion publicada frente a su modelo profesor y con variantes de 9B, 14B, 27B y 122,6B para distintos presupuestos de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-27B) |
| Parametros totales | 27B (segun nombre del modelo y model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 8-bit (esta version); el autor publica tambien FP8, GGUF, MLX 4-bit y pesos sin cuantizar de la familia Mini |
| Idiomas soportados | Ingles (en) |
| Licencia | Mistral AI Research License (MRL-0.1), uso no comercial / solo investigacion |
| Formato de pesos | safetensors (MLX) |
| Modelo base | Qwen/Qwen3.5-27B (Apache 2.0) y destilado de ecogpt/humanizer-v195b |
| Libreria de inferencia | mlx-lm |
| Tamano del repositorio | 28,6 GB |
| Plantilla de chat | ChatML directa, sin etiquetas think |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura densa de Qwen3.5-27B (origen Apache 2.0) y se destila a partir de EcoHuman-1, un modelo profesor de 122,6B derivado a su vez de mistralai/Mistral-Large-Instruct-2411. La destilacion transfiere al estudiante de 27B el comportamiento de reescritura del profesor: conservar estructura de parrafos, listas numeradas, hechos, nombres propios, numeros, fechas, citas literales, URL y placeholders, sin anadir informacion nueva ni omitir puntos.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se documenta la evaluacion sobre un conjunto retenido de 64 borradores escritos por IA, puntuados con el detector ecogpt/dualdet-v3-9b (descrito como sustituto calibrado de GPTZero 5.0b y Pangram 4.1, no como puntuaciones de API en vivo) y con comprobaciones mecanicas de fidelidad (preservacion de longitud, retencion de numeros, deteccion de bucles y basura). La decodificacion recomendada es temperature 0.95, top_p 0.96, min_p 0.020, presence_penalty 0.08 y tokens de parada `<|im_end|>` y `<|endoftext|>`.

## Capacidades

- Reescritura de texto en un solo paso ("one-shot") para eliminar rasgos de estilo generado por IA.
- Preservacion de fidelidad mecanica: mantiene numeros, fechas, nombres propios, citas, URL, placeholders y encabezados.
- Mantenimiento de estructura: mismo numero de parrafos y de elementos numerados o con vinetas.
- Conservacion de voz, registro y punto de vista del original.
- Generacion de texto conversacional en ingles con plantilla ChatML directa.
- Sin modo de razonamiento previo: no emite bloques de etiquetas think, lo que reduce latencia y simplifica el despliegue.
- No se documentan capacidades de tool calling, agentes, vision, audio ni matematica avanzada; el modelo esta orientado exclusivamente a reescritura de prosa.

## Casos de uso

- Reescritura de memorandos y correos internos: el modelo toma un borrador generado por IA y lo devuelve con estilo humano manteniendo cifras, fechas y nombres; es adecuado porque la evaluacion mecanica reportada incluye retencion de numeros del 0,911.
- Edicion de ensayos y prosa academica de estudiantes: permite pasar un texto por un reescritor local para ajustar el registro sin anadir afirmaciones nuevas, gracias a la instruccion de no inventar detalles.
- Explicaciones tecnicas y documentacion: conserva encabezados, listas y URL, por lo que puede integrarse en un pipeline de publicacion de documentacion donde el texto deba sonar natural sin perder precision.
- Procesamiento por lotes en local en Apple Silicon: al estar en formato MLX 8-bit y usar mlx-lm, se puede ejecutar en un Mac con 32 GB de memoria unificada segun la propia model card, sin depender de APIs externas.
- Evaluacion comparativa de detectores de IA: el modelo se uso como sujeto de prueba frente a dualdet-v3-9b, de modo que sirve para investigacion sobre detectabilidad estilistica.
- Prototipado de asistentes de escritura en ingles: la plantilla ChatML sin etiquetas think permite respuestas inmediatas en herramientas como LM Studio, Ollama o llama.cpp (con la variante GGUF).
- Filtro de estilo en flujos editoriales: reescribir automaticamente borradores antes de revision humana, manteniendo la longitud cercana al original (ratio de longitud mediano de 0,823x en la evaluacion).

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre 64 documentos retenidos escritos por IA, pasada unica (K=1), con el detector ecogpt/dualdet-v3-9b y comprobaciones mecanicas:

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | Joint Pass | Fidelidad mecanica | Estricto (Joint + Mech) | Ratio de longitud mediano | Retencion de numeros |
|---|---:|---:|---:|---:|---:|---:|---:|
| Profesor EcoHuman-1-FP8 (122,6B) | 31/64 (48,4%) | 52/64 (81,2%) | 31/64 (48,4%) | 53,1% | 20,3% | 0,956x | 0,889 |
| Mini 27B (MLX 8-bit) | 51/64 (79,7%) | 57/64 (89,1%) | 51/64 (79,7%) | 60,9% | 42,2% | 0,823x | 0,911 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: la model card indica que la variante de 27B "runs on 24 GB VRAM / 32 GB Mac". El repositorio en MLX 8-bit ocupa 28,6 GB, por lo que en Mac se recomienda al menos 32 GB de memoria unificada.
- GPU recomendadas: no se especifican modelos concretos; para la variante MLX, Apple Silicon con 32 GB o mas. Para las variantes GGUF o FP8 en GPU dedicada, se requiere hardware con al menos 24 GB de VRAM (por ejemplo, RTX 3090/4090 en cuantizacion 4-bit o A6000/H100 en formatos mayores), aunque esto no esta confirmado en la documentacion.
- Cabe en GPU de consumo: si, segun la model card, en configuraciones de 24 GB (variantes cuantizadas); la version MLX 8-bit esta pensada para Mac de 32 GB.
- Opciones de despliegue: mlx-lm (nativo para esta version), llama.cpp, Ollama y LM Studio (via las variantes GGUF del autor), vLLM (mencionado en la model card para la plantilla ChatML).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman Mini 27B (MLX 8-bit) | 27B denso | No disponible | Reescritura humanizadora en ingles | MRL-0.1 (no comercial) | Hugging Face, variantes 9B/14B/27B/122,6B |
| EcoHuman-1-FP8 (profesor) | 122,6B | No disponible | Reescritura humanizadora en ingles | MRL-0.1 (no comercial) | Hugging Face (NVFP4) |
| EcoHuman Mini 9B / 14B | 9B / 14B | No disponible | Reescritura humanizadora en ingles | MRL-0.1 (no comercial) | Hugging Face, formatos FP8, GGUF, MLX 4/8-bit |
| Qwen/Qwen3.5-27B (base) | 27B | No disponible | Modelo generalista | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de terceros fuera de la familia EcoHuman.

## Limitaciones y advertencias

- Licencia MRL-0.1: uso exclusivamente no comercial y de investigacion; cualquier uso comercial requiere licencia separada de Mistral AI. Cualquier uso permitido debe atribuir a EcoGPT con enlaces a ecogpt.com y al repositorio del modelo (MRL §2.3).
- Solo soporta ingles; no hay soporte multilingue documentado.
- La evaluacion se realizo con un detector propio (dualdet-v3-9b) descrito como sustituto calibrado, no con puntuaciones reales de GPTZero o Pangram; los porcentajes de "pass" no equivalen a resultados de servicios comerciales.
- La fidelidad mecanica estricta es del 42,2%, lo que implica que mas de la mitad de las reescrituras no cumplen simultaneamente todos los criterios de fidelidad y evasion de deteccion.
- El ratio de longitud mediano de 0,823x indica tendencia a acortar el texto respecto al original.
- Riesgo de alucinacion o de omision de puntos pese a las instrucciones explicitas del prompt; se recomienda revision humana en produccion.
- No se documentan sesgos especificos, pero al estar entrenado sobre prosa en ingles y destilado de un modelo derivado de Mistral Large, hereda los sesgos de sus datos de origen.
- La longitud de contexto no esta publicada, lo que dificulta planificar documentos largos.
- El recuento de parametros no esta verificado por la plataforma y no debe usarse para inferir el tamano de pesos o VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-8bit
- Modelo profesor EcoHuman-1: https://huggingface.co/ecogpt/humanizer-v195b
- Detector dualdet-v3-9b: https://huggingface.co/ecogpt/dualdet-v3-9b
- Modelo base Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- Familia Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Familia Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Familia Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- EcoHuman-1 NVFP4: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Perfil del autor: https://huggingface.co/karsten-ml
- Web de EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- ecogpt.co: https://www.ecogpt.co/
- Sobre ecogpt.co: https://www.ecogpt.co/about
- Contacto de licencias comerciales de Mistral AI: https://mistral.ai/contact/
