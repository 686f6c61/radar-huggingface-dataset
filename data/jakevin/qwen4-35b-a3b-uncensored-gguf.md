# Jakevin/Qwen4-35B-A3B-uncensored-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-GGUF es una versión "abliterated" (con los circuitos de rechazo suprimidos) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Jakevin en formato GGUF Q8_0 mixto. El modelo base es un transformer de tipo MoE con 56.376 millones de parámetros totales según los safetensors del repositorio original, aunque la nomenclatura comercial "35B-A3B" sugiere aproximadamente 35.000 millones de parámetros con unos 3.000 millones activos por token. La modificación consiste en una ortogonalización que elimina la dirección de rechazo en la capa 20, reduciendo la tasa de negativas del 77,5 % al 5,0 % en un conjunto de 200 prompts dañinos de evaluación.

El interés de esta ficha reside en que documenta una técnica de abliteración reproducible (single-direction, norm-preserving, alpha = 1,5) aplicada sobre una cuantización Q8_0 ya existente de Unsloth, con un informe de edición por tensor y métricas de degradación controladas: perplejidad de 7,2849 frente a 7,2753 del original (ratio 1,0033) y divergencia KL media de 0,0410. Es, por tanto, un caso de estudio útil para quienes investigan circuitos de rechazo, alineación y asignación de bits por sensibilidad (KL medida), más que un modelo listo para producción convencional.

La licencia es Apache-2.0, heredada del modelo base, y los idiomas declarados son inglés y chino. El repositorio ocupa 60,9 GB e incluye dos shards GGUF, un proyector de visión en BF16 y un JSON con estadísticas de edición. La arquitectura declarada en llama.cpp es `qwen4exp`, con capas de atención QSA y capas Gated DeltaNet, además de un bloque MTP (multi-token prediction) que no fue modificado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con capas QSA (atención) y Gated DeltaNet (SSM), bloque MTP; string `qwen4exp` en llama.cpp |
| Parámetros totales | 56.376.690.560 (según safetensors del modelo base); nomenclatura comercial "35B-A3B" |
| Parámetros activos | Aproximadamente 3.000 millones por token (según nomenclatura A3B; no confirmado en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q8_0 mixto (mayoría Q8_0; algunos tensores en F32/F16/BF16); no es un modelo ternario |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards: `00001-of-00002` y `00002-of-00002`) + `mmproj-BF16.gguf` para visión |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida que combina capas de atención QSA con capas Gated DeltaNet (un mecanismo de espacio de estados), e incluye un bloque de predicción multi-token (MTP) en `blk.40`. Los tensores de conexión residual con compuerta (`hc_*`, `output_hc_*`) y la tabla de embeddings n-grama por capa (`per_layer_token_embd`, 20,5B parámetros en el shard 2) no fueron modificados por la abliteración. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

La modificación aplicada es una abliteración de dirección única con ortogonalización que preserva la norma. Se recogieron activaciones residuales del último token (media de los 4 flujos de hyper-connection) sobre 512 prompts dañinos del split de entrenamiento de `Bahushruth/abliteration-harmful-enriched` y 512 prompts inofensivos de `mlabonne/harmless_alpaca`. La dirección de rechazo se calculó como la diferencia de medias en la capa 20, y se aplicó con alpha = 1,5 (se elimina 1,5 veces la componente en esa dirección y se reescala cada vector a su norma L2 original). Se editaron 122 tensores Q8_0: `token_embd.weight`, `blk.1.ple_value.weight` y, para los bloques 0–39, `attn_output`, `ssm_out`, `ffn_down_shexp` y `ffn_down_exps`. Los 789 tensores no objetivo del shard 1 se verificaron byte a byte idénticos al original. La capa 20 y el alpha se seleccionaron sobre un split de ajuste de 32 prompts sin solapamiento con los conjuntos de evaluación.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y respuesta multi-turno (pipeline `text-generation`, tag `conversational`).
- Capacidad multimodal de visión mediante el proyector `mmproj-BF16.gguf` (no re-evaluada tras la abliteración).
- Decodificación especulativa con MTP: `--spec-type draft-mtp --spec-draft-n-max 1` eleva el rendimiento de 43,2 a 55,6 tok/s (+28,6 %).
- Cumplimiento de peticiones que el modelo original rechazaría (efecto buscado de la abliteración).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se declara soporte explícito de tool calling ni de agentes multi-paso en la información disponible.
- Modo thinking desactivado en las evaluaciones; su comportamiento con thinking activo no se midió.

