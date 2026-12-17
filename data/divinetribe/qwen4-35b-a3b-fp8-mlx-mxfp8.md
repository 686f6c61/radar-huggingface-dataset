# divinetribe/Qwen4-35B-A3B-FP8-MLX-mxfp8

## Resumen

Qwen4-35B-A3B-FP8-MLX-mxfp8 es una cuantizacion en formato MLX mxfp8 (8 bits con microscaling) del modelo Qwen4-35B-A3B, publicada por el usuario divinetribe. El modelo base, desarrollado por el equipo Qwen, es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones de parametros activos, con capacidades de vision (pipeline image-text-to-text) y etiquetas que indican soporte para generacion de texto e imagen-texto.

La particularidad de esta build es que parte de los pesos oficiales en FP8 de Qwen en lugar de los pesos bf16, manteniendo la precision de 8 bits con microscaling (mxfp8) para ejecucion en Apple Silicon. Esta disenada para inferencia local en Macs con memoria unificada, y segun la model card del autor fue la mejor de su comparativa local de 16 tareas de negocio (94,30% de puntuacion final, 99,22% en comprobaciones de codigo), por delante de otras builds comunitarias de 8 y 6 bits.

Su relevancia actual radica en que permite ejecutar un modelo MoE de 35B con vision en hardware Apple Silicon de gama alta (96 GB o mas de memoria unificada), con un pico de memoria de 61 GB y velocidades de unos 43,7 tokens/s en decodificacion, lo que habilita casos de uso locales sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen4_moe), multimodal (image-text-to-text) |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mxfp8 (8 bits con microscaling), derivada de los pesos oficiales FP8 del modelo base |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional de la inferencia frente a un modelo denso del mismo tamano. El pipeline declarado es image-text-to-text, lo que indica que el modelo integra un codificador de vision junto al backbone de lenguaje, aunque la model card no detalla la arquitectura exacta del componente visual ni la composicion del dataset de entrenamiento.

Esta build concreta no ha sido reentrenada: es una cuantizacion directa de los pesos oficiales FP8 de Qwen a formato MLX mxfp8, pensada para Apple Silicon. El autor indica que parte de los pesos FP8 oficiales en lugar de los bf16, lo que mantiene la representacion numerica cercana a la publicada por Qwen. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de texto en ingles con razonamiento y conversacion multi-turno.
- Comprension de imagenes y respuesta a prompts que combinan texto e imagen (pipeline image-text-to-text).
- Generacion y comprobacion de codigo: en la comparativa del autor alcanzo un 99,22% en tareas de verificacion de codigo.
- Escritura y redaccion evaluada con jueces (7,5 sobre 10 en la comparativa del autor).
- Ejecucion local en Apple Silicon mediante mlx-vlm (version 0.8.2 o superior, con soporte qwen4_moe).
- No se dispone de informacion sobre soporte de tool calling, function calling, uso de agentes o modo de razonamiento explicito (etiquetas think) en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion local en Mac: el modelo puede generar y revisar codigo en un flujo de trabajo tipo agente local, ejecutandose integramente en el equipo sin enviar codigo a servicios externos, gracias a su puntuacion del 99,22% en comprobaciones de codigo en la comparativa del autor.
- Redaccion y comunicacion empresarial: generacion de respuestas a clientes, correos y documentos en ingles, con calidad de escritura evaluada en 7,5/10 en la comparativa, adecuada para borradores que un humano revisa.
- Analisis de imagenes con texto asociado: descripcion de capturas, extraccion de informacion de imagenes y respuesta a preguntas sobre contenido visual, aprovechando el pipeline image-text-to-text.
- Procesamiento por lotes de tareas de negocio en local: el autor lo evaluo en 16 tareas de negocio (codigo y escritura) con un 94,30% de exito, lo que lo hace util para automatizar tareas repetitivas de oficina en un Mac de 128 GB.
- Prototipado de aplicaciones de IA sin coste de API: desarrolladores que quieran probar flujos multimodales en local antes de pasar a produccion pueden usar este modelo con mlx-vlm en un Mac de gama alta.
- Investigacion sobre cuantizacion y eficiencia: como build mxfp8 derivada de FP8 oficial, sirve de referencia para estudiar el impacto de la cuantizacion en modelos MoE multimodales en Apple Silicon.
- Uso offline en entornos con requisitos de privacidad: al ejecutarse localmente, permite procesar documentos e imagenes sensibles sin salida de datos a la nube.

## Benchmarks y rendimiento

La model card del autor incluye una comparativa propia de 16 tareas de negocio (comprobaciones de codigo y escritura evaluada por jueces) ejecutada en un Mac M5 de 128 GB:

