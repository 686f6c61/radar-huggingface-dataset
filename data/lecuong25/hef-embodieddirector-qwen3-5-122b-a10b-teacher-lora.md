# lecuong25/HEF-EmbodiedDirector-Qwen3.5-122B-A10B-Teacher-LoRA

## Resumen

HEF-EmbodiedDirector-Qwen3.5-122B-A10B-Teacher-LoRA es un adaptador LoRA de tipo teacher (profesor) desarrollado por lecuong25 sobre el modelo base Qwen/Qwen3.5-122B-A10B, un transformer MoE de aproximadamente 122.000 millones de parametros totales y unos 10.000 millones activos por token. Forma parte del proyecto de investigacion abierta Holistic-Embodied-Flow (HEF), orientado a la direccion de animacion 3D de personajes con esqueleto de 55 huesos y 52 unidades FACS de expresion facial, incluyendo modelos VRM.

El adaptador se entrena con un paradigma de co-entrenamiento bilingue (vietnamita e ingles) sobre persona y subtexto, y coreografia de micro-organos, y acompana a un banco de destilado en formato JSONL comprimido (teacher_122b_gold_distill.jsonl.gz) que alimenta las seis variantes student y workstation del proyecto (de 0,8B a 27B). El modelo resuelve la generacion de directrices estructuradas de animacion corporal y facial para personajes 3D en tiempo real, un nicho poco cubierto por los LLM generalistas.