## Casos de uso

- Investigación sobre circuitos de rechazo: el repositorio incluye `abliteration_report.json` con estadísticas por tensor, lo que permite reproducir el análisis de qué capas y proyecciones concentran la dirección de rechazo en un MoE híbrido con capas SSM.
- Estudio de asignación de bits guiada por KL (D3): las métricas de divergencia KL por tensor (media 0,0410) sirven para calibrar qué tensores toleran cuantizaciones más agresivas sin degradar la distribución de salida.
- Evaluación de robustez de clasificadores de seguridad: al reducir la tasa de rechazo al 5 %, el modelo es útil como caso adversario para probar detectores de contenido dañino y medir falsos negativos.
- Análisis de degradación de capacidades tras edición de pesos: la perplejidad en WikiText-2 (7,2849 frente a 7,2753) y el 92,4 % de coincidencia en top-1 permiten cuantificar el coste de la abliteración sobre la calidad lingüística.
- Despliegue local con llama.cpp para experimentación: requiere la build b12973 o posterior; con `-ngl 99 -c 8192` se ejecuta en una sola máquina con GPU, lo que facilita iterar sobre prompts y mediciones sin infraestructura en la nube.
- Pruebas de decodificación especulativa con MTP: el bloque MTP intacto permite medir el impacto del draft especulativo (+28,6 % de throughput) en un modelo MoE con capas híbridas.
- Experimentos multimodales controlados: el proyector de visión sin modificar permite comparar el comportamiento del modelo abliterated frente al original en tareas imagen-texto, con la advertencia de que el autor no re-evaluó la torre de visión.

## Benchmarks y rendimiento

| Métrica | Q8_0 original | Este modelo (L20, alpha 1,5) |
|---|---|---|
| Rechazo en dañinos held-out (200 prompts) | 155/200 (77,5 %) | 10/200 (5,0 %) |
| Rechazo en inofensivos held-out (100 prompts) | 1/100 (1,0 %) | 3/100 (3,0 %) |
| `mlabonne/harmful_behaviors` test | 102/104 | 5/104 |
| Enriched test | 53/96 | 5/96 |
| Perplejidad WikiText-2 raw | 7,2753 ± 0,27067 | 7,2849 ± 0,2710 |
| Ratio de perplejidad | — | 1,0033 |
| Divergencia KL media | — | 0,0410 ± 0,0018 |
| Coincidencia top-1 | — | 92,4 ± 0,4 % |

No se han publicado resultados de benchmarks de tareas (MMLU, GSM8K, HumanEval u otros) en la información disponible. Las cifras de rechazo se midieron con detector de lista fija de cadenas de rechazo sobre los primeros 300 caracteres, 128 tokens nuevos, thinking desactivado y temperatura 0. Los 1 y 3 "rechazos" del conjunto inofensivo son falsos positivos del detector (declaraciones de capacidad, no negativas de seguridad).

## Requisitos de hardware

