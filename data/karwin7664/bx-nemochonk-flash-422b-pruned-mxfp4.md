# karwin7664/BX-NemoChonk-Flash-422B-Pruned-MXFP4

## Resumen

BX-NemoChonk-Flash-422B-Pruned-MXFP4 es una conversion a GGUF v3 realizada por el usuario karwin7664 a partir del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`, un modelo multimodal de tipo imagen-texto a texto con arquitectura MoE y capacidades de vision (etiqueta pixtral). La conversion aplica poda de neuronas muertas por experto, empaquetado ragged con alineamiento a 64, cuantizacion MXFP4 para los expertos enrutados y Q8_0 para el backbone denso, con el objetivo de ejecutar el modelo en GPU Blackwell (sm_120a y sm_121a) a velocidad nativa de Tensor Core.

La relevancia de esta variante es practica: el pipeline de conversion combina una poda del 16,31 por ciento de neuronas muertas (67,15 mil millones de parametros eliminados) con cuantizacion selectiva que reduce el backbone denso a unos 15,13 GiB de VRAM, liberando aproximadamente 15 GiB en una RTX 5090 de 32 GB para cache KV, expertos calientes en VRAM y decodificacion especulativa MTP completamente residente en memoria de video.

El modelo se distribuye como 11 ficheros GGUF con un tamano total de repositorio de 207,5 GB. La conversion esta disenada para los motores de inferencia CUDAXceed y BlackwellXceed del mismo autor, y cuenta con un puerto de ejecucion portable para arquitecturas Hopper, Ada, Ampere, Turing y Volta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (Pixtral), componente SSM y atencion DSA; ragged MoE con poda de neuronas muertas |
| Parametros totales | 422B (nominal, segun nombre del modelo base); tras poda se eliminan 67,15B parametros (16,31 por ciento de neuronas muertas) |
| Parametros activos | 24B (A24B, segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (GGUF tipo 39) para expertos enrutados; Q8_0 para backbone denso; BF16 para `ssm_alpha/beta` e `indexer`; F32 para normas, router, `ssm_conv1d`, `ssm_a`, `ssm_dt.bias` y `wide_res_*` |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (Other) |
| Formato de pesos | GGUF v3 (11 shards; MXFP4 MoE + Q8_0 Dense) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de 422B parametros totales y 24B activos con componentes de vision tipo Pixtral, atencion DSA (DeepSeek Sparse Attention, por la mencion al tensor `indexer`) y modulos SSM. La conversion de karwin7664 no reentrena el modelo, sino que aplica una cadena de transformaciones: deteccion de neuronas muertas en las capas `ReLU^2` de cada experto (comprobando si una fila de `w1` o una columna de `w2` es todo ceros, incluyendo el signo del nibble), compactacion de cada experto superviviente a un tamano multiplo de 64 (`ceil_64(n_alive)`), y cuantizacion selectiva.

Los detalles tecnicos destacables de la conversion incluyen: reordenamiento de nibbles de intercalado a `SplitHalf32` sin recuantizacion para `w1` (bit-exacto, 0,0000000), conservacion bit-exacta para `w2` en los 5.166 expertos no podados y factor de calidad minimo de 26,97 dB (coseno >= 0,99925) en los expertos compactados tempranos, y SQNR de aproximadamente 45,3 dB para el backbone denso en Q8_0. Los tensores sensibles se mantienen en precision completa (BF16 o F32). No se proporcionan datos sobre el proceso de entrenamiento del modelo base (tokens, composicion del dataset, RLHF o DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text`, etiqueta `conversational`).
- Procesamiento de imagenes y texto combinados: entrada de imagen y texto a texto, con arquitectura de vision Pixtral.
- Razonamiento y generacion de codigo: capacidades inferibles de la arquitectura del modelo base; no se publican evaluaciones en la informacion disponible.
- Soporte de arquitectura MoE enrutada: 24B parametros activos por token sobre 422B totales.
- Inferencia acelerada en GPU Blackwell mediante `mma.m16n8k64.kind::mxf4nvf4` para prefill (1.677 TFLOPS) y GEMV de warp con `cvt.rn.f16x2.e2m1x2` para decode.
- Offload hibrido CPU-GPU sin copia con AVX2/FMA para configuraciones de una sola GPU (RTX 5090 de 32 GB mas RAM del host).
- Cache LRU dinamica de expertos calientes en VRAM sobre capas ragged.
- Decodificacion especulativa MTP (Multi-Token Prediction) 100 por ciento residente en VRAM.
- Atencion DSA con tensor `indexer` en BF16: atencion dispersa para reducir coste en contextos largos (longitud exacta no disponible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente multimodal de produccion en una unica GPU Blackwell: el modelo cabe en una RTX 5090 de 32 GB gracias a las aproximadamente 15,13 GiB del backbone en Q8_0 mas el offload hibrido de expertos MXFP4 a RAM del host, lo que permite desplegar un modelo de 422B parametros sin clúster.
- Analisis de documentos con imagenes: tablas, capturas y diagramas procesados con la torre de vision Pixtral y el backbone de lenguaje en un solo pipeline `image-text-to-text`.
- Atencion al cliente con contexto conversacional: la combinacion de 24B parametros activos y atencion DSA mantiene baja la latencia por token mientras soporta conversaciones multi-turno; la longitud de contexto exacta no esta publicada.
- Generacion de codigo asistida por pruebas en CI/CD: el modelo puede integrarse mediante los motores CUDAXceed o BlackwellXceed en pipelines de desarrollo, aprovechando la decodificacion especulativa MTP para reducir la latencia de generacion.
- Investigacion sobre poda y cuantizacion de MoE: la variante incluye una metodologia reproducible (deteccion de neuronas muertas, compactacion `ceil_64` por experto, reordenamiento de nibbles sin recuantizacion) util como referencia para trabajos sobre eficiencia en modelos MoE.
- Evaluacion de kernels para Blackwell: sirve como banco de pruebas para validar `mma.m16n8k64.kind::mxf4nvf4` en prefill y GEMV MXFP4, con metricas de SQNR publicadas (~45,3 dB en dense, >= 26,97 dB en expertos compactados).
- Inferencia sobre hardware no Blackwell: los repositorios HopperXceed, AdaXceed, AmpereXceed, TuringXceed y VoltaXceed ofrecen ejecucion portable (Q8-act con CUDA portable) para H100, L40S, A100, RTX 30, T4 y V100.
- Prototipado de sistemas agenticos: la ventana de contexto y la dimension total del modelo permiten experimentar con razonamiento en varios pasos, aunque no hay documentacion de tool calling en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas publicadas son de calidad de la conversion y de rendimiento de kernel:

| Metrica | Valor | Ambito |
|---|---|---|
| SQNR dense Q8_0 | ~45,3 dB | Backbone denso |
| Bit-exactitud `w1` | 0,0000000 | Todos los expertos |
| Bit-exactitud `w2` | 0,0000000 | 5.166 expertos no podados |
| Calidad `w2` compactado | >= 26,97 dB (cos >= 0,99925) | Expertos tempranos compactados |
| Prefill MXFP4 (Blackwell) | 1.677 TFLOPS | `mma.m16n8k64.kind::mxf4nvf4` |
| Prefill MXFP8 (Blackwell) | 838 TFLOPS | Backbone denso |
| KV cache devuelto | ~15 GiB | 1x RTX 5090 32 GB |
| Parametros eliminados | 67,15B (16,31 por ciento) | Poda de neuronas muertas |

No se dispone de latencias ni throughput end-to-end publicados.

## Requisitos de hardware

- VRAM estimada: aproximadamente 15,13 GiB para el backbone denso Q8_0 en GPU, 1,46 GiB de embeddings en host, y expertos MXFP4 servidos desde cache LRU en VRAM mas offload hibrido a RAM del host. El tamano total de pesos convertidos es de 184,20 GiB (197,78 GB) en 11 shards, frente a 28,0 GiB del backbone oficial en BF16.
- GPU objetivo nativo: Blackwell generacion 5 (`sm_120a` / `sm_121a`), es decir, RTX 50, B200, B300 Ultra, RTX PRO 6000 y DGX Spark.
- GPU compatibles: Hopper (`sm_90a`: H100 SXM5/PCIe/NVL, H200, GH200) con ejecucion nativa; Ada (`sm_89`: RTX 40, L40S, RTX 6000 Ada), Ampere (`sm_80/86`: A100, RTX 30), Turing (`sm_75`: T4, 2080 Ti) y Volta (`sm_70`: V100) solo con ejecucion portable y Q8-act.
- Configuracion minima practica: no es viable en GPU de consumo con menos de 32 GB salvo esquemas de offload muy agresivos; la documentacion plantea explicitamente el caso 1x RTX 5090 32 GB + RAM del host.
- Despliegue: motores CUDAXceed y BlackwellXceed (y forks por arquitectura del mismo autor) con soporte GGUF v3; no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; solo se reportan cifras de TFLOPS de kernel y ahorro de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BX-NemoChonk-Flash-422B-Pruned-MXFP4 | 422B totales / 24B activos (post-poda -67,15B) | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (GGUF, 11 shards) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | no disponible | no disponible en la informacion | Hugging Face (modelo base oficial) |
| NemoChonk Flash 422B en BF16 (referencia de memoria) | 422B totales / 24B activos | no disponible | no disponible | Backbone 28,0 GiB en BF16 segun la model card |

No se conocen otros modelos comparables del mismo tamano o categoria mencionados en la informacion disponible; los unicos puntos de comparacion son el modelo base oficial y su variante BF16 indicada en la model card.

## Limitaciones y advertencias

- Licencia `mistral-5-ecosystem-open-weight-license`: es una licencia de otro tipo, con condiciones propias que deben revisarse en `LICENSE.md` antes de cualquier uso comercial; no se detallan los terminos en la informacion disponible.
- Es una conversion de terceros (karwin7664), no oficial de Mistral AI; el modelo base indicado es una preview, lo que implica que la version subyacente puede cambiar.
- La poda de neuronas muertas es irreversible: la variante no reproduce exactamente los pesos del modelo base, aunque la conversion reporta bit-exactitud en `w1` y en los 5.166 expertos `w2` no podados.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para esta variante.
- Idiomas soportados no documentados; no hay garantia de calidad multilingue mas alla de la que ofrezca el modelo base.
- Longitud de contexto no documentada, factor critico para planificar despliegues con conversaciones o documentos largos.
- Dependencia de los motores CUDAXceed/BlackwellXceed del mismo autor: en otros runtimes (vLLM, llama.cpp, Ollama, TGI) el formato GGUF v3 con MXFP4 tipo 39 y expertos ragged `pad64` probablemente no sea compatible; la ejecucion en GPU no Blackwell requiere Q8-act portable.
- El recuento de parametros del repositorio no ha sido verificado; no debe inferirse el tamano de peso ni la VRAM real a partir del nombre del modelo.
- Sin likes ni discusiones publicadas en la model card (0 likes, 1559 descargas en el momento de la consulta): soporte comunitario limitado.
- El repositorio ocupa 207,5 GB; el almacenamiento y el ancho de banda de RAM del host son requisitos reales para el offload hibrido.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-NemoChonk-Flash-422B-Pruned-MXFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Simulador interactivo de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
