# kaitchup/Qwen4-35B-A3B-suisui-GGUF

## Resumen

Qwen4-35B-A3B-suisui-GGUF es una cuantizacion GGUF de precision mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario kaitchup. El objetivo declarado es ofrecer una version rapida y de alta fidelidad que quepa en 24 GB de VRAM en GPU para su uso con llama.cpp y kaiLLM, manteniendo cada matriz 2D restringida a formatos nativos rapidos de GGML (`Q4_0`, `Q4_K`, `Q8_0`, `F16`) y sin codebooks IQ mas lentos.

El checkpoint principal, Q4_K_XL, ocupa 23,91 GB en GPU (excluyendo el embedding `token_embd.weight` de 1,02 GB en BF16, la tabla Engram y los pesos MTP) y se distribuye en el formato de dos shards de Unsloth. Segun la evaluacion del autor, el modelo queda dentro del ruido estadistico respecto al BF16 original en GPQA Diamond (+0,5 puntos ± 1,3) y mantiene una elevada fidelidad en KL@10 y EAR@10.

Es relevante porque demuestra que es posible cuantizar un modelo MoE de 56.376.690.560 parametros totales (con 35B-A3B en el nombre) hasta un tamano que cabe en una GPU consumer de 24 GB sin degradar de forma apreciable el rendimiento en razonamiento, codigo y matematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen4-35B-A3B; el nombre indica MoE con parametros activos A3B) |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion del autor usa una ventana de 262.144 tokens) |
| Tipos de cuantizacion | Formatos GGML nativos: Q4_0, Q4_K, Q8_0, F16; precision mixta por capa; checkpoint principal Q4_K_XL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards), mmproj-BF16 para vision, MTP drafter opcional en GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de Qwen/Qwen4-35B-A3B, que segun su nombre combina un total de 35B parametros con 3B activos, lo que sugiere una arquitectura MoE (mixture of experts). Los pesos completos en BF16 ocupan 69,11 GB en GPU y 70,13 GB en el shard 1. La model card no detalla datos de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO sobre el modelo base; esa informacion no esta disponible en el material proporcionado.

La innovacion tecnica de esta version reside en la cuantizacion: cada matriz 2D se restringe a los formatos GGML nativos `Q4_0`, `Q4_K`, `Q8_0` y `F16` (evitando codebooks IQ mas lentos), y las escalas y capas densas se ajustan de extremo a extremo contra la referencia BF16. El embedding `token_embd.weight` (1,02 GB) se mantiene en BF16 y se excluye del objetivo de 24 GB en GPU (se puede descargar a CPU con `-ot token_embd.weight=CPU` en llama.cpp). El checkpoint incluye pesos MTP (multi-token prediction) en Q8_0 de 0,92 GB dentro del shard 1, una tabla Engram `IQ4_NL` de 11,52 GB en el shard 2 (intercambiable por Q5_1, Q8_0 o BF16) y deja por separado el encoder de vision `mmproj-BF16.gguf` (0,90 GB) y un drafter MTP opcional (2,01 GB). El autor evaluo 27 versiones de Qwen4, con 15 GGUFs frente a BF16 procesando 12,6 millones de tokens por archivo en siete idiomas naturales y cinco lenguajes de programacion.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos, con un modo de esfuerzo de razonamiento `xhigh` en kaiLLM.
- Razonamiento de alta dificultad y programacion agentica (conjunto de evaluacion `hc2-L`).
- Codigo: generacion de codigo en tres dimensiones (voxel-dev) y cinco lenguajes de programacion en los tests del autor.
- Matematicas y conocimiento cientifico, evaluado en GPQA Diamond (87,4% con Q4_K_XL).
- Capacidades de vision gracias al encoder `mmproj-BF16.gguf` (0,90 GB), aunque la model card no detalla que tareas concretas cubre.
- Decodificacion especulativa con MTP (multi-token prediction) integrado en el shard 1 y un drafter MTP opcional independiente.
- Soporte en llama.cpp y kaiLLM; el modelo base Qwen4 tambien descarga los pesos para vLLM y llama.cpp.
- Idiomas soportados: no disponible en los metadatos, aunque la evaluacion cubre siete idiomas naturales.
- Tool calling / function calling: no disponible de forma explicita en la model card.

## Casos de uso

