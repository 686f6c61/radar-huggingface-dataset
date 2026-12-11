# ildargiv/Qwen4-35B-A3B-Basalt-sm86-3060-12gb

## Resumen

Qwen4-35B-A3B-Basalt-sm86-3060-12gb es un paquete de inferencia listo para ejecutar del modelo Qwen4-35B-A3B, convertido al formato propietario `.basalt` por el usuario ildargiv para el motor Basalt (fork sm_86). No es un modelo nuevo ni un fine-tuning: es un artefacto de conversion que empaqueta los pesos del Qwen4-35B-A3B (en cuantizacion UD-Q4_K_M) junto con un drafter MTP (multi-token prediction) en un unico fichero de 33,65 GiB, pensado para correr en una sola GPU consumer NVIDIA RTX 3060 de 12 GB bajo Windows.

El modelo subyacente, Qwen4-35B-A3B, es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, desarrollado por el equipo Qwen de Alibaba. La relevancia de este paquete concreto reside en que demuestra que un MoE de 35B puede servirse en una GPU de gama media de 12 GB repartiendo expertos entre VRAM (7,4 GiB, 39%) y RAM del sistema (11,4 GiB, 61%), con velocidades de decodificacion de entre 56 y 84 tok/s segun el tipo de salida.

El pack incluye decodificacion especulativa mediante MTP con un parametro `--spec` ajustable; el autor documenta que `spec 2` es el punto dulce en su host limitado por CPU (Xeon E5-2673 v3 con AVX2, sin AVX-512). La licencia de los pesos es Apache-2.0, heredada del modelo original de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con drafter MTP para decodificacion especulativa |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 16K estable en el host de referencia; 32K puede alcanzar el limite de RAM del motor (no se especifica el contexto maximo nativo del modelo base) |
| Tipos de cuantizacion | UD-Q4_K_M (unica incluida en el pack); KV cache en int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); MIT (motor y tooling) |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt); origen GGUF UD-Q4_K_M |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con capas de mezcla de expertos (MoE): de los 35B parametros totales, solo 3B se activan por token, lo que reduce el coste computacional por paso de decodificacion a costa de requerir almacenar todos los expertos en memoria. El pack anade un drafter MTP (multi-token prediction) de 31 tensores en BF16, obtenido del repositorio oficial `Qwen/Qwen4-35B-A3B` y actualizado a la revision `e45bb952` (2026-05-07). Este drafter permite decodificacion especulativa: el modelo propone varios tokens por paso y el modelo principal los verifica en paralelo.

La conversion se realizo con la herramienta `tools/convert/convert.py` del motor Basalt, con las opciones `--no-vision --no-draft --mtp-source <dir> --compat-bf16`, que reconstruye las secciones mtp, dense+mtp y experts, y regenera hc8. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo original, ya que la model card de este pack no los documenta. El autor advierte que los packs autoconvertidos son mas lentos que los `.basalt` oficiales.

## Capacidades

- Generacion de texto en modo conversacional, prosa y salida estructurada (JSON), con velocidades medidas diferenciadas para cada tipo.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4-35B-A3B (no documentado explicitamente en la model card del pack).
- Decodificacion especulativa mediante MTP con parametro `--spec` (1, 2, 3, 4, 5, 8) para acelerar la generacion.
- Salida estructurada optimizada: el modo JSON alcanza 83,6 tok/s con `spec 2`, frente a 51,9 tok/s en baseline.
- Servicio de inferencia via `basalt.exe serve` con configuracion JSON o parametros de linea de comandos.
- Gestion de KV cache en int8 y control de reserva de RAM (`--ram-reserve-mib`) y `--mmap-experts` para ajustar el reparto VRAM/RAM/SSD.
- Capacidades multimodales: no disponibles en este pack (conversion con `--no-vision`).

## Casos de uso

- Asistente conversacional local en estacion de trabajo con RTX 3060: el pack permite servir un MoE de 35B en 12 GB de VRAM con 56,1 tok/s en conversacion (spec 2), adecuado para chat multi-turno sin depender de la nube.
- Generacion de JSON estructurado en pipelines de datos: con 83,6 tok/s en modo struct (spec 2), es util para extraccion de entidades, clasificacion o rellenado de formularios a granel en local.
- Prototipado de agentes y tool calling en hardware consumer: el motor expone un endpoint `serve` que permite integrar el modelo en flujos de agentes sin GPU de datacenter.
- Desarrollo y pruebas offline en Windows: al ser un pack portable con binarios, configs y scripts, sirve para validar prompts y flujos antes de desplegar en infraestructura mayor.
- Investigacion sobre decodificacion especulativa: el barrido de `spec` documentado (1 a 8) permite estudiar el equilibrio entre aceptacion del drafter y sobre-generacion en hosts limitados por CPU.
- Evaluacion de tecnicas de offload de expertos: el reparto 39% VRAM / 61% RAM con 0% SSD es un caso de referencia para estudiar el rendimiento de MoE con expertos en memoria del sistema.
- Generacion de prosa y documentacion tecnica: 61,3 tok/s en prosa (spec 2) permite redactar textos largos de forma interactiva en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si documenta mediciones de rendimiento del motor (Basalt 0.6.2, fork sm_86) en su host de referencia (RTX 3060 12 GB, Xeon E5-2673 v3, 32 GB DDR4, Windows 10, CUDA 13.0.48):

