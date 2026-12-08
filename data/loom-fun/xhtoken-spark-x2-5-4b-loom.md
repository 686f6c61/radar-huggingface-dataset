# loom-fun/XHToken-Spark-X2.5-4B-loom

## Resumen

XHToken-Spark-X2.5-4B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Spark-X2.5-4B-Q4_K_M.gguf`, publicado por XHToken bajo el identificador `XHToken/Spark-X2.5-4B-GGUF`. Lo desarrolla el colectivo loom-fun como parte del ecosistema Loom, un stack de inferencia orientado a GPUs AMD (ROCm) que incluye el servidor `loom-serve` y la herramienta de distribucion `loom-fetch`. El objetivo no es ofrecer un modelo nuevo, sino un artefacto listo para ejecutar un modelo de 4B parametros en hardware AMD concreto: la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la GPU de estacion de trabajo Radeon AI PRO R9700 (gfx1201, 32 GB).

La relevancia del paquete es fundamentalmente de infraestructura: demuestra y cuantifica el rendimiento de un motor de inferencia alternativo frente a llama.cpp en GPUs AMD, con mediciones publicas de decode y prefill. El modelo subyacente es un transformer denso de 4B parametros cuantizado en Q4_K_M, con soporte de modo thinking opcional (las etiquetas think aparecen en el ejemplo de peticion mediante `enable_thinking`). La ficha tecnica del modelo base (arquitectura exacta, contexto, datos de entrenamiento) no se detalla en la informacion disponible; esta ficha describe el paquete Loom y lo que se puede afirmar con certeza a partir de los datos publicados.

El paquete se publico el 7 de noviembre de 2026 y se actualizo el 4 de diciembre de 2026, con 75 descargas y 0 likes en el momento de la consulta. La licencia es MIT tanto en el paquete como en el modelo base declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Spark-X2.5-4B; detalles de capas y atencion no disponibles) |
| Parametros totales | 4B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card; las pruebas de rendimiento usan contextos de hasta 32k tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint `Spark-X2.5-4B-Q4_K_M.gguf`) empaquetado como artefacto Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre la arquitectura interna ni el proceso de entrenamiento del modelo base Spark-X2.5-4B. Lo unico verificable es que se trata de un transformer denso de aproximadamente 4B parametros distribuido en GGUF con cuantizacion Q4_K_M, y que el checkpoint se sirve "sin modificar" respecto al original de XHToken. No se documentan numero de tokens de entrenamiento, composicion del dataset, ni fases de RLHF/DPO.

La innovacion tecnica relevante esta en la capa de despliegue: Loom genera presets especificos por GPU (`chat` para Strix Halo, `chat-r9700` para la R9700) con un pool de memoria de asignacion fija (`--pool_backing=fixed`) y espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`). El paquete no incluye cabezal MTP ni drafter, por lo que la decodificacion especulativa no esta disponible en este artefacto (la propia model card lo indica como "n/a").

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo thinking opcional, controlable por peticion con `chat_template_kwargs.enable_thinking`.
- Servicio multiusuario: el benchmark reporta agregacion de 4 streams concurrentes.
- Procesamiento de contextos largos: se miden prefill y decode con contextos de hasta 32k tokens.
- Despliegue en GPUs AMD via ROCm (gfx1151 y gfx1201).
- Integracion con Lemonade mediante `lemonade pull`.
- Tool calling, function calling, agentes, vision, audio y capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en APU Strix Halo: un equipo con Ryzen AI Max+ 395 puede servir el modelo con `loom-serve` a velocidades de decode superiores a 70 tok/s en contexto corto, adecuado para asistentes locales sin GPU dedicada.
- Servicio de chat en estacion de trabajo con R9700: la GPU de 32 GB permite alojar el modelo Q4_K_M con margen amplio y atender peticiones concurrentes; util para prototipos internos de aplicaciones conversacionales.
- Evaluacion comparativa de motores de inferencia: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm y Vulkan, lo que lo convierte en un banco de pruebas para decidir el stack en hardware AMD.
- Procesamiento de documentos de hasta 32k tokens: el prefill medido (hasta ~2900 tok/s en Strix Halo) permite resumir o extraer informacion de documentos largos en pocos segundos.
- Integracion en pipelines con interfaz OpenAI: cualquier cliente compatible con la API de chat (SDKs, orquestadores, frameworks de agentes basicos) puede apuntar a `127.0.0.1:8080` sin adaptadores.
- Modo thinking para tareas que requieren razonamiento explicito: activando `enable_thinking` se puede separar la fase de razonamiento de la respuesta final en aplicaciones de analisis.
- Despliegue reproducible con Lemonade: equipos que ya usan Lemonade pueden incorporar el modelo con un solo comando, simplificando la distribucion en flotas de maquinas AMD.

