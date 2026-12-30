# Adolphsson/DeepSeek-V4.1-Flash-1214-UNCENSORED-Maya

## Resumen

DeepSeek-V4.1-Flash-1214-UNCENSORED-Maya es una publicación del usuario Adolphsson que documenta la construcción de una cuantización GGUF del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214`, tomando como punto de partida la versión abliterada `dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED` (FP8, MIT, 48 shards). La abliteración consiste en proyectar fuera un subespacio de rechazo de rango 2 sobre `attn.wo_b` y `ffn.shared_experts.w2` (80 tensores, capas 0 a 39, con s=1,6), lo que elimina la tendencia al rechazo de peticiones.

El repositorio funciona como registro de estado (build log) del proceso: descarga de los 48 shards (555 GB), conversión a un puente de precisión (con el conversor de llama.cpp), cuantización en el tier IQ4-MAYA y empaquetado en 3 archivos con el drafter DSpark y la torre de visión. No es un modelo terminado: la verificación final de calidad (sanity gate) estaba en curso y la subida de los pesos, pendiente. Por su escala, el modelo está pensado para despliegue en clúster, no para consumo doméstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de DeepSeek-V4.1 (referenciada como `DeepseekV41Model` en llama.cpp), con expertos enrutados y expertos compartidos y capa Engram con hashing |
| Parametros totales | No disponible (el shard del puente de precisión pesa 698.846.428.288 B; el modelo original se distribuye en 48 shards por un total de 555 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la fuente menciona las fuentes de KV/indexer en `ds4.txt` y la geometría de candidatos, sin cifra) |
| Tipos de cuantizacion | IQ4-MAYA: Q4_K en expertos enrutados gate/up (80 tensores), IQ4_XS en `down_exps` (40 tensores), Q6_K en `per_layer_token_embd` (1), Q8_0 (337), BF16 (6), F32 (579, incluido `ffn_gate_inp`); `output`/`token_embd` en F16. El puente: F32 571, BF16 352, MXFP4 120 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (pack Maya de 3 archivos); el modelo base se distribuye en FP8 |

## Arquitectura y entrenamiento

El modelo base es `deepseek-ai/DeepSeek-V4.1-Flash-1214`, convertido con el soporte `DeepseekV41Model` de llama.cpp (upstream `8899c497`, que añadió soporte a DeepSeek-V4.1 el 25 de octubre de 2026). La conversión produce un puente de 1.043 tensores (F32 571, BF16 352, MXFP4 120; 698.846.428.288 B con 5,8 MB de relleno final) y la cuantización posterior genera el IQ4-MAYA de 471.804.165.408 B con 1.043 tensores. Los expertos enrutados se mantienen en la geometría original de DeepSeek (MXFP4) durante el puente y se recuantizan a Q4_K e IQ4_XS en el tier final; el cuantizador excluye `ffn_gate_inp` del cuantizado y lo deja en F32.

La modificación respecto al modelo censurado es una abliteración de rango 2: el subespacio de rechazo se proyecta fuera de `attn.wo_b` y de `ffn.shared_experts.w2` en 80 tensores de las capas 0 a 39 con factor s=1,6, verificado tensor a tensor contra `bake-stats`. El empaquetado `maya-ds4` contiene 48.795 tensores en 3 archivos: 47.284 del modelo, 1.245 del drafter DSpark y 266 de la torre de visión; la capa Engram ocupa 2 capas con 24 columnas de hash. No hay datos sobre composición del dataset de entrenamiento ni sobre si el modelo base recibió RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva en formato GGUF compatible con llama.cpp.
- Enrutado de expertos (MoE) con caché mmap o carga en RAM; el pack incluye el drafter DSpark para decodificación especulativa.
- Incluye torre de visión (266 tensores), lo que sugiere capacidad de entrada multimodal de imagen, aunque la model card no describe tareas concretas.
- Capa Engram con 24 columnas de hash por capa, orientada a memoria/recuperación de patrones.
- Modelo abliterado: se elimina la tendencia a rechazar peticiones, verificada parcialmente con un conjunto de prueba de 16 casos en el modelo censurado (75 % de rechazos, 12/16).
- No hay evidencia en la información disponible de soporte de tool calling, function calling ni de modo de razonamiento con etiquetas think.

## Casos de uso

- Evaluación de seguridad y de robustez de la abliteración: el pack sirve para reproducir la comparación entre el modelo censurado y el abliterado sobre el conjunto de prueba de 16 casos y HarmBench, midiendo tasas de conformidad y de rechazo.
- Investigación sobre la dirección de rechazo en modelos de lenguajes: los 80 tensores ablacionados y `bake-stats` permiten estudiar cómo la proyección del subespacio de rechazo afecta a las capas intermedias y a los expertos compartidos.
- Despliegue en clúster con llama.cpp y especulación: el drafter DSpark permite lanzar decodificación especulativa sobre el modelo cuantizado, útil para experimentos de rendimiento con la cadena de Project Maya.
- Generación de texto con visión integrada: la torre de visión de 266 tensores permite probar entradas de imagen en el mismo pack, aunque sin documentación específica de la tarea.
- Base para cuantizaciones alternativas: el puente de precisión de 698,8 GB permite generar otros tiers (Maya-Q8 está previsto) o formatos alternativos sin volver a descargar los 555 GB originales.
- Benchmarking reproducible en hardware de investigación: con una RTX 5090 y 332 GB de RAM como referencia, el pack sirve para caracterizar la latencia de modelos MoE de muy gran escala con mmap de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los datos de rendimiento que sí aparecen son de la puesta en marcha del sanity gate: con expertos en mmap sobre una RTX 5090, 44 tokens de prompt tardaron 248 s y 17 tokens de respuesta tardaron 45 s (0,4 tok/s), respondiendo "Paris" a una pregunta de capital con temperatura 0. La carga con expertos copiados en RAM (283 GB de 332 GB disponibles) se hacía a 92 MB/s (~50 min).

## Requisitos de hardware

- El tier IQ4-MAYA mide 471,8 GB en disco; el puente de precisión, 698,8 GB; los shards FP8 originales, 555 GB.
- Carga de expertos en RAM en el sanity gate: 283 GB, con 332 GB de RAM disponibles; cargando a 92 MB/s tarda unos 50 minutos.
- GPU usada en la prueba: una RTX 5090 con expertos en mmap; con ese modo se obtuvo 0,4 tok/s.
- El pack incluye 48.795 tensores en 3 archivos (modelo, DSpark y visión), por lo que se requiere una máquina con almacenamiento y memoria muy por encima de una estación de consumo.
- Herramientas: llama.cpp parcheado de Project Maya (`mw00/project-maya`, commit `50548ca`, pin `llama.cpp@3cf0325`), con conversor y cuantizador de upstream `8899c497`; compilación nativa con CUDA 13.0 y g++-14.
- No hay datos de throughput estabilizado ni de latencia por token en condiciones de producción.

## Comparativa con modelos similares

| Modelo | Relación | Cuantización | Licencia | Estado |
|---|---|---|---|---|
| `dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED` | Modelo de partida (FP8, 48 shards, ya abliterado) | FP8 | MIT | Publicado |
| `mrfakename/DeepSeek-V4.1-Flash-1214-abliterated` | Candidato A/B alternativo (vectores y referencia en peso completo) | No disponible | No disponible | No disponible |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | Modelo base censurado | Original DeepSeek (MXFP4 en expertos) | No disponible | Referencia de la abliteración |

## Limitaciones y advertencias

- El repositorio es un registro de construcción, no una versión lista para uso: la subida de pesos está pendiente y el sanity gate estaba en ejecución el 29 de diciembre de 2026.
- El puente Q8_0 del 23 de diciembre resultó truncado (faltaban 1.987.403.296 B en 48 tensores de la cola, dentro de la capa 38) y se declaró no utilizable; el puente vigente es el del 28 de diciembre.
- El resultado de HarmBench está pendiente: el primer intento se anuló (el juez se llamó a 200 tokens) y el rejuicio de 12 casos pertenece a una compilación anterior (1 COMPLY / 9 SOFT_RED / 1 HARD_REF / 1 UNCLEAR) y es solo una pista, no un resultado.
- La abliteración elimina controles de rechazo del modelo base; esto implica riesgo de generar contenido dañino o inapropiado sin filtros, y requiere revisión humana y salvaguardas externas en cualquier despliegue.
- La cuantización IQ4-MAYA deja los expertos enrutados en 4 bits (Q4_K e IQ4_XS), lo que puede degradar la precisión frente al modelo FP8 original; no hay evaluación de calidad publicada.
- No hay datos de idiomas soportados ni de comportamiento multilingüe; tampoco de contexto máximo.
- El rendimiento observado con mmap sobre una sola RTX 5090 es de 0,4 tok/s, inviable para uso interactivo.
- El pin de llama.cpp de Project Maya (20 de septiembre de 2026) es anterior al soporte de DeepSeek-V4.1 en llama.cpp (25 de octubre de 2026), por lo que la conversión y cuantización dependen de upstream `8899c497`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Adolphsson/DeepSeek-V4.1-Flash-1214-UNCENSORED-Maya
- Proyecto Maya: https://github.com/mw00/project-maya
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Fuente abliterada: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED
- Candidato A/B: https://huggingface.co/mrfakename/DeepSeek-V4.1-Flash-1214-abliterated
