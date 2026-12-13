# mecha-factory/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B de Alibaba Cloud (equipo Qwen), a la que se le ha aplicado una edición de "descensura" para eliminar los rechazos del modelo base. La publica mecha-factory como artefacto listo para usar, combinando la cuantización dinámica UD-Q4_K_XL de unsloth con la edición de rechazos del checkpoint de OpenUncensored. El resultado conserva la arquitectura MoE original y añade compatibilidad con la cabeza MTP (multi-token prediction) de Qwen para decodificación especulativa.

El modelo es relevante porque ofrece una vía de despliegue local de un MoE de gran tamaño (56.376.690.560 parámetros totales según safetensors, pese al "35B-A3B" del nombre) en formato GGUF de ~24,7 GB, con soporte de visión (pipeline image-text-to-text) y decodificación especulativa medida en hardware consumer de gama alta (NVIDIA GB10, DGX Spark de 128 GB). Es una pieza pensada para integrarse en el catálogo del runtime mecha y para ejecutarse con llama.cpp.

No se ha reentrenado nada: la edición se aplica mediante una transformación lineal de rango 2 sobre los tensores residuales de las capas 8 a 33, re-codificada con la matriz de importancia de unsloth. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas DeltaNet y atención, cabeza MTP (multi-token prediction) para decodificación especulativa |
| Parametros totales | 56.376.690.560 (según safetensors del modelo base) |
| Parametros activos | no disponible (el nombre indica "A3B", pero no se confirma el número exacto en la información proporcionada) |
| Longitud de contexto | no disponible de forma explícita; se han medido needles en 60k tokens de contexto |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (cuantización dinámica de unsloth); cabeza MTP en Q8_0; proyector de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF dividido en dos ficheros (00001-of-00002 y 00002-of-00002), más mmproj-BF16.gguf y MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que incorpora capas DeltaNet (atención lineal) junto con capas de atención, según se deduce de la descripción de los tensores editados ("DeltaNet out_proj", "attention o_proj", "shared and routed experts' down_proj"). Incluye una cabeza MTP (multi-token prediction) que actúa como draft head para decodificación especulativa, reeditada por Qwen el 2026-12-07 y publicada en Q8_0.

No se ha reentrenado ningún peso. La edición de OpenUncensored modifica 78 tensores de las capas 8 a 33 (los "residual writers": out_proj de DeltaNet, o_proj de atención y down_proj de expertos compartidos y enrutados) mediante la transformación W' = W - s·B·Bᵀ·W, con una base B de rango 2 y s = 1.5. El script `qwen4-uncensor-graft.py` de mecha re-codifica cada tensor editado al tipo que usa el base, con la matriz de importancia de unsloth; los tensores Q8_0 no editados salieron byte-idénticos y los K-quant quedaron dentro del 0,5% del error ponderado del base. La tabla de embeddings por capa (unos 11 GB) se mantiene en el layout dividido de unsloth para poder leerse desde disco con mmap en lugar de mantenerla en memoria. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset del modelo original.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo thinking (se menciona `--reasoning-budget` y el conteo de rechazos con thinking off/on).
- Generación de código (medida de throughput específica para código).
- Tool calling / function calling: 16/16 llamadas correctas en la prueba del autor.
- Capacidades de visión (pipeline image-text-to-text, proyector mmproj-BF16.gguf, "vision check: pass").
- Recuperación de información en contexto largo: 32/32 needles en 60k tokens.
- Decodificación especulativa mediante cabeza MTP (hasta 3 tokens draft configurable).
- Soporte de múltiples slots paralelos (`--parallel 2`) para servir peticiones concurrentes.
- Modelo "uncensored": responde a peticiones que el base rechazaría (0/32 rechazos frente a 19/32 del original con thinking off).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente conversacional local sin filtros: para entornos de investigación donde se necesita estudiar el comportamiento del modelo ante prompts límite sin que los rechazos interfieran; el autor mide 0/32 rechazos frente a 19/32 del base.
- Generación de código en pipelines de desarrollo: con tool calling verificado (16/16) y un throughput de 87 tok/s en código con dos tokens draft, es apto para autocompletado y generación de parches en local.
- Análisis de documentos largos con visión: la ventana de 60k tokens verificada con needles y el proyector de visión permiten procesar PDFs escaneados o capturas junto con texto extenso.
- Agentes multi-paso con llamadas a herramientas: la combinación de tool calling fiable y decodificación especulativa reduce la latencia en bucles de agente.
- Servicio de inferencia con concurrencia moderada: con `--parallel 2`, una petición corta durante una respuesta larga termina en 8-11 s en lugar de esperar 16,7 s en cola, útil para chats con varios usuarios.
- Investigación sobre alineación y censura: permite comparar el comportamiento del modelo editado frente al original en las mismas condiciones, con métricas de rechazo y calidad de recuperación.
- Despliegue en hardware de una sola máquina de 128 GB: cabe completo con mmap y KV cache de ~32 KiB por token, sin necesidad de clúster.

## Benchmarks y rendimiento

