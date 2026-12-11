# lecuong25/HEF-EmbodiedDirector-Qwen3.5-4B-GGUF

## Resumen

HEF-EmbodiedDirector-Qwen3.5-4B es un ajuste fino (LoRA) del modelo base Qwen3.5-4B, desarrollado por lecuong25 dentro del proyecto de investigacion Holistic-Embodied-Flow (HEF). El modelo esta especializado en la generacion de direccion artistica para animacion 3D de personajes VRM con esqueletos de 55 huesos, es decir, traduce instrucciones en lenguaje natural a secuencias de keyframes y parametros de movimiento corporal y facial. Se distribuye en formato GGUF con dos cuantizaciones (Q3_K_M y Q4_K_M) pensadas para ejecutarse en GPUs de consumo con solo 4 GB de VRAM.

El modelo resuelve el problema de dirigir animaciones de avatares 3D en tiempo real desde hardware modesto, un escenario tipico de companeros virtuales, VTubers o aplicaciones de escritorio. La propuesta tecnica se apoya en destilacion desde un profesor MoE de 122B parametros hacia un modelo denso de 4B, con un entrenamiento bilingue (vietnamita e ingles) de 400K muestras y una exportacion directa en un solo paso desde BF16 a GGUF.

Es relevante ahora porque demuestra que tareas de control embodied complejas (cinematica de 55 huesos, gates fisicos, bloqueo de mandibula) pueden ejecutarse a 40 tok/s en una RTX 3050 de 4 GB, con metricas reportadas de 1,02 cm de MPJPE en dominio. El repositorio incluye los pesos GGUF, el adaptador LoRA, un informe de evaluacion y demos en video de cuatro vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-4B) con ajuste LoRA |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M (Slim), Q4_K_M (MaxPrec); adaptador LoRA en .pt; base en BF16 |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (qwen35_4b_omni_v2_q3_k_m.gguf, qwen35_4b_omni_v2_q4_k_m.gguf), LoRA en .pt |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer densa de Qwen3.5-4B y se especializa mediante un adaptador LoRA entrenado sobre 400K muestras bilingues (vietnamita e ingles). El entrenamiento sigue un regimen de destilacion desde un profesor MoE de 122B parametros (Qwen3.5-122B-A10B) con el conjunto de datos Full55-v3, orientado a la generacion de movimientos sobre un esqueleto de 55 huesos con gates fisicos verificables. El adaptador LoRA resultante ocupa 116,37 MB y se exporta directamente desde BF16 a las cuantizaciones Q3_K_M y Q4_K_M en un solo paso.

La innovacion principal es el enfoque Holistic-Embodied-Flow, que combina la generacion de keyframes corporales y faciales con restricciones fisicas explicitas (pies plantados, bloqueo de mandibula en modo escucha, ausencia de arrastre de pose entre turnos, microgrados de libertad como el encogimiento de clavicula de +22 grados). El modelo no es un generador de texto generalista: su salida esta estructurada para alimentar un motor de animacion 3D. No se detalla en la informacion disponible si se aplico RLHF o DPO, ni la composicion exacta del dataset mas alla del numero de muestras.

## Capacidades

- Generacion de direccion de animacion 3D para esqueletos VRM de 55 huesos a partir de instrucciones en lenguaje natural.
- Produccion de keyframes corporales con gates fisicos verificables (pies plantados, jerk controlado, sin arrastre de pose entre turnos).
- Control facial y bloqueo de mandibula (JawLock) para estados como escucha.
- Microgrados de libertad articulares, incluido encogimiento de clavicula de +22 grados.
- Generacion de secuencias multi-golpe (por ejemplo, signo de victoria a tres tiempos) con control de suavidad.
- Soporte bilingue vietnamita e ingles.
- Compatible con endpoints de inferencia (tag endpoints_compatible) y con llama.cpp/llama-server.
- Conversacional: puede mantener turnos multiples con verificacion de reintento.
- No se documentan capacidades de tool calling, vision ni audio en la informacion disponible.

## Casos de uso

- Companero virtual de escritorio en tiempo real: el modelo dirige un avatar VRM en una aplicacion local con GPU de 4 GB, generando gestos y expresiones a partir del dialogo, gracias a sus 40 tok/s y su huella de 2,04 GiB.
- VTubing y streaming: control de un avatar 3D con animaciones generadas dinamicamente segun el texto del streamer, con gates que evitan deslizamiento de pies y poses residuales entre turnos.
- Prototipado de animacion para videojuegos: generacion rapida de clips de movimiento para previsualizacion antes de la captura definitiva, reduciendo el coste de iteracion artistica.
- Investigacion en embodied AI: banco de pruebas para destilacion de profesores grandes a modelos pequenos con metricas de cinematica (MPJPE) y gates fisicos reproducibles.
- Aplicaciones educativas de lenguaje de signos o gestos: generacion de secuencias gestuales controladas con suavidad verificada (jerk acotado) para ensenanza.
- Demos interactivas en navegador con backend local: el modelo se sirve con llama-server y alimenta un visor WebGL de cuatro vistas, adecuado para ferias o instalaciones con hardware modesto.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye dos variantes (Q3_K_M y Q4_K_M) con metricas reportadas, util para estudiar el impacto de la cuantizacion en tareas de control.

