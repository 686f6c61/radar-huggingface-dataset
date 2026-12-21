# kaitchup/Qwen4-35B-A3B-suisui-GGUF

## Resumen

Qwen4-35B-A3B-suisui-GGUF es una cuantizacion GGUF de precision mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario kaitchup. El objetivo declarado es ofrecer una version del modelo que quepa en 24 GB de VRAM en GPU para su uso con llama.cpp y kaiLLM, manteniendo una fidelidad alta respecto al modelo original en BF16. La cuantizacion restringe todas las matrices 2D a los formatos nativos rapidos de GGML (`Q4_0`, `Q4_K`, `Q8_0`, `F16`), evitando codebooks IQ mas lentos, y ajusta escalas y capas densas de extremo a extremo contra BF16.

El modelo base es un Qwen4 de 35B de parametros totales con arquitectura Mixture-of-Experts (A3B indica aproximadamente 3B de parametros activos por token), lo que permite una inferencia mucho mas rapida que un modelo denso de 35B. El checkpoint Q4_K_XL ocupa 23,91 GB en GPU (excluyendo el `token_embd` en BF16, el MTP y la tabla Engram), lo que lo hace viable en GPUs de 24 GB como la RTX 4090 o la RTX 3090.

La relevancia de esta publicacion radica en que demuestra que es posible ejecutar un modelo MoE de 35B con contexto de hasta 262.144 tokens en hardware de consumo, con una perdida de calidad minima respecto a BF16 (GPQA Diamond de 87,4 frente a 86,9 del modelo original, dentro del ruido estadistico). El autor proporciona evaluaciones detalladas con KL@10 y EAR@10 sobre 12,6 millones de tokens en siete idiomas naturales y cinco lenguajes de programacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con MTP (multi-token prediction) y tabla Engram (n-gram) |
| Parametros totales | 56.376.690.560 (metadatos Hub); el nombre comercial indica 35B |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun el nombre del modelo) |
| Longitud de contexto | 262.144 tokens (segun la evaluacion del autor) |
| Tipos de cuantizacion | Formatos nativos GGML: `Q4_0`, `Q4_K`, `Q8_0`, `F16`; checkpoint principal Q4_K_XL; tabla Engram en `IQ4_NL` (intercambiable por `Q5_1`, `Q8_0`, `BF16`) |
| Idiomas soportados | No disponible en metadatos; evaluado en siete idiomas naturales y cinco lenguajes de programacion |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (layout de dos shards de Unsloth), con `mmproj-BF16.gguf` para vision y MTP opcional separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con aproximadamente 3B de parametros activos por token sobre un total de 56,4B parametros en pesos. Incluye componentes adicionales: un modulo MTP (multi-token prediction) para decodificacion especulativa, una tabla Engram (n-gram) de 11,52 GB en `IQ4_NL` que actua como memoria de n-gramas, y un codificador de vision (`mmproj-BF16.gguf`, 0,90 GB) que habilita capacidades multimodales.

La cuantizacion suisui aplica precision mixta por capa: cada matriz 2D se restringe a formatos GGML nativos rapidos (`Q4_0`, `Q4_K`, `Q8_0`, `F16`), con escalas y capas densas ajustadas de extremo a extremo contra BF16. El `token_embd.weight` (1,02 GB) se mantiene sin cuantizar en BF16 y se excluye del objetivo de 24 GB en GPU, pudiendo descargarse a CPU mediante `-ot token_embd.weight=CPU` en llama.cpp. El checkpoint se empaqueta en dos shards: el shard 1 incluye el `token_embd` en BF16 y el MTP `Q8_0` integrado (0,92 GB); el shard 2 incluye la tabla Engram `IQ4_NL` de Unsloth (11,52 GB). El autor no detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento avanzado (evaluado con `xhigh` reasoning effort en GPQA Diamond).
- Generacion de codigo, incluyendo codigo de generacion de vóxeles 3D (`voxel-dev`) y coding agentico (`hc2-L`).
- Razonamiento matematico y resolucion de problemas complejos.
- Capacidades multimodales de vision mediante el codificador `mmproj-BF16.gguf` separado.
- Decodificacion especulativa mediante MTP (multi-token prediction) integrado o como drafter independiente (`mtp-Qwen4-35B-A3B-Q8_0.gguf`, 2,01 GB).
- Memoria de n-gramas mediante tabla Engram, intercambiable entre precisiones.
- Soporte multilingue: evaluado en siete idiomas naturales.
- Compatible con endpoints (tag `endpoints_compatible`) y con llama.cpp y kaiLLM.