- Inferencia en GPU consumer de 24 GB: el checkpoint Q4_K_XL ocupa 23,91 GB en GPU y permite ejecutar un modelo de 56.376.690.560 parametros en tarjetas como la RTX 4090 o la RTX 3090 con llama.cpp o kaiLLM, algo inviable en BF16 (69,11 GB).
- Servicios de razonamiento y QA cientifico: con 87,4% en GPQA Diamond y un modo `xhigh`, puede usarse para responder preguntas complejas de dominio cientifico y tecnico en entornos self-hosted.
- Generacion de codigo en pipelines de desarrollo: soporta evaluacion en cinco lenguajes de programacion y generacion de codigo voxel en 3D, por lo que es adecuado para tareas de autocompletado y generacion de scripts.
- Asistentes conversacionales multilingues: la evaluacion cubre siete idiomas naturales en el conjunto `hc2`, lo que permite desplegar chatbots en contextos no solo ingleses sin reentrenamiento.
- Decodificacion especulativa en produccion: los pesos MTP integrados (0,92 GB en Q8_0) y el drafter opcional permiten acelerar la generacion de tokens cuando la latencia es critica.
- Razonamiento agentico de multiples pasos: la evaluacion `hc2-L` incluye tareas de programacion agentica, por lo que el modelo se puede usar como planificador en flujos de agentes complejos.
- Despliegue con vision: el mmproj-BF16 de 0,90 GB habilita tareas multimodales en el mismo entorno de inferencia, util para analisis de imagenes o documentos tecnicos.
- Ahorro de memoria mediante offload de Engram: la tabla Engram de 11,52 GB se puede cambiar por versiones Q5_1, Q8_0 o BF16 segun el presupuesto de memoria disponible, lo que da flexibilidad en servidores con poca RAM/VRAM.

## Benchmarks y rendimiento

| Checkpoint | En GPU (GB) | Shard 1 (GB, sin Engram) | KL@10 (hc2) ↓ | EAR@10 hc2 ↑ | EAR@10 hc2-L ↑ | EAR@10 voxel-dev ↑ | GPQA Diamond (%) ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| suisui Q4_K_XL | 23,91 | 25,84 | 0,0596 | 93,15% | 92,66% | 95,65% | 87,4 |
| dondon Q5_K_S | 23,98 | 25,00 | 0,0513 | 93,65% | 93,10% | 95,99% | 87,9 |
| dondon Q3_K_S | 15,99 | 17,01 | 0,0942 | 90,76% | 90,12% | 93,88% | 87,6 |
| unsloth UD-Q4_K_XL | 23,83 | 24,72 | 0,0684 | 93,37% | 92,82% | 95,79% | 87,6 |
| unsloth UD-Q2_K_XL | 15,38 | 16,16 | 0,1306 | 89,59% | 88,95% | 93,57% | 86,9 |
| Qwen4-35B-A3B BF16 | 69,11 | 70,13 | — | — | — | — | 86,9 |

Las metricas KL@10 y EAR@10 miden la concordancia con BF16 en razonamiento, codigo, matematicas, seguimiento de instrucciones, conversacion, libros y texto web en ingles y multilingue (`hc2`), razonamiento duro y codigo agentico (`hc2-L`), y generacion de codigo voxel 3D (`voxel-dev`), con cache KV en BF16 y Engram en BF16. GPQA Diamond promedia dos ejecuciones por pregunta (198 x 2 = 396 muestras) en kaiLLM con esfuerzo `xhigh`, 262.144 tokens de contexto, `temperature=1.0`, `top_p=0.95`, `top_k=20` y MTP BF16 con K=3. El autor senala que suisui Q4_K_XL queda dentro del ruido estadistico respecto a BF16 (+0,5 puntos ± 1,3).

## Requisitos de hardware

