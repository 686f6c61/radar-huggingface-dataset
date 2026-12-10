# anerjy/MiniCPM5-15B-A2.5B-oQ3h-mlx

## Resumen
MiniCPM5-15B-A2.5B-oQ3h-mlx es una cuantizacion en formato MLX del modelo base openbmb/MiniCPM5-15B-A2.5B, publicada por el usuario anerjy. El modelo original, desarrollado por OpenBMB, es un transformer de tipo Mixture of Experts (MoE) con 160 expertos enrutados y top-16, orientado a generacion de texto y conversacion. Esta version concreta aplica la receta oQ3h de oMLX (cuantizacion de 3 bits con rotacion de Walsh-Hadamard en los expertos y calibracion mediante matriz de importancia), reduciendo el peso en disco de 28 GB en bfloat16 a 6,7 GB.

La relevancia de esta ficha radica en que permite ejecutar un MoE de gran tamano nominal en hardware Apple Silicon con MLX, a costa de una perdida medible de calidad en tareas aritmeticas y de razonamiento fisico. El autor advierte explicitamente de que no se recomienda para tareas que exijan aritmetica fiable o derivaciones fisicas. El checkpoint incluye 2.904.899.296 parametros en safetensors (dato del repositorio), aunque el nombre comercial del modelo base alude a 15B totales y 2,5B activos.

