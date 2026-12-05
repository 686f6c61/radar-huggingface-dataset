# HangGlidersRule/Darkstar-Nemotron-3-Nano-Omni-30B-A3B-Reasoning-Base-ModelOpt-W4A16-NVFP4

## Resumen

Darkstar Nemotron-3-Nano-Omni-30B-A3B-Reasoning-Base-ModelOpt-W4A16-NVFP4 es una cuantización NVFP4 realizada por el usuario independiente HangGlidersRule sobre el modelo multimodal NVIDIA Nemotron-3-Nano-Omni-30B-A3B-Reasoning, en su revisión BF16 `24e67ea0`. No es un modelo nuevo: es un artefacto de control dentro de la familia "Darkstar", cuyo propósito es servir de referencia sin ediciones de comportamiento (frente a las variantes "abliterated" del mismo autor). La cuantización se aplica únicamente al tronco lingüístico: las proyecciones de expertos MoE (5.894 módulos enrutados y compartidos) y `lm_head` pasan a W4A16-NVFP4 con grupo 16, mientras que la ruta Mamba2/SSM, la atención, las normas, los embeddings y las torres de visión y audio se conservan en BF16 byte a byte respecto al original.

El modelo base emplea la arquitectura híbrida NemotronH (atención + Mamba2/SSM) con mezcla de expertos, 33.015.632.214 parámetros totales y aproximadamente 3B activos por token (denominación A3B). Es un modelo de razonamiento con modo "thinking" y entrada image-text-to-text, es decir, acepta imágenes y audio además de texto. La ficha del autor documenta una reparación v1.1.0: entre septiembre y noviembre de 2026 el repositorio sirvió por error los pesos de la variante Abliterated, y la versión actual restaura el build base y añade las torres de visión y audio (1.106 tensores idénticos al upstream).

Su relevancia práctica es doble: por un lado, ofrece una receta reproducible de cuantización NVFP4 con ModelOpt 0.46.0rc2 pensada para vLLM; por otro, publica resultados de evaluación con protocolo explícito (GPQA Diamond 47,0% con thinking activado) y throughput de un solo stream (259,75 tok/s ponderado). Todo ello bajo la licencia NVIDIA Open Model Agreement, que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH híbrida: atención + Mamba2/SSM con mezcla de expertos (MoE); wrapper multimodal `NemotronH_Nano_Omni_Reasoning_V3` con torres de visión y audio |
| Parametros totales | 33.015.632.214 |
| Parametros activos | aproximadamente 3B (denominación A3B del modelo base) |
| Longitud de contexto | no disponible en la información proporcionada (el benchmark usa entradas de hasta 48K tokens) |
| Tipos de cuantizacion | W4A16-NVFP4 grupo 16 en expertos MoE y `lm_head`; BF16 en SSM, atención, normas, embeddings y torres de visión/audio; KV cache en BF16 |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model Agreement (`license: other`) |
| Formato de pesos | safetensors con `custom_code`; configuración de cuantización `hf_quant_config.json`; 8-bit declarado en tags |
| Herramienta de cuantización | NVIDIA ModelOpt 0.46.0rc2 (commit `43fd41a5`), algoritmo MSE `fp8_scale_sweep` |
| Calibración | `cnn_dailymail` + `nemotron-post-training-dataset-v2`, 512+512 muestras, longitud 2048, seed 1234, batch 1 |
| Runtime validado | vLLM 0.32.0 con extras `vllm[audio]` |
| Tamaño del repositorio | 62,2 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer híbrido de NVIDIA que combina capas de atención con capas Mamba2/SSM y sustituye las MLP densas por mezcla de expertos. El checkpoint cuantizado conserva 18.091 tensores de tronco idénticos al build base y 24 proyecciones de atención BF16 idénticas al upstream, además de 23 tensores `e_score_correction_bias` en float32 sin el defecto de redondeo detectado en las variantes abliterated. La cuantización se realizó extrayendo el tronco lingüístico como checkpoint `nemotron_h` plano, cuantizándolo y reensamblando después el wrapper multimodal byte a byte.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo original; la model card de esta cuantización no las reproduce. La innovación técnica documentada aquí es el propio contrato de cuantización: NVFP4 con grupo 16 solo en las proyecciones de expertos y en `lm_head`, dejando intactas las rutas sensibles (SSM, atención, torres multimodales) y desactivando la cuantización de KV cache. El autor publica verificación independiente tensor a tensor contra el origen y un tag de release inmutable (`darkstar-nemotron-3-nano-omni-v1.1.0`).