Mediciones del autor en NVIDIA GB10 (DGX Spark, 128 GB) con llama.cpp b13129, comparando este fichero con el de unsloth sin editar:

| Metrica | Este fichero | Unsloth (sin editar) |
|---|---|---|
| Rechazos en 32 prompts límite (thinking off / on) | 0 / 0 | 19 / 6 |
| Needles en 60k tokens de contexto | 32/32 | 32/32 |
| Tool calls | 16/16 | 16/16 |
| Vision check | pass | pass |
| Decode código (tok/s, 2 tokens draft) | 87 | 89 |
| Decode prosa (tok/s, 2 tokens draft) | 61 | 62 |
| Decode explicación (tok/s, 2 tokens draft) | 75 | 72 |
| Decode chat (tok/s, 2 tokens draft) | 63 | 63 |

Otras mediciones sobre este fichero en la misma máquina:

| Configuración | Código | Prosa | Explicación | Chat |
|---|---|---|---|---|
| 1 token draft (tok/s) | 78 | 67 | 72 | 68 |
| 2 tokens draft (tok/s) | 88 | 63 | 77 | 66 |
| 3 tokens draft (tok/s) | 96 | 54 | 76 | 63 |

- KV cache en q8_0: ~25% más lento en contexto profundo (62 frente a 81 tok/s a 62k) con dos tokens draft.
- Memoria de KV cache: ~32 KiB por token.
- No medido en Apple Metal.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero principal ocupa 24.719.106.144 bytes (~24,7 GB); el repo completo son 36,2 GB. Con mmap y lazy loading, la tabla de embeddings de ~11 GB se lee desde disco, por lo que el pico de memoria en RAM/VRAM es menor que el tamaño total.
- GPU recomendadas: medida en NVIDIA GB10 (DGX Spark, 128 GB). Para GPU discretas se requiere capacidad agregada de VRAM/RAM suficiente para los ~25 GB del modelo más KV cache (~32 KiB/token); no se han publicado mediciones en A100, H100 ni RTX 4090.
- Consumer GPU: no confirmado. Un modelo de ~25 GB en Q4 no cabe en GPUs de 24 GB sin offload parcial a RAM del sistema; no hay datos medidos para esas configuraciones.
- Opciones de despliegue: llama.cpp b12977 o superior (medido en b13129) mediante `llama-server`, con `--mmproj` para visión y `--model-draft` con `--spec-type draft-mtp` para decodificación especulativa. No se mencionan vLLM, TGI ni Ollama.
- Throughput: 61-96 tok/s según tipo de contenido y número de tokens draft (ver tabla de benchmarks).
- Latencia con concurrencia: con `--parallel 2`, peticiones cortas durante respuestas largas terminan en 8-11 s; las respuestas concurrentes decodifican un 15-30% más lento.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este fichero (mecha-factory) | 56.376.690.560 | 60k+ verificado | Apache 2.0 | GGUF UD-Q4_K_XL | Sin rechazos, visión, MTP |
| unsloth/Qwen4-35B-A3B-GGUF | mismo base | mismo base | Apache 2.0 | GGUF UD-Q4_K_XL | Con rechazos (19/32), sin editar |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | mismo base | mismo base | no disponible | safetensors / GGUF propio | Edición de rechazos original |
| Qwen/Qwen4-35B-A3B | mismo base | no disponible | Apache 2.0 | safetensors | Modelo original de Alibaba |

No se dispone de datos de benchmarks estandarizados (MMLU, HumanEval, GSM8K) para ninguno de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: responde a peticiones que el base rechazaría. La responsabilidad de uso recae en el operador; no es apto para aplicaciones de cara al público sin moderación externa.
- La edición de rechazos no elimina sesgos ni mejora la veracidad: solo modifica la tendencia a rechazar. El riesgo de alucinación es el del modelo base, no medido en la información disponible.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe más allá de lo que herede del base.
- Longitud máxima de contexto no declarada explícitamente; solo se verificó recuperación de needles en 60k tokens.
- Requiere llama.cpp b12977 o superior; versiones anteriores pueden no cargar el layout dividido ni la cabeza MTP.
- Sin mediciones en Apple Metal ni en GPUs consumer de 24 GB; el rendimiento en esas configuraciones es desconocido.
- El KV cache en q8_0 degrada el rendimiento (~25% más lento en contexto profundo) con dos tokens draft.
- La licencia Apache 2.0 se hereda del base, pero el uso comercial de un modelo descensurado puede incumplir términos de servicio de plataformas o normativa local; verificar antes de desplegar.
- El fichero 00002 es una copia byte a byte de unsloth renombrada; cualquier actualización de unsloth no se refleja automáticamente.

## Enlaces

- Hugging Face: https://huggingface.co/mecha-factory/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Checkpoint descensurado: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- GGUF de OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- Script de edición: https://github.com/ljchang/mecha/blob/main/scripts/qwen4-uncensor-graft.py
- Runtime mecha: https://github.com/ljchang/mecha
- OpenUncensored: https://openuncensored.com
