# Doubleword/GLM-5.3-NVFP4-FP8Attn

## Resumen

Doubleword/GLM-5.3-NVFP4-FP8Attn es un checkpoint de precisión mixta del modelo GLM-5.3 de Z.ai, empaquetado por Doubleword para su uso nativo en vLLM sobre hardware Blackwell de NVIDIA. El modelo combina expertos enrutados del MoE en NVFP4 (grupo de 16) con atención en bloques FP8 de 128×128, indexer DSA y expertos compartidos también en FP8, eliminando la necesidad de parches personalizados en el cargador de vLLM. Con 753.329.940.480 parámetros totales y un repositorio de 448,3 GB, se posiciona como una alternativa más ligera y rápida que el checkpoint NVFP4 original de NVIDIA (464,5 GB), liberando aproximadamente 16 GiB de HBM3e por GPU.

La relevancia de esta ficha radica en que el modelo mantiene la fidelidad del original byte a byte (sin recuantización) mientras mejora métricas de serving: mayor capacidad de caché KV para contexto de 1M tokens, menor latencia entre tokens (ITL) y mayor throughput por GPU. Está pensado para despliegues de producción en clústeres con GPUs B300, no para inferencia en hardware de consumo.

La arquitectura es un transformer MoE con atención dispersa (DSA), cuantización mixta ModelOpt y soporte de decodificación especulativa DFlash. El contexto máximo verificado es de 1.048.576 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa (glm_moe_dsa) y capas MTP |
| Parametros totales | 753.329.940.480 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (verificado con needle-in-a-haystack a 905K) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, grupo 16), FP8 block 128×128 (atención, indexer, expertos compartidos), FP8 (MLP denso capas 0–2), BF16/FP32 (embeddings, lm_head, norms, router, MTP) |
| Idiomas soportados | no disponible |
| Licencia | glm-5.3 (other) + NVIDIA Open Model Agreement |
| Formato de pesos | safetensors (50 shards, 448.268.714.768 bytes) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con atención dispersa DSA, distribuido en 78 capas más una capa MTP (multi-token prediction) en la posición 78. Las capas 3–77 contienen los expertos enrutados cuantizados en NVFP4; las capas 0–2 usan un MLP denso en FP8. La atención, el indexer DSA (matriz `wq_b`) y los expertos compartidos se almacenan en FP8 con bloques de 128×128, sumando 636 matrices de peso. Embeddings, `lm_head`, normas, router `gate`, `eh_proj`, `indexer.wk`, `indexer.weights_proj`, `indexer.k_norm`, `e_score_correction_bias` y la capa MTP 78 permanecen en BF16/FP32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card del checkpoint cuantizado no los detalla. La innovación técnica destacable es el empaquetado nativo en formato `modelopt_mixed` de vLLM: las escalas block-FP8 se almacenan como `<prefix>.weight_scale` en float32 con forma `[cdiv(out, 128), 1, in // 128, 1]`, compatible con `ModelOptMixedPrecisionConfig` / `KFp8Block128` (`DeepGemmFp8BlockScaledMMKernel` y BMM FP8 MLA de copia cero para `W_UK`/`W_UV`). El checkpoint también soporta decodificación especulativa DFlash con K=7.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline text-generation).
- Razonamiento multi-paso y contexto extremadamente largo (hasta 1M tokens verificado).
- Capacidad de mezcla de expertos con enrutamiento disperso, orientada a eficiencia en inferencia.
- Decodificación especulativa DFlash (K=7) para acelerar la generación.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Serving de conversaciones de contexto largo: el modelo permite mantener hasta 1M tokens de contexto con caché KV en FP8, lo que habilita asistentes que retienen historiales extensos o documentación completa sin truncar. Verificado con needle-in-a-haystack a 905K tokens.
- Despliegue en clústeres Blackwell B300: al requerir cero parches en el cargador de vLLM, se puede arrancar directamente con la configuración `modelopt_mixed`, reduciendo el tiempo de puesta en producción y el mantenimiento de forks.
- Inferencia de alto throughput en producción: con configuraciones 4P+4D y DFlash K=7, ofrece hasta 35,5 tokens/s por usuario y 441,1 tokens/s de salida por GPU a C=64, adecuado para APIs de generación a escala.
- Procesamiento de documentos masivos: la ventana de 1M tokens permite analizar contratos, informes o bases de código completas en una sola pasada, con caché KV eficiente en memoria.
- Pipelines de agentes con razonamiento extendido: la capa MTP y la decodificación especulativa reducen la latencia en cadenas de razonamiento largas, útil para agentes que encadenan múltiples llamadas.
- Evaluación comparativa de precisión mixta: sirve como referencia para medir el impacto de NVFP4+FP8 frente a BF16 en tareas de fidelidad (Top-1 match del 92,58% frente a producción), útil en investigación de cuantización.
- Sustitución del checkpoint NVFP4 de NVIDIA en infraestructuras existentes: al liberar ~16 GiB por GPU, permite aumentar el tamaño de lote o la longitud de contexto en el mismo hardware.