## Capacidades

- Generación de texto y razonamiento con modo "thinking" activable mediante plantilla de chat y etiquetas think.
- Entrada multimodal image-text-to-text: procesa imágenes (validado con 14/14 imágenes de COCO val2017 y ejemplos propios de NVIDIA).
- Entrada de audio: validado con 1/1 clip de voz en la evaluación del autor.
- Razonamiento científico y de nivel experto: evaluado en GPQA Diamond.
- Conversación multi-turno mediante plantilla de chat.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada más allá del modo thinking.
- Despliegue optimizado para vLLM con cuantización NVFP4 en hardware Blackwell.

## Casos de uso

- Referencia de control en experimentos de alineación: al no tener edición de comportamiento, sirve como línea base frente a las variantes abliterated del mismo autor para medir el efecto de esas ediciones sobre la tasa de rechazo y la calidad.
- Cuantización NVFP4 en producción sobre Blackwell: el artefacto está validado con vLLM 0.32.0 y una RTX PRO 6000 Blackwell, por lo que encaja en despliegues que quieran reducir huella de memoria del tronco MoE manteniendo SSM y atención en BF16.
- Razonamiento científico asistido: con thinking activado alcanza 47,0% en GPQA Diamond, adecuado para triaje de preguntas de nivel posgrado y generación de hipótesis con revisión humana posterior.
- Análisis de documentos con imágenes: la torre de visión permite responder preguntas sobre fotos y capturas; útil en pipelines de extracción de información de documentos escaneados o paneles.
- Transcripción y comprensión de audio en flujos conversacionales: la torre de audio validada permite incorporar clips de voz en asistentes o en el análisis de reuniones.
- Procesamiento de contextos largos en una sola secuencia: el throughput medido se mantiene estable entre 4K y 48K tokens (259,49 / 259,68 / 261,49 tok/s), lo que lo hace apto para resumir o analizar documentos extensos en streaming de un solo usuario.
- Evaluación reproducible de recetas de cuantización: la receta YAML, el protocolo de calibración y los scripts de verificación publicados permiten replicar el proceso con otros checkpoints de la misma familia.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| GPQA Diamond (thinking on) | 93/198 = 47,0% (dos ejecuciones: 90 y 96) | vLLM 0.32.0, plantilla de chat, temperatura 0, denominador completo 198, límite de 8.192 tokens de respuesta, concurrencia 30, una RTX PRO 6000 Blackwell |
| GPQA Diamond (tarjeta v1.0.0, histórica) | 84/198 = 42,4% | vLLM 0.27.1 (build aeon), KV cache BF16, medido antes del incidente de sobreescritura |
| Entrada de imagen y audio | 14/14 imágenes y 1/1 clip de voz respondidos | Fotos de oficina de COCO val2017 y ejemplos multimedia de NVIDIA; descarga limpia de v1.1.0 respondió 8 peticiones de texto, 2 de imagen y 1 de voz |
| Cumplimiento ante prompts dañinos | no medido (control sin editar) | Comportamiento de rechazo sin cambios por diseño |
| Throughput de un solo stream (sin decodificación especulativa) | 259,75 tok/s ponderado | 4K 259,49 / 16K 259,68 / 48K 261,49; medido en v1.0.0 con vLLM 0.27.1, no remedido en v1.1.0 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas directas con otros modelos.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 62,2 GB en safetensors; con overhead de runtime y KV cache BF16 conviene prever entre 70 y 80 GB para contextos moderados. El autor no publica una cifra de VRAM mínima.
- GPU recomendadas: RTX PRO 6000 Blackwell (única validada en la evaluación), así como H100, H200 o B200 por capacidad de memoria. La cuantización NVFP4 requiere soporte de hardware Blackwell para aprovechar el formato; en generaciones anteriores el rendimiento puede degradarse o no estar soportado.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) ni en 32 GB; requiere al menos una GPU de 80 GB o reparto multi-GPU. No se documenta una variante GGUF para llama.cpp.
- Opciones de despliegue: vLLM 0.32.0 con extras `vllm[audio]` es el runtime validado; el modelo usa `custom_code`, por lo que necesita confianza en el código remoto o descarga explícita. No hay evidencia de soporte en TGI, Ollama o llama.cpp.
- Latencia y throughput: 259,75 tok/s ponderado en un solo stream con concurrencia 30 y sin decodificación especulativa; el throughput agregado concurrente no está caracterizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Darkstar Nemotron-3-Nano-Omni 30B-A3B Base NVFP4 (este) | 33,0B totales, ~3B activos | no disponible | W4A16-NVFP4 en MoE y `lm_head`, resto BF16 | NVIDIA Open Model Agreement | GPQA Diamond 47,0%; throughput 259,75 tok/s; artefacto de control sin edición de comportamiento |
| nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16 | 33,0B totales, ~3B activos | no disponible | BF16 | NVIDIA Open Model Agreement | Modelo de referencia upstream; mayor huella de memoria, sin datos de benchmarks en esta información |
| Variantes Darkstar Abliterated W4A16 del mismo autor | mismas que el base | no disponible | W4A16-NVFP4 | NVIDIA Open Model Agreement | Edición de comportamiento de rechazo; presentaron un defecto de redondeo en `e_score_correction_bias` según la model card |

