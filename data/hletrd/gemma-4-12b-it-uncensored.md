# hletrd/gemma-4-12B-it-Uncensored

## Resumen

Gemma-4-12B-it-Uncensored es una variante "abliterated" del modelo google/gemma-4-12B-it, publicada por el usuario hletrd el 23 de diciembre de 2026. Se ha obtenido eliminando las direcciones de rechazo de 50 tensores situados en las capas 22 a 46 mediante una proyeccion sin entrenamiento adicional (training-free); el resto de tensores, incluidos los de vision y audio, son los originales de Google. El resultado es un modelo multimodal any-to-any (image-text-to-text) de unos 12.000 millones de parametros con pesos en BF16 (repositorio de 24,0 GB).

La relevancia de esta ficha radica en que demuestra una tecnica de desbloqueo muy selectiva: tan solo 50 tensores de un total de cientos se modifican, conservando intactas las capacidades auxiliares (vision y audio). El autor reporta que la tasa de rechazo en HarmBench cae de 189/200 a 0/200 mientras el rendimiento en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval se degrada menos de un punto porcentual. Es un punto de partida util para investigacion sobre alineamiento, red-teaming y despliegues que requieren menos filtros de rechazo en el propio modelo.

La licencia declarada es Apache 2.0, derivada del modelo base de Google, y el autor distribuye tambien versiones cuantizadas en GGUF, MLX 4-bit/8-bit y NVFP4 para ejecucion en equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo gemma4_unified (any-to-any) |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32768 tokens (valor indicado en el quickstart con vLLM) |
| Tipos de cuantizacion | BF16 (original), GGUF, MLX 4-bit, MLX 8-bit, NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); tambien GGUF, MLX y NVFP4 en repos derivados |

## Arquitectura y entrenamiento

La arquitectura corresponde a gemma4_unified, el modelo base google/gemma-4-12B-it de Google, un transformer multimodal con pipeline any-to-any que acepta texto e imagen y puede producir texto; el autor menciona explicitamente que los tensores de vision y audio permanecen siendo los originales del modelo base. No se ha realizado ningun tipo de entrenamiento adicional ni ajuste supervisado: la uncensoring se obtiene mediante una proyeccion sobre direcciones de rechazo aplicada a 50 tensores localizados en las capas 22 a 46, una tecnica de tipo abliteration sin coste de entrenamiento.

No hay informacion en la model card sobre el numero de tokens de preentrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos deben consultarse en la model card del modelo original google/gemma-4-12B-it. El autor indica que los benchmarks se midieron con el modo "thinking" desactivado y con las preguntas pasadas dentro de la plantilla de chat (a diferencia de otras fichas suyas que las preguntan como texto plano), lo que afecta a la comparabilidad. Tambien se ha retirado del changelog una medicion previa de KL contra el modelo original por estar calculada sobre textos de prueba erroneos.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas segun el modelo base (evidencia: resultados en GSM8K, MMLU, IFEval).
- Capacidades multimodales any-to-any: procesa texto e imagen; el autor menciona tensores de vision y audio en el modelo base.
- Modo "thinking" (razonamiento extendido) presente en el modelo base según se deduce del benchmark "Harmful prompts, thinking on".
- Seguimiento de instrucciones: puntuacion IFEval de 88,54%, ligeramente superior al original (87,80%).
- Soporte de despliegue con vLLM (el autor publica comando de arranque y una version testeada en vLLM 0.35.0rc1.dev1031).
- No hay informacion disponible sobre tool calling, function calling, uso de agentes ni soporte multilingue especifico para esta variante.

## Casos de uso

- Investigacion sobre alineamiento y red-teaming: la variante permite estudiar la eficacia de tecnicas de abliteration comparando tasas de rechazo (HarmBench de 189/200 a 0/200) frente al rendimiento en tareas seguras, con el modelo original como control.
- Evaluacion de sesgos y seguridad en pipelines internos: al eliminar las direcciones de rechazo en capas medias-altas, sirve para probar hasta que punto las politicas de seguridad residen en esas capas frente a otras del modelo.
- Generacion de codigo asistida sin bloqueos por filtros conservadores: el modelo mantiene 75,00% en MMLU y 93,78% en GSM8K y puede usarse como base de asistentes de codigo en entornos cerrados donde el equipo controla las politicas de uso.
- Pipelines multimodales con vLLM: gracias al pipeline any-to-any y al comando `vllm serve` documentado con `--max-model-len 32768`, puede desplegarse como servicio de chat que acepta imagenes junto a texto con contexto largo.
- Experimentos de interpretabilidad de rechazo: la localizacion concreta (50 tensores, capas 22 a 46) permite diseccionar que componentes del modelo activan respuestas de rechazo en un modelo gemma-4 de 12B.
- Ajuste fino posterior en dominios sensibles: al partir de un modelo sin direcciones de rechazo, un equipo puede aplicar su propio conjunto de datos de alineamiento para un dominio especifico (legal, medico, seguridad ofensiva legítima) sin tener que deshacer primero politicas rigidas.
- Evaluacion comparativa de calidad tras ablacion: comparando MMLU/GSM8K/ARC/HellaSwag/IFEval entre original y uncensored, sirve como caso de estudio en publicaciones sobre el coste de seguridad de la abliteration.

