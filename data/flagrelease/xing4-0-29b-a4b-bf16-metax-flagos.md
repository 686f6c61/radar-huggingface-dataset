# FlagRelease/Xing4.0-29B-A4B-BF16-metax-FlagOS

## Resumen

Xing4.0-29B-A4B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por China Telecom Artificial Intelligence Technology Co., Ltd. como parte de la familia Xingchen, construido sobre la serie TeleChat1-3. Cuenta con 29.000 millones de parametros totales y solo 4.000 millones activados por token, y esta disenado especificamente para escenarios de agentes de IA: planificacion multi-paso, invocacion de herramientas y cadenas de razonamiento complejas.

La variante publicada en este repositorio, `Xing4.0-29B-A4B-BF16-metax-FlagOS`, es una adaptacion de la comunidad FlagOS para aceleradores MetaX C550 en precision BF16, con imagen Docker y scripts de despliegue listos para usar sobre vLLM 0.24.0. El modelo soporta de forma nativa una ventana de contexto de 256K tokens, extensible hasta 512K, y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en dos factores: por un lado, es el primer modelo de decenas de miles de millones de parametros entrenado integramente en hardware y frameworks domesticos chinos; por otro, la adaptacion multi-chip de FlagOS permite desplegarlo en nueve plataformas de aceleradores distintas, lo que facilita la portabilidad en entornos con hardware heterogeneo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con mHC+MLA+MTP (custom_code) |
| Parametros totales | 29B (segun la model card) |
| Parametros activos | 4B (segun la model card) |
| Longitud de contexto | 256K nativo, extensible a 512K |
| Tipos de cuantizacion | BF16 (esta variante); W4A8 disponible para plataforma ARM |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 124,9 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con atencion multi-cabeza latente (MLA), mecanismo mHC y prediccion multi-token (MTP), orientada a reducir el coste de inferencia manteniendo capacidad de razonamiento: solo 4B de los 29B de parametros se activan por token. Dispone de un parser de razonamiento dedicado (`--reasoning-parser xing4_0` en vLLM), lo que indica soporte estructurado para cadenas de pensamiento durante la generacion.

Segun la model card, se trata del primer modelo chino de decenas de miles de millones de parametros entrenado por completo sobre potencia de computo y frameworks domesticos. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La adaptacion de FlagOS se valido mediante comparacion de precisión frente al stack nativo de NVIDIA sobre benchmarks publicos (FlagEval).

## Capacidades

- Generacion de texto y razonamiento multi-paso en chino e ingles.
- Resolucion de matematicas y problemas cientificos (ver benchmarks).
- Soporte nativo para escenarios de agentes: planificacion de horizonte largo y ejecucion de cadenas de razonamiento complejas.
- Invocacion de herramientas y funciones (tool calling / function calling), segun la descripcion de la model card.
- Modo de razonamiento estructurado con parser especifico (`xing4_0`) en vLLM.
- Procesamiento de tareas de ingenieria complejas y contextos extensos gracias a la ventana de 256K-512K tokens.
- Se desconoce en la informacion disponible si dispone de capacidades de vision, audio u otras modalidades.

## Casos de uso

- Automatizacion de atencion al cliente en chino e ingles: con 256K tokens de contexto puede mantener conversaciones multi-turno muy largas y recordar el historial completo de la interaccion sin truncar.
- Agentes autonomos de tareas de ingenieria: su entrenamiento orientado a horizontes largos y planificacion multi-paso permite descomponer tareas complejas, invocar herramientas externas y ejecutar cadenas de acciones secuenciales.
- Resolucion de problemas matematicos y cientificos: con un 95% en Math_500 en esta variante, es adecuado para asistentes de calculo simbolico o tutorizacion STEM.
- Generacion y refactorizacion de codigo asistida por agentes: combinando tool calling con el modo de razonamiento, puede integrarse en flujos de revision de codigo o pipelines de CI/CD como paso de analisis.
- Despliegue en infraestructura con aceleradores nacionales chinos: al estar adaptado a MetaX C550 (y publicado tambien para T-Head, Huawei Ascend, Hygon, etc.), habilita servicios de IA generativa en entornos con hardware no NVIDIA.
- Sistemas de recuperacion aumentada (RAG) sobre documentos extensos: la ventana de 256K permite ingerir manuales tecnicos o expedientes completos sin fragmentacion agresiva.
- Analisis de documentacion tecnica bilingue chino-ingles en empresas con presencia en ambos mercados.

