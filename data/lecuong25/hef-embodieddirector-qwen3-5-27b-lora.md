# lecuong25/HEF-EmbodiedDirector-Qwen3.5-27B-LoRA

## Resumen

HEF-EmbodiedDirector-Qwen3.5-27B-LoRA es un adaptador LoRA de PEFT entrenado sobre el modelo base Qwen/Qwen3.5-27B, desarrollado por el autor lecuong25 dentro del proyecto de investigacion abierta Holistic-Embodied-Flow (HEF). Su proposito es actuar como "director encarnado" (embodied director): a partir de texto en vietnamita o ingles genera secuencias de control para animacion 3D de personajes VRM con 55 huesos y 52 blendshapes FACS, cubriendo cuerpo y rostro de forma conjunta.

El adaptador anade 400 capas LoRA con rango r=24 y 163,18 millones de parametros entrenables sobre el modelo base de 27B. Segun la model card, el entrenamiento combina SFT empaquetado, una fase diferenciable de articulaciones 3D y una etapa de optimizacion de preferencias en cinco modos cinematicos (RPO-DPO). El resultado declarado alcanza un MPJPE de 1,03 cm en escenarios OOD_Hard, 0,00 % de autocolision y un MAE de 1,349 grados en los 30 dedos.

Es relevante porque propone un enfoque de "LLM como director de animacion": en lugar de generar keyframes con modelos generativos de video o de movimiento dedicados, utiliza un LLM grande con un LoRA especializado para emitir comandos estructurados de esqueleto y expresion facial, con un consumo de VRAM de 17,3 GiB en NF4 sobre GPU de 24-32 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-27B |
| Parametros totales | No disponible (modelo base 27B; adaptador 163,18 M entrenables en 400 capas LoRA, r=24) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 + BF16 LoRA (segun la model card); no se listan otras cuantizaciones del adaptador |
| Idiomas soportados | Vietnamita (vi) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `hef_director_qwen35_27b_lora.pt` (checkpoint PyTorch de PEFT); tamano del repo 0,4 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el transformer Qwen3.5-27B mediante 400 capas LoRA de rango 24, con 163,18 millones de parametros entrenables. El paradigma de entrenamiento declarado es "Bilingual (VI+EN) + 55-Bone Co-Training", estructurado en tres fases: Packed-SFT, una etapa diferenciable de articulaciones 3D (Differentiable Joint-3D) y una fase final de optimizacion de preferencias en cinco modos cinematicos (5-Mode Kinematic RPO-DPO). No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

La innovacion tecnica principal es el acoplamiento cuerpo-rostro: el modelo emite simultaneamente control para 55 huesos y 52 blendshapes FACS, evaluado con metricas fisicas como MPJPE, autocolision, PalmNormal_Cos, Finger30 MAE, Face52 MAE y jerk de articulaciones (F10 Jerk = 1.740,3). La model card indica que el modelo funciona en modo "RAW LLM 100%" con el grounder desactivado, es decir, sin un modulo externo de correccion postural. El proyecto incluye ademas una jerarquia de modelos destilados (Qwen3.5-9B, 4B, 2B, 0.8B, Gemma-4-E2B y un profesor MoE Qwen3.5-122B-A10B) entrenados a partir de un banco de destilacion dorado generado por el modelo profesor.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Qwen3.5-27B, especializado mediante LoRA en direccion de animacion 3D.
- Generacion de comandos de esqueleto para personajes VRM de 55 huesos (cuerpo completo, incluidas clavicula, munecas y dedos).
- Generacion de expresiones faciales con 52 blendshapes FACS.
- Control cinematico en cinco modos (5-Mode Kinematic), segun la model card.
- Soporte bilingue vietnamita e ingles.
- Evaluacion en 12 escenarios en vivo con resultado 12/12 en RawStrict y JawLock 0,000.
- Capacidad de operar sin grounder externo (RAW LLM 100 %).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Animacion de personajes VRM en tiempo real para aplicaciones de compania virtual: el modelo traduce instrucciones en lenguaje natural a poses de 55 huesos y expresiones FACS, con 0,00 % de autocolision declarado, lo que reduce la necesidad de un post-procesado fisico.
- Direccion de escenas multi-turno en motores 3D: al ser un LLM con contexto conversacional, puede encadenar ordenes sucesivas ("saluda", "gira la cabeza", "sonrie") manteniendo coherencia de pose entre turnos, segun las metricas de cross-turn pose carry reportadas.
- Prototipado rapido de cinemáticas para estudios pequenos: con 17,3 GiB en NF4 cabe en una workstation de 24-32 GB, permitiendo generar keyframes de cuerpo y rostro sin depender de modelos de difusion de video.
- Investigacion en IA encarnada: el adaptador sirve como referencia reproducible para estudiar el acoplamiento cuerpo-rostro con metricas fisicas (MPJPE, Finger30 MAE, Face52 MAE) y comparar con los modelos destilados de la misma familia.
- Generacion de animaciones para avatares en vietnamita: es uno de los pocos adaptadores documentados para direccion 3D con soporte nativo de vietnamita e ingles.
- Evaluacion academica de metodos RPO-DPO en dominios estructurados: el pipeline de tres fases (SFT, Joint-3D diferenciable, RPO-DPO) puede replicarse sobre otros modelos base.
- Integracion en pipelines de captura de movimiento asistida: el modelo puede proponer poses iniciales que luego se refinan con datos de tracking, gracias a su baja tasa de colision y al error de 1,03 cm en OOD_Hard.

## Benchmarks y rendimiento

Datos declarados en la model card para el adaptador de 27B:

