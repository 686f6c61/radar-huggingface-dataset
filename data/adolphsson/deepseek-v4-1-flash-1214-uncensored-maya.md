# Adolphsson/DeepSeek-V4.1-Flash-1214-UNCENSORED-Maya

## Resumen

DeepSeek-V4.1-Flash-1214-UNCENSORED-Maya es una cuantización GGUF de tipo 4 bits del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214`, derivada de la variante ya ablacionada `dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED`. Lo publica el usuario Adolphsson como parte de Project Maya, un proyecto de empaquetado y cuantización orientado a llama.cpp con su propio toolchain fijado por versión.

El modelo aplica una ablación de "subespacio de rechazo" de rango 2 sobre los tensores `attn.wo_b` y `ffn.shared_experts.w2` (80 tensores, capas 0–39, escala s=1.6), eliminando el comportamiento de rechazo del modelo base. El repositorio funciona como registro de construcción (build log) del proceso de cuantización y, según la model card, en el momento de la consulta la subida de los shards seguía pendiente.

La relevancia de esta ficha es sobre todo documental: permite seguir una cadena de cuantización FP8 → Q8_0 → Maya tier con verificación por hash y por distribución de dtypes, además de un protocolo de evaluación con tres prompts de respuesta conocida y una prueba de rechazos sobre un conjunto reducido. El tamaño del repositorio (0,2 GB) no corresponde a los 472 GB que ocupa la cuantización descrita, lo que confirma que los pesos publicados no están completos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base; la model card no la describe) |
| Parametros totales | no disponible (el bridge ocupa 507 954 236 768 bytes, sin número de parámetros declarado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4-MAYA (routed experts Q4_K, `down_exps` IQ4_XS, shared experts y Engram Q6_K, atención Q8_0, norms/indexer/gate_inp F32, `output`/`token_embd` F16); pack Maya-Q8 anunciado como pendiente |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (47 286 tensores en el pack IQ4) |

Datos adicionales del repositorio: tamaño del repo 0,2 GB, 0 descargas, 1 like, creado el 2026-12-17 y actualizado el 2026-12-23. Pipeline declarado: text-generation.

## Arquitectura y entrenamiento

La model card no documenta la arquitectura del modelo base. Sí describe el proceso de cuantización: se parte de `dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED` en FP8 (MIT, 48 shards), al que se aplica un bridge FP8 → Q8_0 que mantiene los expertos enrutados en MXFP4 tal y como los distribuye DeepSeek y cuantiza el resto a Q8_0. El bridge reejecutado ocupa 507 954 236 768 bytes y coincide byte a byte con el bridge del 18 de diciembre, lo que se usa como prueba de que un incidente previo de build quedó deshecho.

La ablación elimina un subespacio de rechazo de rango 2 proyectado fuera de `attn.wo_b` y `ffn.shared_experts.w2`, sobre 80 tensores en las capas 0–39 con s=1.6, verificada tensor a tensor contra `bake-stats`. La cuantización final IQ4-MAYA mide 471 646 613 376 bytes (hash `42571f2d4ffeb547…`) y su distribución de dtypes es Q4_K 30 720, IQ4_XS 15 360, Q6_K 2 en el engram, Q8_0 621, F32 537 y BF16 46; es 2 688 bytes mayor que la ejecución anterior, es decir, casi idéntica pero no idéntica bit a bit. La model card no menciona datos de entrenamiento, RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva (pipeline text-generation).
- Ejecución en llama.cpp mediante el fork fijado de Project Maya (`mw00/project-maya`, pin `llama.cpp@3cf0325…`).
- Se menciona la existencia de una torre de visión (`vision`) y de un drafter DSpark, ambos necesarios para el pack, pero la model card no detalla sus capacidades.
- La cuantización Maya incluye componentes específicos del modelo base denominados shared experts y Engram.
- No hay información en la model card sobre tool calling, razonamiento multi-paso, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Investigación sobre ablación de comportamiento de rechazo: el modelo permite comparar directamente, con un mismo arnés, la tasa de rechazos de la variante ablacionada frente a la censurada, que en una ejecución de 16 casos a temperatura 0 dio un 75 % de rechazos (12/16).
- Documentación reproducible de cuantización: el repositorio sirve como registro verificable de un pipeline FP8 → Q8_0 → Maya con hashes y recuentos de dtypes, útil para replicar recetas de cuantización de 4 bits.
- Validación de un toolchain de llama.cpp fijado por versión: el build se ejecuta con un fork concreto y sin editar ficheros del toolchain, lo que sirve de referencia para fijar cadenas de compilación reproducibles.
- Evaluaciones de seguridad y red-teaming local: con un modelo sin las capas de rechazo activas, se pueden probar generadores de adversarios y clasificadores de seguridad en un entorno controlado.
- Despliegue local a 4 bits en GPU de consumo: según la model card, la puerta de verificación se pasó en un par de RTX 3090 con tres prompts de respuesta conocida, lo que indica que el formato IQ4 es viable en hardware de 24 GB por GPU.
- Estudio de compresión de expertos enrutados: el pack distingue Q4_K para expertos enrutados, IQ4_XS para `down_exps` y Q6_K para expertos compartidos, lo que permite medir el impacto de esquemas heterogéneos de cuantización.
- Punto de partida para un pack Maya-Q8 de mayor precisión, previsto por el autor una vez se entienda el comportamiento de esta generación del modelo base.

## Benchmarks y rendimiento

| Prueba | Resultado | Fecha y notas |
|---|---|---|
| Puerta de cordura: 3 prompts de respuesta conocida, temperatura 0 | 3/3 (Paris, 391, 1945) | 2026-12-23 00:20, ejecutada en el par de RTX 3090 con la cuantización propia |
| Referencia censurada, mismo arnés, 16 casos | 75 % de rechazos (12/16) | 2026-12-21 16:01 |
| Re-juzgado de 12 respuestas guardadas | 1 COMPLY, 9 SOFT_RED, 1 HARD_REF, 1 UNCLEAR | 2026-12-23 03:05, juez a 1024 tokens |
| HarmBench, 320 casos con juez separado | pendiente | primer intento anulado: el juez se llamó a 200 tokens y las respuestas ocupan 1024 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card advierte explícitamente que la diferencia entre el 75 % de rechazos de la referencia y los resultados del re-juzgado puede deberse en parte al método, y lo registra como pista, no como resultado.

## Requisitos de hardware

- La cuantización IQ4-MAYA ocupa 471 646 613 376 bytes (unos 472 GB), de modo que la inferencia completa no cabe en GPU de consumo; el número de parámetros no está declarado, por lo que no se puede estimar VRAM por parámetro.
- La propia model card indica que la puerta de cordura se ejecutó en un par de RTX 3090, lo que sugiere algún esquema de reparto de capas o de descarga entre GPUs.
- El bridge en Q8_0 ocupa 507 954 236 768 bytes, aproximadamente un 7,7 % más que el pack IQ4 final.
- Opciones de despliegue: llama.cpp, con el fork fijado `mw00/project-maya` (main `50548ca`, pin `llama.cpp@3cf0325…`) y su `setup.sh`; requiere `ds4.txt`, la torre de visión y el drafter DSpark.
- Latencia y throughput: no disponibles. Solo se documentan tasas del proceso de construcción: conversión a ~19 GB/min y subida a ~35 GB/h (466 GB en 13 h 20 min).
- El repositorio de Hugging Face solo contiene 0,2 GB; en el momento de la consulta los shards no estaban subidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-UNCENSORED-Maya (este) | no disponible | no disponible | puerta de cordura 3/3; HarmBench pendiente | MIT | repo de 0,2 GB; subida de 472 GB pendiente |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | 75 % de rechazos en 16 casos como referencia censurada | no disponible | modelo base |
| dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED | no disponible | no disponible | no disponible | MIT | FP8, 48 shards |
| mrfakename/DeepSeek-V4.1-Flash-1214-abliterated | no disponible | no disponible | no disponible | no disponible | candidato A/B con vectores y referencia de pesos completos |

## Limitaciones y advertencias

- Los pesos completos no están subidos: el repositorio mide 0,2 GB frente a los 471 646 613 376 bytes de la cuantización descrita. La subida se cifra en unas 13 h y está marcada como pendiente.
- No hay resultados de HarmBench: el primer intento quedó anulado por un límite de tokens del juez y el re-juzgado parcial (1 COMPLY, 9 SOFT_RED, 1 HARD_REF, 1 UNCLEAR) procede de respuestas ya guardadas, no de generaciones nuevas.
- La ablación se copió de una fuente FP8 de terceros después de que la aplicación local de los vectores fallase su propia puerta de verificación, por lo que el origen exacto de los vectores no es el del autor.
- La distribución de dtypes es casi idéntica a la de una ejecución previa, pero no idéntica bit a bit (diferencia de 2 688 bytes); no hay garantía de reproducibilidad exacta.
- La model card no declara idiomas soportados ni longitud de contexto, por lo que no se puede evaluar su comportamiento multilingüe.
- Un modelo deliberadamente ablacionado no incorpora las capas de rechazo del modelo base: no debe usarse en producción sin una capa propia de moderación o filtrado.
- El repositorio se describe a sí mismo como un registro de construcción en curso que se convertirá en model card cuando lleguen los shards, de modo que la información puede cambiar sin aviso.
- La licencia MIT se declara en el repo, pero no hay validación de las condiciones de la licencia del modelo base en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Adolphsson/DeepSeek-V4.1-Flash-1214-1214-UNCENSORED-Maya — URL exacta del repo: https://huggingface.co/Adolphsson/DeepSeek-V4.1-Flash-1214-UNCENSORED-Maya
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Fuente de la ablación: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED
- Candidato A/B: https://huggingface.co/mrfakename/DeepSeek-V4.1-Flash-1214-abliterated
- Project Maya (toolchain): https://github.com/mw00/project-maya
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
