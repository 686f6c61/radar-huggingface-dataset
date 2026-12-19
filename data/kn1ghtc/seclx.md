# kn1ghtc/seclx

## Resumen

seclx es un repositorio de distribucion de pesos cuantizados para el gateway de inferencia local seclx, un proyecto open source orientado a Apple Silicon que expone una API compatible con OpenAI sobre pools de backends aislados que se cargan de forma perezosa y liberan memoria cuando estan inactivos. El autor, kn1ghtc, publica aqui los artefactos cuantizados que el gateway puede servir, no modelos entrenados desde cero.

El artefacto principal incluido es `seclx-aux-9b-4bit`, una cuantizacion MLX de 4 bits (group size 64, 4,501 bits por peso) del modelo denso Qwen/Qwen3.5-9B, con 4,7 GiB de tamano y 32.768 tokens de contexto. Su proposito es actuar como tier auxiliar de bajo coste para tareas cortas: respuestas breves, expansion de prompts para endpoints de imagen, video y audio, y extraccion estructurada, evitando despertar un modelo mayor (por ejemplo, uno de 27B) solo para esas tareas.

Es relevante porque ilustra un patron de despliegue realista en estaciones de trabajo Apple Silicon: un unico equipo aloja varios modelos con carga perezosa, sin alquilar GPUs, y con trazabilidad completa de la receta de cuantizacion (manifiesto y config por artefacto) para que terceros puedan reproducir la conversion y comparar bytes. La cuantizacion es post-entrenamiento round-to-nearest sin calibracion, por lo que el comportamiento y la alineacion de seguridad del modelo upstream no se modifican; solo cambia la precision numerica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B) |
| Parametros totales | 9B (modelo base denso) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | MLX 4-bit, group size 64 (4,501 bits/peso) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (mapa de cuantizacion en `config.json`) |

Datos adicionales del artefacto `seclx-aux-9b-4bit`: tamano 4,7 GiB; receta `mlx_lm convert -q --q-bits 4 --q-group-size 64`; calibracion: ninguna (post-training round-to-nearest, sin datos); tamano total del repositorio: 25,7 GB.

## Arquitectura y entrenamiento

