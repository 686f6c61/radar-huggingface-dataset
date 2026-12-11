# lecuong25/HEF-EmbodiedDirector-Qwen3.5-0.8B-GGUF

## Resumen

HEF-EmbodiedDirector-Qwen3.5-0.8B es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por Le Cuong dentro del proyecto de investigación abierta Holistic-Embodied-Flow (HEF). El modelo está especializado en la dirección de animación 3D corporativa sobre esqueletos VRM de 55 huesos (55-bone), es decir, transforma instrucciones en lenguaje natural en secuencias de pose y movimiento articulado para personajes 3D, en lugar de generar texto conversacional genérico. Se distribuye en formato GGUF cuantizado Q5_K_M con un tamaño de 567,84 MB y está pensado para ejecutarse en hardware de borde (edge), por debajo de 1 GB de VRAM.

El modelo es la variante de menor tamaño de una familia de siete niveles (de 0,8B a 122B-A10B) que comparten un mismo banco de destilación denominado Full55-v3. Según la model card, este nivel de 0,8B alcanza 133,8 tok/s en una RTX 3050 de 4 GB con 0,55 GiB de VRAM, mantiene un 100% de cumplimiento de sintaxis RawStrict y un 100% de JawLock en 12 escenarios de evaluación en vivo, y presenta un error de posición articular (MPJPE) de 1,20 cm en dominio y 3,63 cm fuera de dominio difícil.

Su relevancia radica en que demuestra que un modelo por debajo de 1B de parámetros, destilado desde un profesor MoE de 122B, puede dirigir animación 3D con restricciones cinemáticas verificables (pies plantados, liberación de pose entre turnos, límites oculares) en tiempo real y en GPUs de consumo. El modelo base es Qwen3.5-0.8B, con 772.845.888 parámetros reales según safetensors, licencia Apache 2.0 e idiomas vietnamita e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-0.8B), ajustado para direccion de animacion 3D |
| Parametros totales | 772.845.888 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (GGUF); el autor menciona entrenamiento en BF16 puro y conversion directa en 1 paso a Q5_K_M |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (qwen35_08b_omni_v2_q5_k_m.gguf, 567,84 MB); LoRA en PyTorch (Qwen__Qwen3.5-0.8B_omni_400k_lora.pt, 39,09 MB) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer densa de Qwen3.5-0.8B y se ajusta mediante LoRA sobre un regimen de entrenamiento descrito por el autor como "400K Bilingual + Full55-v3 Distilled from 122B Teacher". El proceso consiste en destilar el comportamiento de un profesor MoE Qwen3.5-122B-A10B (cuantizado AWQ-4bit con LoRA) hacia el modelo pequeño, usando un banco de datos bilingüe (vietnamita e inglés) de aproximadamente 400K ejemplos y un conjunto de destilación específico para el esqueleto de 55 huesos denominado Full55-v3. El entrenamiento se realizó en BF16 puro y se convirtió directamente a GGUF Q5_K_M en un solo paso.

La innovación técnica principal no está en la arquitectura del transformer, sino en la formulación del problema: el modelo genera secuencias de dirección de pose con restricciones sintácticas estrictas (RawStrict) y mecanismos de control cinemático como JawLock (bloqueo de mandíbula), liberación de pose entre turnos (PREV_TURN pose release), pies plantados sin giro de cadera (0,00° en F8) y límites de rotación ocular (Eye <= 4,21°). El autor reporta además una validación de cinemática 3D con MPJPE en dominio de 1,20 cm y fuera de dominio difícil de 3,63 cm, junto con una pérdida de validación OOD_Hard de 0,0308 y un 100% de acierto en Finger10.

## Capacidades

