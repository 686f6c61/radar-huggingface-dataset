# jeff2air/DeepSeek-V4.1-Flash-1214-StageC-MXFP8-MXFP4-EXL3-2.82bpw

## Resumen

DeepSeek-V4.1-Flash-1214-StageC-MXFP8-MXFP4-EXL3-2.82bpw es una cuantización híbrida publicada por el usuario jeff2air sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, un modelo MoE (mixture of experts) de la familia DeepSeek V4.1 con 124.816.300.754 parámetros totales según los metadatos del Hub. El paquete reduce el peso de los expertos enrutados a 2,820 bits por peso (bpw) manteniendo una columna vertebral (spine) no enrutada en MXFP8/BF16 sin pérdida, y está optimizado para ejecutarse en 2× NVIDIA DGX Spark con tensor-parallel de 2 (TP=2, arquitectura sm_121a).

El problema que resuelve es el de desplegar un modelo MoE de gran tamaño con capacidades de imagen-texto (pipeline image-text-to-text) en hardware de escritorio de gama alta con memoria limitada: el paquete ocupa unos 98,50 GiB de pesos residentes por dispositivo en TP=2, dejando las tablas Engram L1 y L14 (94,42 GiB) en NVMe mediante io_uring y O_DIRECT. El autor reporta el menor KLD medio medido en la clase de 2,8 bpw sobre 2× DGX Spark (0,015441 de KLD medio y 96,67 % de acuerdo top-1 sobre 246.855 posiciones evaluadas).

Es relevante ahora porque demuestra una estrategia de cuantización mixta por capas (MXFP4 nativo para expertos "calientes", trellis EXL3 MUL1 para el resto) que requiere un motor específico (TensorFold-Surgical) y publica métricas de fidelidad frente a alternativas de la misma clase de bpw, algo poco habitual en cuantizaciones comunitarias. El repositorio tiene 322 descargas y 0 likes, con licencia MIT y pesos de stock sin modificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con spine no enrutado CSA2, compresores, indexadores, engram.wkv, expertos compartidos, routers y mHC; incluye drafter MTP DSpark de 3 capas |
| Parametros totales | 124.816.300.754 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Hibrida: MXFP8 (32x32) + BF16/F32 en spine; MXFP4 nativo en 1.520 expertos; EXL3 MUL1 (trellis Hessian w2+1b) en 13.840 expertos; FP8 + UE8M0 en tablas Engram; 2,82 bpw en expertos enrutados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (46 shards alineados a 4.096 B con O_DIRECT; faltan 2 shards Engram del repo upstream) |

## Arquitectura y entrenamiento

El paquete es una cuantización del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, no un modelo entrenado desde cero. La arquitectura es un MoE de 40 capas (L0..39) con una columna vertebral no enrutada compuesta por CSA2, compresores, indexadores, engram.wkv, expertos compartidos, routers y mHC, más un drafter MTP DSpark de 3 capas (mtp.0..2) con 128 expertos MXFP4 por capa y cabezas Markov/confianza. Los pesos en disco son 100 % de stock, no abliterados: no hay ediciones de pesos integradas en los 46 shards safetensors.

La innovación central es la asignación híbrida por capas: todos los expertos (4,4), (4,5) y (5,5) de exl3_moe_plan.json en L0..39 (1.520 expertos, incluidos 1.487 en L0..19 y 1 top en L32) usan MXFP4 nativo sin pérdida; los 13.840 restantes usan trellis MUL1 de escalera Hessian w2+1b procedentes de Avifenesh/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw, recompuestos canónicamente de bloques 4D [2, kt, nt_half, words] a 3D [kt, 2*nt_half, words]. El spine y la cabeza se mantienen en MXFP8/BF16 sin pérdida. No se indica información sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO del modelo base. El paquete requiere el motor TensorFold-Surgical (dsv41-tensorfold-a) para cargar la disposición mixta MXFP4 + MUL1 a partir de surgical_tiers.json; los cargadores estándar solo EXL3 o builds de TensorFold sin ese fichero no pueden cargarlo directamente.

## Capacidades

