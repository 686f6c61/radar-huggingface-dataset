# FlagRelease/MiniCPM5-15B-A2.5B-BF16-ascend-FlagOS

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de arquitectura MoE dispersa desarrollado por ModelBest, orientado a despliegue nativo en dispositivos de borde como smartphones y PC. Cuenta con 15.002.556.640 parametros totales y 2.500 millones de parametros activos por token, lo que permite separar la capacidad de almacenamiento (15B) del coste computacional por inferencia (2.5B). El modelo esta disenado como base para agentes: razonamiento, uso de herramientas y tareas multi-paso ejecutadas en local.

La version recogida en esta ficha no es el checkpoint original de ModelBest, sino la adaptacion cross-chip realizada por la comunidad Zhongzhi FlagOS sobre su pila de software unificada multi-chip. Esta variante concreta (BF16-ascend-FlagOS) esta empaquetada para ejecutarse sobre Huawei Ascend 910C mediante el runtime SGLang incluido en la imagen FlagOS, y forma parte de un conjunto de adaptaciones que cubre diez plataformas (T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlun, Metax, Moore Threads, Iluvatar, Mac M5 y CIX P1). El interes practico es la portabilidad: el mismo modelo puede desplegarse en centro de datos o en borde ARM sin reescribir el stack.

La relevancia actual radica en dos factores. Primero, el rendimiento declarado por el autor: 11 puntos en el Artificial Analysis Intelligence Index, primer puesto entre modelos de menos de 20B parametros, y resultados de razonamiento matematico competitivos (123/126 en la final del CMO 2026 con test-time scaling generate-verify-refine, y 32 puntos en autoevaluacion IMO 2026 frente a un corte de oro de 29). Segundo, la licencia Apache 2.0, que facilita su integracion comercial. La model card no detalla la longitud de contexto ni la composicion del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa (tipo `minicpm5_moe`, requiere `trust_remote_code`) |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2.500 millones (2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en esta variante; W4A8 en las variantes para CPU de Mac M5 y CIX P1 |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos dispersa: 15B parametros almacenados de los que se activan 2.5B por token, lo que reduce el coste de inferencia respecto a un denso equivalente manteniendo la capacidad del modelo completo. El identificador de arquitectura en el repositorio es `minicpm5_moe` y el checkpoint incluye codigo personalizado, por lo que la carga exige `--trust-remote-code`. La model card no especifica el numero de expertos, el numero de expertos activados por token, el regimen de atencion ni los detalles de la capa de enrutamiento.

En cuanto al entrenamiento, la informacion disponible no detalla el volumen de tokens, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Lo que si se documenta es una estrategia de escalado en tiempo de test denominada generate-verify-refine, usada para obtener los resultados de competicion matematica (CMO 2026 e IMO 2026). El modelo expone un modo de razonamiento controlable mediante el parametro `enable_thinking` en el template de chat, lo que sugiere un entrenamiento orientado a cadenas de razonamiento explicitas. La adaptacion FlagOS anade una capa de portabilidad: kernels optimizados (FlagGems) y un servidor SGLang compilado para NPU Ascend con CANN 9.2 y PyTorch NPU 2.1.3.

## Capacidades

- Generacion de texto y razonamiento general con modo de pensamiento activable (`enable_thinking`).
- Razonamiento matematico de nivel competitivo, con resultados declarados en CMO 2026 e IMO 2026 bajo test-time scaling.
- Capacidades de agente: ejecucion de tareas multi-paso, desarrollo de codigo y analisis de documentos segun la model card.
- Integracion con frameworks de agentes de terceros, mencionandose explicitamente Codex y Claude Code.
- Tool calling y function calling como base del diseno del modelo (agente nativo en dispositivo).
- Soporte bilingue chino-ingles.
- Despliegue en local (inferencia en dispositivo) sin dependencia obligatoria de la nube.
- Servido mediante API compatible con OpenAI (`/v1/chat/completions`) a traves de SGLang.
- No se documentan capacidades de vision, audio ni otros modalidades.

## Casos de uso

- Agente de codigo en local: el modelo puede conectarse a frameworks como Codex o Claude Code y ejecutar tareas de desarrollo multi-paso mediante tool calling, sin enviar el codigo a un servicio externo, lo que resulta adecuado para entornos con requisitos de confidencialidad.
- Asistente de escritorio o movil: con 2.5B parametros activos, la inferencia por token es lo bastante contenida para ejecutarse en PC y, en variantes W4A8, en plataformas ARM como Mac M5 o CIX P1, habilitando asistentes que funcionan sin conexion.
- Analisis de documentos con razonamiento: el modelo puede descomponer un documento en pasos, verificar conclusiones intermedias y refinar la respuesta, aprovechando el patron generate-verify-refine para tareas donde la exactitud importa mas que la latencia.
- Tutoria y resolucion de problemas matematicos: los resultados declarados en olimpiadas lo hacen util para generar soluciones paso a paso con verificacion, en entornos educativos o de investigacion.
- Automatizacion de flujos internos con function calling: integrado en un servidor SGLang con API OpenAI-compatible, puede orquestar llamadas a herramientas internas (consultas a bases de datos, APIs corporativas) en pipelines de automatizacion.
- Despliegue en infraestructura Ascend: la variante de esta ficha permite servir el modelo en Huawei Ascend 910C dentro de un contenedor FlagOS preconfigurado, util para organizaciones con hardware NPU y requisitos de soberania tecnologica.
- Evaluacion y prototipado rapido: la imagen Docker con parametros preconfigurados permite levantar un endpoint funcional en minutos, lo que simplifica la comparacion de calidad frente al stack nativo NVIDIA.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando el checkpoint original sobre NVIDIA con la adaptacion Ascend-FlagOS:

| Metrica | NVIDIA (original) | Ascend (FlagOS) |
|---|---|---|
| Math_500 | 96,40 | 95,00 |
| GPQA_Diamond | 86,9 | 89,90 |

Datos adicionales declarados por el autor, sin tabla comparativa asociada:

| Metrica | Resultado |
|---|---|
| Artificial Analysis Intelligence Index | 11 (primer puesto entre modelos de menos de 20B) |
| CMO 2026 (final, con generate-verify-refine) | 123/126, medalla de oro |
| IMO 2026 (autoevaluacion) | 32 puntos (corte de oro: 29) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 30 GB solo para pesos (el repositorio ocupa 30,0 GB), mas cache KV y overhead del runtime; en la practica se recomienda un acelerador con 40-80 GB.
- GPU/NPU recomendadas: Huawei Ascend 910C (una tarjeta, configuracion validada en la model card con `--tp 1`); el modelo original se distribuye tambien para NVIDIA y otras ocho plataformas via FlagOS.
- Cabe en GPU de consumo: no en BF16 con holgura; las variantes cuantizadas W4A8 estan pensadas para CPU (Mac M5 y CIX P1), no para GPU de consumo. No se documenta una variante GGUF para llama.cpp u Ollama.
- Opciones de despliegue: SGLang (runtime incluido en la imagen FlagOS, con `--device npu`), servidor con API compatible con OpenAI; integracion con AnythingLLM documentada. No se mencionan vLLM, TGI ni llama.cpp para esta variante.
- Parametros de servido validados: `--tp 1`, `--chunked-prefill-size 32768`, `--max-prefill-tokens 65536`, `--max-running-requests 256`, `--mem-fraction-static 0.85`.
- Entorno validado: openEuler 22.03 LTS-SP4, driver 25.5.0, CANN 8.5.0 en host y CANN 9.2 en la imagen, Python 3.12.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos verificables de modelos comparables en la informacion proporcionada. La model card solo establece una comparacion agregada: primer puesto en el AA-Index entre modelos de menos de 20B parametros, sin nombrar a los competidores ni aportar sus puntuaciones. Por tanto, la comparativa con alternativas concretas de la misma categoria (MoE de borde con 2-3B activos) se indica como no disponible.

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (Ascend-FlagOS) | 15B | 2,5B | no disponible | Apache 2.0 | Hugging Face y ModelScope |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse solo con chino e ingles, el comportamiento fuera de esos idiomas es incierto y no esta evaluado.
- Riesgo de alucinacion: no se publican tasas de alucinacion ni evaluaciones de factualidad; los benchmarks presentados son de matemticas y conocimiento cientifico, no de veracidad en generacion abierta.
- Cobertura linguistica limitada: solo zh y en; el castellano no figura entre los idiomas soportados.
- Contexto: la longitud de ventana no se especifica, lo que impide planificar cargas con documentos largos sin una prueba previa.
- Codigo personalizado: el checkpoint requiere `trust_remote_code`, lo que implica ejecutar codigo del autor al cargar el modelo; conviene auditar ese codigo antes de usarlo en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero esta ficha no sustituye la revision de los terminos del checkpoint original de ModelBest ni de los componentes de la imagen FlagOS (SGLang, CANN, driver Ascend), que pueden tener sus propias condiciones.
- Resultados de competicion: las puntuaciones de CMO 2026 e IMO 2026 se obtuvieron con test-time scaling (generate-verify-refine) y, en el caso de IMO, mediante autoevaluacion; no equivalen al rendimiento en una sola pasada sin verificacion.
- Madurez del artefacto: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la adaptacion Ascend esta validada con una unica configuracion de hardware (910C, `--tp 1`); no hay evidencia publica de despliegues a mayor escala.
- Dependencia de plataforma: la variante de esta ficha esta atada al stack Ascend/FlagOS; usarla en NVIDIA u otro hardware requiere el paquete FlagOS correspondiente o el checkpoint original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlagRelease/MiniCPM5-15B-A2.5B-BF16-ascend-FlagOS
- AnythingLLM (integracion documentada): https://anythingllm.com/
- ModelScope (distribucion FlagRelease, referenciada en la model card): no disponible como enlace directo en la informacion proporcionada
- Paper, blog o repositorio de ModelBest sobre MiniCPM5: no disponible en la informacion proporcionada
- Documentacion de FlagOS: no disponible en la informacion proporcionada
