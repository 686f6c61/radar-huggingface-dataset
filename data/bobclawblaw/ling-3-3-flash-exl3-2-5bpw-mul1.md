# BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-mul1

## Resumen

Ling-3.3-flash es un modelo multimodal (texto e imagen) de tipo Mixture-of-Experts (MoE) desarrollado por inclusionAI. Su arquitectura combina los mecanismos de atención KDA, MLA y XXX, una torre de visión basada en Qwen3-MoE-ViT y un routers con 512 expertos por capa, con 550 mil millones de parámetros totales y una ventana de contexto disponible de hasta 1 millón de tokens. Está publicado bajo licencia MIT.

Esta ficha corresponde a una cuantización comunitaria de EXL3 en 2.5 bpw (`mul1`) publicada por el usuario BobClawblaw el 26 de diciembre de 2026, con el repositorio ocupando 191.2 GB y 142 shards de safetensors. El objetivo es reducir el espacio de memoria lo suficiente como para servir el modelo en configuraciones no convencionales: 1x Apple M5 Ultra de 512 GB en Metal, o 1 o 2 nodos DGX Spark de 128 GB en CUDA con tensor y expert parallelism (TP=2/4, EP=4), manteniendo un backbone en FP8 y los embeddings, lm_head y la torre de visión en BF16 sin pérdida.

La relevancia actual reside en que permite ejecutar un modelo de 550B con contexto de hasta 256K–1M tokens en hardware de memoria unificada o en clústeres locales pequeños, y en que el mismo checkpoint de 178.12 GiB sirve tanto para CUDA como para Metal mediante dequantización nativa en carga. Es, asimismo, un ejemplo de cuantización híbrida selectiva (EXL3 en expertos enrutados + FP8 verbatim en el resto) compatible con el drafter oficial DSpark para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (KDA + MLA + XXX, BailingCSAIndexer) con torre de visión Qwen3-MoE-ViT |
| Parametros totales | 550B (modelo base, según model card) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M tokens (según tags); configuraciones verificadas a 256K |
| Tipos de cuantizacion | EXL3 2.5 bpw (`mul1`, K=2.5) en expertos enrutados; FP8 E4M3 block-128 en backbone denso, proyecciones KDA/MLA/CSA e indexador; BF16 sin pérdida en embeddings, lm_head y torre de visión |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (142 shards, 160 ficheros, 178.12 GiB totales) |
| Modelo base | inclusionAI/Ling-3.3-flash |
| Repositorio | 191.2 GB |
| Revision de pesos fijada | SHA `9df8bfde36be90fb848caa194cc0f3ae4c53f1cf` |
| Pipeline | image-text-to-text |
| Descargas / likes | 154 / 0 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que mezcla mecanismos de atención KDA, MLA y XXX, con un indexador propio (BailingCSAIndexer) y una capa MoE de 512 expertos por capa en las capas 4 a 71, que suman 546B de parámetros enrutados. Las capas 0 a 3 son densas. La parte de visión corresponde a una torre Qwen3-MoE-ViT. La model card no detalla la composición del dataset, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

Esta versión concreta no se ha reentrenado: es una cuantización construida sobre el checkpoint oficial FP8 sin pérdida (revisión `dc830a57e4d0`). Los expertos MoE enrutados se convierten a EXL3 2.5 bpw con codebook `mul1`; las proyecciones de backbone, atención e indexador mantienen FP8 E4M3 con escala por bloque de 128, y los embeddings, la cabeza de salida y la torre de visión quedan en BF16. Un único checkpoint sirve para CUDA SM12.1 (que ejecuta el backbone FP8 de forma nativa) y para Metal (que dequantiza el backbone FP8 a BF16 exacto al cargar mediante `TF_LING_BACKBONE=bf16`). El entrenamiento de cuantización lo realiza el autor comunitario junto con el motor TensorFold, no inclusionAI.

## Capacidades

