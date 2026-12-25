# FlagRelease/Xing4.0-29B-A4B-BF16-hygon-FlagOS

## Resumen

Xing4.0-29B-A4B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por China Telecom Artificial Intelligence Technology Co., Ltd. como nueva generación de la familia Xingchen, construido sobre la serie TeleChat1-3. Cuenta con 29.000 millones de parámetros totales y solo 4.000 millones activos por token, con una arquitectura mHC+MLA+MTP y una ventana de contexto nativa de 256K tokens, extensible hasta 512K.

El modelo está disenado especificamente para escenarios de agentes de IA: tareas de largo horizonte, planificacion multi-paso, invocacion de herramientas y cadenas de razonamiento complejas. Segun la model card, es el primer modelo de decenas de miles de millones de parametros entrenado integramente en computo y frameworks domesticos chinos.

La ficha corresponde a la variante FlagOS-Hygon publicada por la comunidad FlagOS, que adapta los pesos BF16 del modelo original al hardware Hygon (DCU BW1000) mediante el stack FlagOS (FlagTree, FlagGems y plugin-FL sobre vLLM). Esta variante permite desplegar el modelo en aceleradores Hygon con precision BF16 y resultados de evaluacion alineados con la linea base de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con mHC+MLA+MTP (Multi-head Latent Attention y Multi-Token Prediction) |
| Parametros totales | 29B |
| Parametros activos | 4B |
| Longitud de contexto | 256K nativo, extensible a 512K |
| Tipos de cuantizacion | BF16 (esta variante); W4A8 disponible en la variante ARM del proyecto |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code, requiere trust_remote_code) |

## Arquitectura y entrenamiento

Xing4.0-29B-A4B emplea una arquitectura MoE con atencion de tipo MLA (Multi-head Latent Attention) y prediccion multi-token (MTP), lo que reduce el coste de atencion en contextos largos y acelera la decodificacion. El modelo deriva de la serie TeleChat1-3 y se presenta como un salto generacional de la familia Xingchen. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El entrenamiento se realizo, segun la model card, integramente sobre computo y frameworks domesticos chinos. La adaptacion multi-chip se completo en nueve plataformas (T-Head, NVIDIA, Moore Threads, Huawei Ascend, MetaX, Hygon, Iluvatar CoreX, Tsingmicro y ARM) mediante el stack FlagOS, con siete plataformas operando en BF16 y ARM en W4A8. Esta variante concreta (FlagOS-Hygon) incluye kernels optimizados de FlagGems para operaciones como MoE agrupado, RMSNorm, rotary embedding y cuantizacion dinamica int8 por token.

## Capacidades

- Generacion de texto en chino e ingles con ventana de contexto de hasta 256K tokens (512K extendido).
- Razonamiento multi-paso y cadenas de razonamiento complejas, con soporte de modo de razonamiento (reasoning parser `xing4_0`).
- Planificacion de largo horizonte orientada a agentes.
- Invocacion de herramientas y function calling, pensado para flujos agenticos.
- Ejecucion de tareas de ingenieria complejas (el modelo se presenta como optimizado para este tipo de tareas).
- Decodificacion acelerada mediante Multi-Token Prediction (MTP).
- No se documentan capacidades de vision, audio ni multimodalidad en la informacion disponible.

## Casos de uso

- Orquestacion de agentes autonomos: el modelo puede mantener planes multi-paso con estado persistente gracias a su contexto de 256K tokens y su soporte de tool calling, adecuado para agentes que ejecutan tareas largas con multiples llamadas a APIs.
- Automatizacion de tareas de ingenieria de software: con 4B parametros activos y soporte de function calling, puede integrarse en pipelines que invocan compiladores, linters o ejecutores de tests dentro de un bucle agentico.
- Asistentes conversacionales en chino e ingles: la ventana de 256K permite gestionar conversaciones multi-turno con documentos extensos o historiales largos sin truncado agresivo.
- Analisis de documentos largos y codebases: el contexto extendido a 512K permite procesar repositorios completos o informes extensos en una sola pasada.
- Despliegue en infraestructura Hygon: la variante FlagOS-Hygon incluye imagen Docker y scripts de arranque para vLLM, lo que permite poner el modelo en produccion sobre DCU BW1000 en minutos.
- Evaluacion y benchmarking en entornos domesticos chinos: util para equipos que necesitan validar modelos de razonamiento (Math_500, MMLU, GPQA) sobre hardware no NVIDIA con resultados alineados con la linea base.
- Razonamiento matematico y cientifico: los resultados reportados en Math_500 (97,2) y GPQA_Diamond (67,17) lo hacen adecuado para tareas de resolucion de problemas cuantitativos.

