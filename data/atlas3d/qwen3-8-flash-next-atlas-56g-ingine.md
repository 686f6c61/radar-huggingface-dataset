# Atlas3D/Qwen3.8-Flash-Next-atlas-56g-ingine

## Resumen

Qwen3.8-Flash-Next-atlas-56g-ingine es un checkpoint cuantizado y empaquetado por Atlas 3D a partir del modelo Qwen3.8-Flash-Next (177B parámetros totales) de Alibaba Qwen, concretamente derivado de la versión GGUF `UD-Q6_K_XL` publicada por unsloth. Se trata de un modelo de solo texto con arquitectura Mixture-of-Experts (`qwen4exp`, 48 capas, 512 expertos con top-10 y Hyper-Connections de 4 vías) en formato safetensors de precisión mixta denominado `atlas-56g`, diseñado específicamente para el runtime `atlas-ingine` de Atlas3DSS.

El objetivo del empaquetado es comprimir el checkpoint original de 158 GB a 59,22 GB de pesos en GPU (más 28,80 GB de shards PLE solo en host, mapeados en memoria) manteniendo la paridad de forward-pass de 48 capas frente al `UD-Q6_K_XL` dequantizado en FP32 (coseno 0,97220816, top-1 `' Paris'`). El repositorio ocupa 88,04 GB en 144 archivos: 49 shards de pesos GPU y 81 shards NVFP4 de Per-Layer Embedding que no consumen VRAM.

