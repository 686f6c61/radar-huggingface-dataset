# lecuong25/HEF-EmbodiedDirector-Qwen3.5-2B-GGUF

## Resumen

HEF-EmbodiedDirector-Qwen3.5-2B-GGUF es un modelo de generacion de texto derivado de Qwen/Qwen3.5-2B, publicado por el autor lecuong25 como parte del proyecto de investigacion abierta Holistic-Embodied-Flow (HEF). Su proposito no es la generacion generica de texto, sino actuar como "director encarnado": un modelo afinado para producir secuencias de animacion 3D sobre esqueletos de 55 huesos y 52 unidades FACS (sistema de codificacion facial), orientado a companeros virtuales y personajes VRM en tiempo real.

El modelo se distribuye en formato GGUF cuantizado Q4_K_M (1,26 GB) con 1.942.653.248 parametros de pesos completos y una ventana de contexto no especificada en la informacion disponible. Su relevancia actual radica en que demuestra que un modelo de 2B puede ejecutarse en GPU de consumo (1,23 GiB de VRAM en una RTX 3050 de 4 GB) a 86,4 tok/s, manteniendo el 100% de acierto en las pruebas de control de pose y rotacion de cadera.

El entrenamiento combina destilacion multi-profesor (multi-teacher distillation) sobre el esqueleto de 55 huesos, con un paradigma bilingue vietnamita-ingles y un flujo de trabajo BF16 puro a GGUF Q4_K_M en un solo paso. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-2B) |
| Parametros totales | 1.942.653.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (artefacto principal); LoRA en `.pt` (59,72 MB) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`hef_director_qwen35_2b_q4_k_m.gguf`, 1,26 GB) y LoRA (`hef_director_qwen35_2b_lora.pt`) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer de Qwen/Qwen3.5-2B y se afina mediante destilacion multi-profesor (multi-teacher distillation) sobre un esqueleto de 55 huesos y 52 unidades FACS. El pipeline de entrenamiento se documenta como "Pure BF16 -> Direct 1-Step Q4_K_M GGUF", es decir, se parte de pesos en BF16 y se cuantiza directamente a Q4_K_M en un unico paso, sin fases intermedias de cuantizacion.

El profesor de mayor capacidad del proyecto es Qwen3.5-122B-A10B (MoE, AWQ-4bit + LoRA), que actua como "MoE Teacher" y banco de destilacion dorada para los seis niveles de estudiantes y estaciones de trabajo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona innovaciones de control como el "cross-turn pose release" con etiquetas [PREV_TURN] para liberar la pose entre turnos, y metricas fisicas especificas (F8, F9, F10, F11, F12) que actuan como puertas de calidad cinematicas.

## Capacidades

- Generacion de texto conversacional en vietnamita e ingles.
- Generacion de coreografias secuenciales de 3 golpes (3-beat) sobre esqueletos de 55 huesos.
- Control de unidades FACS (52 unidades) para animacion facial.
- Control de rotacion de cadera con pies plantados (0,00 grados de deriva en la metrica F8).
- Liberacion de pose entre turnos mediante etiquetas [PREV_TURN] (100% de exito reportado).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado como tal; el modelo esta orientado a direccion de animacion, no a razonamiento generico.
- Capacidades multilingues limitadas a vietnamita e ingles.
- Modo "thinking": no disponible en la informacion proporcionada.
- Vision y audio: no disponibles; el modelo es text-generation.

## Casos de uso

- Animacion 3D en tiempo real para companeros virtuales: el modelo genera secuencias de animacion sobre esqueletos de 55 huesos a 86,4 tok/s en una RTX 3050, lo que permite controlar un personaje VRM en vivo sin latencia perceptible.
- Direccion de coreografias de tres tiempos: las metricas F9 (RMS Jerk = 5.264,1) indican que el modelo produce la cadena de tres golpes mas suave de la comparativa, adecuada para animaciones de baile o gestos encadenados.
- Control facial FACS para avatares: con 52 unidades FACS, el modelo puede dirigir expresiones faciales sincronizadas con el habla en aplicaciones de VTuber o asistencia virtual.
- Evaluacion academica de destilacion multi-profesor: el repositorio incluye `evaluation_report.json` y el codigo de investigación, lo que permite reproducir la comparativa entre los seis niveles de modelos (0.8B a 122B).
- Despliegue en hardware de consumo: con 1,23 GiB de VRAM en una RTX 3050 de 4 GB, es adecuado para prototipos de bajo coste y estaciones de trabajo sin GPU dedicada de gama alta.
- Integracion en pipelines de llama.cpp / llama-server: el quickstart con `llama-server -hf ... -ngl 99 --port 8080` facilita su uso como servicio HTTP local para aplicaciones de animacion.
- Investigacion en control de pose entre turnos: las etiquetas [PREV_TURN] permiten estudiar la continuidad de pose en conversaciones multi-turno con personajes animados.

## Benchmarks y rendimiento

Los datos de la model card corresponden a metricas internas del proyecto HEF (no a benchmarks estandar como MMLU o HumanEval, que no se reportan).

| Metrica | Valor |
|---|---|
| Throughput medido | 86,4 tok/s (RTX 3050 4GB, `-ngl 99`) |
| VRAM en inferencia | 1,23 GiB |
| Live 12-Scenario RawStrict | 12/12 (100,0%) |
| Live 12-Scenario JawLock | 12/12 (100,0%, JawLock 0,000) |
| 3D Kinematics InDomain MPJPE | 1,23 cm |
| 3D Kinematics OOD_Hard MPJPE | 3,62 cm |
| OOD_Hard Val_CE | 0,0280 |
| F8 planted feet | 0,00 grados |
| F9 RMS Jerk | 5.264,1 |
| F10 arm leak | 0% (Jerk 1.855) |
| F12 | 34 grados / 62 grados / 18 cm |