- Generación de texto e imagen-texto (pipeline image-text-to-text), heredadas del modelo base DeepSeek-V4.1-Flash-1214.
- Razonamiento y matemáticas: el plan de evaluación incluye dominios Math y Agentic con 9.064 y 16.356 posiciones respectivamente.
- Generación de código: dominio Code con 162.118 posiciones evaluadas, el mayor del panel.
- Razonamiento agéntico multi-paso: dominio Agentic evaluado con 16.356 posiciones.
- Contexto largo: dominio Long evaluado con 16.758 posiciones (la tabla del README está truncada en ese punto).
- Decodificación especulativa mediante el drafter MTP DSpark de 3 capas y, opcionalmente, una cabeza de profundidad de borrador de 4 pesos (assets/conf_feat_v33.txt).
- Subespacio de rechazo opcional en tiempo de ejecución (assets/ablit_piecrust_1214.bin, base rango-2 TFABLT01, activado por defecto con ABLIT_SCALE=1.0 en V1.56/V1.57; ABLIT_SCALE=0 para fidelidad stock 0-ULP).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en 2× NVIDIA DGX Spark: el paquete está preparado explícitamente para TP=2 con sm_121a y 98,50 GiB de pesos residentes por dispositivo, lo que permite servir un MoE de 124,8B en hardware de escritorio con NVMe para las tablas Engram.
- Asistente de programación con fidelidad alta: el dominio Code muestra 0,00719 de KLD y 97,50 % de acuerdo top-1, el mejor resultado del panel, adecuado para autocompletado y generación de código en entornos locales.
- Evaluación de cuantizaciones en investigación: las métricas de KLD, PPL y acuerdo top-1 sobre 246.855 posiciones permiten comparar políticas de cuantización (MXFP4 + MUL1 frente a EXL3 puro) con una referencia reproducible.
- Razonamiento matemático en producción interna: 0,01542 de KLD en Math con 95,70 % de acuerdo top-1; útil para pipelines de verificación de cálculos donde se tolera una pérdida mínima frente al modelo stock (PPL 1,5187).
- Flujos agénticos de varios pasos: 0,01568 de KLD y 96,57 % de acuerdo en el dominio Agentic, con decodificación especulativa vía el drafter DSpark para reducir latencia.
- Procesamiento de entradas largas con tablas Engram en disco: las tablas L1 y L14 (94,42 GiB) permanecen en NVMe y se leen con io_uring y O_DIRECT, permitiendo atender contextos extensos sin cargar esas tablas en VRAM.
- Análisis multimodal imagen-texto: el pipeline image-text-to-text del modelo base se conserva en el spine MXFP8/BF16 sin pérdida.

## Benchmarks y rendimiento

Panel KLD nativo-1214 sobre 246.855 posiciones puntuadas (pesos stock, ABLIT_SCALE=0):

| Paquete | Routed bpw | Spine / Head | KLD medio ↓ | KLD p99 ↓ | Acuerdo top-1 ↑ | PPL (nativo 1,5187) |
|---|---:|---|---:|---:|---:|---:|
| Stage-C C1-A (este repo) | 2,820 | MXFP8 / BF16 sin pérdida | 0,015441 | 0,2362 | 96,67 % | 1,5298 |
| Avifenesh 2.8 bpw (MIT) | 2,794 | EXL3 K4/K5 / K5 | 0,015813 | 0,2359 | 96,61 % | 1,5303 |
| sudoingx 2.8 bpw (Apache-2.0) | 2,800 | EXL3 K4 / K4 | 0,016767 | 0,2546 | 96,46 % | 1,5317 |
| Mia-AiLab v3 2.9 bpw (Apache-2.0) | 2,920 | EXL3 K4/K5 / K5 | 0,022457 | 0,3320 | 95,83 % | 1,5390 |
| TF-Surgical Stage-B (anterior) | 2,736 | MXFP8 / BF16 sin pérdida | 0,036054 | 0,6466 | 95,15 % | 1,5618 |

Desglose por dominio (246.855 posiciones):

| Dominio (posiciones) | Stage-B | Avifenesh 2.8 bpw | Stage-C C1-A | Delta vs Stage-B |
|---|---:|---:|---:|---:|
| Code (162.118) | 0,01309 (96,63 %) | 0,00730 (97,43 %) | 0,00719 (97,50 %) | -45,1 % |
| Math (9.064) | 0,02152 (95,01 %) | 0,01558 (95,84 %) | 0,01542 (95,70 %) | -28,4 % |
| Agentic (16.356) | 0,03231 (94,92 %) | 0,01660 (96,63 %) | 0,01568 (96,57 %) | -51,5 % |
| Long (16.758) | no disponible (tabla truncada) | no disponible | no disponible | no disponible |

No hay resultados de MMLU, HumanEval o GSM8K en la información proporcionada.

## Requisitos de hardware

