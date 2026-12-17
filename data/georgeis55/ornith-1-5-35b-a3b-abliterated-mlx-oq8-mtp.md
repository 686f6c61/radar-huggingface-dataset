# georgeis55/Ornith-1.5-35B-A3B-Abliterated-MLX-oQ8-mtp

## Resumen

Ornith-1.5-35B-A3B-Abliterated-MLX-oQ8-mtp es una cuantizacion de 8 bits en formato MLX del modelo Ornith-1.5-35B-A3B (arquitectura `qwen3_5_moe`, es decir, un transformer con mezcla de expertos) desarrollado por ornith-ai, publicada por el usuario georgeis55. Se trata de una variante "refusal-ablated": los pesos base han sido modificados mediante ablacion direccional para suprimir los comportamientos de rechazo del modelo original, y ademas se le ha injertado la cabeza MTP (multi-token prediction) oficial de Ornith para habilitar decodificacion especulativa Lightning-MTP.

El modelo esta pensado para ejecutarse en Apple Silicon mediante oMLX, con cuantizacion mixta en 8 bits (grupo de 64) y soporte nativo de decodificacion especulativa. El nombre indica 35B de parametros totales y 3B activos (MoE), aunque la informacion de parametros del repositorio no esta verificada. Su relevancia actual reside en combinar un MoE grande con cuantizacion oQ8 y MTP en un stack de inferencia local para Mac, a costa de eliminar las barreras de seguridad del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (transformer con mezcla de expertos) |
| Parametros totales | 35B (segun nombre del modelo; no verificado) |
| Parametros activos | 3B (segun nombre del modelo; no verificado) |
| Longitud de contexto | no disponible (se evalua hasta 32K en la tabla de rendimiento) |
| Tipos de cuantizacion | 8 bits, group size 64 (oQ, cuantizacion mixta de precision) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors |
| Modelo base | ornith-ai/Ornith-1.5-35B-A3B |
| Libreria | mlx |
| Tamano del repo | 75.9 GB |
| Cabeza MTP | oficial de Ornith, cuantizada a 8 bits junto con el cuerpo |

## Arquitectura y entrenamiento

El modelo deriva de Ornith-1.5-35B-A3B, un transformer con mezcla de expertos (`qwen3_5_moe`) de 35B parametros totales y 3B activos. Sobre esa base se aplicaron dos transformaciones: (1) ablacion direccional para suprimir la conducta de rechazo, y (2) re-injerto de la cabeza MTP oficial de Ornith, que la version refusal-ablated original no incluia, cuantizada en la misma pasada oQ8 que el cuerpo.

La cuantizacion emplea oQ (oMLX v0.6.3rc3) con precision mixta a 8 bits y group size 64. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, `conversational`).
- Razonamiento y generacion de codigo, segun las capacidades heredadas del modelo base (no detalladas en la informacion disponible).
- Decodificacion especulativa Lightning-MTP nativa en oMLX gracias a la cabeza MTP injertada.
- Ejecucion local en Apple Silicon con cuantizacion 8-bit.
- Comportamiento de rechazo suprimido: el modelo produce contenido danino, ilegal o peligrosamente incorrecto con mayor facilidad que el modelo instruct original.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac: el modelo esta optimizado para oMLX en Apple Silicon, con rendimiento medido de 1.670-2.084 tok/s en prefill y 76-90 tok/s en decode hasta 32K de contexto en un M1 Ultra de 64 nucleos de GPU.
- Decodificacion especulativa: la cabeza MTP injertada permite usar Lightning-MTP en oMLX para acelerar la generacion en entornos locales.
- Investigacion sobre seguridad y alineacion: al ser una variante refusal-ablated, es util para estudiar como se comporta un modelo sin guardrails y disenar capas de moderacion externas.
- Evaluacion de cuantizacion oQ8: sirve como referencia para medir el impacto de la cuantizacion mixta de 8 bits sobre un MoE de 35B con cabeza MTP.
- Prototipado de aplicaciones conversacionales en local: con 3B parametros activos y cuantizacion 8-bit, es viable en equipos con memoria unificada amplia.
- Pruebas de pipelines de generacion de texto con contexto largo: la tabla de rendimiento cubre hasta 32K, lo que permite validar cargas de trabajo de contexto extendido en hardware Apple.
- No se recomienda su uso en produccion orientada al usuario sin una capa de moderacion propia, dado que las guardrails originales han sido eliminadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una tabla de rendimiento de inferencia en Apple M1 Ultra (64-core GPU):

| Contexto | Prefill (tok/s) | Decode (tok/s) |
|---|---:|---:|
| 1K | 1.670 | 81,8 |
| 4K | 2.084 | 76,1 |
| 8K | 1.965 | 85,1 |
| 16K | 1.738 | 90,2 |
| 32K | 1.402 | 79,2 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible de forma verificada; el repo ocupa 75,9 GB en disco, por lo que se requiere memoria unificada amplia en Apple Silicon.
- GPU recomendadas: Apple M1 Ultra (64-core GPU) es la referencia medida en la model card.
- Cabe en consumer GPU: no hay datos para GPUs NVIDIA; el formato MLX esta orientado a Apple Silicon.
- Opciones de despliegue: oMLX (libreria nativa, con Lightning-MTP), descarga via `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.670-2.084 tok/s en prefill y 76-90 tok/s en decode segun contexto (M1 Ultra, 64-core GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Abliterated-MLX-oQ8-mtp (este) | 35B totales / 3B activos (no verificado) | no disponible (hasta 32K medido) | MLX safetensors 8-bit | MIT | Refusal-ablated, MTP injertado, Apple Silicon |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors | no disponible | Modelo instruct original con guardrails |
| Derivado refusal-ablated sin MTP | 35B totales / 3B activos | no disponible | no disponible | no disponible | Sin cabeza MTP, no soporta Lightning-MTP |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Contenido danino: el modelo produce contenido danino, ilegal o peligrosamente incorrecto con mayor facilidad que el modelo instruct original; el usuario asume la capa de moderacion.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible, pero es un riesgo general de los modelos de lenguaje.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el contexto maximo no esta documentado (solo se mide hasta 32K).
- Restricciones de licencia: MIT, pero el usuario sigue siendo responsable de la licencia del modelo base y de la legislacion aplicable.
- Caveat de produccion: el modelo no es apto para despliegues orientados al usuario sin moderacion externa; el formato MLX limita su uso a Apple Silicon y oMLX.
- Los parametros (35B/3B) provienen del nombre del modelo y no estan verificados.

## Enlaces

- Hugging Face: https://huggingface.co/georgeis55/Ornith-1.5-35B-A3B-Abliterated-MLX-oQ8-mtp
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- oMLX (libreria de cuantizacion e inferencia): https://github.com/jundot/omlx