| Metrica | Valor |
|---|---|
| RawStrict / JawLock (12 escenarios en vivo) | 12/12 (100,0 %) / 12/12 (100,0 %, JawLock 0,000) |
| MPJPE InDomain / OOD_Hard | 1,07 cm / 1,03 cm |
| OOD_Hard RAW_E2E | 0,9656 |
| Autocolision | 0,00 % |
| PalmNormal_Cos | 0,9900 |
| Finger30 MAE | 1,349 grados |
| Face52 MAE | 0,0035 |
| F10 Jerk | 1.740,3 |
| Throughput | 3,9 tok/s (HF NF4 eager) |

Comparativa dentro de la familia HEF, segun la model card:

| Modelo | Formato | VRAM objetivo | Throughput | RawStrict / JawLock | MPJPE InDomain / OOD_Hard |
|---|---|---|---|---|---|
| Qwen3.5-27B (este) | NF4+BF16 LoRA (400 capas) | 24-32 GB | 3,9 tok/s | 100 % / 100 % | 1,07 / 1,03 cm |
| Qwen3.5-9B | BF16 LoRA (200 capas) | 12-16 GB | 10,0 tok/s | 100 % / 100 % | 2,60 / 4,25 cm |
| Qwen3.5-4B | GGUF Q3_K_M / Q4_K_M | 2,04 / 2,62 GiB | 40,0-40,4 tok/s | 100 % / 100 % | 1,02 / 2,93 cm |
| Gemma-4-E2B | GGUF Q4_K_M + F16-PLE | 2,57 GiB | 63,4 tok/s | 91,7 % / 100 % | 1,17 / 2,99 cm |
| Qwen3.5-2B | GGUF Q4_K_M | 1,23 GiB | 86,4 tok/s | 100 % / 100 % | 1,23 / 3,62 cm |
| Qwen3.5-0.8B | GGUF Q5_K_M | 0,55 GiB | 133,8 tok/s | 100 % / 100 % | 1,20 / 3,63 cm |
| Qwen3.5-122B-A10B | AWQ-4bit + LoRA (MoE) | A100 40/80 GB | 284,0 tok/s | 100 % / 100 % | 3,13 / 6,74 cm |

No se han publicado en la informacion disponible resultados de benchmarks estandar de LLM (MMLU, HumanEval, GSM8K) para este adaptador.

## Requisitos de hardware

- VRAM estimada: 17,3 GiB en cuantizacion NF4 con LoRA en BF16, segun la model card.
- GPU objetivo declarada: workstation de 24-32 GB de VRAM o A100.
- No cabe en GPU de consumo de gama media; si cabe en RTX 3090/4090 (24 GB) en NF4, aunque la model card no lo confirma explicitamente.
- Throughput medido: 3,9 tok/s en HF NF4 eager, lo que implica latencia alta por turno en aplicaciones interactivas.
- Opciones de despliegue: la model card solo documenta carga del checkpoint `.pt` con `torch.load` y `huggingface_hub`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Para alternativas de menor VRAM, la propia familia HEF ofrece variantes GGUF de 0,55 a 2,62 GiB con 40-134 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HEF-EmbodiedDirector Qwen3.5-27B LoRA (este) | Base 27B + 163,18 M LoRA | No disponible | MPJPE OOD_Hard 1,03 cm; 0,00 % colision; 3,9 tok/s | Apache 2.0 | Hugging Face, repo de 0,4 GB |
| HEF-EmbodiedDirector Qwen3.5-9B | Base 9B + LoRA BF16 | No disponible | MPJPE OOD_Hard 4,25 cm; 10,0 tok/s | Apache 2.0 (misma familia) | Hugging Face |
| HEF-EmbodiedDirector Qwen3.5-4B GGUF | Base 4B | No disponible | MPJPE OOD_Hard 2,93 cm; 40 tok/s; 2,04-2,62 GiB | Apache 2.0 (misma familia) | Hugging Face |
| HEF-EmbodiedDirector Gemma-4-E2B | Base Gemma-4-E2B | No disponible | MPJPE OOD_Hard 2,99 cm; 63,4 tok/s; RawStrict 91,7 % | No disponible | Hugging Face |

No se dispone de datos de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente para vietnamita e ingles; el rendimiento en otros idiomas no esta documentado.
- El throughput de 3,9 tok/s en NF4 eager limita su uso en aplicaciones interactivas en tiempo real con este tier de 27B.
- La evaluacion se basa en 12 escenarios en vivo y metricas fisicas del propio proyecto; no hay evaluacion independiente ni benchmarks estandar de LLM.
- Las demostraciones visuales usan el personaje Mornye de Wuthering Waves (c) Kuro Games, con fines academicos no comerciales; los modelos `.vrm` propietarios no se redistribuyen.
- Los pesos del adaptador se distribuyen como `.pt` de PEFT; no se ofrecen versiones GGUF ni cuantizaciones alternativas para este tier.
- No se documentan salvaguardas, filtros de contenido ni evaluaciones de sesgo del modelo base Qwen3.5-27B en esta ficha.
- El proyecto se presenta como investigacion abierta con 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en produccion.
- Riesgo de alucinacion en la generacion de poses fuera de distribucion: aunque se reporta OOD_Hard RAW_E2E de 0,9656, no se detallan los escenarios OOD evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-27B-LoRA
- Repositorio de investigacion Holistic-Embodied-Flow: https://github.com/lecuong2512/Holistic-Embodied-Flow
- Perfil del autor en Hugging Face: https://huggingface.co/lecuong25
- Demo en video: https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-27B-LoRA/resolve/main/demo_4view.mp4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