| Test | spec 2 (recomendado) | spec 0 (baseline) |
|---|---:|---:|
| Decodificacion conversacional | 56,1 tok/s | 43,9 tok/s |
| Decodificacion estructurada (JSON) | 83,6 tok/s | 51,9 tok/s |
| Decodificacion de prosa | 61,3 tok/s | 51,5 tok/s |
| Prefill 16K (motor) | 2183 tok/s | 2165 tok/s |

Barrido de `spec` (conv/struct/prose): spec 1 = 48,5/53,7/51,8; spec 2 = 56,1/83,6/61,3; spec 3 = 54,2/84,7/61,0; spec 4 = 32,3/79,2/57,6; spec 8 = 57,3/79,2/59,0. Mediciones con n=1. Tras actualizar el MTP (2026-05-08), en una sesion con 64 GB RAM: spec 2 = 42,8/47,0/41,8 tok/s; spec 5 = 42,3/56,8/40,1; control con MTP antiguo spec 2 = 41,1/44,6/41,5.

## Requisitos de hardware

- VRAM estimada: 7,4 GiB durante decodificacion (39% de los expertos), con 11,4 GiB en RAM del sistema (61%) y 0% en SSD.
- GPU de referencia: NVIDIA RTX 3060 12 GB (GA106, Ampere, sm_86). El pack esta compilado especificamente para sm_86.
- RAM del sistema: 32 GB para contexto de 16K estable; 64 GB mejora el margen. Con 32K puede alcanzarse el limite de RAM del motor.
- CPU: Xeon E5-2673 v3 (12C/24T, AVX2, sin AVX-512); el pool de expertos en CPU corre sobre AVX2.
- Sistema operativo: Windows 10 19045; driver 616.92; CUDA 13.0.48 (requiere `cublas64_13.dll` y `cublasLt64_13.dll`) y VC++ 2015-2022 x64.
- Cabe en GPU consumer: si, en RTX 3060 12 GB y previsiblemente en otras Ampere sm_86 con 12 GB o mas; no se documenta compatibilidad con otras arquitecturas.
- Opciones de despliegue: motor Basalt (fork sm_86, binarios en releases v0.6.2-sm86-win64-r2); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 56,1 tok/s conversacional, 83,6 tok/s JSON, 61,3 tok/s prosa, prefill 16K a 2183 tok/s (spec 2, n=1).

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base en la informacion proporcionada, por lo que no es posible comparar rendimiento de forma rigurosa. A continuacion se compara a nivel de especificaciones con alternativas de la misma categoria (MoE de ~35B con pocos parametros activos):

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (este pack) | 35B / 3B | 16K estable en este host (nativo no disponible) | Apache-2.0 | Pack `.basalt` en HF; pesos originales en Qwen |
| Qwen4-35B-A3B (GGUF Unsloth) | 35B / 3B | no disponible | Apache-2.0 | GGUF en `unsloth/Qwen4-35B-A3B-GGUF` |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es contra el propio modelo en modo baseline (spec 0) y contra el MTP antiguo, recogidas en la seccion de benchmarks.

## Limitaciones y advertencias

- Es un pack autoconvertido, no una release oficial de Basalt ni de Qwen; el convertidor advierte que estos packs son mas lentos que los `.basalt` oficiales.
- Las mediciones son n=1 por celda; deben tratarse como observaciones, no como garantias.
- El build sm_86 tiene fallbacks sin fusionar en la cola MoE y mid_chain (limitacion del fork).
- El host de referencia no tiene AVX-512, por lo que el pool de expertos en CPU corre en AVX2; en hosts mas rapidos los resultados pueden diferir.
- Contexto: 16K es estable con 32 GB de RAM; 32K puede activar el guard de RAM del motor (mitigable con `--ram-reserve-mib` o `--mmap-experts`).
- Sin capacidades de vision (conversion con `--no-vision`).
- Idiomas soportados no documentados en la model card del pack.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los del modelo base Qwen4-35B-A3B.
- Licencia Apache-2.0 permite uso comercial de los pesos; el motor y el fork son MIT. Verificar terminos del repositorio del fork para el tooling.
- Dependencia de CUDA 13 y de binarios Windows especificos; no se documenta soporte Linux ni otras GPUs.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/ildargiv/Qwen4-35B-A3B-Basalt-sm86-3060-12gb
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fork del motor Basalt para sm_86: https://github.com/ildargiv/basalt-3060-12gb
- Releases del motor (v0.6.2-sm86-win64-r2): https://github.com/ildargiv/basalt-3060-12gb/releases/tag/v0.6.2-sm86-win64-r2
- Sitio del proyecto: https://ildargiv.github.io/basalt-3060-12gb/
- Motor Basalt original: https://github.com/jesdga95/basalt
- Registro de benchmarks: https://github.com/ildargiv/rtx3060-strata-tuning/blob/main/journal/entries/010.md
