# lecuong25/HEF-EmbodiedDirector-Qwen3.5-9B-LoRA

## Resumen
HEF-EmbodiedDirector-Qwen3.5-9B-LoRA es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por lecuong25 dentro del proyecto de investigación abierta Holistic-Embodied-Flow (HEF). No es un modelo conversacional de propósito general: está especializado en la dirección de animación 3D encarnada, es decir, en generar secuencias de pose y movimiento para esqueletos VRM de 55 huesos (cuerpo y cara, con expresiones FACS) a partir de instrucciones en lenguaje natural. Forma parte de la etapa 1 del release HEF-Omni-Full55-v3, aceptada y bloqueada el 11 de diciembre de 2026.

El adaptador se entrenó en BF16 puro con 200 capas LoRA y 80,22 millones de parámetros entrenables, y se distribuye como un único fichero de pesos de 153,12 MB dentro de un repositorio de 0,2 GB. El autor reporta el menor error de entropía cruzada fuera de dominio en la familia Qwen3.5 para la tarea Joint-3D (0,0162), así como un 100 % de éxito en las 12 pruebas de evaluación en vivo (RawStrict y JawLock).

Su relevancia es acotada pero clara: demuestra que un modelo de 9B con un adaptador ligero puede actuar como "director encarnado" en hardware de consumo (12-16 GB de VRAM), generando animación corporal y facial coherente sin un pipeline separado de post-procesado cinemático. Está pensado para investigadores y desarrolladores que construyen avatares 3D en tiempo real, no para tareas de texto general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-9B) con adaptador LoRA PEFT de 200 capas |
| Parametros totales | 9B (modelo base) + 80,22M entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (adaptador en BF16 puro); el autor menciona variantes GGUF Q3_K_M, Q4_K_M y Q5_K_M para otros tiers de la familia, no para este adaptador |
| Idiomas soportados | vietnamita (vi) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (checkpoint PyTorch del adaptador LoRA, 153,12 MB); no se distribuyen safetensors ni GGUF de este adaptador |
| Modelo base | Qwen/Qwen3.5-9B |
| Libreria | peft |
| Tamano del repositorio | 0,2 GB |
| Hardware objetivo | 12-16 GB VRAM en escritorio / A100 (17,2 GiB en BF16 eager) |
| Throughput medido | 10,0 tok/s (HF BF16 eager) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen3.5-9B, un transformer decoder-only de 9B parámetros. La innovación no está en la arquitectura del modelo base, sino en el régimen de entrenamiento del LoRA: el autor describe un pipeline de tres fases encadenadas, Packed-SFT, Differentiable Joint-3D y 5-Mode Kinematic RPO-DPO, sobre un corpus bilingüe vietnamita-inglés de 400K ejemplos. La fase final aplica optimización de preferencias (RPO-DPO) con cinco modos cinemáticos, lo que sugiere un ajuste fino orientado a restricciones físicas del esqueleto más que a preferencias conversacionales.

El adaptador tiene 200 capas LoRA y 80,22M parámetros entrenables, entrenados en BF16 puro (sin cuantización del adaptador). El autor reporta métricas de coherencia cinemática como el MAE de los 30 dedos (1,448°), el jerk en transiciones de turno (1.828) y la colocación de pies plantados (0,00°/0,00° con pecho a +64,5°). El repositorio incluye además un informe de evaluación (`evaluation_report.json`), rollouts de 12 escenarios (`raw_12scenarios_rollouts.json`) y un vídeo de demostración de evaluación en vivo con cuatro vistas (`demo_4view.mp4`).

## Capacidades
- Generación de secuencias de pose para esqueletos VRM de 55 huesos (cuerpo completo más cara) a partir de instrucciones en lenguaje natural.
- Control de expresiones faciales mediante blendshapes compatibles con FACS, con bloqueo de mandíbula (JawLock) verificado al 100 % en las pruebas del autor.
- Dirección de animación con restricciones físicas: pies plantados, límites de flexión de muñeca, continuidad entre turnos y control de jerk.
- Razonamiento multi-paso sobre la secuencia de movimiento (el autor lo denomina "director encarnado", con planificación de beats de animación).
- Soporte bilingüe vietnamita-inglés para las instrucciones de dirección.
- Capacidades de generación de texto heredadas del modelo base Qwen3.5-9B (no evaluadas de forma específica en la información disponible).
- No se documenta soporte de tool calling, function calling, visión ni audio en la información proporcionada.