## Benchmarks y rendimiento

Rendimiento de inferencia medido en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), comparado con la mejor variante de llama.cpp (ROCm b1374 o Vulkan b12211):

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 72,2 | +18 % | 87 % |
| Decode tok/s, contexto 2k | 68,4 | +18 % | 86 % |
| Decode tok/s, contexto 32k | 50,3 | +21 % | 89 % |
| Prefill tok/s, documento 1k | 2879,2 | +78 % | 38 % |
| Prefill tok/s, documento 2k | 2899,3 | +68 % | 39 % |
| Prefill tok/s, documento 8k | 2908,4 | +71 % | 41 % |
| Prefill tok/s, documento 16k | 2596,8 | +69 % | 39 % |
| Prefill tok/s, documento 32k | 2211,4 | +74 % | 38 % |
| 4 streams, decode agregado tok/s | 244,3 | +51 % | 82 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a |

Metodologia declarada: mediana de 3 sesiones (2 para 4 streams), mismos prompts y mismo tipo de runner, sin tuning en ninguno de los dos motores. La roofline se calcula para 216 GB/s de ancho de banda y 59 TFLOP/s. Los resultados de la Radeon AI PRO R9700 aparecen truncados en la informacion disponible. No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada: un GGUF Q4_K_M de 4B parametros ocupa aproximadamente 2,5-3 GB de pesos; con overhead de contexto y pool fijo, el consumo total es de unos pocos GB, muy por debajo de los 32 GB de la R9700 y de la memoria unificada de Strix Halo.
- GPUs soportadas explicitamente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU de consumo: no se documenta soporte para GPUs consumer AMD o NVIDIA; el paquete esta orientado a ROCm sobre las dos plataformas citadas.
- Opciones de despliegue: `loom-serve` (con `loom-fetch` para descargar el artefacto) o Lemonade (`lemonade pull loom-fun/XHToken-Spark-X2.5-4B-loom`).
- Throughput medido en Strix Halo: 72,2 tok/s de decode en contexto corto, 50,3 tok/s a 32k, 244,3 tok/s agregados con 4 streams y prefill de hasta ~2900 tok/s.
- Parametros de ejecucion recomendados por el autor: `--pool_backing=fixed` y `completion_spin_ns=4294967295` (espera activa, consume CPU mientras la GPU trabaja).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| XHToken-Spark-X2.5-4B-loom | 4B | hasta 32k en pruebas | GGUF Q4_K_M + Loom | MIT | Paquete de despliegue optimizado para GPUs AMD |
| XHToken/Spark-X2.5-4B-GGUF (base) | 4B | no disponible | GGUF | MIT | Checkpoint original, sin preset de motor |
| llama.cpp (ROCm/Vulkan) con el mismo GGUF | 4B | configurable | GGUF | MIT | Motor generico; referencia de rendimiento en la comparativa |

No se dispone de datos para comparar con otros modelos de 4B de la misma categoria en terminos de calidad. La comparativa disponible es de motor de inferencia, no de modelo.

## Limitaciones y advertencias

- La model card no documenta sesgos, idiomas, datos de entrenamiento ni evaluaciones de calidad; no hay base para afirmar nada sobre robustez o alucinacion mas alla de lo habitual en modelos de 4B.
- El paquete es especifico de hardware: los presets estan generados para gfx1151 y gfx1201; en otras GPUs el rendimiento o la compatibilidad no estan garantizados.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU de forma continua durante la inferencia; en entornos con CPU limitada puede degradar el rendimiento global.
- No hay decodificacion especulativa disponible (sin cabezal MTP ni drafter publicado para este modelo exacto).
- Las mediciones comparativas se tomaron en fechas distintas para Loom y llama.cpp y en runners potencialmente distintos; el propio autor advierte de que no se re-midio llama.cpp para este paquete.
- El modelo base tiene 4B parametros: no es adecuado para tareas que exijan razonamiento complejo o conocimiento factual extenso sin verificacion.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar las condiciones del modelo base original por si hubiera terminos adicionales no reflejados en el paquete.
- El paquete tiene muy poca adopcion (75 descargas, 0 likes) y no cuenta con validacion de la comunidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun/XHToken-Spark-X2.5-4B-loom
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B-GGUF
- Repositorio del sistema Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark Loom (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/46556702148
- Ejecucion de benchmark llama.cpp (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/43390795404/job/131769975724
