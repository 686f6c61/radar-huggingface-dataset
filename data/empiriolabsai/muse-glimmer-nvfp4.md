# empiriolabsai/Muse-Glimmer-NVFP4

## Resumen

Muse Glimmer NVFP4 es un checkpoint cuantizado del modelo multimodal Muse Glimmer 30B, desarrollado originalmente por RadixArk a partir del export en bf16 `meta-models/Muse-Glimmer-30B`. Esta version aplica la receta de cuantizacion mixta propietaria del vendedor (`fp_awq`, `MIXED_PRECISION`) para reducir el peso de 52 GiB en bf16 a 18,34 GiB, manteniendo las capas mas sensibles en mayor precision. El repositorio aqui referenciado es un espejo sin modificaciones del original publicado por RadixArk.

El modelo resuelve el problema del despliegue de un LLM de 30B en hardware de gama alta de consumo: con 18,34 GiB de pesos puede servirse en una unica RTX 5090 de 32 GB, algo imposible con el export bf16. Esta empaquetado especificamente para SGLang mediante un fork con soporte para la arquitectura Muse Glimmer, e incluye soporte para decodificacion especulativa mediante el draft model DFlash.

La relevancia actual radica en que combina cuantizacion de precision mixta (NVFP4 + MXFP8), un formato emergente en GPUs Blackwell, con un pipeline de serving optimizado. El modelo base tiene 52 capas, hidden size 6656, 32 cabezas Q y 2 KV (GQA), y un vocabulario de 202.048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Muse Glimmer), 52 capas, hidden 6656, 32 Q / 2 KV heads (GQA) |
| Parametros totales | 18.100.386.304 (~18,1B en pesos del checkpoint cuantizado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1, grupo 16) en la mayoria de proyecciones; MXFP8 (E4M3, grupo 32) en `v_proj`, `down_proj`, `lm_head`; normas en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (segun el archivo LICENSE del repositorio original) |
| Formato de pesos | Safetensors, 5 shards, 18,34 GiB; configuracion en `hf_quant_config.json` con `quant_algo: MIXED_PRECISION` |

## Arquitectura y entrenamiento