- Generación de texto conversacional multirronda con contexto de hasta 1M tokens (256K verificados en los informes de la model card).
- Comprensión de imagen y texto (pipeline image-text-to-text); la torre de visión es Qwen3-MoE-ViT sin cuantizar.
- Razonamiento y demostraciones lógicas verificadas mediante el arnés de cualificación "10-Question Logic Gate", por ejemplo a 256K de contexto en los informes citados.
- Compatibilidad con el drafter oficial DSpark para decodificación especulativa.
- Capacidades de generación multimodal: la model card enlaza demos WebGL2, voxels 3D y juegos, aunque no se detallan capacidades de salida no textual.
- Tool calling y function calling: no se mencionan de forma explícita en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Atención al cliente automatizada con contexto largo: el modelo mantiene conversaciones multi-turno apoyándose en una ventana de hasta 256K tokens verificados, lo que permite adjuntar historiales, políticas o documentos extensos sin resumir.
- Análisis de documentos largos y revisión de contratos: su contexto de 1M (según tags) permite procesar textos completos y comparar cláusulas o informes en una sola pasada.
- Asistentes de código y generación asistida: la arquitectura MoE de 550B y la decodificación especulativa con DSpark reducen la latencia de generación en entornos con memoria suficiente.
- Procesamiento de documentos con imagen: capturas de pantalla, tablas o páginas escaneadas se procesan con la torre de visión Qwen3-MoE-ViT junto a instrucciones de texto.
- Investigación de modelos MoE híbridos: sirve para estudiar el desarrollo de KDA/MLA/CSA y su efecto con cuantización selectiva, comparando métricas del arnés de cualificación en distintos nodos.
- Inferencia en clúster local de baja escala: 2x o 4x DGX Spark 128 GB con RoCE permiten servir el checkpoint en producción con TP=2 o TP=4 y EP=4.
- Demostración en Apple Silicon: en una única M5 Ultra de 512 GB con Metal 4 NAX el modelo corre con contexto de 1M y backbone dequantizado a BF16 al cargar.

## Benchmarks y rendimiento

| Metrica | 4x DGX Spark 128 GB (CUDA SM12.1, TP=4/EP=4) | 2x DGX Spark 128 GB (CUDA SM12.1, TP=2) | 1x M5 Ultra 512 GB (Metal 4 NAX) | FP8 oficial + DSpark (2x M5 Ultra RDMA) |
|---|---|---|---|---|
| Contexto verificado | 256K | 256K | 1M | No disponible |
| Memoria por rango | 54.61 GiB por rango | No disponible | No disponible | No disponible |
| Cache | 16 GiB | No disponible | No disponible | No disponible |
| Dossier | `20261228-020819-logic` | `20261228-034442-logic` | `20261226-063631-logic` | `20261225-221526-logic` |
| Motor TensorFold | `a461b5467a` | `a461b5467a` | PR #12052 (`38c2f49a2a`) | PR #11922 (`d3841afb26`) |

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible. Los informes citados en la model card corresponden a pruebas del arnés propio del autor (dossier lógico y "10-Question Logic Gate"), cuyos valores numéricos no se detallan en el extracto.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 178.12 GiB. En 4x DGX Spark 128 GB se reporta 54.61 GiB por rango con 16 GiB de caché y contexto de 256K.
- GPU recomendadas: NVIDIA DGX Spark 128 GB (2 o 4 nodos, CUDA SM12.1 con TP/EP y RoCE a 200 GbE); el tag incluye también gb10 y cuda.
- Apple Silicon: 1x Apple M5 Ultra con 512 GB de memoria unificada y Metal 4 NAX; también 2x M5 Ultra con RDMA para la línea de referencia FP8.
- GPU de consumo: no se indica soporte en RTX 4090 ni GPUs de consumo; el tamaño del checkpoint (178.12 GiB) lo excluye en una sola tarjeta.
- Despliegue: motor TensorFold con ramas específicas para CUDA y Metal; decodificación especulativa con el drafter oficial DSpark (`inclusionAI/Ling-3.3-flash-dspark`).
- Latencia y throughput: no disponible.
- Aviso: el recuento de parámetros y de VRAM por rango no es oficial ni ha sido verificado por el autor de los datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-flash (base) | 550B MoE, 546B activos/enrutados | hasta 1M | no disponible | MIT | Hugging Face, FP8 oficial |
| Ling-3.3-flash EXL3 2.5 bpw (este) | 550B (mismo, cuantizado selectivamente) | 256K–1M verificado | informes del autor (sin valores numéricos) | MIT | 191.2 GB, safetensors |
| Ling-3.3-flash FITQ 2.0 2.5 bpw | 550B | no disponible | no disponible | MIT | `BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw` |
| Ling-3.3-flash + DSpark (FP8 oficial) | 550B + drafter | 1M | referencia sin pérdida según la model card | MIT | `inclusionAI/Ling-3.3-flash-dspark` |

