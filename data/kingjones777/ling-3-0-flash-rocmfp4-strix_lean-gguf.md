# kingjones777/Ling-3.0-flash-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Ling-3.0-flash-ROCmFP4-STRIX_LEAN-GGUF es una cuantización en formato GGUF del modelo inclusionAI/Ling-3.0-flash (versión instruct), publicada por el usuario kingjones777. Se trata de un build de servicio en 4 bits (ftype 106, `Q4_0_ROCMFP4_STRIX_LEAN`) diseñado específicamente para hardware AMD con arquitectura gfx1151, es decir, Ryzen AI Max+ 395 con 128 GB de memoria unificada (plataforma Strix Halo).

La relevancia de esta ficha radica en que no es un GGUF convencional: emplea tipos de tensor ROCmFP4/ROCmFPX que no existen en llama.cpp mainline, por lo que requiere un build específico (Super Roc, o las toolboxes de ROCmFPX). Además, el autor documenta una decisión técnica importante: protege el LM head (`output.weight`) en Q6_K en lugar de dejarlo en 4 bits, ya que el modelo tiene `tie_word_embeddings = false` y una cuantización de 4 bits del head degrada la calidad de forma apreciable.

El modelo base es un MoE de la familia Bailing (arquitectura `bailingmoe3`), con 127.486.405.600 parámetros totales según los metadatos del Hub, 938 tensores, 43 bloques y una ventana de contexto declarada de 262.144 tokens. El repo ocupa 137,8 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailingmoe3` (MoE híbrido con capas KDA y capas de atención completa; 43 bloques, 35 capas KDA y 7 de atención completa) |
| Parametros totales | 127.486.405.600 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (declarada en el GGUF); 131.072 en la configuración de servicio medida |
| Tipos de cuantizacion | GGUF ftype 106 `Q4_0_ROCMFP4_STRIX_LEAN`: cuerpo en 4 bits, embeddings `token_embd.weight` en Q5_K, LM head `output.weight` en Q6_K; 4,28 BPW; 68.136.565.408 bytes |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (938 tensores), generado desde un GGUF BF16 de 255.091.083.232 bytes |
| Modelo base | inclusionAI/Ling-3.0-flash (instruct), commit `42766a814ab117e75e2e61465d5e131b72d931a3` |
| Cabecera MTP | `nextn_predict_layers = 1`, head MTP en `blk.42` |
| sha256 | `cbf2521b08a6dca0bddf386ae418436b87a0569fc23b380ee2abc83cf093abd4` |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `bailingmoe3`, una mezcla de expertos con 43 bloques. Según la documentación del autor, 35 de las 42 capas son capas KDA (atención lineal) y 7 son capas de atención completa, lo que da un esquema híbrido orientado a eficiencia en contexto largo. El modelo incluye una cabeza de predicción multi-token (`nextn_predict_layers = 1`, en `blk.42`), utilizable para decodificación especulativa, aunque en las mediciones publicadas el drafter está desactivado. El checkpoint tiene 127.486.405.600 parámetros totales y `tie_word_embeddings = false`, de modo que `output.weight` es un tensor independiente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card del autor de la cuantización no documenta esos detalles del modelo base.

La innovación técnica de esta publicación concreta está en la receta de cuantización: cuerpo en 4 bits con tipos ROCmFP4, embeddings en Q5_K y head en Q6_K protegido, verificado por nombre exacto de tensor (`output.weight`, evitando coincidencias parciales con `attn_output.weight`). El autor advierte que ftype 106 no protege el head por sí solo: si se reconstruye sin `--output-tensor-type q6_K`, se obtiene un head en 4 bits y un modelo peor con apariencia idéntica. También documenta un parche al conversor para renombrar los tensores de puerta KDA de `blk.N.ssm_f_a`/`ssm_g_a` a `blk.N.ssm_f`/`ssm_g` (35 pares, sin restos `_a`).

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Modo de razonamiento ("thinking") activable por petición mediante `chat_template_kwargs.enable_thinking`; en el comando de ejemplo se sirve desactivado.
- Tool calling / function calling: medido por el autor con resultado de 7/8 en modo required y 7/8 en modo auto.
- Generación de código: medida específica de 41,6 tok/s (media de dos prompts de código).
- Caché de prompt: en el segundo turno se reutilizan 6.972 de 6.996 tokens de prompt.
- Contexto largo: carga verificada de 131.072 tokens en la configuración de servicio.
- Capacidades multilingües: no disponible.
- Visión y audio: no disponible.

## Casos de uso

- Servicio local en Strix Halo: es el caso principal declarado por el autor. En un Ryzen AI Max+ 395 con 128 GB se obtienen 459,1 tok/s de procesamiento de prompt (p1k) y 45,19 tok/s de generación, con carga del modelo en 203 s. Adecuado para un asistente personal o de equipo sin GPU dedicada.
- Asistente de programación en local: con 41,6 tok/s en generación de código y tool calling funcional (7/8), el modelo sirve para autocompletado y refactorización asistida dentro de un IDE o un flujo de terminal, sin salida a la nube.
- Agentes con múltiples pasos: la combinación de tool calling, modo thinking activable por petición y 131.072 tokens de contexto permite orquestar tareas con varias llamadas a herramientas manteniendo el historial completo en contexto.
- Análisis de documentos largos: la ventana de 262.144 tokens declarada (y 131.072 verificados en servicio) permite resumir o consultar contratos, informes o bases de código extensas en una sola pasada, con caché de prompt que evita reprocesar el prefijo en turnos sucesivos.
- Chat multi-turno con historial persistente: la caché de prompt (6.972 de 6.996 tokens reutilizados en el turno 2) hace viable mantener conversaciones largas sin penalización de reprocesamiento.
- Despliegue en infraestructura AMD sin CUDA: al usar tipos ROCmFP4 y el runtime Super Roc, el modelo encaja en entornos donde no hay GPUs NVIDIA y se quiere aprovechar la memoria unificada de un APU de 128 GB.
- Integración vía Lemonade: el autor documenta `lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade` y `lemonade pull Ling-3.0-flash` para desplegarlo como backend compatible con endpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas publicadas son de rendimiento de inferencia, medidas por el autor en un Ryzen AI Max+ 395 con 128 GB y Super Roc 0.20.0, una petición a la vez, el 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 203 s |
| Prompt tok/s (p1k) | 459,1 |
| Prompt tok/s (p8k) | 202,6 |
| Generacion tok/s (p1k) | 45,19 |
| Generacion tok/s (p8k) | 39,79 |
| Generacion de codigo tok/s | 41,6 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cached / prompt tokens) | 6.972 / 6.996 |
| Contexto cargado | 131.072 tokens |
| Drafter | desactivado |
| Decode (medicion del build) | 30,7 t/s (prompt 107,9 t/s) |
| Dry-run a construido | 64.973,85 MiB (4,28 BPW) a +6,242 MiB |

## Requisitos de hardware

- VRAM/memoria: el archivo pesa 68.136.565.408 bytes (aproximadamente 63,5 GiB). Con 131.072 tokens de contexto cargados se necesita bastante más memoria para la caché KV; el autor lo ejecuta en un sistema con 128 GB de memoria unificada.
- GPU objetivo: AMD Ryzen AI Max+ 395 (gfx1151, plataforma Strix Halo). No hay datos de funcionamiento en GPUs NVIDIA ni en otras arquitecturas AMD.
- GPU de consumo: no cabe en GPUs de consumo convencionales de 8-24 GB por el tamaño del archivo y del contexto. El único entorno de consumo documentado es el APU Strix Halo con 128 GB.
- Despliegue: requiere un build de llama.cpp con soporte ROCmFPX (tipos `Q4_0_ROCMFP4_*`, `Q*_0_ROCMFPX*`). El autor usa Super Roc (motor de inferencia local para Strix Halo) y documenta integración con Lemonade. No carga en llama.cpp mainline, Ollama ni LM Studio.
- Latencia y throughput: 203 s de carga, 459,1 tok/s de prompt a p1k, 45,19 tok/s de generación a p1k y 39,79 tok/s a p8k, con una petición concurrente.

## Comparativa con modelos similares

El autor publica tres builds del mismo checkpoint, que no son intercambiables:

| Build | Proposito | Head | Tamano relativo |
|---|---|---|---|
| 106 STRIX_LEAN (esta ficha) | Servicio por defecto; mejor relacion calidad/GB | Q6_K protegido | 68,1 GB |
| Research 106 | Receta de investigación, head sin proteger | 4 bits | Menor |
| Research Q6 AGENT (114) | Máxima fidelidad, 8 bits | Protegido | Mayor y más lento |

No se dispone de datos de modelos alternativos de la misma categoría (mismo tamaño o misma tarea) en la información proporcionada, ni de comparativas de calidad frente a otras cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos de tensor ROCmFP4/ROCmFPX no están en llama.cpp mainline. El modelo no carga en llama.cpp estándar, Ollama ni LM Studio; requiere un build con soporte ROCmFPX.
- Hardware específico: la receta está optimizada para gfx1151 (Ryzen AI Max+ 395). No hay datos de rendimiento ni de corrección en otras GPUs.
- Riesgo de degradación silenciosa: si se reconstruye el GGUF sin `--output-tensor-type q6_K`, el head queda en 4 bits y el modelo empeora sin que el archivo lo delate. El autor lo califica como defecto de calidad real, no de redondeo.
- Dependencia del parche al conversor: los tensores KDA se renombran de `ssm_f_a`/`ssm_g_a` a `ssm_f`/`ssm_g`. Un conversor sin parchear puede producir un GGUF que el runtime no carga correctamente.
- Alucinación y sesgos: no hay información publicada sobre sesgos, tasas de alucinación ni evaluaciones de seguridad del modelo base.
- Idiomas: no se documenta qué idiomas soporta el modelo; no se puede asumir cobertura multilingüe.
- Licencia: MIT, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base inclusionAI/Ling-3.0-flash, ya que esta ficha solo cubre la cuantización.
- Modo thinking: en el comando de servicio de ejemplo está desactivado (`--think off`); hay que activarlo por petición con `chat_template_kwargs.enable_thinking`, lo que implica un coste de latencia adicional si se usa.
- Decodificación especulativa: el head MTP existe (`blk.42`), pero las mediciones publicadas son con el drafter desactivado; no hay cifras de aceleración.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ling-3.0-flash-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