- VRAM: 98,50 GiB de pesos residentes por dispositivo en TP=2 (98,50 GiB por rank), repartidos en: embed + norm + head BF16 1,23 GiB; spine no enrutado de 40L 3,86 GiB; drafter DSpark de 3L 3,81 GiB; expertos enrutados Stage-C 89,60 GiB. Las tablas Engram L1 y L14 suman 94,42 GiB en NVMe y 0 GiB en VRAM.
- GPU recomendadas: 2× NVIDIA DGX Spark con sm_121a y TP=2, el único objetivo documentado. Para esta arquitectura no se indica soporte en A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el empaquetado está alineado y dimensionado para DGX Spark, no se documenta ejecución en GPUs de consumo.
- Opciones de despliegue: motor DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks-TensorFold-V1.57 (rama v1.57) con TensorFold-Surgical; la preparación TP=2 se omitió del repo (94,42 GiB) y debe regenerarse; puede reproducirse el empalme con splice/build_stage_c_pack.py. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la decodificación especulativa con el drafter MTP de 3 capas es el mecanismo de aceleración previsto, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Routed bpw | Spine | KLD medio | Acuerdo top-1 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| DeepSeek-V4.1-Flash-1214 Stage-C C1-A (este repo) | 2,820 | MXFP8 / BF16 sin pérdida | 0,015441 | 96,67 % | MIT | HF (322 descargas) |
| Avifenesh DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw | 2,794 | EXL3 K4/K5 / K5 | 0,015813 | 96,61 % | MIT | HF |
| sudoingx DeepSeek-V4.1-Flash-1214 2.8 bpw | 2,800 | EXL3 K4 / K4 | 0,016767 | 96,46 % | Apache-2.0 | HF |
| Mia-AiLab v3 DeepSeek-V4.1-Flash-1214 2.9 bpw | 2,920 | EXL3 K4/K5 / K5 | 0,022457 | 95,83 % | Apache-2.0 | HF |
| TensorFold-Surgical Stage-B | 2,736 | MXFP8 / BF16 sin pérdida | 0,036054 | 95,15 % | MIT (según repo base) | HF / GitHub del autor |

## Limitaciones y advertencias

- Requiere un motor específico: TensorFold-Surgical (dsv41-tensorfold-a). Los cargadores solo EXL3 y los builds estándar de TensorFold que no leen surgical_tiers.json no cargan la disposición mixta MXFP4 + MUL1.
- Faltan dos shards en el repo (model-00047-of-00048 y model-00048-of-00048, 94,42 GiB): son las tablas Engram L1 y L14 y deben descargarse del commit fijado 1589ebaad349c28fa53ee02584ff0b48c1728522 del repo upstream; sin ellas el modelo no está completo.
- Las cachés de motor TP=2 prepreparadas se omitieron (94,42 GiB) y están atadas a TP=2, sm_121a y una versión concreta de TensorFold prepare, por lo que la reproducibilidad exige el mismo entorno.
- Alineación y acceso O_DIRECT a 4.096 B en los 46 shards: sistemas de ficheros o controladores que no respeten la alineación pueden degradar el rendimiento o fallar.
- El paquete activa por defecto una base de subespacio de rechazo (assets/ablit_piecrust_1214.bin, ABLIT_SCALE=1.0) procedente de Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated; para fidelidad stock hay que fijar ABLIT_SCALE=0. Esta base puede alterar el comportamiento de rechazo del modelo en producción.
- Riesgo de alucinación y sesgos: no se documentan; son los heredados del modelo base DeepSeek-V4.1-Flash-1214, no evaluados en la información disponible.
- Idiomas soportados: no disponible en la model card.
- Longitud de contexto: no disponible; el dominio Long se evaluó con 16.758 posiciones pero el resultado está truncado en el README.
- Licencia MIT documentada sobre los pesos, con la declaración del autor de no contener componentes AGPL-3.0; conviene verificar la declaración antes de uso comercial en producción.
- Los pesos son de stock (no abliterados en disco), por lo que los filtros y la política de seguridad del modelo base siguen presentes salvo por la base opcional de rechazo señalada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jeff2air/DeepSeek-V4.1-Flash-1214-StageC-MXFP8-MXFP4-EXL3-2.82bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor y scripts (V1.57): https://github.com/jeff-defuser/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks-TensorFold-V1.57/tree/v1.57
- Repo de la base de rechazo: https://huggingface.co/Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated
- Repo de origen de los trellis MUL1: https://huggingface.co/Avifenesh/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