- Generación de direcciones de animación 3D para esqueletos VRM de 55 huesos a partir de instrucciones en lenguaje natural.
- Cumplimiento estricto de sintaxis de salida (RawStrict) verificado al 100% en 12 escenarios en vivo.
- Control de mandíbula (JawLock) con bloqueo consistente al 100% en la evaluación en vivo.
- Cinemática corporal con restricciones físicas: pies plantados (0,00° de giro de cadera), liberación de pose entre turnos (0% de arrastre de pose), rodilla alta (34°/62°/18 cm) y límites oculares (<= 4,21°).
- Control fino de dedos (Finger10 al 100% de acierto reportado).
- Capacidad bilingüe en vietnamita e inglés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Animación de avatares VTuber en tiempo real: el modelo puede generar poses de 55 huesos a 133,8 tok/s en una RTX 3050 de 4 GB, lo que permite actualizar el esqueleto de un avatar VRM por turno de conversación con latencia de aproximadamente 4 segundos por turno.
- Compañeros 3D conversacionales en dispositivos de borde: al ocupar 0,55 GiB de VRAM, puede convivir con otros modelos en una GPU de consumo y gestionar la capa de expresión corporal de un asistente virtual sin desplazar al modelo de lenguaje principal.
- Previsualización de animación en pipelines de producción: el modelo puede generar keyframes preliminares de pose a partir de descripciones textuales, útiles para iterar rápido antes de pasar a animación manual o a un modelo mayor de la misma familia.
- Robótica de bajo coste y simulación: las restricciones cinemáticas verificables (pies plantados, límites oculares, control de dedos) permiten usar el modelo para generar trayectorias articuladas en simuladores o en robots con esqueletos simplificados.
- Educación y demostraciones interactivas: al caber en GPUs de consumo y ejecutarse con llama-server, sirve para talleres y demos donde se necesita un director de animación 3D local, sin dependencia de la nube.
- Investigación en destilación de modelos: el repositorio incluye el LoRA y el informe de evaluación, lo que permite reproducir y comparar el proceso de destilación desde un profesor de 122B hacia un estudiante de 0,8B en una tarea estructurada.
- Integración en herramientas de creación de contenido: mediante la API compatible con endpoints de llama-server, puede conectarse a editores 3D o motores como Unity o Godot para generar poses bajo demanda.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y corresponden a la evaluación del propio modelo y de la familia HEF. No se han verificado de forma independiente.

| Metrica | Valor reportado |
|---|---|
| Throughput | 133,8 tok/s (~4,0 s por turno) en RTX 3050 4 GB |
| VRAM en inferencia | 0,55 GiB (con -ngl 99) |
| RawStrict (12 escenarios) | 12/12 (100,0%) |
| JawLock (12 escenarios) | 12/12 (100,0%, valor 0,000) |
| MPJPE en dominio | 1,20 cm |
| MPJPE OOD_Hard | 3,63 cm |
| OOD_Hard Val_CE | 0,0308 |
| Finger10 | 100,0% |
| Pies plantados (F8) | 0,00°/0,00° (pecho +57,2°) |
| Arrastre de pose entre turnos (F10) | 0% |
| Rodilla alta (F12) | 34°/62°/18 cm |
| Limite ocular | <= 4,21° |

Comparativa de la familia HEF publicada por el autor:

| Modelo | Formato | VRAM objetivo | Throughput | MPJPE InDomain / OOD_Hard |
|---|---|---|---|---|
| Qwen3.5-27B | NF4+BF16 LoRA | 24-32 GB | 3,9 tok/s | 1,07 / 1,03 cm |
| Qwen3.5-9B | BF16 LoRA | 12-16 GB | 10,0 tok/s | 2,60 / 4,25 cm |
| Qwen3.5-4B | Q3_K_M / Q4_K_M GGUF | 2,04 / 2,62 GiB | 40,0-40,4 tok/s | 1,02 / 2,93 cm |
| Qwen3.5-2B | Q4_K_M GGUF | 1,23 GiB | 86,4 tok/s | 1,23 / 3,62 cm |
| Qwen3.5-0.8B (este) | Q5_K_M GGUF | 0,55 GiB | 133,8 tok/s | 1,20 / 3,63 cm |
| Qwen3.5-122B-A10B | AWQ-4bit + LoRA | A100 40/80 GB | 284,0 tok/s | 3,13 / 6,74 cm |

