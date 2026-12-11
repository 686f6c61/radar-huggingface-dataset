# lecuong25/HEF-EmbodiedDirector-Qwen3.5-122B-A10B-Teacher-LoRA

## Resumen

HEF-EmbodiedDirector-Qwen3.5-122B-A10B-Teacher-LoRA es un adaptador LoRA publicado por el investigador lecuong25 sobre el modelo base Qwen/Qwen3.5-122B-A10B, un transformer de mezcla de expertos (MoE) de 122B parametros totales y 10B activos. Forma parte del proyecto de investigacion abierta Holistic-Embodied-Flow (HEF), concretamente de la etapa Stage 1 (HEF-Omni-Full55-v3), y actua como profesor de destilacion para el resto de niveles del ecosistema (desde 0,8B hasta 27B). El objetivo declarado es generar guiones de direccion corporal y facial para companeros 3D en tiempo real, con coreografia de micro-organos, subtexto y persona bilingue.

El adaptador se entrena sobre una version cuantizada del modelo base en AWQ-4bit y se distribuye junto a un banco de destilacion (teacher_122b_gold_distill.jsonl.gz) que alimenta a los seis estudiantes del sistema Full55-v3. El repositorio incluye ademas un informe de evaluacion y un video de demostracion de animacion VRM en cuatro vistas. Es un artefacto de investigacion, no un modelo listo para produccion general: el peso LoRA ocupa unos 110 MB y el repositorio completo 0,1 GB.