Es relevante porque demuestra un flujo completo de destilacion teacher-student en el que un modelo MoE de gran escala genera datos de oro que luego se destilan a modelos de 0,8B a 27B desplegables en GPU de consumo (RTX 3050 4 GB o 24-32 GB). El repositorio incluye pesos LoRA (110,45 MB), el banco de destilado, un informe de evaluacion y una demo 4-vista en MP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen/Qwen3.5-122B-A10B) con adaptador LoRA PEFT |
| Parametros totales | Aproximadamente 122B (modelo base); LoRA de 110,45 MB |
| Parametros activos | Aproximadamente 10B (MoE A10B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ-4bit para el teacher; el proyecto tambien publica GGUF Q3_K_M, Q4_K_M, Q5_K_M y NF4+BF16 LoRA en las variantes student |
| Idiomas soportados | vietnamita (vi) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador PEFT (.pt) sobre base AWQ-4bit; banco de destilado en JSONL.GZ |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-122B-A10B es un transformer de mezcla de expertos (MoE) con 122B parametros totales y unos 10B activos. Sobre el se aplica un adaptador LoRA PEFT que ensena al modelo a generar directrices estructuradas de animacion 3D: poses de 55 huesos, 52 unidades FACS faciales y coreografia de micro-organos, con salida en esquema estricto (RawStrict) y bloqueo de mandibula (JawLock).

El entrenamiento sigue un paradigma de "Bilingual MoE Teacher Co-Training + Gold Distillation Bank", con una tecnica de "Shared Pinned CPU DMA" que reduce en 9,7 veces el trafico PCIe en A100 de 40 GB y permite cero reintentos del allocator. El adaptador se uso como profesor para generar el banco de destilado de oro que alimenta las seis variantes student (0,8B, 2B, 4B, 9B, 27B y Gemma-4-E2B). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto con salida estructurada en esquema estricto (100% RawStrict en 12 escenarios en vivo).
- Direccion de animacion 3D: poses de cuerpo de 55 huesos y expresiones faciales de 52 unidades FACS.
- Coreografia de micro-organos y control de mandibula (JawLock 100%).
- Capacidad bilingue: vietnamita e ingles.
- Razonamiento multi-paso para secuencias de animacion encadenadas.
- Destilacion: el modelo actua como profesor generando datos de oro para modelos student.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de directrices de animacion 3D para personajes VRM: el modelo produce secuencias estructuradas de poses (55 huesos) y expresiones (52 FACS) que un motor de animacion puede ejecutar directamente, gracias a su 100% de conformidad de esquema en los 12 escenarios evaluados.
- Creacion de un banco de datos de destilado: el modelo genera ejemplos de oro (teacher_122b_gold_distill.jsonl.gz) que se usan para entrenar variantes student de 0,8B a 27B, permitiendo desplegar el comportamiento en GPU de consumo.
- Companeros 3D en tiempo real: con 284 tok/s en A100 80GB, el modelo puede generar respuestas de direccion de animacion en entornos interactivos o de investigacion.
- Evaluacion de calidad de animacion: el informe de evaluacion (evaluation_report.json) y las metricas MPJPE permiten comparar la fidelidad cinematica de distintos modelos en tareas de animacion corporal y facial.
- Investigacion academica en embodied AI: el modelo sirve como referencia teacher en estudios de destilacion y en la comparativa multi-escala del proyecto HEF.
- Prototipado bilingue de personajes: la cobertura de vietnamita e ingles permite generar guiones y directrices de animacion para personajes en ambos idiomas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Throughput en A100 80GB | 284,0 tok/s |
| Throughput en A100 40GB (Packed-SFT) | 116 tok/s |
| RawStrict / JawLock (12 escenarios en vivo) | 100,0% / 100,0% |
| MPJPE InDomain | 3,13 cm |
| MPJPE OOD_Hard | 6,74 cm |
| Joint-3D OOD_CE | 0,0446 |
| Finger10 | 93,8% |
| Reintentos del allocator | 0 (Shared Pinned DMA) |

En la comparativa multi-escala del proyecto, el teacher 122B-A10B obtiene 3,13 / 6,74 cm de MPJPE frente a 1,07 / 1,03 cm de Qwen3.5-27B, 2,60 / 4,25 cm de Qwen3.5-9B, 1,02 / 2,93 cm de Qwen3.5-4B, 1,17 / 2,99 cm de Gemma-4-E2B, 1,23 / 3,62 cm de Qwen3.5-2B y 1,20 / 3,63 cm de Qwen3.5-0,8B. Es decir, el teacher no es el mas preciso en cinematica, pero su rol es generar datos de destilado.

## Requisitos de hardware

- VRAM estimada: A100 40 GB o 80 GB con el modelo base en AWQ-4bit mas LoRA; en 40 GB se usa "Shared Pinned CPU DMA" con 9,7x de reduccion de trafico PCIe.
- GPU recomendadas: NVIDIA A100 80GB (284 tok/s) y A100 40GB (116 tok/s con Packed-SFT).
- No cabe en GPU de consumo: las variantes student del proyecto si caben (Qwen3.5-4B en 2,04-2,62 GiB, Qwen3.5-2B en 1,23 GiB, Qwen3.5-0,8B en 0,55 GiB, Gemma-4-E2B en 2,57 GiB).
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI para el teacher; el repositorio usa PEFT y Hugging Face Hub. Las variantes student publican GGUF para llama.cpp.
- Latencia y throughput: 284,0 tok/s en A100 80GB y 116 tok/s en A100 40GB; no se da la latencia por peticion.

## Comparativa con modelos similares

| Modelo | Formato | VRAM objetivo | Throughput | RawStrict / JawLock | MPJPE InDomain / OOD_Hard | Licencia |
|---|---|---|---|---|---|---|
| Qwen3.5-122B-A10B (teacher) | AWQ-4bit + LoRA | A100 40/80 GB | 284,0 tok/s | 100% / 100% | 3,13 / 6,74 cm | Apache 2.0 |
| Qwen3.5-27B | NF4+BF16 LoRA | 24-32 GB | 3,9 tok/s (HF eager) | 100% / 100% | 1,07 / 1,03 cm | no disponible |
| Qwen3.5-9B | BF16 LoRA | 12-16 GB | 10,0 tok/s (HF eager) | 100% / 100% | 2,60 / 4,25 cm | no disponible |
| Qwen3.5-4B | GGUF Q3_K_M / Q4_K_M | 2,04 / 2,62 GiB | 40,0-40,4 tok/s | 100% / 100% | 1,02 / 2,93 cm | no disponible |
| Qwen3.5-0,8B | GGUF Q5_K_M | 0,55 GiB | 133,8 tok/s | 100% / 100% | 1,20 / 3,63 cm | no disponible |

El teacher 122B-A10B es el unico que requiere GPU de datacenter; las variantes student ofrecen mejor MPJPE y despliegue en GPU de consumo, pero el teacher es el que genera el banco de destilado.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se documenta una evaluacion de alucinacion; el modelo esta orientado a salida estructurada, lo que reduce el riesgo en tareas de esquema pero no lo elimina en texto libre.
- Limitaciones de idioma: solo vietnamita e ingles; no hay soporte documentado de castellano.
- Restricciones de licencia: el adaptador es Apache 2.0, pero las demos visuales usan el personaje Mornye de Wuthering Waves (Kuro Games) solo para evaluacion academica no comercial; los modelos .vrm propietarios no se redistribuyen.
- Caveats para produccion: requiere A100 40/80 GB; el throughput en 40 GB (116 tok/s) es menos de la mitad que en 80 GB; no se documentan opciones de despliegue estandar como vLLM o TGI; el modelo es un teacher de investigacion, no un modelo listo para produccion general.
- El proyecto es una publicacion de investigacion con 0 descargas y 2 likes en el momento de la ficha; la madurez del ecosistema es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-122B-A10B-Teacher-LoRA
- Repositorio de investigacion: https://github.com/lecuong2512/Holistic-Embodied-Flow
- Perfil de Hugging Face: https://huggingface.co/lecuong25
- Demo 4-vista: https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-122B-A10B-Teacher-LoRA/resolve/main/demo_4view.mp4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