El modelo base Muse Glimmer 30B es un transformer decoder-only con 52 capas, dimension oculta de 6656, atencion con 32 cabezas de query y 2 de key/value (GQA), y un vocabulario de 202.048 tokens. El export bf16 incluye una torre de vision, si bien este checkpoint cuantizado no la incorpora: la model card recomienda explicitamente el serving solo de texto (`--language-model-only`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica principal de este checkpoint es la receta de cuantizacion mixta `fp_awq` del vendedor: NVFP4 (formato de 4 bits con escala por grupo de 16) en la mayoria de proyecciones y MXFP8 (8 bits, grupo 32) en las capas de mayor sensibilidad (`v_proj`, `down_proj`, `lm_head`), dejando las normas en bf16. El empaquetado se realiza con `convert_fp_awq_to_hf.py` del fork de SGLang. Ademas, el modelo soporta decodificacion especulativa mediante el draft model DFlash con block size 5, y expone parsers de razonamiento (`--reasoning-parser muse`) y de tool calling (`--tool-call-parser muse`) en SGLang.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con parser de razonamiento dedicado (`muse`) en SGLang, lo que sugiere soporte de modo de razonamiento estructurado mediante etiquetas think.
- Tool calling / function calling, con parser dedicado y soporte de llamadas paralelas a herramientas (la model card advierte que anadir `<|eom|>` como EOS rompe el tool calling paralelo).
- Capacidades multimodales (image-text-to-text) presentes en el modelo base, aunque la torre de vision no se incluye en este checkpoint cuantizado; el serving recomendado es solo texto.
- Decodificacion especulativa compatible con el draft model DFlash para acelerar la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Serving de un LLM de 30B en una unica RTX 5090: con 18,34 GiB de pesos, el modelo cabe en 32 GB de VRAM, permitiendo desplegar un modelo grande en hardware de consumo sin infraestructura de datacenter.
- Asistentes conversacionales multi-turno: el modelo esta disenado para dialogos conversacionales y su serving con SGLang permite gestionar sesiones concurrentes con KV cache gestionado por el servidor.
- Agentes con tool calling: el parser `muse` de SGLang y el soporte de llamadas paralelas a herramientas permiten integrar el modelo en pipelines de agentes que invocan APIs externas o funciones de negocio.
- Razonamiento estructurado: el parser de razonamiento permite separar el proceso de pensamiento de la respuesta final, util para tareas de analisis o generacion de codigo donde se quiere auditar el razonamiento.
- Despliegue en dispositivos con memoria unificada (DGX Spark / GB10): la model card documenta configuraciones especificas (`--mem-fraction-static 0.40`) para evitar OOM en este tipo de hardware, lo que lo hace apto para prototipado en estaciones de trabajo compactas.
- Generacion de codigo en produccion: el modelo base es un LLM de proposito general de 30B; con tool calling y serving via SGLang puede integrarse en pipelines de CI/CD para revision o generacion de codigo, aunque no hay benchmarks publicados que confirmen su calidad en esta tarea.
- Aceleracion de inferencia con decodificacion especulativa: combinado con DFlash, el throughput medido sube de 12,1 a 36,4 tok/s en batch 1, lo que lo hace util para aplicaciones interactivas de baja latencia.

## Benchmarks y rendimiento

La model card solo publica mediciones de throughput en 1x DGX Spark (GB10) con SGLang, 1024 tokens de entrada / 1024 de salida, greedy:

| Batch size | Output tok/s (NVFP4) | vs objetivo bf16 | + DFlash (sim acc=5) |
|---:|---:|---:|---:|
| 1 | 12,1 | 2,7x | 36,4 |
| 4 | 47,7 | 2,7x | 156,2 |
| 8 | 92,2 | 2,6x | 300,7 |

Notas de la model card: el decode esta limitado por memoria, por lo que la aceleracion sigue la reduccion de pesos de 52 a 18 GiB. En GB10 el prefill cuantizado es mas lento que bf16 con batch >= 4 (~650 vs ~1500 tok/s de entrada), por lo que las cargas con mucho prefill deben medirse. La correccion se verifico con pruebas de humo (aritmetica greedy y generacion con stop tokens correctos); la suite completa de precision esta pendiente.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 18,34 GiB de pesos; cabe en una RTX 5090 de 32 GB segun la model card. El export bf16 (52 GiB) no cabe en esa GPU.
- GPU recomendadas: RTX 5090 (32 GB) para serving en consumo; DGX Spark / GB10 (memoria unificada) con `--mem-fraction-static 0.40` (0,38 con DFlash) para evitar OOM durante la carga.
- Opciones de despliegue: SGLang con el fork que incluye soporte de Muse Glimmer (PR sgl-project/sglang#34262, model support PR #3) hasta que se fusione upstream. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Decodificacion especulativa: opcional con `RadixArk/Muse-Glimmer-DFLASH` y `--speculative-dflash-block-size 5`.
- Latencia y throughput: ver tabla de benchmarks (12,1 tok/s en batch 1 sin DFlash, 36,4 con DFlash en GB10).
- Parametros de muestreo recomendados: temperatura 0,95, top_p 1,0.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks de calidad ni especificaciones de modelos alternativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La torre de vision no esta incluida en este checkpoint cuantizado; el serving recomendado es solo texto (`--language-model-only`). No debe usarse para tareas de imagen.
- La suite completa de precision esta pendiente: solo se han verificado pruebas de humo de correccion. El impacto de la cuantizacion NVFP4/MXFP8 en la calidad no esta cuantificado.
- El prefill cuantizado es mas lento que bf16 en GB10 con batch >= 4 (~650 vs ~1500 tok/s de entrada); las cargas con mucho prefill pueden no beneficiarse.
- Requiere un fork de SGLang no fusionado upstream; la disponibilidad futura del soporte depende de que el PR se integre.
- En DGX Spark / GB10 es imprescindible usar `--mem-fraction-static 0.40` (0,38 con DFlash); fracciones mayores pueden provocar OOM de la maquina durante la carga.
- No anadir `<|eom|>` (200007) como token EOS: rompe el tool calling paralelo. `generation_config.json` ya incluye los stops correctos.
- Licencia Apache 2.0 segun el repositorio original, pero el campo de licencia del Hub figura como no disponible; conviene verificar el archivo LICENSE antes de uso comercial.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo.
- Este repositorio es un espejo sin modificaciones del original de RadixArk; el credito y el mantenimiento corresponden al autor original.

## Enlaces

- Repositorio espejo: https://huggingface.co/empiriolabsai/Muse-Glimmer-NVFP4
- Repositorio original: https://huggingface.co/RadixArk/Muse-Glimmer-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Draft model para decodificacion especulativa: https://huggingface.co/RadixArk/Muse-Glimmer-DFLASH
- PR de soporte en SGLang: https://github.com/sgl-project/sglang/pull/34262
