# FlagRelease/MiniCPM5-15B-A2.5B-BF16-ascend-FlagOS

## Resumen

MiniCPM5-15B-A2.5B es un modelo base de tipo agente nativo para entornos edge desarrollado por ModelBest, disenado para ejecutarse en dispositivos como telefonos moviles y PC. Emplea una arquitectura MoE dispersa con 15.000 millones de parametros totales y 2.500 millones de parametros activos, lo que permite un equilibrio entre capacidad de razonamiento y requisitos de computo reducidos. La adaptacion publicada por la comunidad FlagOS de Zhongzhi (repositorio FlagRelease) es una variante BF16 optimizada para Huawei Ascend que permite desplegar el modelo sobre la pila de software multicip FlagOS sin modificar los pesos originales.

La relevancia de esta ficha concreta radica en que FlagOS completa la adaptacion cross-chip desde el dia cero, cubriendo 10 plataformas (T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlun, Metax, Moore Threads, Iluvatar, Mac M5 y CIX P1). Segun los datos publicados por el autor, el modelo obtuvo 11 puntos en el Artificial Analysis Intelligence Index (primer puesto entre modelos de menos de 20.000 millones de parametros) y logro 123 de 126 puntos en la final del CMO 2026 mediante una estrategia de test-time scaling "generate-verify-refine".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa (minicpm5_moe, codigo personalizado) |
| Parametros totales | 15.000 millones (15B) |
| Parametros activos | 2.500 millones (2,5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (variante Ascend); el ecosistema FlagOS ofrece W4A8 para plataformas CPU (Mac M5 y CIX P1) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |
| Tarea (pipeline) | no disponible |
| Tamano del repo | 30,0 GB |
| Fecha de creacion | 2026-11-30 |
| Ultima actualizacion | 2026-12-24 |

## Arquitectura y entrenamiento

El modelo utiliza una arquitectura de mezcla de expertos (MoE) dispersa con 15.000 millones de parametros totales de los que solo se activan 2.500 millones por token, lo que reduce drasticamente el coste computacional por inferencia frente a un modelo denso del mismo tamano. La implementacion requiere codigo personalizado (`custom_code`), por lo que es necesario cargarlo con `--trust-remote-code`. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion practica de esta variante es la integracion con la pila FlagOS (FlagTree 0.7.1, FlagGems 5.5.0 y sglang-fl 0.1.0), que abstrae las diferencias de hardware entre chips de distintos fabricantes. El repositorio incluye una imagen Docker especifica para Huawei Ascend 910C con SGLang 0.5.18 y CANN 9.2, con scripts de arranque preconfigurados. Segun el autor, la validacion de consistencia frente a la pila nativa de NVIDIA muestra diferencias minimas en benchmarks publicos.

## Capacidades

- Generacion de texto y razonamiento general en chino e ingles.
- Razonamiento matematico avanzado: el autor reporta 123/126 en la final del CMO 2026 con test-time scaling y 32 puntos en autoevaluacion IMO 2026 (umbral de oro: 29).
- Capacidades de agente: interfaz con frameworks como Codex y Claude Code para tareas multi-paso.
- Soporte de tool calling y function calling para ejecucion local de tareas.
- Desarrollo de codigo y analisis de documentos en flujos de agente.
- Estrategia de test-time scaling "generate-verify-refine" para tareas de razonamiento dificiles.
- Ejecucion local en dispositivos edge (moviles y PC) gracias a los 2,5B de parametros activos.
- Orientado a despliegue cloud-to-edge seleccionable por el desarrollador segun la infraestructura disponible.

## Casos de uso

- Asistente de programacion local en PC o portatil: el modelo puede conectarse a frameworks de agente como Claude Code o Codex y ejecutar ciclos multi-paso de edicion y verificacion de codigo sin salir del dispositivo, reduciendo la dependencia de APIs en la nube.
- Analisis de documentos en movil: con 2,5B de parametros activos y soporte de tool calling, puede resumir, extraer datos y responder preguntas sobre documentos locales en dispositivos ARM con poca memoria disponible.
- Razonamiento matematico asistido: la estrategia generate-verify-refine permite usar el modelo para resolver problemas de olimpiadas y competiciones, verificando y refinando la solucion antes de entregarla.
- Agentes de automatizacion de escritorio: el modelo puede orquestar llamadas a herramientas locales (sistema de archivos, busqueda, scripts) en flujos de multiples pasos para tareas administrativas o de investigacion.
- Despliegue en centros de datos sobre Ascend: gracias a la imagen FlagOS-Ascend y SGLang, se puede servir el modelo en un nodo Huawei Ascend 910C con `--tp 1` para cargas de inferencia concurrentes (hasta 256 peticiones simultaneas en la configuracion publicada).
- Inferencia soberana o regulada: al ser Apache 2.0 y soportar chips nacionales (Kunlun, Metax, Hygon, Iluvatar, T-Head), encaja en entornos que exigen soberania tecnologica y ejecucion local sin salida a servicios extranjeros.
- Evaluacion comparativa de hardware: la ficha incluye un baseline verificado frente a NVIDIA con diferencias de 0,2 puntos en Math_500 y 0,12 en MMLU, lo que permite usar este despliegue como referencia para validar rendimiento en Ascend.

## Benchmarks y rendimiento

| Benchmark | MiniCPM5-15B-A2.5B-Nvidia-Origin | MiniCPM5-15B-A2.5B-Ascend-FlagOS |
|---|---:|---:|
| Math_500 | 97,2 | 97 |
| MMLU | 90,77 | 90,65 |

Otros resultados mencionados en la model card, sin tabla detallada:

| Indicador | Resultado |
|---|---|
| Artificial Analysis Intelligence Index | 11 puntos (primer puesto entre modelos <20B) |
| CMO 2026 (final) | 123/126 (con test-time scaling, medalla de oro reconocida) |
| IMO 2026 (autoevaluacion) | 32 puntos (umbral de oro: 29) |

El baseline de NVIDIA proviene de FlagEval (https://flageval.baai.ac.cn/#/eval/detail?id=3887). No se han publicado resultados de HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 30,0 GB en BF16, por lo que se necesita aproximadamente esa cantidad de memoria para cargar los pesos completos. En cuantizacion W4A8 (disponible solo para CPU) el requisito baja significativamente, aunque no se especifica el valor exacto.
- GPUs/NPUs recomendadas: Huawei Ascend 910C (validado en la model card, con una tarjeta y `--tp 1`); Ascend 910B requiere montajes adicionales de CANN 9.2.1 y `SOC_VERSION=ascend910b1`. Tambien existe variante BF16 para NVIDIA y otros seis chips (T-Head, Hygon, Kunlun, Metax, Moore Threads, Iluvatar).
- En consumer GPU: no disponible en la model card; con 30 GB de pesos en BF16 no cabe en consumidores de 24 GB sin cuantizacion. Las variantes W4A8 estan orientadas a CPU (Mac M5 y CIX P1), no a GPU consumer.
- Opciones de despliegue: SGLang 0.5.18 con `sglang-fl 0.1.0` sobre FlagGems 5.5.0 y FlagTree 0.7.1; la imagen Docker `harbor.baai.ac.cn/flagrelease-public/minicpm5-15b-a2.5b-ascend001-...` permite despliegue en minutos. Compatible con clientes OpenAI-style (`/v1/chat/completions`) y guia de integracion con AnythingLLM.
- Configuracion publicada de servidor: `--device npu --tp 1 --disable-radix-cache --chunked-prefill-size 32768 --max-prefill-tokens 65536 --max-running-requests 256 --mem-fraction-static 0.85`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos (MoE) | Licencia | Hardware objetivo | Contexto | Notas |
|---|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (esta ficha, Ascend-FlagOS) | 15B | 2,5B | Apache 2.0 | Ascend 910C/B, otros 9 chips FlagOS | no disponible | AA-Index 11; Math_500 97; MMLU 90,65 |
| MiniCPM5-15B-A2.5B-Nvidia-Origin | 15B | 2,5B | Apache 2.0 | NVIDIA | no disponible | Rendimiento de referencia: Math_500 97,2; MMLU 90,77 |
| Modelos <20B evaluados en AA-Index | no disponible | no disponible | no disponible | no disponible | no disponible | El autor afirma que MiniCPM5 es primero en su categoria, sin listar cuales son |
| Otras variantes FlagOS para Ascend del ecosistema | no disponible | no disponible | no disponible | Ascend | no disponible | No se proporcionan nombres concretos en la informacion disponible |

No hay modelos comparables adicionales detallados en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado por la plataforma (aviso de Hugging Face); el tamano de pesos en BF16 (30 GB) es coherente con 15B, pero la cifra oficial no esta contrastada.
- Solo se declaran idiomas chino e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no se indica en la ficha; no se pueden garantizar ventanas largas de conversacion.
- Requiere `trust_remote_code` y codigo personalizado (`minicpm5_moe`), lo que implica revisar el codigo del repositorio antes de ejecutarlo en produccion.
- La variante W4A8 solo esta disponible para CPU (Mac M5 y CIX P1); no hay cuantizaciones GPU documentadas para consumer.
- Las pruebas del autor son en su mayoria autoevaluaciones o resultados internos (AA-Index 11, CMO 2026, IMO 2026); no hay validacion independiente en gran escala publicada.
- Riesgo de alucinacion estandar en modelos de 2,5B activos; para tareas criticas conviene encadenar verificacion (como propone la propia estrategia generate-verify-refine).
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero no exime de cumplir las condiciones de los componentes FlagOS (FlagTree, FlagGems, SGLang) ni de la imagen Docker.
- El despliegue en Ascend 910C requiere CANN 9.2, driver 25.5.0 y permisos `--privileged` en Docker; en Ascend 910B se necesita un montaje adicional, lo que complica entornos no controlados.
- Solo 32 descargas y 0 likes en el momento de la consulta: comunidad pequena, sin soporte comunitario verificado.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/MiniCPM5-15B-A2.5B-BF16-ascend-FlagOS
- Baseline NVIDIA en FlagEval: https://flageval.baai.ac.cn/#/eval/detail?id=3887
- AnythingLLM: https://anythingllm.com/
- Paper: no disponible en la informacion proporcionada.
- Blog: no disponible en la informacion proporcionada.
- Repositorio de codigo: no disponible en la informacion proporcionada.
- Demo: no disponible en la informacion proporcionada.