## Benchmarks y rendimiento

| Metrica | Q3_K_M (Slim) | Q4_K_M (MaxPrec) |
|---|---|---|
| Throughput | 39,9-42,0 tok/s | 40,4 tok/s |
| RawStrict (12 escenarios) | 12/12 (100%) | 12/12 (100%) |
| JawLock (12 escenarios) | 12/12 (100%, 0.000) | 12/12 (100%, 0.000) |
| MPJPE InDomain | 1,02 cm | 1,02 cm |
| MPJPE OOD_Hard | 2,93 cm | 2,93 cm |
| OOD_Hard E2E | 0,9396 | 0,9396 |
| OOD_Hard CE | 0,0230 | 0,0230 |

Comparativa de la familia HEF reportada por el autor (extracto):

| Modelo | Formato | VRAM | Throughput | RawStrict / JawLock | InDomain / OOD_Hard MPJPE |
|---|---|---|---|---|---|
| Qwen3.5-27B | NF4+BF16 LoRA | 24-32 GB | 3,9 tok/s | 100% / 100% | 1,07 / 1,03 cm |
| Qwen3.5-9B | Pure BF16 LoRA | 12-16 GB | 10,0 tok/s | 100% / 100% | 2,60 / 4,25 cm |
| Qwen3.5-4B (este) | Q3_K_M / Q4_K_M | 2,04 / 2,62 GiB | 40,0-40,4 tok/s | 100% / 100% | 1,02 / 2,93 cm |
| Qwen3.5-2B | Q4_K_M | 1,23 GiB | 86,4 tok/s | 100% / 100% | 1,23 / 3,62 cm |
| Qwen3.5-0.8B | Q5_K_M | 0,55 GiB | 133,8 tok/s | 100% / 100% | 1,20 / 3,63 cm |

No se han publicado resultados de benchmarks estandar de NLP (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores son especificas de la tarea de direccion de animacion.

## Requisitos de hardware

- VRAM estimada: 2,04 GiB para Q3_K_M y 2,62 GiB para Q4_K_M con `-ngl 99` (todos los capas en GPU).
- GPU objetivo declarada: RTX 3050 de 4 GB, dejando margen para un visor WebGL de cuatro vistas.
- Cabe en GPUs de consumo con 4 GB o mas de VRAM; con 6 GB o mas se recomienda la variante Q4_K_M por mayor precision.
- Despliegue mediante llama.cpp / llama-server (`llama-server -hf ... -ngl 99`); compatible con endpoints de inferencia.
- Throughput medido: aproximadamente 40 tok/s en la RTX 3050 de referencia.
- No se documentan requisitos para vLLM, TGI u Ollama en la informacion disponible, aunque el formato GGUF es compatible con Ollama y llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM | Throughput | Licencia |
|---|---|---|---|---|---|
| HEF-EmbodiedDirector Qwen3.5-4B | 4,33B | no disponible | 2,04-2,62 GiB | ~40 tok/s | Apache 2.0 |
| Qwen3.5-2B (tier HEF) | ~2B | no disponible | 1,23 GiB | 86,4 tok/s | Apache 2.0 (base) |
| Qwen3.5-9B (tier HEF) | ~9B | no disponible | 12-16 GB | 10,0 tok/s | Apache 2.0 (base) |
| Gemma-4-E2B (tier HEF) | ~2B | no disponible | 2,57 GiB | 63,4 tok/s | no disponible |

La comparativa se limita a los tiers de la propia familia HEF y a Gemma-4-E2B, unicos datos reportados. No se dispone de comparaciones con modelos de direccion de animacion de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: no es un asistente generalista y su utilidad fuera de la direccion de animacion 3D es limitada.
- Solo soporta vietnamita e ingles; el castellano no esta cubierto de forma declarada.
- No se documenta la longitud de contexto, lo que dificulta planificar conversaciones largas o prompts extensos.
- Las metricas de rendimiento proceden del autor y no han sido verificadas de forma independiente; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- Riesgo de alucinacion en la generacion de movimientos fisicamente invalidos fuera de las condiciones de entrenamiento (OOD_Hard muestra degradacion de 1,02 cm a 2,93 cm de MPJPE).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B y de los datos de destilacion.
- El modelo depende de un formato de salida estructurado para el motor de animacion; usarlo como generador de texto libre puede producir resultados sin sentido.
- No hay informacion sobre sesgos, filtros de seguridad ni evaluaciones de robustez conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-4B-GGUF
- Repositorio del proyecto Holistic-Embodied-Flow: https://github.com/lecuong2512/Holistic-Embodied-Flow
- Namespace del autor en Hugging Face: https://huggingface.co/lecuong25
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Demo 4 vistas: https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-4B-GGUF/resolve/main/demo_4view.mp4
- Demo MaxPrec Q4_K_M: https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-4B-GGUF/resolve/main/demo_maxprec_q4km_4view.mp4
- Demo JawLock y reintento multi-turno: https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-4B-GGUF/resolve/main/demo_jawlock_retry_4view.mp4