## Benchmarks y rendimiento

Resultados verificados en 8×B300 con configuración 4P+4D y DFlash K=7 (`--kv-cache-dtype fp8 --max-model-len 1048576 --gpu-memory-utilization 0.92`):

| Métrica | nvidia/GLM-5.3-NVFP4 (BF16 Attn) | Doubleword/GLM-5.3-NVFP4-FP8Attn | Delta |
|---|---:|---:|---:|
| Top-1 match emparejado 256 pasos vs prod | 90,62% | 92,58% | +1,96% |
| KL teacher-forced emparejado 256 pasos | 0,0616 | 0,0766 | Paridad ajustada |
| Capacidad caché KV por GPU decode | 1,64× ctx 1M | 1,90× ctx 1M (1,997M tok/GPU) | +16% |
| C=1 ITL / tok/s/usuario (out/GPU) | 3,53 ms / 283,1 (28,1) | 3,33 ms / 300,0 (35,5) | +6,0% ITL / +26% tput |
| C=4 ITL / tok/s/usuario (out/GPU) | 4,87 ms / 205,3 (83,3) | 4,50 ms / 222,1 (88,8) | +8,2% ITL / +6,6% tput |
| C=8 ITL / tok/s/usuario (out/GPU) | 5,86 ms / 170,8 (130,3) | 5,69 ms / 175,8 (134,0) | +2,9% ITL / +2,8% tput |
| C=64 ITL / tok/s/usuario (out/GPU) | 9,96 ms / 100,4 (411,4) | 9,71 ms / 103,0 (441,1) | +2,6% ITL / +7,2% tput |
| Needle-in-a-haystack 905K tokens | PASS | PASS (0,7 s en caché) | Contexto 1M verificado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo ocupa 448,27 GB; en la configuración verificada se usa 8×B300 con `--gpu-memory-utilization 0.92`, lo que implica aproximadamente 56 GB de pesos por GPU más caché KV y activaciones.
- GPU recomendadas: NVIDIA B300 (Blackwell) en configuraciones 4P+4D o 8×B300; no se ha verificado en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no. El tamaño del checkpoint (448 GB) y la necesidad de NVFP4 nativo (Blackwell) lo impiden.
- Opciones de despliegue: vLLM con formato nativo `modelopt_mixed` (sin parches), decodificación especulativa DFlash K=7, caché KV en FP8. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: ITL de 3,33 ms a C=1 y 9,71 ms a C=64; throughput de salida por GPU de 35,5 tok/s a C=1 y 441,1 tok/s a C=64.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Doubleword/GLM-5.3-NVFP4-FP8Attn | 753,3B | 1.048.576 | NVFP4 + FP8 block | glm-5.3 + NVIDIA OMA | Hugging Face |
| nvidia/GLM-5.3-NVFP4 | no disponible | no disponible | NVFP4 (BF16 Attn) | NVIDIA OMA | Hugging Face |
| zai-org/GLM-5.3 | no disponible | no disponible | BF16 | glm-5.3 | Hugging Face |

La comparativa con modelos de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Requiere hardware Blackwell (B300) para aprovechar NVFP4; no es desplegable en GPUs anteriores sin conversión.
- El checkpoint está empaquetado para vLLM nativo; otros motores de inferencia no están verificados.
- La licencia glm-5.3 y el NVIDIA Open Model Agreement imponen restricciones que deben revisarse antes de uso comercial; no se detallan los términos exactos en la información disponible.
- Los benchmarks publicados son de fidelidad y serving frente al checkpoint NVFP4 de NVIDIA, no evaluaciones de calidad en tareas (MMLU, HumanEval, GSM8K); no se puede inferir calidad absoluta.
- El KL teacher-forced es ligeramente superior (0,0766 frente a 0,0616), lo que indica una pequeña divergencia de distribución respecto al original, aunque dentro de paridad ajustada.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- El tamaño del repositorio (448,3 GB) exige almacenamiento y ancho de banda considerables para descarga y carga en clúster.

## Enlaces

- Hugging Face: https://huggingface.co/Doubleword/GLM-5.3-NVFP4-FP8Attn
- Modelo base NVFP4: https://huggingface.co/nvidia/GLM-5.3-NVFP4
- Modelo base original: https://huggingface.co/zai-org/GLM-5.3
- Checkpoint DFlash usado en benchmarks: https://huggingface.co/modal-labs/GLM-5.3-NVFP4-DFlash
- Licencia: LICENSE en el repositorio de Hugging Face