## Casos de uso

- Despliegue local en GPU de consumo: el checkpoint Q4_K_XL ocupa 23,91 GB en GPU, por lo que puede ejecutarse en una RTX 4090 o RTX 3090 de 24 GB con llama.cpp, manteniendo contexto de hasta 262.144 tokens y calidad cercana a BF16 (GPQA Diamond 87,4 frente a 86,9).
- Razonamiento de largo contexto: la ventana de 262.144 tokens permite procesar documentos extensos, bases de codigo completas o conversaciones multi-turno largas sin truncamiento, adecuado para analisis de repositorios o revision de contratos.
- Generacion de codigo en produccion: el modelo muestra buen rendimiento en coding agentico (`hc2-L` EAR@10 de 92,66%) y generacion de codigo 3D (`voxel-dev` EAR@10 de 95,65%), util en pipelines de CI/CD y asistentes de programacion.
- Asistente conversacional con vision: el codificador `mmproj-BF16.gguf` habilita entrada de imagenes, permitiendo casos como analisis de capturas, diagramas o documentos escaneados en un asistente local.
- Investigacion en cuantizacion: el autor publica evaluaciones detalladas (KL@10, EAR@10, GPQA Diamond) sobre 12,6 millones de tokens, lo que convierte este checkpoint en referencia para estudiar el compromiso tamano-fidelidad en modelos MoE.
- Servicio de inferencia de bajo coste: al ser un MoE con ~3B activos, el throughput por token es mucho mayor que un denso de 35B, adecuado para servir peticiones concurrentes en una sola GPU de 24 GB.
- Decodificacion especulativa: el MTP integrado o el drafter separado permiten acelerar la generacion en llama.cpp, reduciendo la latencia en aplicaciones interactivas.

## Benchmarks y rendimiento

Datos de evaluacion publicados por el autor (evaluacion held-out con KV cache BF16 y `engram-BF16`; GPQA Diamond con 396 muestras, `xhigh` reasoning effort, contexto de 262.144 tokens, `temperature=1.0, top_p=0.95, top_k=20`, MTP BF16 `K=3`):

| Checkpoint | On-GPU GB | Shard 1 GB (excl. Engram) | `hc2` KL@10 ↓ | `hc2` EAR@10 ↑ | `hc2-L` EAR@10 ↑ | `voxel-dev` EAR@10 ↑ | GPQA Diamond (%) ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| suisui Q4_K_XL | 23,91 | 25,84* | 0,0596 | 93,15% | 92,66% | 95,65% | 87,4 |
| dondon Q5_K_S | 23,98 | 25,00 | 0,0513 | 93,65% | 93,10% | 95,99% | 87,9 |
| dondon Q3_K_S | 15,99 | 17,01 | 0,0942 | 90,76% | 90,12% | 93,88% | 87,6 |
| unsloth UD-Q4_K_XL | 23,83 | 24,72* | 0,0684 | 93,37% | 92,82% | 95,79% | 87,6 |
| unsloth UD-Q2_K_XL | 15,38 | 16,16* | 0,1306 | 89,59% | 88,95% | 93,57% | 86,9 |
| Qwen4-35B-A3B BF16 | 69,11 | 70,13 | — | — | — | — | 86,9 |