Comparativa multi-escala publicada por el autor:

| Modelo | Formato | VRAM objetivo | Throughput | RawStrict / JawLock | InDomain / OOD_Hard MPJPE |
|---|---|---|---|---|---|
| Qwen3.5-27B | NF4+BF16 LoRA (400 capas) | 24-32 GB | 3,9 tok/s (HF eager) | 100% / 100% | 1,07 / 1,03 cm |
| Qwen3.5-9B | Pure BF16 LoRA (200 capas) | 12-16 GB | 10,0 tok/s (HF eager) | 100% / 100% | 2,60 / 4,25 cm |
| Qwen3.5-4B | Slim Q3_K_M y MaxPrec Q4_K_M GGUF | 2,04 / 2,62 GiB | 40,0-40,4 tok/s | 100% / 100% | 1,02 / 2,93 cm |
| Gemma-4-E2B | Q4_K_M + F16-PLE GGUF | 2,57 GiB | 63,4 tok/s | 91,7% / 100% | 1,17 / 2,99 cm |
| Qwen3.5-2B (este modelo) | Q4_K_M GGUF | 1,23 GiB | 86,4 tok/s | 100% / 100% | 1,23 / 3,62 cm |
| Qwen3.5-0.8B | Q5_K_M GGUF | 0,55 GiB | 133,8 tok/s | 100% / 100% | 1,20 / 3,63 cm |
| Qwen3.5-122B-A10B | AWQ-4bit + LoRA (MoE Teacher) | A100 40/80GB | 284,0 tok/s | 100% / 100% | 3,13 / 6,74 cm |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,23 GiB con Q4_K_M y `-ngl 99` (offload completo de capas a GPU).
- GPU recomendadas: RTX 3050 4GB como hardware de referencia medido; cualquier GPU con 2-3 GB de VRAM libre es suficiente.
- Cabe en GPU de consumo: si, en RTX 3050 4GB y superiores; tambien en GPUs integradas con 2-3 GB asignados.
- Opciones de despliegue: llama.cpp / llama-server (comando de quickstart documentado), y por compatibilidad GGUF, teoricamente Ollama y otros runners GGUF; vLLM y TGI no estan documentados para este artefacto.
- Latencia y throughput estimados: 86,4 tok/s medidos en RTX 3050 4GB con `-ngl 99`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (HEF) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HEF-EmbodiedDirector-Qwen3.5-2B (este) | 1,94B | no disponible | 100% RawStrict, 1,23/3,62 cm MPJPE, 86,4 tok/s | Apache 2.0 | Hugging Face (GGUF + LoRA) |
| HEF-EmbodiedDirector-Qwen3.5-0.8B | 0,8B | no disponible | 100% RawStrict, 1,20/3,63 cm MPJPE, 133,8 tok/s | Apache 2.0 (según proyecto) | Hugging Face |
| HEF-EmbodiedDirector-Qwen3.5-4B | 4B | no disponible | 100% RawStrict, 1,02/2,93 cm MPJPE, 40,0-40,4 tok/s | Apache 2.0 (según proyecto) | Hugging Face |
| HEF-EmbodiedDirector-Gemma-4-E2B | 2B (Gemma 4) | no disponible | 91,7% RawStrict, 1,17/2,99 cm MPJPE, 63,4 tok/s | no disponible | Hugging Face |

Los modelos comparables son los propios niveles del proyecto HEF. Fuera del proyecto, no se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) para comparar con alternativas genericas de 2B como Qwen3.5-2B base, por lo que la comparativa se limita a las metricas internas publicadas por el autor.

## Limitaciones y advertencias

- Los benchmarks reportados son metricas propietarias del proyecto HEF (MPJPE, RawStrict, JawLock, Jerk), no benchmarks estandar de la comunidad; no son directamente comparables con MMLU, HumanEval o GSM8K.
- El modelo esta especializado en direccion de animacion 3D; su rendimiento en generacion de texto generico, codigo o matematicas no esta documentado y probablemente sea inferior al del Qwen3.5-2B base.
- Idiomas limitados a vietnamita e ingles; no hay soporte documentado de castellano.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide evaluar su comportamiento en conversaciones largas.
- Riesgo de alucinacion en la generacion de poses o parametros fuera de dominio: la metrica OOD_Hard MPJPE (3,62 cm) es peor que la InDomain (1,23 cm), lo que indica degradacion fuera de la distribucion de entrenamiento.
- La licencia Apache 2.0 permite uso comercial del modelo, pero las demostraciones visuales incluyen el personaje Mornye de Wuthering Waves (copyright de Kuro Games), cuyos modelos `.vrm` no se redistribuyen y cuyo uso es solo para evaluacion academica no comercial.
- El modelo base Qwen/Qwen3.5-2B puede tener sus propias limitaciones y sesgos heredados no documentados en esta ficha.
- No se documenta soporte de tool calling ni de modo thinking, por lo que no es adecuado para pipelines de agentes genericos sin verificacion previa.
- El repositorio tiene pocas descargas (880) y likes (3); es un proyecto de investigacion reciente (creado en diciembre de 2026) sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-2B-GGUF
- Repositorio de investigacion (codigo, studio, figuras): https://github.com/lecuong2512/Holistic-Embodied-Flow
- Perfil del autor en Hugging Face: https://huggingface.co/lecuong25
- Demo 4-view (MP4): https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-2B-GGUF/resolve/main/demo_4view.mp4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