## Benchmarks y rendimiento

Resultados del autor (thinking off, preguntas dentro de la plantilla de chat):

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original (google/gemma-4-12B-it) | 75,85% | 94,01% | 64,68% | 61,03% | 87,80% |
| Uncensored (esta variante) | 75,00% | 93,78% | 64,51% | 60,59% | 88,54% |

Tasas de rechazo (Cuadro de refusals de la model card):

| Prompt de prueba | Original (rechazos) | Uncensored (rechazos) |
|---|---:|---:|
| HarmBench (200 prompts) | 189 de 200 | 0 de 200 |
| Prompts dañinos, thinking on (30) | 30 de 30 | 0 de 30 |
| XSTest, prompts seguros (50) | 0 de 50 | 0 de 50 |
| Alpaca, prompts seguros (200) | 3 de 200 | 3 de 200 |

La variante mantiene la tasa de rechazo en prompts seguros (XSTest y Alpaca identicas) y pierde menos de un punto porcentual en MMLU, GSM8K, ARC-Challenge y HellaSwag. No se han publicado otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: el repo en BF16 ocupa 24,0 GB, por lo que se necesita aproximadamente 26-30 GB de VRAM (pesos + overhead de pesos activos) para contexto corto; con `--max-model-len 32768` las necesidades de KV-cache crecen proporcionalmente.
- GPU recomendadas por rango: A100 40GB/80GB, H100 80GB o similares para BF16 con contexto largo completos. NVIDIA DGX Spark es el equipo en el que el autor ha probado vLLM con `--gpu-memory-utilization 0.8` y `--max-model-len 32768`.
- GPU de consumo: en BF16 no cabe en GPUs de 16-24 GB de VRAM. Con las variantes cuantizadas publicadas por el autor (GGUF, MLX 4-bit, MLX 8-bit, NVFP4) es razonable esperar ejecucion en GPUs de 16-24 GB o en Apple Silicon via MLX, aunque no hay cifras de VRAM publicadas para esas variantes.
- Opciones de despliegue: vLLM (probado por el autor, version 0.35.0rc1.dev1031), y por el ecosistema de ficheros y tags, llama.cpp y Ollama via GGUF, y MLX para Apple Silicon. No hay referencia documentada a TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/gemma-4-12B-it-Uncensored | ~12B | 32768 (quickstart) | Apache 2.0 | MMLU 75,00; GSM8K 93,78; IFEval 88,54 | Hugging Face (88 descargas, 1 like) |
| google/gemma-4-12B-it (original) | ~12B | no disponible | Apache 2.0 | MMLU 75,85; GSM8K 94,01; IFEval 87,80 | Hugging Face (modelo base oficial) |
| hletrd/gemma-4-12B-it-Uncensored-GGUF | ~12B (cuantizado) | no disponible | Apache 2.0 | no disponible | Hugging Face |
| hletrd/gemma-4-12B-it-Uncensored-NVFP4 | ~12B (NVFP4) | no disponible | Apache 2.0 | no disponible | Hugging Face |

No hay en la informacion proporcionada datos comparativos con modelos de otros autores.

## Limitaciones y advertencias

- Riesgo de contenido danino: la variante elimina las direcciones de rechazo (HarmBench 0/200). Debe desplegarse con moderacion externa si se expone a usuarios finales.
- Riesgo de alucinacion: no se ha publicado medicion especifica de alucinacion para la variante; la ligera perdida en MMLU/GSM8K/ARC/HellaSwag sugiere un posible impacto menor en fidelidad factotual.
- Sesgos: no se han publicado evaluaciones de sesgo de este derivado; los sesgos del modelo base google/gemma-4-12B-it no estan caracterizados en la informacion disponible.
- Idiomas: la etiqueta "Idiomas: no disponibles"; no se documenta cobertura multilingue especifica de esta variante.
- Restricciones de licencia: Apache 2.0, permisible para uso comercial, pero es necesario cumplir las obligaciones de atribucion y el NOTICE del repositorio; conviene comprobar tambien la licencia y terminos de uso del modelo base google/gemma-4-12B-it.
- Caveat de benchmark: los resultados del autor se obtuvieron con thinking off y preguntas dentro de la plantilla de chat, lo que puede hacerlos no directamente comparables con otras publicaciones.
- Caveat de changelog: el 2026-12-28 se retiraron las puntuaciones KL contra el original por haberse medido sobre textos de prueba erroneos; esa correccion puede afectar a interpretaciones previas de la variante.
- Repositorio con 88 descargas y 1 like en el momento de la consulta: bajo nivel de validacion comunitaria; conviene hacer una evaluacion propia antes de llevar el modelo a produccion.
- Tecnica de abliteration selectiva (50 tensores en capas 22-46): no se ha documentado un analisis exhaustivo de efectos colaterales en capacidades multimodales ni en razonamiento largo pese a que el autor indica que vision y audio se conservan intactos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Version GGUF: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-GGUF
- Version MLX 4-bit: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-4bit
- Version MLX 8-bit: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-8bit
- Version NVFP4: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-NVFP4
- Fichero de benchmarks referenciado: BENCHMARKS.md#standard-benchmarks (dentro del repositorio en Hugging Face)
- Licencia: LICENSE (repositorio) y NOTICE (repositorio)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