El autor indica que suisui Q4_K_XL esta dentro del ruido estadistico respecto a BF16 en GPQA Diamond (+0,5 puntos ± 1,3). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 23,91 GB en GPU para el checkpoint Q4_K_XL (excluyendo `token_embd` en BF16, MTP y tabla Engram). El shard 1 completo ocupa 25,84 GB en disco; el shard 2 (Engram) ocupa 11,52 GB.
- GPU recomendadas: RTX 4090 o RTX 3090 de 24 GB para el checkpoint Q4_K_XL; el `token_embd` puede descargarse a CPU con `-ot token_embd.weight=CPU` en llama.cpp. Para BF16 completo se requieren aproximadamente 69,11 GB en GPU (A100 80GB, H100).
- Cabe en GPU de consumo: si, en GPUs de 24 GB con el checkpoint Q4_K_XL. Existen checkpoints mas pequenos (dondon Q3_K_S de 15,99 GB, unsloth UD-Q2_K_XL de 15,38 GB) para GPUs de 16 GB.
- Opciones de despliegue: llama.cpp y kaiLLM (objetivo declarado); el autor menciona tambien una variante `dokidoki-humming` para kernels nativos de vLLM Humming, y la variante `dondon` para menor KL@10 con formatos GGML estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (GPQA Diamond) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-suisui-GGUF (Q4_K_XL) | 56,4B totales / ~3B activos | 262.144 tokens | 87,4% | Apache 2.0 | Hugging Face (kaitchup) |
| Qwen4-35B-A3B-dondon-GGUF (Q5_K_S) | 56,4B totales / ~3B activos | 262.144 tokens | 87,9% | Apache 2.0 | Hugging Face (kaitchup) |
| Qwen4-35B-A3B-GGUF Unsloth UD-Q4_K_XL | 56,4B totales / ~3B activos | 262.144 tokens | 87,6% | Apache 2.0 | Hugging Face (unsloth) |
| Qwen4-35B-A3B BF16 (original) | 56,4B totales / ~3B activos | 262.144 tokens | 86,9% | Apache 2.0 | Hugging Face (Qwen) |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion disponible no incluye modelos de otros desarrolladores con caracteristicas equivalentes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta en la informacion disponible; el autor recomienda probar el modelo antes de confiar en sus numeros.
- Limitaciones de contexto o idioma: la evaluacion cubre siete idiomas naturales y cinco lenguajes de programacion, pero los idiomas concretos no se detallan en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B debe verificarse por separado.
- La cuantizacion introduce perdida de fidelidad respecto a BF16 (KL@10 de 0,0596 en `hc2`), aunque el autor la considera dentro del ruido estadistico en GPQA Diamond.
- El checkpoint Q4_K_XL excluye el `token_embd` en BF16 del objetivo de 24 GB; para ejecutarlo integramente en GPU se necesita descargarlo a CPU o disponer de mas VRAM.
- Los formatos IQ (codebooks) se evitan deliberadamente por lentitud; si se prioriza menor KL@10 sobre velocidad, el autor recomienda la variante `dondon`.
- El modelo requiere llama.cpp o kaiLLM; la variante `dokidoki-humming` es necesaria para kernels nativos de vLLM Humming.
- Los datos de evaluacion son del propio autor y no han sido replicados de forma independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kaitchup/Qwen4-35B-A3B-suisui-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante dondon: https://huggingface.co/kaitchup/Qwen4-35B-A3B-dondon-GGUF
- Variante dokidoki-humming: https://huggingface.co/kaitchup/Qwen4-35B-A3B-dokidoki-humming
- Modelo relacionado LFM3-1.7B-suisui-GGUF: https://huggingface.co/kaitchup/LFM3-1.7B-suisui-GGUF
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/engram
- llama.cpp: https://github.com/ggml-org/llama.cpp
- kaiLLM: https://github.com/the-kaitchup/kaiLLM
- Comparativa y requisitos de VRAM: https://kaitchup.substack.com/p/qwen4-35b-a3b-gguf-vram-requirements-comparison
- Newsletter del autor: https://kaitchup.substack.com/subscribe
- Paper referenciado (arXiv:2505.22988): https://arxiv.org/abs/2505.22988
- Codificador de vision: https://huggingface.co/kaitchup/Qwen4-35B-A3B-suisui-GGUF/blob/main/mmproj-BF16.gguf
- Drafter MTP: https://huggingface.co/kaitchup/Qwen4-35B-A3B-suisui-GGUF/blob/main/MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf
