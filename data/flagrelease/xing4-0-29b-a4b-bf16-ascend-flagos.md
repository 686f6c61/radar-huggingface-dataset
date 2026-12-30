# FlagRelease/Xing4.0-29B-A4B-BF16-ascend-FlagOS

## Resumen

Xing4.0-29B-A4B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por China Telecom Artificial Intelligence Technology Co., Ltd. como parte de la familia Xingchen, construido sobre la serie TeleChat1-3. Esta variante concreta, publicada por la comunidad FlagOS bajo el identificador `FlagRelease/Xing4.0-29B-A4B-BF16-ascend-FlagOS`, es una adaptación para hardware Huawei Ascend del modelo oficial `XingChen-AGI/Xing4.0-29B-A4B`. Cuenta con 29.000 millones de parametros totales y solo 4.000 millones activos por token, con una ventana de contexto nativa de 256K tokens ampliable a 512K.

El modelo esta disenado para escenarios de agentes de IA: planificacion multietapa, invocacion de herramientas y ejecucion de cadenas de razonamiento complejas. Segun la model card, se trata del primer modelo de decenas de miles de millones de parametros entrenado integramente con potencia de computo y frameworks nacionales chinos. FlagOS completa la adaptacion multi-chip para nueve plataformas (T-Head, NVIDIA, Moore Threads, Huawei Ascend, MetaX, Hygon, Iluvatar CoreX, Tsingmicro y ARM) el mismo dia del lanzamiento, siete de ellas en BF16 y una (ARM) en cuantizacion W4A8.

La relevancia de esta variante reside en que permite desplegar un modelo de 29B/4B activos en hardware Ascend 910C con un stack software verificable (SGLang 0.5.11, CANN 8.5.0, FlagTree 0.6.0, FlagGems 5.3.0), con resultados de precision alineados con la linea base NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con mHC + MLA + MTP (multi-head Latent Attention, multi-Token Prediction) |
| Parametros totales | 29B |
| Parametros activos | 4B |
| Longitud de contexto | 256K nativa; ampliable a 512K |
| Tipos de cuantizacion | BF16 (esta variante); W4A8 en la variante ARM de FlagOS |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 124,9 GB, precision BF16) |

## Arquitectura y entrenamiento

Xing4.0-29B-A4B emplea una arquitectura MoE sobre un backbone Transformer con tres innovaciones declaradas: mHC, MLA (multi-head Latent Attention) y MTP (multi-Token Prediction). La combinacion de 29B parametros totales con 4B activos reduce el coste de inferencia por token a un orden de magnitud modesto, mientras que la atencion latente se emplea para sostener ventanas de 256K tokens y su extension a 512K. El componente MTP se asocia habitualmente a decodificacion especulativa o prediccion multipaso, aunque la model card no detalla su configuracion exacta.

No se proporcionan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, la existencia o no de fases de RLHF o DPO, ni los detalles de la estrategia de extension de contexto. La model card si indica que el modelo fue entrenado integramente con computo y frameworks domesticos chinos y que hereda la serie TeleChat1-3, pero no detalla la arquitectura interna de cada componente mHC ni la relacion de expertos.

## Capacidades

- Generacion de texto en chino e ingles con soporte de plantilla conversacional (`chat_template.jinja`), segun la model card sin prompt de sistema por defecto.
- Razonamiento matematico de alto rendimiento segun la evaluacion reportada (Math_500 de 95 en Ascend frente a 97,4 en la linea base NVIDIA).
- Conocimiento general evaluado con MMLU (85,47 en Ascend frente a 85,72 en NVIDIA).
- Diseñado para tareas de agente: planificacion de multiples pasos, cadenas de razonamiento complejas y tareas de largo horizonte.
- Soporte de invocacion de herramientas (tool calling) segun se describe en la model card para escenarios de agentes.
- Contexto largo nativo de 256K tokens, ampliable a 512K.
- Adaptacion multi-chip para nueve plataformas (T-Head, NVIDIA, Moore Threads, Huawei Ascend, MetaX, Hygon, Iluvatar CoreX, Tsingmicro y ARM).
- Modo de prediccion multi-token (MTP) integrado en la arquitectura.
- No se declara soporte de vision, audio ni otros modales.

## Casos de uso

- **Agentes de automatizacion de oficina en chino**: el modelo puede encadenar planes, invocar herramientas y mantener contexto de 256K tokens, adecuado para flujos de trabajo largos donde el estado debe conservarse entre pasos.
- **Atencion al cliente multi-turno**: con 256K tokens de ventana, se pueden gestionar conversaciones largas o historiales extensos de cliente sin truncamiento agresivo.
- **Despliegue soberano en Ascend 910C**: la variante FlagOS incluye imagen Docker y scripts de arranque con SGLang 0.5.11 y CANN 8.5.0, permitiendo poner el modelo en produccion en infraestructura Huawei Ascend en cuestion de minutos; util en entornos donde no se permite hardware NVIDIA.
- **Aplicaciones de razonamiento matematico**: el resultado de Math_500 (95 en Ascend) lo posiciona para tutorizacion, resolucion de problemas matematicos o generacion de soluciones paso a paso con razonamiento intermedio.
- **Coordinacion de agentes con tool calling**: el soporte de invocacion de herramientas permite conectarlo a APIs externas (calendarios, bases de datos, sistemas internos) en pipelines de agentes.
- **Sistemas bilingues zh/en en entornos corporativos**: para companias chinas o globales con alta carga de contenido en chino y necesidad de comprender y responder en ingles.
- **Procesamiento de documentos largos en chino**: con 256-512K de contexto, util para analisis de contratos, informes o documentacion empresarial extensa.
- **Investigacion sobre modelos MoE eficientes**: el ratio 29B/4B activos sirve como objeto de estudio para tecnicas de inferencia eficiente y la comparativa entre stacks (NVIDIA nativo frente a Ascend + FlagOS).

## Benchmarks y rendimiento

| Metrica | Xing4.0-29B-A4B-Nvidia-Origin | Xing4.0-29B-A4B-Ascend-FlagOS |
|---|---:|---:|
| Math_500 | 97,4 | 95 |
| MMLU | 85,72 | 85,47 |

La linea base NVIDIA proviene de FlagEval (`https://flageval.baai.ac.cn/#/eval/detail?id=3890`). La diferencia entre ambos stacks es inferior a 2,5 puntos en Math_500 y 0,25 puntos en MMLU, lo que la model card presenta como validacion de la consistencia de precision del stack FlagOS en Ascend.

## Requisitos de hardware

- **VRAM estimada**: no proporcionada en la informacion disponible. El tamano del repositorio (124,9 GB en BF16) sugiere que la carga completa de pesos en BF16 exige del orden de 120 GB de memoria, pero la model card no confirma requisitos exactos ni la sobrecarga de estados KV.
- **GPU/NPU recomendadas**: segun la model card, el despliegue de referencia se realiza en **Huawei Ascend 910C x 4** (tensor parallel 4) con SGLang 0.5.11. La variante NVIDIA se ejecuta sobre plataformas con BF16 y con la linea base oficial; no se detallan modelos concretos (A100, H100, etc.).
- **Cabe en GPU de consumo**: no disponible; la model card solo documenta despliegue en Ascend 910C y no menciona consumer GPUs. El ratio 4B activos podria en teoria permitir cuantizaciones agresivas, pero no hay datos publicados.
- **Opciones de despliegue**: imagen Docker publicada en `harbor.baai.ac.cn/flagrelease-public/xing4.0-29b-a4b-ascend001-...` con SGLang 0.5.11, sglang-fl 0.1.0, FlagTree 0.6.0, FlagGems 5.3.0, CANN 8.5.0 y openEuler 22.03. Descarga de pesos via ModelScope (`modelscope download --model FlagRelease/Xing4.0-29B-A4B-BF16-ascend-FlagOS`). No se menciona vLLM, llama.cpp ni Ollama para esta variante.
- **Latencia y throughput**: no disponibles.
- **Precision**: BF16 en esta variante Ascend; W4A8 en la variante ARM.

## Comparativa con modelos similares

| Modelo | Parametros (total/activos) | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Xing4.0-29B-A4B (esta variante) | 29B / 4B | 256K (adaptable a 512K) | Apache 2.0 | Despliegue verificado en Ascend 910C x 4 con FlagOS |
| Xing4.0-29B-A4B (Nvidia-Origin) | 29B / 4B | 256K (adaptable a 512K) | Apache 2.0 | Linea base oficial del mismo modelo en plataforma NVIDIA |
| Otros modelos MoE de ~30B / ~3-4B activos | no disponible | no disponible | no disponible | No se incluyen referencias concretas en la informacion proporcionada |

No se han facilitado en la informacion disponible comparativas directas con alternativas de la misma categoria (por ejemplo, otros MoE de ~30B con ~3-4B activos); la unica comparativa publicada es la del propio modelo entre stacks NVIDIA y Ascend.

## Limitaciones y advertencias

- **Idiomas**: la model card solo declara chino e ingles; no se garantiza el rendimiento en otros idiomas, incluido el espanol.
- **Riesgo de alucinacion**: como todos los modelos de lenguaje, la model card no documenta tasas especificas de alucinacion ni mecanismos de mitigacion.
- **Sesgos**: no se proporciona informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- **Plantilla conversacional**: la model card exige usar el `chat_template.jinja` oficial del modelo `XingChen-AGI/Xing4.0-29B-A4B` (md5 `990df9caee9eaee9dfd99890ec2d6e6a`), que no inyecta `default_system`; sustituirlo por plantillas distintas puede degradar el rendimiento.
- **Licencia Apache 2.0**: permite uso comercial, modificacion y redistribucion con atribucion; sin embargo, el modelo tiene codigo personalizado (`custom_code`) que conviene revisar antes de integrarlo en produccion.
- **Restricciones de hardware**: esta variante esta especificamente adaptada a Ascend 910C con CANN 8.5.0 y SGLang 0.5.11; no se garantiza su funcionamiento en otras configuraciones sin cambios.
- **Alcance de parametros no verificado**: la model card declara 29B totales y 4B activos, pero esta informacion no ha sido verificada de forma independiente.
- **Repositorio de 124,9 GB**: el espacio de almacenamiento y el ancho de banda de descarga son considerables y deben planificarse.
- **Contexto declarado sin evidencia publicada**: 256K tokens nativos y 512K ampliables segun el autor, pero no se aportan resultados de benchmarks de contexto largo.
- **Datos de entrenamiento no disponibles**: numero de tokens, composicion y fases de alineacion no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Xing4.0-29B-A4B-BF16-ascend-FlagOS
- Linea base NVIDIA (FlagEval): https://flageval.baai.ac.cn/#/eval/detail?id=3890
- Imagen Docker: `harbor.baai.ac.cn/flagrelease-public/xing4.0-29b-a4b-ascend001-gems5.3.0-tree0.6.0-cx0.13.0-pluginnone-vllmnone-sglang0.5.11-sglangfl0.1.0-cp311-ptnpu28-cann85-a64-none:202609181434`
- Modelo oficial de referencia (segun la model card): `XingChen-AGI/Xing4.0-29B-A4B`