## Casos de uso
- Creación de avatares 3D en tiempo real: el adaptador genera poses de 55 huesos directamente desde texto, lo que permite animar un avatar VRM en un motor de juego o en una aplicación de escritorio sin un pipeline separado de captura de movimiento. Encaja en hardware de consumo de 12-16 GB de VRAM.
- Prototipado rápido de animación para estudios pequeños: un animador puede describir un beat de movimiento en vietnamita o inglés y obtener una pose base que luego se retoca en Blender o Unity, reduciendo el coste de las primeras iteraciones.
- Investigación en IA encarnada: el repositorio incluye rollouts de 12 escenarios y un informe de evaluación, lo que permite reproducir las métricas cinemáticas y comparar variantes dentro de la familia HEF.
- Generación de expresiones faciales FACS para doblaje o VTuber: el control de JawLock y los blendshapes faciales permiten sincronizar la boca y las expresiones con un guion, manteniendo la mandíbula estable cuando el personaje habla.
- Dirección de escenas multi-turno: la continuidad entre turnos (métrica F10, jerk de 1.828) permite encadenar instrucciones sucesivas sobre el mismo esqueleto sin que la pose se desplace entre turnos.
- Evaluación comparativa de adaptadores LoRA en dominios estructurados: sirve como referencia para estudiar cómo un LoRA pequeño (80M parámetros) especializa un modelo de 9B en una tarea de salida estructurada y con restricciones físicas.
- Integración en herramientas de autoría de contenido 3D: al ser un adaptador PEFT sobre Qwen3.5-9B, se puede cargar junto al modelo base en un servidor de inferencia y exponer una API de dirección de animación para un editor.

## Benchmarks y rendimiento
Los datos provienen de la model card del autor. Las métricas de MPJPE se expresan en centímetros (menor es mejor) y las de entropía cruzada (CE) también son menores-mejor.

| Metrica | Resultado |
|---|---|
| RawStrict (12 escenarios en vivo) | 12/12 (100,0 %) |
| JawLock (12 escenarios en vivo) | 12/12 (100,0 %), desviación 0,000 |
| MPJPE InDomain | 2,60 cm (1 época) |
| MPJPE OOD_Hard | 4,25 cm (1 época) |
| Joint-3D OOD_CE | 0,0162 |
| MAE dedos (Finger30) | 1,448° |
| Pies plantados (F8) | 0,00°/0,00° con pecho a +64,5° |
| Jerk en transición de turno (F10) | 1.828 |
| Flexión de muñeca (F11) | +19° |
| OrganSpeed_r | 0,5397 |
| Throughput | 10,0 tok/s (HF BF16 eager) |
| VRAM en BF16 eager | 17,2 GiB (A100) |

Comparación dentro de la familia HEF publicada por el autor:

| Modelo | Formato | VRAM objetivo | Throughput | MPJPE InDomain / OOD_Hard |
|---|---|---|---|---|
| Qwen3.5-27B | NF4+BF16 LoRA (400 capas) | 24-32 GB | 3,9 tok/s | 1,07 / 1,03 cm |
| Qwen3.5-9B (este) | BF16 LoRA (200 capas) | 12-16 GB | 10,0 tok/s | 2,60 / 4,25 cm |
| Qwen3.5-4B | GGUF Q3_K_M / Q4_K_M | 2,04 / 2,62 GiB | 40,0-40,4 tok/s | 1,02 / 2,93 cm |
| Qwen3.5-2B | GGUF Q4_K_M | 1,23 GiB | 86,4 tok/s | 1,23 / 3,62 cm |
| Qwen3.5-0.8B | GGUF Q5_K_M | 0,55 GiB | 133,8 tok/s | 1,20 / 3,63 cm |

