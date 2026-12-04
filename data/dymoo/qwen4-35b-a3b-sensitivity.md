# dymoo/Qwen4-35B-A3B-Sensitivity

## Resumen

Qwen4-35B-A3B-Sensitivity es un artefacto de analisis publicado por el usuario dymoo que documenta el perfil de sensibilidad a la cuantizacion por capa y por componente del modelo Qwen/Qwen4-35B-A3B-FP8. No es un modelo entrenado ni afinado, sino un repositorio de datos de calibracion, graficas y rankings de sensibilidad que permiten construir recetas de cuantizacion de precision mixta sobre la arquitectura qwen4_moe. El autor lo publica junto a variantes GGUF derivadas (SG-IQ3_S, SG-MXFP4, SG-Q4_K) en un repositorio separado.

El modelo base analizado es un transformer MoE de 40 capas con 30 capas GatedDeltaNet, 10 capas QSA de atencion dispersa completa, una tabla PLE de n-gramas en la capa 1, 256 expertos enrutados con top-8 activos y hyper-connections. El repositorio en si ocupa 0.0 GB, no contiene pesos y su utilidad es exclusivamente metodologica: sirve para decidir que capas proteger al cuantizar a 3 y 4 bits.

La relevancia actual es practica: la cuantizacion agresiva de modelos MoE con componentes hibridos (DeltaNet, atencion dispersa, tablas PLE) no se comporta igual que en transformers densos, y este trabajo cuantifica esa asimetria con metricas de Hessiano ponderado por activaciones, estadisticas de outliers, histogramas de enrutamiento MoE y divergencia KL de logits de extremo a extremo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe: 40 capas (30 GatedDeltaNet + 10 QSA sparse full-attention), tabla PLE de n-gramas en capa 1, 256 expertos enrutados top-8, hyper-connections |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 11 formatos medidos: int4_sym_g128, int4_sym_g32, mxfp4_e2m1_g32, rocmfp4_e2m1_g32, int3_sym_g128, int3_sym_g32, rocmfp2_s40_g32, fp8_e4m3_b128, entre otros |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Repositorio de datos (JSON de sensibilidad, imagenes PNG); no contiene pesos. Las variantes derivadas se publican en GGUF |

## Arquitectura y entrenamiento

Este repositorio no entrena ningun modelo. Contiene el perfil de sensibilidad del checkpoint Qwen/Qwen4-35B-A3B-FP8, medido sobre las 40 capas con calibracion de 8192 tokens ([16, 512]) y una sonda de KL de extremo a extremo de 1024 tokens ([4, 256]). La metodologia emplea MSE relativo de Hessiano ponderado por activaciones, con la formula tr(dW G dW^T) / tr(W G W^T), complementado con estadisticas de outliers de activacion, histogramas de enrutamiento MoE, distorsion L2 de salida de capa inmediata y divergencia KL de logits.

La arquitectura analizada combina capas lineales GatedDeltaNet con capas de atencion dispersa QSA, ademas de una tabla PLE de n-gramas externa y 256 expertos enrutados con top-8. El informe identifica componentes especialmente fragiles: el mixer de hyper-connections (input_mix_weight_up alcanza un ratio de outlier de 24.3x y un relMSE INT4 g128 de 0.02476) y embed_tokens (8.8x de outlier, 0.01652 de relMSE INT4 g128). Las capas L00-L09 y L39 aparecen como las que requieren proteccion en las recetas guiadas por sensibilidad.

## Capacidades

- Generacion de datos de sensibilidad por capa y por componente para el modelo base Qwen4-35B-A3B-FP8.
- Calculo de MSE relativo de Hessiano ponderado por activaciones para 11 formatos de cuantizacion.
- Estadisticas de outliers de activacion y ratios de outlier por componente.
- Histogramas de enrutamiento MoE y analisis de distorsion L2 de salida de capa.
- Divergencia KL de extremo a extremo frente a los logits de referencia FP8.
- Generacion de recetas de precision mixta para ROCmFPx (_STRIX, _COHERENT, _LEAN) una vez que la arquitectura qwen4_moe este soportada.
- No soporta inferencia, tool calling, agentes ni capacidades multilingues: es un repositorio de datos, no un modelo ejecutable.

