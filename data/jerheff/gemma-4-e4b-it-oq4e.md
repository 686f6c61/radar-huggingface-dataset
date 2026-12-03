# jerheff/gemma-4-E4B-it-oQ4e

## Resumen

gemma-4-E4B-it-oQ4e es una cuantizacion mixta calibrada en formato MLX del modelo google/gemma-4-E4B-it, desarrollada por el usuario jerheff. El modelo base es un modelo multimodal any-to-any de Google (procesa y genera texto, vision y audio) con aproximadamente 7.941 millones de parametros, y esta cuantizacion lo reduce a unos 5,05 GiB de almacenamiento con un promedio efectivo de 5,467 bits por peso. La relevancia de esta version radica en que permite ejecutar un modelo multimodal de casi 8.000 millones de parametros en hardware Apple Silicon de gama consumer, concretamente un Apple M5 con 32 GB de RAM.

La cuantizacion emplea la herramienta oQ (oMLX v0.8.5.dev1), que asigna precision variable por capas: la mayor parte de los pesos queda en 4 bits (68,9%), una porcion significativa en 5 bits (22,1%), y un pequeno conjunto de capas criticas se mantiene en 6, 8 o incluso BF16 (5,95%). Esta distribucion busca preservar la calidad en las capas mas sensibles mientras reduce el tamano total. El modelo esta pensado exclusivamente para el ecosistema MLX de Apple, por lo que no es directamente utilizable en GPUs NVIDIA o en despliegues CUDA convencionales.

La model card reporta mediciones de rendimiento reales sobre Apple M5, incluyendo throughput de prefill y decodificacion a distintas longitudes de contexto, y recomienda el uso de un modelo drafter (gemma-4-E4B-it-assistant) para acelerar la decodificacion especulativa entre 1,4 y 1,9 veces. Tambien incluye una evaluacion privada de uso de herramientas con un 96% de acierto, lo que la hace interesante para prototipos de agentes en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (any-to-any: texto, vision, audio); cuantizacion mixta MLX |
| Parametros totales | 7.941.100.874 (~7,94B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se miden rendimientos hasta 32K en la model card, pero no se especifica el maximo) |
| Tipos de cuantizacion | Mixta calibrada oQ4e: affine 4-bit grupo 64, 5-bit grupo 64, 6-bit grupo 64, 8-bit grupo 64 y BF16; promedio efectivo 5,467 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (sujeta a la licencia Gemma 4 de Google) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B-it es un modelo multimodal any-to-any de Google que integra componentes de lenguaje (7,469B de pesos logicos), vision (0,167B) y audio (0,305B). La cuantizacion preserva la estructura completa del modelo original, incluyendo los modulos de vision y audio, aunque con distinta asignacion de bits. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica principal de esta version es la cuantizacion mixta calibrada oQ4e, que asigna precision de forma no uniforme: el 68,9% de los pesos logicos se almacena en 4 bits, el 22,1% en 5 bits, el 3,05% en 6 bits, una fraccion minima en 8 bits y el 5,95% se mantiene en BF16. Esta estrategia busca minimizar la perdida de calidad en capas sensibles mientras reduce el tamano total a 5,05 GiB. La model card tambien documenta el uso de decodificacion especulativa mediante un modelo drafter (gemma-4-E4B-it-assistant, ~0,16 GB), que acelera la decodificacion entre 1,4 y 1,9 veces con una tasa de aceptacion de borradores entre el 62% y el 85% segun la longitud de contexto.

## Capacidades

- Generacion de texto y conversacion multi-turno (modelo -it, ajustado para instrucciones).
- Procesamiento y generacion multimodal any-to-any: entrada y salida de texto, vision y audio (segun el pipeline_tag y los componentes de pesos vision/audio).
- Razonamiento y respuesta a instrucciones complejas, heredado del modelo base Gemma 4.
- Uso de herramientas (tool calling / function calling): la model card reporta 101/105 (96%) en una evaluacion privada de 35 escenarios x 3 semillas, con el drafter activado.
- Capacidades agenticas multi-paso: escenarios de chat, tareas en segundo plano, herramientas de datos, memoria y recordatorios.
- Decodificacion especulativa compatible con el modelo assistant de Google para acelerar la inferencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado de agentes locales en Apple Silicon: el modelo soporta tool calling con un 96% de acierto en la evaluacion del autor, por lo que puede usarse para construir asistentes que gestionen recordatorios, memoria y tareas en segundo plano directamente en un Mac con M5 y 32 GB.
- Asistente personal multimodal en local: al conservar los modulos de vision y audio, puede procesar imagenes y audio ademas de texto, util para aplicaciones de accesibilidad o transcripcion con comprension de contexto en un portatil Apple.
- Generacion de codigo y asistencia al desarrollo: el modelo base esta ajustado para instrucciones y puede integrarse en editores o flujos de trabajo locales; la cuantizacion de 5,05 GiB permite mantenerlo cargado junto con otras herramientas en un equipo de 32 GB.
- Chat de atencion al cliente en prototipos: con contexto medido hasta 32K tokens, puede gestionar conversaciones multi-turno con historial largo en entornos de demostracion o pruebas internas sobre hardware Apple.
- Investigacion en cuantizacion: el checkpoint documenta con detalle la distribucion de bits por componente (lenguaje, vision, audio) y el rendimiento a distintas longitudes de contexto, lo que lo convierte en un caso de estudio util para quienes investigan tecnicas de cuantizacion mixta.
- Evaluacion de decodificacion especulativa: la model card proporciona tasas de aceptacion y aceleraciones concretas con el drafter, lo que permite reproducir y comparar configuraciones de inferencia acelerada en MLX.
- Despliegue de demos offline: al no requerir conexion ni GPU dedicada, es adecuado para demostraciones en ferias, entornos air-gapped o aplicaciones de escritorio que necesiten privacidad de datos.