Se trata, por tanto, de una pieza de infraestructura para experimentacion local mas que de un modelo listo para produccion, y su interes esta en la receta de cuantizacion y en el soporte temprano de la arquitectura minicpm5_moe en el ecosistema oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (minicpm5_moe), 160 expertos enrutados, top-16 |
| Parametros totales | 2.904.899.296 (segun safetensors del repo); el modelo base se denomina 15B-A2.5B |
| Parametros activos | 2,5B (segun denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ3h (3 bits con Hadamard), capas mixtas 4/5/6/8 bits afines, group_size 64 |
| Idiomas soportados | no disponible (calibracion multilingue: oqe_code_multilingual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE con 160 expertos enrutados y enrutamiento top-16, una configuracion que reparte la capacidad en muchos expertos pequenos y activa una fraccion reducida por token. Esta distribucion, segun el autor de la cuantizacion, hace al modelo especialmente sensible a la cuantizacion: el redondeo simple a 4 bits (RTN, group size 64) obtiene peor perplejidad que la receta oQ2h.

La cuantizacion se realizo con oMLX 0.8.5 mediante `quantize_oq_streaming(level=3, group_size=64, hadamard=True)` en bfloat16. La calibracion uso el conjunto integrado `oqe_code_multilingual` con 128 muestras de 512 tokens, aplicando la matriz de importancia a 196 de 197 capas lineales (solo `lm_head` carece de ella); los 12.960 expertos enrutados vieron tokens de calibracion. 81 tensores de expertos enrutados apilados se almacenan en forma oQh (rotacion de Walsh-Hadamard con escala por fila) y el resto de capas en precision mixta 4/5/6/8 bits. El soporte de MiniCPM5 requirio oMLX 0.8.5 mas los ficheros MoE de la PR #6075 y un parche en el sanitizador de modelos para apilar los pesos por experto en `switch_mlp` antes de la calibracion.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si se aplicaron RLHF o DPO.

## Capacidades
- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento aritmetico basico y resolucion de expresiones simples, con fiabilidad degradada respecto al modelo en bf16.
- Razonamiento fisico y derivaciones cientificas, con errores documentados en la evaluacion del autor.
- Respuestas en chino en algunas pruebas (prompt de capacidad calorifica del gas de electrones), lo que sugiere cobertura multilingue heredada del modelo base.
- Modo thinking controlable mediante `enable_thinking` (desactivado para respuestas cortas).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso
- Experimentacion con cuantizacion MoE en Apple Silicon: sirve para medir el impacto de recetas oQh frente a RTN en un MoE de 160 expertos, comparando perplejidad y respuestas cualitativas con el checkpoint bf16.
- Prototipado local de asistentes conversacionales: con 6,7 GB en disco cabe en equipos con memoria unificada moderada y permite iterar en dialogos sin infraestructura de servidor.
- Evaluacion de pipelines oMLX: util para validar el cargador oQh (`install_load_hook()`) y el soporte de `minicpm5_moe` antes de adoptar la receta en otros modelos.
- Generacion de texto tecnico en ingles: la evaluacion del autor usa prosa tecnica en ingles con perplejidad de 19,5, aceptable para borradores no criticos.
- Servicio con API compatible OpenAI: el autor lo probo con una copia parcheada de oMLX sirviendo dicha API, lo que permite integrarlo en herramientas que ya hablan ese protocolo.
- Tareas multilingues ligeras: la calibracion multilingue y las respuestas en chino observadas permiten probar generacion en varios idiomas, siempre con verificacion posterior.
- Docencia y demostraciones: permite mostrar el comportamiento de un MoE top-16 cuantizado en un portatil, sin GPU dedicada.

## Benchmarks y rendimiento
Evaluacion del autor sobre ~2.000 tokens de prosa tecnica inglesa reservada (perplejidad) y cuatro prompts con `enable_thinking=False`.

| Build | Tamano | Perplejidad | 17·23+144/12 | k_F del cobre | Modelo de Einstein a baja T | Capacidad calorifica gas de electrones (zh) |
|---|---|---|---|---|---|---|
| bf16 (fuente) | 28 GB | 15,0 | 403 correcto | correcto | correcto | correcto |
| oQ4h | 8,4 GB | 18,8 | 391 incorrecto | desliz 3π², inacabado | mayormente correcto | correcto |
| oQ3h (este repo) | 6,7 GB | 19,5 | 403 correcto | desliz 3π², inacabado | direccion correcta, mecanismo erroneo | mayormente correcto |
| oQ2h | 5,3 GB | 21,6 | 511 incorrecto | bucles | direccion erronea | correcto |
| MLX 4-bit RTN (g64) | 7,9 GB | 24,4 | 409 incorrecto | bucles | direccion erronea | parcialmente erroneo |

El autor advierte de que la muestra es muy pequena (cuatro prompts y un texto de 2k tokens) y que la velocidad de decodificacion vario entre ejecuciones y no se reporta. No hay resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM o memoria unificada estimada: 6,7 GB de pesos en disco; en ejecucion conviene reservar entre 8 y 10 GB para buffers y contexto.
- Plataforma: MLX, por lo que el objetivo natural es Apple Silicon (M1/M2/M3/M4). No es un checkpoint para CUDA.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables directamente; el formato MLX esta pensado para memoria unificada de Apple.
- Cabe en equipos consumer Apple con 16 GB de memoria unificada o superior; con 8 GB el margen es muy ajustado.
- Despliegue: requiere una build de oMLX que conozca `minicpm5_moe` (PR #6075 o posterior) y el cargador oQh. Una oMLX 0.8.5 estandar no lo carga. Tambien admite inferencia directa con MLX.
- vLLM, llama.cpp, Ollama y TGI: no soportados por el formato oQh de este repositorio.
- Latencia y throughput: no reportados; el autor indica que la velocidad de decodificacion vario entre ejecuciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-oQ3h-mlx (este) | 2,9B en safetensors (base 15B-A2.5B) | no disponible | oQ3h, 6,7 GB | Apache-2.0 | MLX con oMLX parcheado |
| MiniCPM5-15B-A2.5B (bf16) | 15B totales / 2,5B activos | no disponible | bf16, 28 GB | Apache-2.0 | MLX estandar |
| MiniCPM5-15B-A2.5B oQ2h | idem | no disponible | oQ2h, 5,3 GB | Apache-2.0 | MLX con oMLX parcheado |
| MiniCPM5-15B-A2.5B MLX 4-bit RTN | idem | no disponible | 4-bit RTN, 7,9 GB | Apache-2.0 | MLX estandar |

La comparativa se limita a las variantes del mismo modelo base documentadas por el autor; no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Perdida de calidad medible: perplejidad de 19,5 frente a 15,0 en bf16, y errores aritmeticos y de derivacion fisica que el modelo original no comete.
- El autor desaconseja explicitamente su uso en tareas que requieran aritmetica fiable o derivaciones de fisica.
- Sensibilidad del MoE a la cuantizacion: con 160 expertos y top-16, el redondeo simple a 4 bits resulta peor que oQ2h; la receta oQh mitiga pero no elimina el dano.
- Dependencia de software no publicado: requiere oMLX con la PR #6075 y un parche en el sanitizador; una instalacion estandar falla al cargar.
- Evaluacion muy limitada: cuatro prompts y un texto de 2k tokens; los resultados deben leerse como orientativos.
- Idiomas soportados no documentados; la cobertura multilingue se infiere de la calibracion y de respuestas en chino observadas.
- Longitud de contexto no disponible; no se puede planificar su uso en conversaciones largas sin verificacion previa.
- Riesgo de alucinacion y bucles: se observan bucles en variantes de menor precision (oQ2h, RTN) y deslices numericos en oQ3h.
- Licencia Apache-2.0 permite uso comercial, pero la calidad degradada hace necesaria una validacion propia antes de producción.
- Modelo de autor individual (anerjy) con 0 descargas y 1 like en el momento de la consulta; sin garantias de mantenimiento.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/anerjy/MiniCPM5-15B-A2.5B-oQ3h-mlx
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio oMLX: https://github.com/jundot/omlx
- PR de soporte MiniCPM5 MoE en oMLX: https://github.com/jundot/omlx/pull/6075