- VRAM estimada: 23,91 GB en GPU para el checkpoint Q4_K_XL (excluyendo el embedding BF16 de 1,02 GB y la tabla Engram). Alternativas del ecosistema Qwen4: dondon Q3_K_S de 15,99 GB y Unsloth UD-Q2_K_XL de 15,38 GB.
- GPU recomendadas: no especificadas en la model card; con 24 GB de VRAM es compatible con tarjetas consumer de 24 GB como RTX 4090 y RTX 3090. No se indica compatibilidad con A100 ni H100.
- GPU consumer: el objetivo declarado es 24 GB, por lo que cabe en tarjetas de 24 GB o superiores con llama.cpp o kaiLLM.
- Opciones de despliegue: llama.cpp y kaiLLM como motores principales; el modelo base Qwen4 tambien se puede ejecutar en vLLM con kernels Humming nativos (variante dokidoki-humming).
- Offload: el embedding se puede descargar a CPU con `-ot token_embd.weight=CPU` en llama.cpp; la tabla Engram es intercambiable (Q5_1, Q8_0, BF16).
- Latencia y throughput: no disponibles como cifras absolutas. El autor indica que los formatos GGML nativos se eligieron por ser mas rapidos que los codebooks IQ, y se incluye MTP para decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| suisui Q4_K_XL (este) | 56.376.690.560 (35B-A3B) | no disponible (evaluado a 262.144) | GPQA Diamond 87,4%; KL@10 0,0596; EAR@10 hc2 93,15% | Apache 2.0 | Hugging Face, GGUF |
| dondon Q5_K_S | mismo modelo base | no disponible | GPQA Diamond 87,9%; KL@10 0,0513; EAR@10 hc2 93,65% | Apache 2.0 | Hugging Face, GGUF |
| Unsloth UD-Q4_K_XL | mismo modelo base | no disponible | GPQA Diamond 87,6%; KL@10 0,0684; EAR@10 hc2 93,37% | Apache 2.0 | Hugging Face, GGUF |
| Qwen4-35B-A3B BF16 | 56.376.690.560 (35B-A3B) | no disponible | GPQA Diamond 86,9% | Apache 2.0 | Hugging Face, BF16 |

No hay datos de modelos de otras familias en la informacion disponible; la comparativa se limita a las cuantizaciones del mismo modelo base publicadas por el autor y por Unsloth.

## Limitaciones y advertencias

- La cuantizacion a Q4_K_XL introduce una perdida de fidelidad medible frente a BF16 (KL@10 de 0,0596), aunque el autor la considera dentro del ruido en GPQA Diamond.
- El checkpoint principal no incluye el embedding en el calculo de 24 GB; en la practica hay que sumar 1,02 GB en BF16 o hacer offload a CPU.
- La tabla Engram del shard 2 ocupa 11,52 GB y se descarga aparte; los datos de evaluacion se obtuvieron con Engram en BF16, por lo que resultados con otras cuantizaciones de Engram pueden variar.
- El modelo base Qwen4-35B-A3B no desglosa en la model card datos de entrenamiento, sesgos conocidos, riesgo de alucinacion ni restricciones adicionales de uso comercial, por lo que esa informacion no esta disponible.
- Los pesos MTP incluidos en el shard 1 (0,92 GB) anaden tamano al download; el drafter MTP independiente suma otros 2,01 GB.
- El autor recomienda probar el modelo antes de confiar en sus numeros; las cifras de evaluacion son del propio autor y no de terceros independientes.
- Existen alternativas con mejor KL@10 y EAR@10 al mismo tamano (dondon Q5_K_S), por lo que la eleccion de suisui debe justificarse por velocidad de formatos GGML nativos o compatibilidad con kaiLLM.

## Enlaces

- Hugging Face: https://huggingface.co/kaitchup/Qwen4-35B-A3B-suisui-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante dondon: https://huggingface.co/kaitchup/Qwen4-35B-A3B-dondon-GGUF
- Variante dokidoki-humming: https://huggingface.co/kaitchup/Qwen4-35B-A3B-dokidoki-humming
- Guia de cuantizacion Qwen4-35B-A3B (newsletter): https://kaitchup.substack.com/p/qwen4-35b-a3b-quantization-guide
- Comparativa GGUF y requisitos de VRAM: https://kaitchup.substack.com/p/qwen4-35b-a3b-gguf-vram-requirements-comparison
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio kaiLLM: https://github.com/the-kaitchup/kaiLLM
- GGUFs de Unsloth Qwen4-35B-A3B (Engram): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/engram
- Paper referenciado en los tags (arXiv 2505.22988): https://arxiv.org/abs/2505.22988
- Asset de heatmap de precision por capa: https://huggingface.co/datasets/kaitchup/model-card-assets/resolve/main/qwen4-suisui/precision-suisui-Q4_K_L.svg
- Asset de evaluacion: https://huggingface.co/datasets/kaitchup/model-card-assets/resolve/main/qwen4-suisui/evaluation.svg