La relevancia actual reside en su enfoque: usar un MoE grande como profesor para destilar capacidades de direccion embodied (poses, articulaciones, gestos) en modelos pequenos desplegables en GPUs de consumo, con metricas de cinematica 3D reportadas (MPJPE en centimetros) y una evaluacion de 12 escenarios en vivo. La licencia Apache 2.0 facilita su reutilizacion, aunque el modelo base tiene sus propias condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen3.5-122B-A10B); adaptador LoRA sobre version AWQ-4bit |
| Parametros totales | 122B (modelo base); LoRA ~110,45 MB |
| Parametros activos | 10B (MoE del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ-4bit (base) + LoRA; el ecosistema incluye NF4, BF16, GGUF Q3_K_M, Q4_K_M y Q5_K_M para otros niveles |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | LoRA (.pt) sobre base AWQ-4bit; banco de destilacion en .jsonl.gz |
| Hardware objetivo | NVIDIA A100 80GB / A100 40GB |
| Throughput medido | 284,0 tok/s (A100 80GB, 400K); 116 tok/s (Full55 Packed-SFT en 40GB) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 122B parametros totales y 10B activos, sobre el que se aplica un adaptador LoRA entrenado sobre una version cuantizada AWQ-4bit. El regimen de entrenamiento declarado es "400K Bilingual Teacher Co-Training + Gold Distillation Bank", con tres etapas del pipeline Full55-v3 entrenadas al 100% en A100 40GB mediante una tecnica propia denominada Shared Pinned DMA, que el autor cifra en una reduccion de 9,7x en trafico PCIe y cero avisos del asignador de VRAM. El conjunto de datos combina 400K muestras bilingues de persona y subtexto con coreografia de micro-organos.

La innovacion principal no esta en la arquitectura del transformer sino en el rol del modelo dentro del ecosistema: actua como profesor que genera un banco de destilacion (teacher_122b_gold_distill.jsonl.gz) consumido por seis estudiantes de menor tamano (0,8B, 2B, 4B, 9B, 27B y una variante Gemma-4-E2B). No se detalla en la informacion disponible si hubo RLHF o DPO, ni la composicion exacta del dataset mas alla de la cifra de 400K muestras. Tampoco se especifica la longitud de contexto del modelo base ni del adaptador.

## Capacidades

- Generacion de texto orientada a direccion embodied: guiones de pose, gestos y micro-movimientos para avatares 3D (VRM).
- Coreografia de cuerpo y cara acoplada: el proyecto menciona "55-Bone Body-Face Rectified Flow Matching", con control de articulaciones y dedos.
- Generacion bilingue vietnamita-ingles con modelado de persona y subtexto.
- Produccion de datos de destilacion: genera el banco gold que alimenta a los estudiantes del ecosistema Full55-v3.
- Evaluacion de cinematica 3D reportada por el autor: MPJPE InDomain de 3,13 cm y OOD_Hard de 6,74 cm en el checkpoint 400K.
- Capacidad de mantener consistencia fisica en escenarios de animacion: 100% en RawStrict y JawLock sobre 12 escenarios en vivo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Direccion de animacion 3D en tiempo real: el adaptador genera secuencias de movimiento para avatares VRM con control de 55 huesos, adecuado para studios que necesitan prototipar coreografias sin animadores dedicados.
- Profesor de destilacion para modelos pequenos: el banco teacher_122b_gold_distill.jsonl.gz permite entrenar estudiantes de 0,8B a 27B desplegables en GPUs de consumo, reduciendo el coste de inferencia en produccion.
- Companeros virtuales embodied: la combinacion de persona, subtexto y micro-organos encaja en agentes conversacionales con representacion corporal, como asistentes en entornos XR.
- Generacion de datasets sinteticos de movimiento: util para aumentar corpus de animacion con etiquetas de articulaciones y angulos, aprovechando las metricas de cinematica reportadas.
- Investigacion en destilacion MoE a modelos densos: el par profesor-estudiante permite estudiar transferencia de capacidades de direccion desde un MoE de 122B a modelos de 0,8B-27B.
- Evaluacion de consistencia fisica en animacion: los escenarios RawStrict y JawLock sirven como banco de pruebas para medir colisiones, deslizamiento de pies y continuidad de pose entre turnos.
- Localizacion bilingue vietnamita-ingles: adecuado para productos dirigidos al mercado vietnamita que requieran generacion de contenido con matices culturales y de subtexto.

## Benchmarks y rendimiento

| Metrica | Valor (checkpoint 400K) |
|---|---|
| RawStrict / JawLock (12 escenarios en vivo) | 7/7 (100,0%) / 100,0% |
| MPJPE InDomain | 3,13 cm |
| MPJPE OOD_Hard | 6,74 cm |
| Full55 Joint-3D OOD_CE | 0,0446 |
| Finger10 | 93,8% |
| Throughput (A100 80GB) | 284,0 tok/s |
| Throughput (Full55 Packed-SFT, 40GB) | 116 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son metricas propias del proyecto HEF y no son comparables directamente con benchmarks de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en AWQ-4bit requiere aproximadamente 60-70 GB; el autor reporta ejecucion en A100 40GB y A100 80GB.
- GPU recomendadas: NVIDIA A100 40GB y A100 80GB. No se reporta soporte en GPUs de consumo para este nivel de 122B.
- Cabe en GPU de consumo: no para el modelo de 122B; los estudiantes del ecosistema si caben (4B en RTX 3050 4GB, 2B en 1,23 GiB, 0,8B en 0,55 GiB).
- Opciones de despliegue: no se especifican frameworks concretos (vLLM, llama.cpp, Ollama, TGI) para este adaptador; el repositorio usa la libreria peft y descarga via huggingface_hub.
- Latencia y throughput: 284,0 tok/s en A100 80GB con el checkpoint 400K; 116 tok/s en configuracion Full55 Packed-SFT sobre 40GB.
- Tecnica de memoria: Shared Pinned DMA reportada con reduccion de 9,7x en trafico PCIe y cero avisos del asignador de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HEF-EmbodiedDirector-Qwen3.5-122B-A10B-Teacher-LoRA | 122B totales / 10B activos | no disponible | Direccion embodied, profesor de destilacion | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3.5-27B (nivel HEF) | 27B | no disponible | Estudiante de destilacion, NF4+BF16 LoRA | Apache 2.0 (heredada) | Hugging Face (lecuong25) |
| Qwen3.5-9B (nivel HEF) | 9B | no disponible | Estudiante de destilacion, BF16 LoRA | Apache 2.0 (heredada) | Hugging Face (lecuong25) |
| Gemma-4-E2B (nivel HEF) | 2B | no disponible | Estudiante cross-family, Q4_K_M + F16-PLE | no disponible | Hugging Face (lecuong25) |

La comparativa se limita a los propios niveles del ecosistema HEF, ya que no se dispone de informacion sobre modelos externos dedicados a direccion embodied con caracteristicas equivalentes. El modelo base Qwen3.5-122B-A10B es la referencia directa, pero sus especificaciones completas no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: el repositorio registra 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha (2026-12-11), lo que sugiere una publicacion reciente sin validacion externa.
- Idiomas limitados a vietnamita e ingles; no se reporta soporte de castellano ni de otros idiomas.
- El modelo es un profesor de destilacion, no un asistente de proposito general: su uso previsto es generar datos para estudiantes, no atender consultas directas.
- Las metricas reportadas (MPJPE, RawStrict, JawLock) son propias del proyecto y no han sido replicadas de forma independiente.
- Riesgo de alucinacion en la generacion de movimientos fisicamente plausibles fuera de dominio: el propio autor reporta un empeoramiento de MPJPE OOD_Hard (6,74 cm) frente a InDomain (3,13 cm).
- Dependencia del modelo base Qwen3.5-122B-A10B y de su cuantizacion AWQ-4bit: la licencia Apache 2.0 del adaptador no exime de cumplir las condiciones del modelo base.
- No se detalla la longitud de contexto, lo que impide garantizar conversaciones multi-turno largas.
- Requiere hardware de gama alta (A100) para el profesor; el despliegue en produccion debe hacerse con los estudiantes destilados.
- No se especifican sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-122B-A10B-Teacher-LoRA
- Repositorio de investigacion Holistic-Embodied-Flow: https://github.com/lecuong2512/Holistic-Embodied-Flow
- Namespace del autor en Hugging Face: https://huggingface.co/lecuong25
- Video de demostracion 4-View: https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-122B-A10B-Teacher-LoRA/resolve/main/demo_4view.mp4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