Otras alternativas de tamaño comparable no se mencionan en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks del autor son pruebas internas ("10-Question Logic Gate", dossier lógico) sin métricas cuantitativas publicadas; no equivalen a evaluaciones estándar como MMLU o HumanEval.
- El autor de la cuantización es comunitario (BobClawblaw), no inclusionAI; se recomienda validar el comportamiento en tareas propias antes de usarlo en producción.
- La model card indica que el recuento de parámetros y la VRAM no están verificados; el checkpoint tiene 191.2 GB y no cabe en GPUs de consumo.
- La licencia MIT del modelo base se aplica en principio al checkpoint; no obstante, las dependencias del motor TensorFold y de DSpark deben revisarse por separado.
- La cuantización selectiva a 2.5 bpw en expertos puede degradar la calidad frente al FP8 sin pérdida; los informes solo cubren pruebas lógicas, no tareas amplias de razonamiento o código.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe.
- El contexto de 1M aparece en los tags, pero la configuración CUDA verificada solo llega a 256K.
- Riesgo de alucinación: no se reporta información específica del autor; aplique los controles habituales de evaluación de un modelo de 550B cuantizado.
- Exige revisiones de pesos fijadas (SHA `9df8bfde…`) y ramas específicas del motor si se quiere reproducir; los resultados pueden variar con otras versiones.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Ling-3.3-flash-EXL3-2.5bpw-mul1
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Drafter oficial: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Hermano FITQ 2.0 2.5 bpw: https://huggingface.co/BobClawblaw/Ling-3.3-flash-FITQ2-2.5bpw
- Hub de la familia: https://recipes.c21r.com/models/ling-3-3-flash/
- Dossier 4x DGX Spark: https://recipes.c21r.com/target/ling-33-flash-exl3-2p5bpw-dspark-4x-dgx-spark-roce/20261228-020819-logic/
- Dossier 2x DGX Spark: https://recipes.c21r.com/target/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/20261228-034442-logic/
- Dossier 1x M5 Ultra: https://recipes.c21r.com/target/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/20261226-063631-logic/
- Informe FP8 + DSpark: https://recipes.c21r.com/target/ling-33-flash-fp8-dspark-2x-m5-ultra-rdma/
- Logic Gate 4x DGX Spark: https://recipes.c21r.com/logic/ling-33-flash-exl3-2p5bpw-dspark-4x-dgx-spark-roce/
- Logic Gate 2x DGX Spark: https://recipes.c21r.com/logic/ling-33-flash-exl3-2p5bpw-dspark-2x-dgx-spark-roce/
- Logic Gate 1x M5 Ultra: https://recipes.c21r.com/logic/ling-33-flash-exl3-2p5bpw-dspark-m5-ultra-512/
- GitHub 2x DGX Spark: https://github.com/cantkow/ling-33-flash-exl3-2p5bpw-2x-dgx-sparks
- GitHub M5 Ultra: https://github.com/cantkow/ling-33-flash-exl3-2p5bpw-m5-ultra
- Motor TensorFold (CUDA): https://github.com/cantkow/TensorFold/tree/feat/ling33-cuda-4xspark-perf
- TensorFold PR #12050: https://github.com/ashhart/TensorFold/pull/12050
- TensorFold PR #12052: https://github.com/ashhart/TensorFold/pull/12052
- Demos WebGL2: https://recipes.c21r.com/modalities/demos/
- Demos 3D voxels: https://recipes.c21r.com/modalities/voxel/
- Juegos 3D: https://recipes.c21r.com/modalities/games/