## Benchmarks y rendimiento

| Metrica | Xing4.0-29B-A4B-Nvidia-Origin | Xing4.0-29B-A4B-Hygon-FlagOS |
|---|---:|---:|
| Math_500 | 97,4 | 97,2 |
| MMLU | 85,72 | 85,96 |
| GPQA_Diamond | no disponible | 67,17 |

La linea base NVIDIA procede de FlagEval (https://flageval.baai.ac.cn/#/eval/detail?id=3890). No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 124,9 GB en BF16, por lo que la inferencia en BF16 requiere al menos ~130 GB de memoria agregada. La configuracion de referencia usa 4 aceleradores Hygon DCU BW1000 con tensor-parallel-size 4 y gpu-memory-utilization 0.8.
- GPU recomendadas: Hygon DCU BW1000 (configuracion validada); el proyecto FlagOS tambien publica variantes para NVIDIA, Huawei Ascend, Moore Threads, MetaX, Iluvatar CoreX, Tsingmicro, T-Head y ARM.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; el tamano en BF16 (124,9 GB) lo descarta para GPUs consumer individuales sin cuantizacion adicional.
- Opciones de despliegue: vLLM 0.32.0 con plugin-FL y FlagGems (configuracion oficial de esta variante); imagen Docker `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:xing4.0-29b-a4b-hygon-20261221`; descarga de pesos via ModelScope.
- Latencia y throughput: no disponibles. La configuracion de referencia usa `--max-num-seqs 32`, `--max-num-batched-tokens 8192` y `--max-model-len 262144` con CUDA graphs en modo PIECEWISE.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xing4.0-29B-A4B (esta variante) | 29B / 4B | 256K (512K extendido) | Apache 2.0 | Hugging Face y ModelScope |
| Xing4.0-29B-A4B-Nvidia-Origin | 29B / 4B | 256K (512K extendido) | Apache 2.0 | FlagEval / variantes FlagOS |
| Variantes FlagOS para otras plataformas (Ascend, MetaX, etc.) | 29B / 4B | 256K (512K extendido) | Apache 2.0 | ModelScope y Hugging Face |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada; la unica comparativa documentada es frente a la linea base NVIDIA del mismo modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado principalmente con datos en chino e ingles, es previsible un sesgo linguistico y cultural hacia esos dos idiomas.
- Riesgo de alucinacion: no cuantificado en la model card; como todo LLM sin datos de calibracion publicados, debe validarse en dominios sensibles.
- Limitaciones de contexto o idioma: solo se declaran chino e ingles; no hay soporte documentado para otras lenguas. El contexto maximo verificado en la configuracion de referencia es 262144 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo requiere `trust_remote_code` y codigo personalizado (`custom_code`), lo que implica revisar el codigo remoto antes de ejecutarlo en produccion.
- Caveats de produccion: la variante FlagOS-Hygon depende de componentes FlagOS (FlagTree 0.7.0+hcu3.6, FlagGems 5.5.0.dev0, plugin-FL 0.5.0-dev+hygon-patches) en versiones de desarrollo; el despliegue esta validado sobre 4x DCU BW1000 con vLLM 0.32.0. El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el. El modelo se publica con 44 descargas y 3 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Xing4.0-29B-A4B-BF16-hygon-FlagOS
- FlagEval (linea base NVIDIA): https://flageval.baai.ac.cn/#/eval/detail?id=3890
- AnythingLLM (integracion cliente): https://anythingllm.com/
- Imagen Docker FlagOS-Hygon: harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:xing4.0-29b-a4b-hygon-20261221
- ModelScope (descarga de pesos): `modelscope download --model FlagRelease/Xing4.0-29B-A4B-BF16-hygon-FlagOS`
