# naiss-se/hemma-inkling-2-mini-v0.7

## Resumen

`naiss-se/hemma-inkling-2-mini-v0.7` es un modelo de razonamiento post-entrenado en sueco por NAISS (National Academic Infrastructure for Supercomputing in Sweden), construido sobre `thinkingmachines/Inkling-2-Mini`. El modelo base tiene 26,4B parametros totales con aproximadamente 5,4B de computo activo efectivo mediante capas en bucle de tres pasadas (`inkling2_loop`), y esta especializado en tareas del sector publico sueco, derecho administrativo (*förvaltningsrätt*) y estadisticas oficiales de Kolada y SCB.

El post-entrenamiento se realizo en el superordenador Berzelius (NVIDIA H200) mediante RL verificable (GRPO/RLVR) con un filtro multiplicativo de pureza lexica sueca. Esta version v0.7 se exporta en formato nativo NVFP4/MXFP8 de un solo shard (~19,5 GB), con 176 tensores MoE expert congelados en NVFP4/MXFP8 y 1.068 pesos BF16 de atencion/LLM entrenados, lo que permite servirlo directamente en vLLM y en Macs Apple Silicon de 32 GB o mas.

Es relevante porque demuestra un flujo completo de post-entrenamiento por RL verificable sobre un modelo MoE cuantizado nativamente, orientado a un idioma de recursos medios como el sueco, con evaluaciones especificas del dominio (EuroEval sueco, datos abiertos municipales, derecho administrativo) y despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle de tres pasadas (`inkling2_loop`) |
| Parametros totales | 26,4B (segun model card del autor) |
| Parametros activos | ~5,4B de computo activo efectivo |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM) |
| Tipos de cuantizacion | NVFP4/MXFP8 nativo (8-bit) para tensores MoE expert; BF16 para pesos de atencion/LLM; cuantizacion adicional no disponible |
| Idiomas soportados | Sueco (sv), ingles (en) |
| Licencia | Hereda la licencia y terminos de `thinkingmachines/Inkling-2-Mini` (no especificada en la ficha) |
| Formato de pesos | Safetensors (shard unico nativo NVFP4/MXFP8 + `hf_quant_config.json`) |

## Arquitectura y entrenamiento

El modelo es una variante MoE del transformer `Inkling-2-Mini`, con 26,4B parametros totales y ~5,4B activos por token gracias a un esquema de capas en bucle de tres pasadas. Los 176 tensores de expertos MoE se mantienen congelados en formato NVFP4/MXFP8 nativo, mientras que los 1.068 pesos restantes de atencion y capas LLM se entrenan en BF16 y se fusionan con adaptadores LoRA (`q_proj`, `k_proj`, `v_proj`, `o_proj`) reensamblados de forma bit-exacta.

El post-entrenamiento parte del checkpoint `hemma-inkling-2-mini-v0.6` (`checkpoint-150`) y continua con GRPO on-policy durante 10 horas en una NVIDIA H200. Los entornos RLVR verificables incluyen derecho administrativo sueco (FL/KL/PBL/OSL y jurisprudencia HFD/RA), estadisticas de Kolada v3 y SCB PxWebAPI 2.0, tareas de abstención en tool-use con respuesta en JSON en ingles pero texto limpio en sueco, y tareas curadas del sector publico sueco (`naiss-se/svenska-rl`). Todo ello filtrado por un gate multiplicativo de pureza lexica sueca.

## Capacidades

- Generacion de texto en sueco e ingles, con modo de razonamiento (etiquetas think) parseable mediante `--reasoning-parser inkling` en vLLM.
- Razonamiento multi-paso orientado a tareas administrativas y estadisticas verificables.
- Tool calling y function calling, con comportamiento de abstención calibrado en tareas JSON en ingles.
- Respuestas fundamentadas en datos abiertos municipales y nacionales (Kolada, SCB).
- Comprension lectora en sueco (MultiWikiQA-sv), reconocimiento de entidades (SUC3), correccion gramatical (ScaLA-sv) y conocimiento factual sueco.
- Capacidad de procesar entradas imagen-texto segun los tags del repositorio (`image-text-to-text`), aunque la model card no detalla estas capacidades.
- Soporte multilingue limitado a sueco e ingles.

## Casos de uso

- Atencion al ciudadano en administraciones publicas suecas: el modelo puede mantener conversaciones multi-turno con hasta 32.768 tokens de contexto, respondiendo en sueco puro y con modo de razonamiento activado para justificar decisiones.
- Consultas sobre derecho administrativo sueco: entrenado con verificadores de FL/KL/PBL/OSL y jurisprudencia HFD/RA, puede asistir a gestores en la localizacion de normativa aplicable, siempre con revision humana.
- Analisis de estadisticas municipales y nacionales: integrado con Kolada y SCB PxWebAPI, puede responder preguntas cuantitativas sobre datos abiertos (85,0% exact match en el conjunto `sv-open-data` de 60 items).
- Procesamiento de documentos administrativos con NER: util para extraer entidades en textos suecos (SUC3 micro-F1 67,90) en pipelines de clasificacion o indexado.
- Correccion y revision gramatical de textos suecos: aplicable en herramientas editoriales o de redaccion institucional (ScaLA-sv MCC 60,68).
- Agentes con tool calling en entornos controlados: su comportamiento de abstención en tareas JSON en ingles permite integrarlo en flujos donde debe decidir cuando no responder y devolver texto limpio en sueco.
- Despliegue local en estaciones de trabajo Apple Silicon: al ocupar ~19,5 GB en NVFP4/MXFP8, cabe en Macs de 32 GB o mas mediante `inkling2-mlx` o `llama.cpp`/Ollama compatibles con `inkling2_loop`.