El artefacto es una cuantizacion de un release upstream (Qwen/Qwen3.5-9B, denso, 9B parametros), no un modelo reentrenado. La unica transformacion aplicada es cuantizacion de precision mixta, repacking y, donde se indica, la preservacion de una cabeza de prediccion multi-token (MTP). La receta concreta es `mlx_lm convert -q --q-bits 4 --q-group-size 64`, que produce 4,501 bits por peso, sin calibracion: es un redondeo round-to-nearest puro sobre los pesos entrenados.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO; esos datos corresponden al release upstream de Qwen y no se detallan en la model card proporcionada. La innovacion tecnica destacable de este repositorio no esta en el entrenamiento sino en la infraestructura: el gateway seclx carga pools de forma perezosa, libera memoria al quedar inactivos y expone endpoints compatibles con OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/images/*`, `/v1/videos`, `/v1/audio/*`), con un manifiesto `.seclx-manifest.json` que registra directorio destino, parametros de cuantizacion y tamano para verificacion por checksum.

## Capacidades

- Generacion de texto en ingles y chino, con ventana de 32.768 tokens.
- Respuestas cortas y concisas, orientadas a tareas auxiliares.
- Expansion de prompts: convertir una frase breve del usuario en un prompt detallado para endpoints de imagen, video y audio.
- Extraccion estructurada de informacion (salidas con formato controlado).
- Integracion mediante API compatible con OpenAI a traves del gateway seclx.
- Carga directa con `mlx_lm` (funciones `load` y `generate`), ya que el mapa de cuantizacion vive en `config.json`.
- Modo de razonamiento (thinking) deshabilitado por diseno en este tier: una traza de razonamiento consume todo el presupuesto y contamina el formato de salida de expansion de prompts.
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes en la informacion disponible.

## Casos de uso

- Expansion de prompts para generacion de medios: el gateway recibe una frase corta del usuario en `/v1/images/*`, `/v1/videos` o `/v1/audio/*` y este tier la convierte en un prompt descriptivo detallado; es adecuado porque la tarea es corta y no justifica cargar un modelo de 27B.
- Asistentes locales mono-inquilino: despliegue completo en una unica estacion de trabajo Apple Silicon, con el tier auxiliar atendiendo consultas triviales y el tier mayor reservado para razonamiento complejo.
- Control de costes en enrutado por dificultad: derivar trabajo trivial y adyacente a medios al tier auxiliar de 4,7 GiB y reservar los modelos grandes para tareas de razonamiento multi-paso, reduciendo la memoria residente total.
- Despliegues offline o en entornos aislados (air-gapped): al no depender de una API alojada, el gateway y sus pesos cuantizados pueden operar sin conectividad externa.
- Extraccion estructurada en pipelines de datos: convertir texto libre en campos estructurados (por ejemplo, resumenes o metadatos) con un modelo pequeno que cabe comodamente en memoria unificada.
- Linea base para evaluar recetas de cuantizacion propias: el repositorio publica la receta exacta y el manifiesto, de modo que un equipo puede reproducir la conversion y comparar bytes y calidad frente a su propio esquema.
- Resumenes y respuestas breves en herramientas internas: tareas de baja latencia (0,54 s en peticion en caliente segun la medicion del autor) que no requieren razonamiento profundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se debe afirmar paridad de benchmarks con los releases bf16 upstream. El unico dato de rendimiento medido es de infraestructura: en Apple M5 Ultra con 96 GiB de memoria unificada, arranque en frio de 3,8 s, peticion en caliente de 0,54 s y 5,7 GiB residentes.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,7 GiB de pesos en disco; 5,7 GiB residentes medidos en Apple M5 Ultra con 96 GiB de memoria unificada.
- GPU recomendadas: exclusivamente Apple Silicon para los artefactos MLX; no hay builds GGUF ni CUDA en este repositorio.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (el autor midio 5,7 GiB residentes); no aplica a GPUs NVIDIA por la ausencia de builds CUDA.
- Opciones de despliegue: gateway seclx (`pip install seclx`, `seclx model pull`, `seclx up --config configs/seclx.yaml`) o carga directa con `mlx_lm` (`load` y `generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: arranque en frio 3,8 s y peticion en caliente 0,54 s en Apple M5 Ultra; no se proporciona throughput (tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seclx-aux-9b-4bit | 9B denso | 32.768 | MLX 4-bit, group 64 | Apache-2.0 | Hugging Face (MLX, Apple Silicon) |
| Qwen/Qwen3.5-9B (upstream) | 9B denso | no disponible | bf16 | Apache-2.0 | Hugging Face |
| Modelos de 27B del ecosistema seclx | no disponible | no disponible | no disponible | no disponible | mencionados en la model card sin detalle |

La comparativa relevante es frente al propio upstream Qwen3.5-9B: misma arquitectura y licencia, pero el artefacto de seclx ocupa 4,7 GiB en 4 bits frente a los pesos bf16, a cambio de cambios numericos que impiden mezclar salidas bf16 y 4-bit en una misma evaluacion. No hay datos de benchmarks que permitan comparar calidad con alternativas.

## Limitaciones y advertencias

- Solo Apple Silicon: los artefactos MLX no tienen builds GGUF ni CUDA, lo que excluye GPUs NVIDIA y otros entornos.
- Modo de razonamiento deshabilitado por diseno: el razonamiento multi-paso largo debe enrutarse a un artefacto mayor.
- La cuantizacion cambia la numerica: no se deben mezclar salidas bf16 y 4-bit en una misma evaluacion, y no se debe afirmar paridad de benchmarks con el upstream.
- Contexto limitado a la ventana entrenada (32.768 tokens); el gateway lo limita por pool y no se soporta contexto superior.
- Idiomas: solo ingles y chino; no hay soporte documentado de espanol.
- Sesgos y alucinaciones: no se documentan sesgos conocidos ni tasas de alucinacion; al ser una cuantizacion sin calibracion del upstream, hereda el comportamiento del modelo base, pero no hay datos especificos.
- Uso comercial: licencia Apache-2.0, permisiva; sin embargo, se prohibe redistribuir como un modelo con otro nombre sin conservar los campos de procedencia.
- Fuera de alcance: moderacion de seguridad critica (usar la familia guard) y afirmar paridad de benchmarks con los releases bf16.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kn1ghtc/seclx
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Paquete PyPI del gateway: `pip install seclx` (no se proporciona URL directa en la informacion disponible)
- No se proporcionan enlaces adicionales a papers, blogs, repositorios de codigo ni demos en la informacion disponible.