## Requisitos de hardware
- VRAM estimada: 17,2 GiB en BF16 eager sobre A100 según el autor; el objetivo declarado para escritorio es de 12-16 GB, lo que sugiere que en la práctica se necesita al menos una GPU de 16 GB para cargar el modelo base más el adaptador sin cuantizar.
- GPU recomendadas: A100 (40/80 GB) para la configuración de referencia; en escritorio, GPUs de 16 GB o más (RTX 4080, RTX 4090, RTX A4000, RTX 5000 Ada). No se documenta funcionamiento en GPUs de 8 GB con este adaptador en BF16.
- Cabe en GPU de consumo: sí, en el rango de 16 GB, aunque el autor no publica una receta de cuantización para este adaptador concreto.
- Opciones de despliegue: el autor solo documenta carga mediante `peft` y `huggingface_hub` (checkpoint `.pt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador. Dado que el adaptador está en BF16 y el modelo base es Qwen3.5-9B, sería necesario convertir el checkpoint a formato PEFT estándar para usarlo con esos motores.
- Throughput: 10,0 tok/s medidos en HF BF16 eager. Es una cifra baja para generación de texto, coherente con el uso previsto de secuencias de pose cortas y estructuradas.
- Latencia: no disponible de forma desagregada.

## Comparativa con modelos similares
No se dispone de adaptadores LoRA directamente comparables en la información proporcionada. La comparación más cercana es dentro de la propia familia HEF, que el autor publica como tabla de escalado de siete tiers (ver sección de benchmarks). Frente a ella, este adaptador de 9B se sitúa en el punto medio: mejor que los tiers de 4B, 2B y 0,8B en MPJPE InDomain (2,60 cm frente a 1,02-1,23 cm de los pequeños, que sin embargo son peores en OOD_Hard), y peor que el tier de 27B (1,07/1,03 cm) pero con mayor throughput (10,0 frente a 3,9 tok/s) y menor requisito de VRAM.

| Modelo | Parametros | Contexto | MPJPE InDomain / OOD_Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HEF-EmbodiedDirector-Qwen3.5-9B | 9B + 80,22M LoRA | no disponible | 2,60 / 4,25 cm | Apache 2.0 | Hugging Face |
| HEF Qwen3.5-27B | 27B + LoRA 400 capas | no disponible | 1,07 / 1,03 cm | no disponible | Hugging Face |
| HEF Qwen3.5-4B | 4B + GGUF | no disponible | 1,02 / 2,93 cm | no disponible | Hugging Face |
| HEF Qwen3.5-0.8B | 0,8B + GGUF | no disponible | 1,20 / 3,63 cm | no disponible | Hugging Face |

## Limitaciones y advertencias
- Modelo de nicho: no es un asistente conversacional general; su rendimiento en tareas de texto estándar (razonamiento, código, matemáticas) no se ha evaluado en la información disponible y probablemente se degrade respecto al Qwen3.5-9B original por el ajuste fino especializado.
- Idiomas: solo vietnamita e inglés. No hay soporte declarado de castellano, lo que limita su uso directo en productos para el mercado hispanohablante sin un ajuste adicional.
- Formato de pesos: el adaptador se distribuye como `.pt` en lugar de safetensors o GGUF, lo que complica su integración con motores de inferencia estándar y requiere conversión previa.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse por separado; el adaptador no exime de cumplirla.
- Riesgo de alucinación cinemática: aunque el autor reporta 100 % en RawStrict y JawLock, estas métricas proceden de 12 escenarios internos; no hay validación externa ni evaluación por terceros.
- Datos de benchmarks autopublicados: todas las cifras provienen de la model card del autor y no han sido replicadas de forma independiente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopción ni de informes de la comunidad.
- Sesgos: no documentados en la información disponible; al entrenarse sobre un corpus bilingüe vi-en de 400K ejemplos, es esperable un sesgo hacia esos idiomas y hacia los estilos de movimiento presentes en el dataset.
- Uso previsto restringido: la salida son poses de esqueleto, no texto libre; integrarlo en un producto requiere un pipeline de retargeting y renderizado 3D adicional.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-9B-LoRA
- Repositorio de código, benchmarks y estudio de cuatro vistas: https://github.com/lecuong2512/Holistic-Embodied-Flow
- Espacio de nombres del autor en Hugging Face: https://huggingface.co/lecuong25
- Vídeo de demostración (4 vistas): https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-9B-LoRA/resolve/main/demo_4view.mp4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