## Benchmarks y rendimiento

| Benchmark | Metrica | Inkling-2-Mini (Base) | hemma v0.5 | hemma v0.7 |
|---|---|---|---|---|
| MultiWikiQA-sv | F1 | 71,02 | 74,22 | 73,46 (EM 57,24) |
| SUC3 (NER) | Micro-F1 (sin misc) | 70,05 | 64,36 | 67,90 |
| ScaLA-sv (gramatica) | MCC | 50,08 | 61,76 | 60,68 (Macro-F1 80,30) |
| Swedish-Facts | MCC | 25,55 | 21,93 | 37,05 (Acc 53,12%) |
| StructProxy (15 sondas) | Compuesto | 60,3% | 63,4% | 66,9% (ADD 100%, Collat 100%) |
| Entropy-Flow KL | D_KL(P_gen || P_human) ↓ | 0,080 | 0,110 | 0,083 |
| sv-open-data (60 items) | Exact Match | — (83,3% en 30) | — (86,7% en 30) | 85,0% (51/60, 100% razonamiento) |

Nota: las cifras de EuroEval sueco de v0.7 provienen de la suite reducida `EuroEval-Quick-SV` de 4 tareas con `--num-iterations 1`, no del benchmark completo de 27 tareas. Las cifras de base y v0.5 corresponden a ejecuciones completas multi-iteracion.

## Requisitos de hardware

- VRAM estimada: ~19,5 GB en el formato nativo NVFP4/MXFP8 del repositorio; el ejemplo de vLLM recomienda `--gpu-memory-utilization 0.88`.
- GPU recomendadas: NVIDIA H200 (usada en entrenamiento); cualquier GPU con al menos ~24 GB de VRAM deberia poder servirlo en el formato nativo.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (por ejemplo RTX 4090) usando el checkpoint NVFP4/MXFP8; no se especifican requisitos para cuantizaciones adicionales.
- Apple Silicon: Macs con 32 GB o mas de memoria unificada mediante `inkling2-mlx` o `llama.cpp`/Ollama con soporte `inkling2_loop`.
- Opciones de despliegue: vLLM (`--trust-remote-code --reasoning-parser inkling --max-model-len 32768`), `inkling2-mlx`, `llama.cpp`, Ollama (builds compatibles).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hemma-inkling-2-mini-v0.7 | 26,4B totales / ~5,4B activos | 32.768 | Hereda la de Inkling-2-Mini | Hugging Face, vLLM, MLX, llama.cpp |
| thinkingmachines/Inkling-2-Mini | 26,4B totales / ~5,4B activos | no disponible | no disponible | Hugging Face |
| hemma-inkling-2-mini-v0.5 | 26,4B totales / ~5,4B activos | no disponible | Hereda la de Inkling-2-Mini | Hugging Face |
| Checkpoints MoE de ~35B (mencionados por el autor como referencia) | ~35B | no disponible | no disponible | no disponible |

El autor indica que v0.7 es competitivo con checkpoints MoE de 35B en comprension lectora sueca y estadisticas abiertas, pero no se aportan nombres ni cifras de esos modelos comparables.

## Limitaciones y advertencias

- Evaluacion parcial: las cifras EuroEval de v0.7 provienen de una suite reducida de 4 tareas con una sola iteracion, lo que introduce mayor varianza que las medias de 10 iteraciones.
- Aritmetica de legibilidad: el modelo falla en el calculo exacto de la formula LIX (MAE de 50,0), pese a acertar el 100% en sondas de dependencias (ADD) y ordenacion alfabetica sueca.
- No es un asesor legal: aunque se entrena con verificadores de derecho administrativo, las salidas requieren revision por profesionales cualificados antes de uso operativo.
- Cobertura linguistica limitada a sueco e ingles; no se garantiza rendimiento en otros idiomas.
- Licencia: hereda la de `thinkingmachines/Inkling-2-Mini`, cuyos terminos no se detallan en la ficha; debe consultarse antes de uso comercial.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modo de razonamiento con etiquetas think puede incrementar el coste computacional en produccion.
- El checkpoint requiere `--trust-remote-code` en vLLM por el tipo de arquitectura `inkling2_loop`.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/hemma-inkling-2-mini-v0.7
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio MLX: https://github.com/thinking-machines-lab/inkling2-mlx
- Dataset RL sueco: `naiss-se/svenska-rl` (referenciado en la model card)