## Casos de uso

- Diseno de recetas de cuantizacion a 3 bits: usar el JSON de sensibilidad para decidir que capas mantener en mayor precision y cuales pueden bajar a int3_sym_g32, reduciendo el dano en perplexity frente a una cuantizacion uniforme.
- Cuantizacion a 4 bits para despliegue en consumer GPU: las variantes SG-Q4_K y SG-MXFP4 derivadas de este analisis se ejecutan en llama.cpp stock con soporte nativo de MXFP4_MOE, lo que permite servir el modelo en GPUs de 24 GB.
- Auditoria de calidad de cuantizaciones de terceros: la tabla BPW-KLD permite comparar variantes propias con las de unsloth bajo el mismo corpus (wikitext-2-raw-v1, ctx=512, 16 chunks) y la misma referencia de logits.
- Investigacion sobre cuantizacion de MoE hibridos: el perfil por componente (DeltaNet, QSA, hyper-connections, tabla PLE) sirve para estudiar como se distribuye la sensibilidad en arquitecturas con atencion lineal y atencion dispersa combinadas.
- Preparacion de soporte ROCmFPx: los datos simulados de rocmfp4_e2m1_g32 y rocmfp2_s40_g32 permiten generar recetas de precision mixta en cuanto qwen4_moe se integre en ROCmFPx.
- Validacion de decodificadores especulativos: el repositorio hermano DFly2 se apoya en el mismo checkpoint base, y los datos de sensibilidad ayudan a decidir que capas cuantizar en el drafter sin degradar la tasa de aceptacion.

## Benchmarks y rendimiento

El repositorio publica una comparativa BPW-KLD y perplexity frente a unsloth/Qwen4-35B-A3B-GGUF, con la misma referencia de logits (Qwen4-35B-A3B-FP8 dequantizado a BF16), el mismo corpus (wikitext-2-raw-v1 test, ctx=512, 16 chunks = 8192 tokens) y el mismo shard PLE externo (engram IQ4_NL, 11.52 GB):

| Variante | Origen | BPW sin Engram | Tamano parte 1 | KLD medio vs FP8 | KLD mediana | KLD 99.9% | PPL | Same Top-1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B-FP8 (ref BF16) | Qwen | 16.000 | 71.85 GB | 0.0000 | 0.0000 | 0.000 | 7.5839 | 100.00% |
| UD-IQ3_S | unsloth (derivado de BF16) | 4.073 | 18.29 GB | 0.0745 | 0.0297 | 2.728 | 7.2979 | 87.67% |
| SG-IQ3_S | dymoo (derivado de FP8) | 4.235 | 19.02 GB | 0.1473 | 0.0676 | 3.631 | 7.8884 | 83.48% |
| UD-IQ4_XS | unsloth (derivado de BF16) | 4.569 | 20.52 GB | 0.0613 | 0.0228 | 2.605 | 7.6534 | 90.10% |
| SG-MXFP4 | dymoo (derivado de FP8) | 5.011 | 22.50 GB | 0.0800 | 0.0321 | 2.325 | 7.6311 | 87.67% |
| UD-Q4_K_M | unsloth (derivado de BF16) | 5.270 | 23.66 GB | 0.0464 | 0.0162 | 1.942 | 7.5411 | 90.59% |
| SG-Q4_K | dymoo (derivado de FP8) | 5.496 | 24.68 GB | 0.0550 | 0.0208 | 1.754 | 7.6097 | 89.53% |

El propio autor senala que las cuantizaciones de unsloth, derivadas del checkpoint BF16 sin cuantizar de 113 GB, obtienen menor KLD medio a igual BPW que las derivadas de FP8, por el error de doble cuantizacion. Aun asi, la proteccion guiada por sensibilidad logra menor perplexity (7.6311 frente a 7.6534) y menor KLD en el percentil 99.9 (2.325 frente a 2.605) para SG-MXFP4 frente a UD-IQ4_XS, y menores picos de cola KLD (1.754 / 2.601 frente a 1.942 / 2.869) para SG-Q4_K frente a UD-Q4_K_M.