## Requisitos de hardware

- VRAM estimada para inferencia: 0,55 GiB con cuantización Q5_K_M y todas las capas en GPU (-ngl 99).
- GPU recomendadas: RTX 3050 4 GB (medida por el autor); cualquier GPU consumer con al menos 1 GB de VRAM libre debería ser suficiente.
- Cabe en GPU consumer: sí, en tarjetas de gama de entrada con 4 GB o más (RTX 3050, GTX 1650, etc.).
- Opciones de despliegue: llama.cpp / llama-server (comando de inicio incluido en la model card); otras opciones como vLLM, TGI u Ollama no se mencionan en la información proporcionada.
- Latencia y throughput: 133,8 tok/s y aproximadamente 4,0 s por turno en RTX 3050 4 GB según el autor; el autor indica que es 3,3 veces más rápido que el nivel de 4B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM | Throughput | MPJPE InDomain / OOD_Hard | Licencia |
|---|---|---|---|---|---|---|
| HEF-EmbodiedDirector-Qwen3.5-0.8B | 772,8 M | no disponible | 0,55 GiB | 133,8 tok/s | 1,20 / 3,63 cm | Apache 2.0 |
| HEF Qwen3.5-2B (Q4_K_M) | ~2B | no disponible | 1,23 GiB | 86,4 tok/s | 1,23 / 3,62 cm | no disponible |
| HEF Qwen3.5-4B (Q4_K_M) | ~4B | no disponible | 2,62 GiB | 40,0-40,4 tok/s | 1,02 / 2,93 cm | no disponible |
| Gemma-4-E2B (Q4_K_M + F16-PLE) | ~2B | no disponible | 2,57 GiB | 63,4 tok/s | 1,17 / 2,99 cm | no disponible |

La comparativa se limita a los modelos de la misma familia HEF y a la variante Gemma-4-E2B incluida por el autor en su tabla de escalado. No se dispone de datos de benchmarks frente a modelos de propósito general como Qwen3.5-0.8B base, Llama 3.2 1B o Gemma 3 1B, por lo que la comparación con alternativas fuera del ámbito de animación 3D no está disponible.

## Limitaciones y advertencias

- El modelo está especializado en dirección de animación 3D sobre esqueletos VRM de 55 huesos; su utilidad como modelo de texto general es limitada y no se han publicado evaluaciones en tareas conversacionales, de código o matemáticas.
- Solo soporta vietnamita e inglés; no hay soporte declarado de castellano ni de otros idiomas.
- La longitud de contexto no está especificada en la información disponible, lo que impide evaluar su comportamiento en conversaciones o secuencias largas.
- Los benchmarks y métricas provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente; deben tratarse con cautela.
- Riesgo de alucinación en la generación de poses: aunque el autor reporta un 100% de cumplimiento RawStrict en 12 escenarios, no se documentan evaluaciones a mayor escala ni en dominios fuera del conjunto Full55-v3.
- Sesgos conocidos: no disponible en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B y los datos de destilación del profesor de 122B pueden tener condiciones adicionales que no se detallan en la información disponible.
- El modelo se distribuye únicamente en GGUF Q5_K_M y LoRA en PyTorch; no hay versiones en safetensors completos ni otras cuantizaciones publicadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-0.8B-GGUF
- Repositorio del proyecto Holistic-Embodied-Flow: https://github.com/lecuong2512/Holistic-Embodied-Flow
- Espacio de autor en Hugging Face: https://huggingface.co/lecuong25
- Demo de vídeo 4-View: https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-0.8B-GGUF/resolve/main/demo_4view.mp4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