Es relevante ahora porque propone ejecutar un MoE de 177B en una única GPU de 24-32 GB mediante `TieredExpertCache` (medido en una V100-PCIE-32GB con 4,43 GiB de pesos densos y 25,28 GiB de caché de expertos) o en 80-96 GB con `AllResident`. No obstante, el propio autor advierte que no es compatible con `transformers`, `vLLM`, `llama.cpp` ni `sglang`, y que la mayoría de métricas de calidad (benchmarks, perplejidad, tool-calling, retención de contexto largo) están sin medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts `qwen4exp`, 48 capas, 512 expertos / top-10, Hyper-Connections de 4 vías |
| Parametros totales | 177B (según el autor; recuento de parámetros sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192-262144 (rango citado en la model card; retención no medida) |
| Tipos de cuantizacion | `atlas-56g`: NVFP4 (MoE frontera L0-1, L46-47; token_embd/output; PLE en host), ATLAS3 3,5 b/w (MoE núcleo L2-45), FP8 (proyecciones densas) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (`license: other`) |
| Formato de pesos | safetensors (144 archivos, 88,04 GB; 49 shards GPU + 81 shards PLE host) |
| Modelo base | Qwen/Qwen3.8-Flash-Next (vía unsloth/Qwen3.8-Flash-Next-GGUF `UD-Q6_K_XL`) |
| Libreria / runtime | atlas-ingine (`qwen4exp-cuda`, `INGINE_TP_SIZE=1`) |
| Huella en disco | 81,99 GiB / 88,04 GB |

## Arquitectura y entrenamiento

El modelo es un transformer Mixture-of-Experts de 48 capas con 512 expertos y enrutamiento top-10, más Hyper-Connections de 4 vías, identificado en la model card como arquitectura `qwen4exp`. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO: esos datos pertenecen al modelo base Qwen3.8-Flash-Next y no se reproducen aquí.

La innovación técnica destacable es la cuantización elástica de precisión mixta `atlas-56g`, que asigna formatos distintos por capa (NVFP4 en frontera, ATLAS3 de 3,5 bits por peso en el núcleo MoE, FP8 en proyecciones densas) y separa los Per-Layer Embeddings en 81 shards NVFP4 mapeados desde RAM del host sin ocupar VRAM. El proceso de cuantización se realizó con `tools/quantize_elastic_qwen4exp.py` del repositorio `Atlas3DSS/atlas-ingine` sobre la revisión `766911a6b7369840a91dbcd95f9f997acaab6cd6` de `UD-Q6_K_XL` (158 GB). El autor reporta una variante experimental `atlas-42g` (ATLAS2 de 2,5 bits sin ponderar) que desplazaba el top-1 en sondas factuales y fue descartada. La verificación se apoya en un manifiesto (`atlas_elastic_manifest.json`, digest `6be6f0b4ea6a5d031a22ed6c0fdbeedbf6bf6a7643f9e993964f34519d27ee0f`) y en `SHA256SUMS` sobre 142 archivos.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y conocimiento factual heredados del modelo base Qwen3.8-Flash-Next, aunque la calidad tras cuantización no está medida con benchmarks.
- Capacidad multilingüe: no disponible (los idiomas del modelo no se declaran).
- Tool calling / function calling: no verificado; la model card lo lista explícitamente como no medido.
- Soporte de agentes y razonamiento multi-paso: no verificado.
- Capacidades multimodales: no. El `mmproj` de visión está excluido; es un modelo de solo texto.
- Contexto largo: el rango 8192-262144 se cita, pero la retención no está medida.
- Modo thinking: no disponible en la información proporcionada.
- Ejecución en una sola GPU con caché jerárquica de expertos (`TieredExpertCache`) o residente completo (`AllResident`).

## Casos de uso

- Inferencia de un MoE de 177B en hardware de gama alta de consumo o estación de trabajo: con `TieredExpertCache` el modelo cabe en una V100-PCIE-32GB (medido) y se dimensiona para GPUs de 24 GB, lo que permite experimentar con un modelo de escala 177B sin clúster multi-GPU.
- Despliegue en servidor de 80-96 GB con `AllResident`: los 59,22 GB de pesos GPU más KV cache y buffers caben en A100/H100 de 80 GB o GPUs Blackwell de 96 GB, ofreciendo un endpoint OpenAI-compatible mediante `ingine-serve`.
- Investigación en cuantización de MoE: el checkpoint sirve como caso de estudio reproducible de cuantización elástica por capas (NVFP4/ATLAS3/FP8) con manifiesto y checksums verificables.
- Evaluación de paridad numérica: útil para comparar forward-passes frente al `UD-Q6_K_XL` dequantizado en FP32 (coseno 0,9722, top-1 `' Paris'`) en pipelines de validación de cuantizadores.
- Prototipado de asistentes conversacionales de solo texto en entornos controlados donde se acepte el runtime `atlas-ingine` y no se requiera tool calling ni visión.
- Benchmarking de rendimiento de decodificación en GPUs Volta: el autor midió 6,12 tok/s (re-verificado a 6,06 tok/s) en decodificación greedy de 8 tokens con caché caliente, dato útil como referencia para optimizar el runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos medidos por el autor son de paridad numérica y velocidad en una V100-PCIE-32GB:

| Metrica | Valor |
|---|---|
| Coseno vs `UD-Q6_K_XL` FP32 (48 capas) | 0,97220816 |
| Top-1 en sonda factual | `' Paris'` (id 11751) |
| max_abs / rmse | 2,9486 / 0,5951 |
| Decodificacion greedy 8 tokens (cache caliente) | 6,12 tok/s (re-verificado 6,06 tok/s) |
| Smoke test HTTP | `"The capital of France is Paris."` |

Benchmarks de calidad (MMLU, HumanEval, GSM8K, perplejidad), tool-calling, seguridad y retención de contexto largo: no disponibles.

## Requisitos de hardware

- VRAM medida: V100-PCIE-32GB (`sm_70`) con `TieredExpertCache`: 4,43 GiB de pesos densos + 25,28 GiB de caché de expertos (9.819 slots).
- VRAM dimensionada (sin medir sobre el 177B real): GPU de 24 GB con `TieredExpertCache` o GPU de 80-96 GB con `AllResident` (55,15 GiB / 59,22 GB de pesos GPU más KV cache y buffers).
- RAM de host: >= 28,80 GB (26,82 GiB) para los 81 shards NVFP4 de PLE mapeados en memoria, más margen para el sistema operativo y el runtime.
- Almacenamiento: ~88,04 GB (81,99 GiB) de disco.
- GPU recomendadas: V100-32GB (medida), A100/H100 80 GB y Blackwell 96 GB (dimensionadas, sin medir); builds para `sm_86`, `sm_89`, `sm_120a` y `sm_70` vía CMake (`-DCMAKE_CUDA_ARCHITECTURES="86;89;120a"` o preset `legacy-fp16` en CUDA 12.9).
- No cabe en GPUs de consumo de 8-16 GB según los requisitos declarados; el mínimo dimensionado es 24 GB.
- Opciones de despliegue: exclusivamente `Atlas3DSS/atlas-ingine` (`ingine-serve`, `ingine-bench`, `INGINE_TP_SIZE=1`). No compatible con `transformers`, `vLLM`, `llama.cpp` ni `sglang`.
- Latencia y throughput: 6,12 tok/s en decodificación greedy de 8 tokens con caché caliente en V100-32GB; throughput en frío, prefill de prompts largos y velocidad en `AllResident` sobre 80-96 GB: no medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-atlas-56g-ingine | 177B MoE (sin verificar) | 8192-262144 (no medido) | Paridad coseno 0,9722 vs UD-Q6_K_XL; 6,12 tok/s en V100-32GB | qwen-community-1.0 | Hugging Face, solo runtime atlas-ingine |
| Qwen/Qwen3.8-Flash-Next (base) | 177B MoE | no disponible | no disponible | qwen-community-1.0 | Hugging Face, ecosistema estándar |
| unsloth/Qwen3.8-Flash-Next-GGUF (`UD-Q6_K_XL`) | 177B MoE (158 GB) | no disponible | no disponible | qwen-community-1.0 | Hugging Face, GGUF (llama.cpp) |
| Variante experimental `atlas-42g` | 177B MoE | no disponible | Descartada: desplazaba el top-1 en sondas factuales | qwen-community-1.0 | Retenida por el autor |

No se dispone de datos de benchmarks comparativos entre estas variantes ni frente a otros MoE de escala similar.

## Limitaciones y advertencias

- No es compatible con `transformers`, `vLLM`, `llama.cpp` ni `sglang`; requiere compilar y usar `atlas-ingine`, lo que limita drásticamente su integración en stacks existentes.
- No soporta paralelismo tensorial multi-GPU (`INGINE_TP_SIZE > 1`).
- No es multimodal: el `mmproj` de visión está excluido.
- La mayoría de métricas de calidad están sin medir: benchmarks generales, perplejidad, tool-calling, comportamiento de seguridad/rechazo, retención de contexto largo (8192-262144) y distancia respecto a los pesos sin cuantizar de Qwen3.8-Flash-Next.
- El autor declara `certifies_zero_unknowns: false`: las mediciones reales cubren solo V100-PCIE-32GB con `TieredExpertCache`; `AllResident` en SM120a/80-96 GB, `TieredExpertCache` en 24 GB, ejecuciones en SM86/SM89/SM90, throughput en caché fría y prefill de prompts largos no están medidos.
- El recuento de parámetros (177B) no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir de él.
- Riesgo de alucinación y sesgos: no evaluados tras la cuantización; la variante `atlas-42g` ya mostró degradación del top-1 en sondas factuales, lo que indica sensibilidad de la cuantización agresiva a hechos concretos.
- Idiomas soportados no declarados; no se garantiza cobertura multilingüe.
- Licencia `qwen-community-1.0` (`other`): conviene revisar los términos del archivo `LICENSE` antes de uso comercial.
- El script de inicio rápido clona la rama `main` de `atlas-ingine` sin fijar revisión, lo que introduce riesgo de reproducibilidad.
- El repositorio ocupa 88 GB y exige >= 28,80 GB de RAM de host además de la VRAM, lo que puede ser un cuello de botella en estaciones de trabajo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atlas3D/Qwen3.8-Flash-Next-atlas-56g-ingine
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF de origen: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Repositorio del runtime: https://github.com/Atlas3DSS/atlas-ingine
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