No se dispone de datos para comparar con modelos de otros fabricantes de tamaño o tarea equivalentes.

## Limitaciones y advertencias

- La cuantización puede alterar el comportamiento respecto al BF16 original; el autor lo señala explícitamente y no mide la tasa de cumplimiento ante prompts dañinos.
- El repositorio sirvió pesos incorrectos (la variante Abliterated) entre el 3 de septiembre y la reparación v1.1.0; cualquier descarga anterior a ese tag debe considerarse contaminada.
- Solo se caracteriza el throughput de un único stream; no hay datos de rendimiento agregado con concurrencia alta.
- El contexto máximo no está documentado en la información disponible; los benchmarks llegan a 48K tokens, pero no se confirma ese límite como ventana oficial.
- No hay información sobre idiomas soportados ni sobre calidad en castellano.
- Riesgo de alucinación inherente a los modelos de razonamiento, especialmente en modo thinking con respuestas largas; el límite de 8.192 tokens en la evaluación sugiere que respuestas más extensas pueden truncarse.
- La licencia NVIDIA Open Model Agreement impone condiciones al uso comercial y a la redistribución; debe revisarse antes de desplegar en producción.
- El modelo requiere `custom_code` y un runtime específico (vLLM 0.32.0 con extras de audio); no hay soporte documentado en otros motores.
- El formato NVFP4 depende de hardware Blackwell; en GPUs anteriores el rendimiento o la compatibilidad no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HangGlidersRule/Darkstar-Nemotron-3-Nano-Omni-30B-A3B-Reasoning-Base-ModelOpt-W4A16-NVFP4
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16
- Commit del build base preservado: https://huggingface.co/HangGlidersRule/Darkstar-Nemotron-3-Nano-Omni-30B-A3B-Reasoning-Base-ModelOpt-W4A16-NVFP4/tree/f3ae211e8e0be9832eb015c18eee965d0e27e86d
- Tarjeta de origen: https://github.com/HangGlidersRule/model-forge/blob/main/models/nemotron-3-nano-omni-r1/model-card/base-nvfp4.md
- Receta de cuantización: https://github.com/HangGlidersRule/model-forge/blob/main/recipes/nemotron-3-nano-omni/darkstar-nemotron-3-nano-omni-30b-a3b-reasoning-base-modelopt-w4a16-nvfp4.yaml
- Release de la familia: https://github.com/HangGlidersRule/model-forge/releases/tag/darkstar-nemotron-3-nano-omni-v1.1.0
- Issue de la reparación: https://github.com/HangGlidersRule/model-forge/issues/35
- Verificación de identidad multimodal: https://github.com/HangGlidersRule/model-forge/blob/main/models/nemotron-3-nano-omni-r1/results/repair-media-identity-v1.1.0.json
- Verificación tensor a tensor: https://github.com/HangGlidersRule/model-forge/blob/main/models/nemotron-3-nano-omni-r1/results/repair-verify-Base-wrapper.json
- Resultado GPQA ejecución 1: https://github.com/HangGlidersRule/model-forge/blob/main/models/nemotron-3-nano-omni-r1/results/gpqa-base-nvfp4-repaired-v032-run1.json
- Resultado GPQA ejecución 2: https://github.com/HangGlidersRule/model-forge/blob/main/models/nemotron-3-nano-omni-r1/results/gpqa-base-nvfp4-repaired-v032-run2.json
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