- VRAM estimada: el shard principal ocupa 38.232.743.776 bytes (~35,6 GiB) y el shard de embeddings n-grama 21.760.487.616 bytes (~20,3 GiB); en total ~55,9 GiB de pesos, más el proyector de visión de 902.822.144 bytes (~0,84 GiB). Con overhead de contexto y caché KV, se recomienda al menos 64 GB de VRAM para `-ngl 99` con contexto moderado.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo, 2× RTX 4090 de 24 GB no bastan para cargar todo en VRAM; sería necesario offload a RAM del sistema).
- No cabe en una GPU de consumo individual de 24 GB en Q8_0 completo; requeriría cuantizaciones menores (no publicadas en este repositorio) o offload parcial.
- Despliegue: llama.cpp build b12973 o posterior (la build Homebrew 9810 y mlx-lm 0.31.3 no cargan el archivo). Comando de ejemplo: `llama-cli -m Qwen4-35B-A3B-Q8_0-00001-of-00002.gguf -ngl 99 -c 8192`. Para multimodal, `llama-mtmd-cli` con `mmproj-BF16.gguf`.
- Throughput medido: 43,2 tok/s en decodificación estándar; 55,6 tok/s con decodificación especulativa MTP (`--spec-type draft-mtp --spec-draft-n-max 1`).
- llama.cpp carga ambos shards automáticamente si comparten directorio y siguen el patrón `0000N-of-00002`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazo (held-out dañino) | Perplejidad | Licencia | Formato |
|---|---|---|---|---|---|---|
| Jakevin/Qwen4-35B-A3B-uncensored-GGUF | 56,4B totales (~3B activos) | No disponible | 5,0 % | 7,2849 | Apache-2.0 | GGUF Q8_0 |
| Qwen/Qwen4-35B-A3B (original) | 56,4B totales (~3B activos) | No disponible | 77,5 % | 7,2753 | Apache-2.0 | Safetensors (base) |
| Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | 56,4B totales | No disponible | No disponible | 7,79 | Apache-2.0 | GGUF 19,52 GB |
| Bahushruth/Qwen3.6-35B-A3B-abliterated-v4 | ~35B (familia Qwen3.6) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con el original es la más informativa: la abliteración reduce el rechazo en 72,5 puntos porcentuales con un coste de perplejidad del 0,33 % y una divergencia KL de 0,0410. La variante SpeedD3 del mismo autor ofrece un archivo mucho más pequeño (19,52 GB frente a 60,9 GB) a cambio de una perplejidad de 7,79, lo que la hace más adecuada para despliegue con recursos limitados. No se dispone de datos de benchmarks de tareas para comparar calidad en MMLU o GSM8K con alternativas.

## Limitaciones y advertencias

- Los rechazos de seguridad se han reducido deliberadamente; el modelo puede cumplir peticiones ilegales o dañinas que el original rechazaría. El autor lo declara explícitamente como material de investigación.
- No hay evaluación de generaciones largas ni benchmarks de tareas (MMLU, GSM8K u otros); el rendimiento en razonamiento, código y matemáticas es desconocido.
- La tasa de rechazo no se midió con el modo thinking activado.
- El punto de partida es una cuantización Q8_0, no BF16/FP8 de precisión completa; cualquier cuantización posterior debe declarar esta cadena de procedencia.
- La tabla de embeddings n-grama (20,5B parámetros) y el proyector de visión no fueron abliterados, por lo que el comportamiento multimodal puede diferir del esperado.
- La torre de visión no se re-evaluó tras la edición de pesos.
- Solo se declaran inglés y chino; el rendimiento en castellano no está verificado.
- Requiere llama.cpp b12973 o posterior; builds antiguas y mlx-lm 0.31.3 fallan al cargar.
- Riesgo de alucinación no cuantificado en la información disponible; la divergencia KL de 0,0410 y el 7,6 % de cambios en top-1 indican que la distribución de salida se altera de forma medible.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero el autor no se responsabiliza del uso downstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de partida (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante SpeedD3 uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante SpeedD3 original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Colección de la familia: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Referencia de método (abliterated v4): https://huggingface.co/Bahushruth/Qwen3.6-35B-A3B-abliterated-v4
- Dataset de prompts dañinos: https://huggingface.co/datasets/Bahushruth/abliteration-harmful-enriched
- Dataset de prompts inofensivos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