## Benchmarks y rendimiento

Resultados publicados en la model card para esta variante y la referencia NVIDIA original:

| Metric | Xing4.0-29B-A4B-Nvidia-Origin | Xing4.0-29B-A4B-Metax-FlagOS |
|---|---:|---:|
| Math_500 | 97.4 | 95 |
| MMLU | 85.72 | 85.14 |
| GPQA_Diamond | no disponible | 60.61 |

La variante Metax-FlagOS muestra una degradacion minima (2,4 puntos en Math_500 y 0,58 puntos en MMLU) respecto a la linea base NVIDIA, lo que valida la consistencia de la adaptacion. No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni otros benchmarks adicionales.

## Requisitos de hardware

- El perfil de despliegue validado utiliza 2 GPU MetaX C550 en tensor-parallel de 2, con peso en BF16 y uso de memoria GPU del 90%.
- El repositorio de pesos completo ocupa 124,9 GB en BF16; la model card advierte de que el recuento de parametros no esta verificado y no permite inferir VRAM a partir del mismo.
- Opciones de despliegue: vLLM 0.24.0 con plugin FlagOS (configuracion oficial de referencia), imagen Docker `metax-vllm-0.24.0-pluginfl-tree3.6:xing4.0-metax-20261216`, y descarga de pesos via ModelScope.
- La configuracion de servidor publicada fija `--max-model-len 32768` y `--max-num-seqs 256`, con timeouts de iteracion de 7200 s.
- No se dispone de datos de latencia ni throughput medidos; tampoco se ha confirmado que el modelo pueda ejecutarse en GPU de consumo (RTX 4090 u otras) ni con cuantizaciones ligeras tipo GGUF.
- Existen variantes multi-chip para T-Head, NVIDIA, Moore Threads, Huawei Ascend, Hygon, Iluvatar CoreX, Tsingmicro y ARM (W4A8) publicadas por FlagRelease.
- Para plataforma ARM se ofrece una version cuantizada W4A8, lo que reduce requisitos de memoria, aunque no se detallan cifras exactas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xing4.0-29B-A4B | 29B | 4B | 256K (ext. 512K) | Apache 2.0 | Hugging Face / ModelScope |
| Xing4.0-29B-A4B-Nvidia-Origin | 29B | 4B | 256K (ext. 512K) | Apache 2.0 | FlagEval / FlagRelease |
| TeleChat1-3 (modelo base de la familia) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos comparativos frente a modelos de terceros de la misma categoria (por ejemplo, MoEs de 30B con 3-4B activos), por lo que la comparativa queda limitada a las variantes propias y a la referencia NVIDIA.

## Limitaciones y advertencias

- Idiomas: solo chino e ingles de forma oficial; el rendimiento en castellano u otras lenguas no esta documentado.
- El recuento de parametros (29B totales, 4B activos) no esta verificado segun el propio repositorio; no debe usarse para dimensionar VRAM.
- Requiere `--trust-remote-code` y codigo personalizado (`custom_code`), lo que implica revisar el codigo antes de desplegar en produccion.
- La configuracion de FlagOS exige exportar una lista negra de operadores completa (`VLLM_FL_FLAGOS_BLACKLIST`); omitir entradas como `bmm`/`linear` provoca fallos de compilacion en Triton, segun advierte la propia documentacion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero el modelo se distribuye junto a scripts y dependencias de terceros (FlagOS, vLLM, Triton) cuyas condiciones deben revisarse por separado.
- La ventana de 512K es una extension declarada; la configuracion de servidor publicada solo valida 32K, por lo que el comportamiento a contextos mayores no esta demostrado en la documentacion disponible.
- Sesgos conocidos no documentados; al estar entrenado principalmente con datos chinos, es esperable un sesgo cultural hacia ese dominio, aunque no se proporcionan datos concretos.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Xing4.0-29B-A4B-BF16-metax-FlagOS
- FlagEval (referencia NVIDIA): https://flageval.baai.ac.cn/#/eval/detail?id=3890
- AnythingLLM (guia de integracion): https://anythingllm.com/
- FlagGems: https://github.com/op (URL truncada en la informacion disponible)
- ModelScope: disponible via `modelscope download --model FlagRelease/Xing4.0-29B-A4B-BF16-metax-FlagOS`
