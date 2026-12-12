# jcbtc/Apodex1.1-mini-Ciru-Halo-Agent-vllm-strix-halo

## Resumen

Apodex1.1-mini-Ciru-Halo-Agent es un checkpoint cuantizado a 4 bits del modelo multimodal Apodex-1.1-mini, empaquetado junto con una pila de servicio personalizada (Ciru v4.1.2) basada en vLLM y ROCm para su ejecución en hardware AMD Strix Halo (gfx1151). Lo desarrolla el usuario jcbtc, partiendo del modelo base apodex/Apodex-1.1-mini, y su objetivo es ofrecer un servidor de agentes locales con soporte de herramientas, visión y contextos largos sobre una única máquina con memoria unificada, sin necesidad de GPUs de datacenter.

La propuesta diferencial es el perfil de servicio por defecto: 262.144 tokens de capacidad por petición, ocho secuencias activas simultáneas, un pool compartido de 44 GiB para KV y estados recurrentes, caché de prefijos y decodificación especulativa nativa MTP4 con tensores BF16 propios del modelo, sin descargar un drafter externo. El checkpoint incluye el runtime y el plugin necesarios, ya que el formato empaquetado personalizado no puede servirse directamente con vLLM estándar, Transformers o llama.cpp.

Es relevante ahora porque demuestra un flujo completo de despliegue agéntico local sobre AMD (Ryzen AI Max+ 395 / Radeon 8060S, 128 GB de memoria unificada), una alternativa a las pilas habituales centradas en CUDA. La licencia es Apache 2.0, aunque el uso práctico está condicionado al runtime incluido y a la arquitectura concreta para la que fue medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con cabezas MTP (multi-token prediction) para decodificacion especulativa; detalles completos de la arquitectura del modelo base no disponibles |
| Parametros totales | no disponible (la imagen de assets sugiere "Apodex-35B", sin confirmacion en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens por peticion (prompt y salida compartiendo el mismo presupuesto) |
| Tipos de cuantizacion | Checkpoint personalizado de 4 bits; tensores MTP y vision en BF16; KV en BF16 y estado recurrente en FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado en formato custom, servido mediante runtime vLLM/ROCm propio (no compatible con vLLM, Transformers ni llama.cpp estandar) |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base: no se indican numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se detalla es la arquitectura de despliegue. El checkpoint conserva las cabezas MTP nativas en BF16 para decodificacion especulativa especulativa de cuatro tokens (MTP4), junto con un encoder y proyector de vision tambien en BF16 heredados del modelo original. La pila Ciru aplica mejoras propias de prefill compartido, atencion de contexto largo y runtime de herramientas nativas sobre ese stack MTP.

El servidor usa un pool de memoria compartido de 44 GiB para KV y estados recurrentes, con cache de prefijos y un intervalo de retencion de 1.120 tokens. El planificador trabaja con un presupuesto de lote de 8.192 tokens y chunks de prefill largo de 4.480 tokens, con cadencia 4 para prompts iniciales superiores a 8.192 tokens. La plantilla de chat original activa el modo de razonamiento por defecto y los parsers de herramientas y razonamiento son adaptadores estrictos `qwen3_xml` / `qwen3`, lo que sugiere una genealogia de plantilla compatible con la familia Qwen3.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto en la plantilla original.
- Codigo: la model card cita pruebas de HumanEval en su diagnostico interno.
- Matematicas: pruebas de GSM8K en el mismo diagnostico.
- Vision: entrada de imagenes mediante encoder y proyector BF16; clientes OMP deben anunciar `input: [text, image]` para habilitarla.
- Tool calling y function calling nativos, con soporte de llamadas concurrentes (ocho llamadas en la validacion) y continuacion tras resultados de herramientas.
- Razonamiento multi-paso y flujos agénticos con historiales de trabajo largos.
- Reutilizacion de prefijos de hasta 64K tokens validada en las pruebas del runtime.
- Decodificacion especulativa MTP4 integrada, sin drafter externo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de codigo locales: el modelo puede mantener historiales largos de repositorio y ejecutar tool calling para leer ficheros, aplicar parches y lanzar tests, aprovechando los 262.144 tokens de contexto y la cache de prefijos para no reprocesar el prompt en cada turno.
- Automatizacion de operaciones con herramientas concurrentes: con ocho secuencias activas y soporte de llamadas paralelas, encaja en un orquestador que consulta varias APIs o ejecuta comandos en paralelo y consolida resultados.
- Asistente de documentacion tecnica con vision: la entrada image-text-to-text permite analizar capturas de interfaz, diagramas o graficos junto a texto, util para generar guias o responder dudas sobre pantallas.
- Analisis de documentos largos: informes, expedientes o logs de decenas de miles de tokens caben en una sola peticion, con razonamiento y respuesta compartiendo el presupuesto restante.
- Laboratorio de evaluacion en hardware AMD: sirve como banco de pruebas para medir latencia, throughput y calidad de agentes sobre Strix Halo con ROCm, comparando perfiles de contexto y cache.
- Desarrollo y depuracion de harnesses agénticos: al exponer una API compatible con OpenAI en `http://127.0.0.1:8081/v1` con modelo `main`, se puede conectar cualquier cliente agéntico sin adaptadores propios.
- Prototipado de asistentes de atencion al cliente multi-turno en local: el contexto largo y la reutilizacion de prefijos reducen coste en conversaciones con historial extenso, aunque el despliegue queda limitado al hardware soportado.

## Benchmarks y rendimiento

Los datos disponibles son diagnosticos internos seleccionados del build Ciru v3, no estimaciones de precision sobre suites completas. Se ejecutaron con ocho peticiones activas en el pico y sin errores de inferencia ni respuestas truncadas.

| Prueba | Resultado | Notas |
|---|---|---|
| IFEval (estricto) | 7/8 | Diagnostico de 22 preguntas dificiles de Ciru v3 |
| GSM8K | 8/8 | Mismo diagnostico |
| HumanEval | 6/6 | Mismo diagnostico |
| Validacion de runtime Ciru v4 | 15/15 peticiones completadas de forma natural | Ocho llamadas de herramienta concurrentes, continuacion tras resultados, reutilizacion de prefijo de 64K, cargas de longitud mixta y vision |
| Comparativa de salida completa (v4.1.1) | Mejora del 7.9-12.4% a 8 GiB | Clasificada como ruidosa por el autor; los IDs de tokens, razonamiento y respuestas coinciden |

No se han publicado resultados de benchmarks estandar completos (MMLU, MMLU-Pro, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware medido: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y 128 GB de memoria unificada.
- VRAM o memoria unificada: el repo pesa 23,6 GB; el perfil por defecto reserva 44 GiB para KV y estados recurrentes, ademas de los pesos y el runtime.
- GPUs recomendadas: unicamente se documenta Strix Halo con ROCm; no hay datos para A100, H100 ni RTX 4090, y el formato empaquetado no se sirve con vLLM estandar.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo convencionales; el requisito es el hardware AMD soportado por el runtime.
- Despliegue: runtime propio incluido (`runtime/INSTALL-APODEX-RUNTIME.sh` y `bundle/serve.sh`), sobre vLLM con ROCm; no compatible con llama.cpp, Ollama, TGI ni Transformers directos.
- Parametros del lanzador: `--context`, `--cache-gib` y `--max-seqs`; el perfil cualificado es el valor por defecto.
- Latencia y throughput: no disponibles de forma numerica; solo se reporta la validacion de 15/15 peticiones con ocho secuencias activas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apodex1.1-mini-Ciru-Halo-Agent | no disponible | 262.144 tokens | Cuantizado 4 bits + runtime vLLM/ROCm para Strix Halo, agentes y vision | Apache 2.0 | Hugging Face, requiere runtime incluido |
| apodex/Apodex-1.1-mini (base) | no disponible | no disponible | Modelo original multimodal y agéntico | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos de la misma categoria en parametros, rendimiento o contexto.

## Limitaciones y advertencias

- El checkpoint exige el runtime y el plugin suministrados; vLLM estandar, Transformers y llama.cpp no pueden servirlo directamente.
- El pool de memoria es compartido: ocho peticiones no reciben 44 GiB cada una, y no se garantiza que ocho historiales completos de 256K quepan a la vez. Hay que reservar espacio de salida y compactar o recortar historiales antes del limite.
- El servidor no incorpora autenticacion y el lanzador por defecto escucha en `0.0.0.0`; hay que restringirlo a localhost o poner un proxy con autenticacion delante.
- Los clientes deben preservar la plantilla incluida, los esquemas de herramientas, los IDs de llamadas y los mensajes de resultado; alterarlos rompe el tool calling.
- La validacion se limita a diagnosticos seleccionados y a un unico entorno de hardware; no hay estimaciones de precision sobre suites completas.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- La licencia Apache 2.0 cubre los pesos, pero el uso en produccion depende de la estabilidad del runtime y de la disponibilidad de hardware AMD Strix Halo.
- El nombre de la imagen de assets menciona "Apodex-35B", pero la model card no confirma el numero de parametros; no debe asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcbtc/Apodex1.1-mini-Ciru-Halo-Agent-vllm-strix-halo
- Modelo base: https://huggingface.co/apodex/Apodex-1.1-mini
- Notas de parche 4.1.2: PATCH-NOTES-4.1.2.md (en el repositorio del modelo)
- Instrucciones de instalacion y actualizacion: INSTALL.md (en el repositorio del modelo)
- Notas de correcciones del runtime: RUNTIME-FIXES.md (en el repositorio del modelo)
- Resultados de validacion Ciru v4: CIRU-V4-VALIDATION.json (en el repositorio del modelo)
- Resultados y limites de la cualificacion 4.1.1: evaluation/CIRU-V4.1.1-QUALIFICATION.md (en el repositorio del modelo)
- Uso de vision: VISION.md (en el repositorio del modelo)
- Defaults de generacion: bundle/generation-defaults.json (en el repositorio del modelo)
- Repositorio del proyecto Ciru: https://github.com/ciru-ai/ornith-ciru-halo-agent
- Pull request comunitario #2: https://github.com/ciru-ai/ornith-ciru-halo-agent/pull/2