| Puesto | Modelo | Final | Codigo | Escritura (0-10) | Tiempo | Memoria pico |
|---|---|---|---|---|---|---|
| 1 | Esta build (Qwen4 FP8 oficial -> MLX mxfp8) | 94,30% | 99,22% | 7,5 | 39,0 min | 61,0 GB |
| 2 | Qwen4 8-bit (group size 32) | 91,41% | 97,35% | 7,0 | 36,8 min | 67,1 GB |
| 3 | Qwen4 8-bit con MTP | 91,36% | 97,20% | 7,0 | 34,0 min | 64,6 GB |
| 4 | Qwen4 6-bit | 89,47% | 96,72% | 6,4 | 36,3 min | 48,6 GB |
| 5 | DaisyRose-27B bf16 | 86,66% | 97,16% | 5,2 | 275,1 min | 59,1 GB |
| 6 | Qwen4 uncensored 8-bit | 85,66% | 92,66% | 6,8 | 44,8 min | 67,6 GB |
| 7 | Inkling 2 Mini | 84,78% | 95,94% | 4,9 | 81,8 min | 32,6 GB |
| 8 | Qwen4 4-bit | 80,72% | 88,62% | 6,1 | 63,0 min | 35,6 GB |

Rendimiento de inferencia reportado por el autor: aproximadamente 43,7 tokens/s en decodificacion y unos 2.050 tokens/s en procesamiento de prompt. 15 de las 16 tareas se superaron perfectamente.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: requiere un Mac con 96 GB o mas; el autor reporta un pico de 61 GB, por lo que no cabe en un Mac de 64 GB.
- GPU recomendadas: Apple Silicon de gama alta con 96 GB o 128 GB de memoria unificada (el autor lo probo en un M5 de 128 GB). No es ejecutable en GPUs NVIDIA ni en consumer GPU convencionales por el formato MLX.
- Cabe en consumer GPU: no en el sentido habitual; solo en Macs configurados con 96 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-vlm 0.8.2 o superior (con soporte qwen4_moe), mediante `python -m mlx_vlm.generate` con `--trust-remote-code`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: aproximadamente 43,7 tokens/s en decodificacion y unos 2.050 tokens/s en procesamiento de prompt, segun el autor.
- Tamano del repositorio: 58,2 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (comparativa del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-MLX-mxfp8 (esta build) | 35B totales / 3B activos | no disponible | 94,30% final, 99,22% codigo | Apache-2.0 | Hugging Face, formato MLX |
| Qwen4 8-bit (group size 32) | 35B totales / 3B activos | no disponible | 91,41% final, 97,35% codigo | Apache-2.0 (base) | Build comunitaria |
| Qwen4 6-bit | 35B totales / 3B activos | no disponible | 89,47% final, 96,72% codigo | Apache-2.0 (base) | Build comunitaria |
| DaisyRose-27B bf16 | 27B | no disponible | 86,66% final, 97,16% codigo | no disponible | Build comunitaria |
| Inkling 2 Mini | no disponible | no disponible | 84,78% final, 95,94% codigo | no disponible | Build comunitaria |

Las alternativas comparadas pertenecen a la misma categoria de modelos locales para Apple Silicon. La build mxfp8 obtiene la mejor puntuacion final de la comparativa, con un pico de memoria de 61 GB, inferior al de las builds de 8 bits estandar (67,1 GB) y al de la build uncensored (67,6 GB).

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles (en); el rendimiento en castellano u otros idiomas no esta documentado.
- Alucinacion: no se han publicado evaluaciones especificas de tasas de alucinacion; como cualquier modelo de lenguaje, puede generar contenido incorrecto con apariencia de certeza.
- Sesgos: no hay informacion sobre sesgos conocidos en la model card.
- Licencia: Apache-2.0, lo que permite uso comercial con las obligaciones de atribucion correspondientes. La build conserva la licencia del modelo base.
- Hardware: requiere Apple Silicon con 96 GB o mas de memoria unificada; no es ejecutable en GPUs NVIDIA ni en Macs de 64 GB o menos.
- Formato propietario de Apple (MLX): no es portable a otros ecosistemas de inferencia sin reconversion.
- Dependencia de software: requiere mlx-vlm 0.8.2 o superior y `--trust-remote-code`, lo que implica ejecutar codigo remoto del repositorio.
- Recuento de parametros sin verificar: el tamano de 35B totales / 3B activos proviene del nombre del modelo, no de un recuento verificado.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas que requieran ventanas largas sin verificarlo en el modelo base.
- Los datos de rendimiento provienen de una comparativa propia del autor con 16 tareas, no de benchmarks estandarizados ni revisados por pares.
- La build no ha sido reentrenada ni ajustada: sus capacidades dependen integramente del modelo base Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Qwen4-35B-A3B-FP8-MLX-mxfp8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
- Codigo de los tests de la comparativa: https://github.com/nicedreamzapp/agent12/tree/main/suites/business
- Video de la comparativa: https://youtu.be/1SsXcPZ0HgQ
- Articulo completo de la comparativa: https://nicedreamzwholesale.com/2026/12/10/best-local-llm-128gb-mac-qwen4-vs-inkling-2-mini-vs-daisyrose/