## Benchmarks y rendimiento

La model card no incluye benchmarks academicos estandar (MMLU, HumanEval, GSM8K, etc.). Los datos de rendimiento disponibles son mediciones de inferencia y una evaluacion privada de uso de herramientas:

| Metrica | Resultado |
|---|---|
| Tool calling (eval privada, 35 escenarios x 3 semillas, con drafter) | 101/105 (96%) |
| Prefill a 1K contexto (Apple M5, oMLX) | ~2.000 tok/s |
| Prefill a 32K contexto | ~1.540 tok/s |
| Decodificacion a 1K sin drafter | 39,1 tok/s |
| Decodificacion a 1K con drafter | 76,1 tok/s (aceptacion 85%) |
| Decodificacion a 32K sin drafter | 25,5 tok/s |
| Decodificacion a 32K con drafter | 36,7 tok/s (aceptacion 62%) |

No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~5,5 GB cargado en memoria (5,05 GiB de pesos en disco, 5,426 GB de tamano de repo).
- Hardware de referencia: Apple M5 base con 32 GB de RAM unificada, motor oMLX nativo.
- GPU recomendadas: exclusivamente Apple Silicon (M-series) por el formato MLX; no compatible de forma nativa con CUDA/NVIDIA.
- Cabe en GPU consumer: si, en equipos Apple Silicon con al menos 8-16 GB de RAM unificada (el modelo ocupa ~5,5 GB, dejando margen para el sistema y el drafter de ~0,16 GB).
- Opciones de despliegue: oMLX (motor nativo), libreria MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: prefill de ~1.540-2.100 tok/s y decodificacion de 25,5-76,1 tok/s segun contexto y uso de drafter (medido en Apple M5, 32 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| jerheff/gemma-4-E4B-it-oQ4e | 7,94B | no disponible (medido hasta 32K) | MLX safetensors, 5,467 bits/peso | apache-2.0 (licencia Gemma 4) | Cuantizacion mixta para Apple Silicon; 5,05 GiB |
| google/gemma-4-E4B-it | 7,94B (aprox.) | no disponible | safetensors (BF16) | licencia Gemma 4 | Modelo base sin cuantizar; mayor tamano en disco y memoria |
| google/gemma-4-E4B-it-assistant | ~0,16 GB | no disponible | MLX | licencia Gemma 4 | Drafter para decodificacion especulativa, no es un modelo autonomo |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Exclusivo de Apple Silicon: el formato MLX no es portable a GPUs NVIDIA ni a la mayoria de stacks de servidor convencionales, lo que limita su uso en produccion sobre infraestructura cloud estandar.
- Idiomas soportados no documentados: la model card no especifica la cobertura linguistica, por lo que no se puede garantizar calidad en castellano u otros idiomas sin evaluacion propia.
- Longitud de contexto maxima no confirmada: aunque se miden rendimientos hasta 32K, no se indica el limite oficial del modelo base.
- Riesgo de alucinacion en acciones de agente: la model card advierte que en el 4% de fallos de la evaluacion de tool calling el modelo afirmaba haber guardado una memoria o encolado una tarea sin realizar la llamada real; se recomienda anadir verificacion en la aplicacion para turnos con multiples acciones.
- Sin benchmarks academicos publicados: no hay datos de MMLU, HumanEval, GSM8K ni similares, lo que dificulta comparar su calidad frente a alternativas.
- Licencia: aunque el repo declara apache-2.0, el uso esta sujeto a la licencia Gemma 4 de Google, que puede imponer restricciones adicionales para uso comercial; conviene revisar el enlace de licencia antes de desplegar.
- Modelo derivado de terceros: al ser una cuantizacion no oficial de un usuario independiente (43 descargas, 0 likes), no cuenta con el respaldo ni las garantias de Google.
- Perdida de calidad por cuantizacion: el promedio de 5,467 bits/peso implica una degradacion potencial frente al modelo BF16 original, no cuantificada en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jerheff/gemma-4-E4B-it-oQ4e
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo drafter recomendado: https://huggingface.co/google/gemma-4-E4B-it-assistant
- Herramienta de cuantizacion oQ / oMLX: https://github.com/jundot/omlx
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