## Requisitos de hardware

- El repositorio de sensibilidad no requiere GPU: solo contiene JSON y PNG. El calculo original se ejecuto en CUDA y tardo 1649 s.
- Inferencia del modelo base con las variantes derivadas: SG-IQ3_S ocupa 19.02 GB, SG-MXFP4 22.50 GB y SG-Q4_K 24.68 GB (parte 1, mas shard PLE externo de 11.52 GB).
- GPU recomendadas: RTX 4090 (24 GB) para SG-MXFP4 y SG-Q4_K con el shard PLE en RAM o SSD; A100 40/80 GB y H100 para FP8 sin cuantizar.
- Cabe en consumer GPU de 24 GB con las variantes de 4 bits, asumiendo descarga parcial del shard PLE o suficiente memoria unificada.
- Despliegue: llama.cpp master con soporte qwen4_moe (#33626), carga PLE externa (--ple, #31185) y MXFP4_MOE nativo. ROCmFPx aun no soporta qwen4_moe. ExLlamaV3 dev tiene soporte inicial no probado de Qwen4Moe, pero espera el checkpoint BF16, no el FP8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD medio / PPL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (base) | 35B totales, ~3B activos | no disponible | 0.0000 / 7.5839 | apache-2.0 | Hugging Face |
| dymoo/Qwen4-35B-A3B-Sensitivity | 35B (analisis) | no disponible | no aplica (datos) | apache-2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales, ~3B activos | no disponible | 0.0464-0.0745 / 7.30-7.65 | apache-2.0 | Hugging Face |
| dymoo/Qwen4-35B-A3B-GGUF (SG) | 35B totales, ~3B activos | no disponible | 0.0550-0.1473 / 7.61-7.89 | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es desplegable ni ejecutable por si mismo.
- La calibracion uso 8192 tokens y la sonda KL 1024 tokens, un volumen reducido que puede no representar dominios especializados.
- La fuente wikitext2 no estaba disponible durante la calibracion (HfUriError); se sustituyo por documentos de codigo, agentes y matematicas, lo que sesga el perfil hacia esos dominios.
- Las cuantizaciones derivadas de FP8 arrastran error de doble cuantizacion, visible especialmente en SG-IQ3_S, con KLD medio de 0.1473, mas del doble que UD-IQ3_S.
- ROCmFPx no soporta aun qwen4_moe: las recetas _STRIX, _COHERENT y _LEAN no son ejecutables hasta que se rebase sobre llama.cpp #33626 y #31185.
- El soporte de Qwen4Moe en ExLlamaV3 dev es inicial y no probado, y espera el checkpoint BF16 con formato de escala PLE distinto al FP8.
- No hay datos de sesgos, alucinacion ni rendimiento multilingue porque el artefacto no es un modelo generativo.
- La licencia apache-2.0 cubre los datos de sensibilidad, pero el uso comercial del modelo base queda sujeto a la licencia de Qwen/Qwen4-35B-A3B-FP8.

## Enlaces

- Repositorio de sensibilidad: https://huggingface.co/dymoo/Qwen4-35B-A3B-Sensitivity
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- GGUFs guiados por sensibilidad: https://huggingface.co/dymoo/Qwen4-35B-A3B-GGUF
- Decodificador especulativo DFly2: https://huggingface.co/dymoo/Qwen4-35B-A3B-DFly2
- GGUFs de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- PR de soporte qwen4_moe en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- PR de carga PLE externa en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/31185
- ROCmFPx (fork HarshaVardhan3002): https://github.com/HarshaVardhan3002/ROCmFPX
- ROCmFPx (fork charlie12345): https://github.com/charlie12345/ROCmFPX
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Corpus de evaluacion: https://huggingface.co/datasets/Salesforce/wikitext
- Shard PLE externo: https://huggingface.co/engram/Qwen4-35B-A3B-engram
