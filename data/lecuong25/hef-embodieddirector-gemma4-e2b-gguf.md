# lecuong25/HEF-EmbodiedDirector-Gemma4-E2B-GGUF

## Resumen

HEF-EmbodiedDirector-Gemma4-E2B-GGUF es una cuantización GGUF publicada por lecuong25 sobre el modelo base google/gemma-4-E2B-it, adaptada mediante LoRA y destilación de un profesor mayor (Qwen3.5-122B-A10B) para actuar como "director encarnado" (Embodied Director) en el proyecto de investigación Holistic-Embodied-Flow (HEF). El modelo no es un asistente conversacional general, sino un generador de secuencias de movimiento para un esqueleto humanoide de 55 huesos (Full55-v3), con salida orientada a animación 3D VRM y cinemática de cuerpo completo, incluyendo cara, manos y tren inferior.

La relevancia del artefacto es su perfil de despliegue: con 2,57 GiB de VRAM y 63,4 tok/s medidos en una RTX 3050 de 4 GB, demuestra que un modelo de aproximadamente 4,65 mil millones de parámetros totales puede ejecutar una tarea de control motor estructurado en hardware de consumo. La publicación forma parte de la etapa 1 del proyecto HEF, con fecha de aceptación y bloqueo del 11 de diciembre de 2026.

El interés técnico principal reside en la preservación en F16 de las 70 compuertas Per-Layer Embedding (PLE) del modelo base Gemma-4-E2B, lo que según el autor permite mantener sin pérdida la flexión de muñeca de -25° y la suavidad de la cinemática del tren inferior (Jerk F12 = 2.063). El modelo está etiquetado como multilingüe vietnamita-inglés y su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base google/gemma-4-E2B-it) con adaptación LoRA y destilación cross-family; decodificación GGUF en llama.cpp |
| Parametros totales | 4.647.450.147 (dato de safetensors del repo base) |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M + F16-PLE (archivo `gemma4_e2b_omni_v2_q3_k_s.gguf`, 2,63 GB); también se menciona Q3_K_S en el nombre del archivo |
| Idiomas soportados | vi, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; LoRA en PyTorch (`google__gemma-4-E2B-it_omni_v2_lora.pt`, 69,25 MB) |
| Modelo base | google/gemma-4-E2B-it |
| Tamano del repo | 2,8 GB |
| Regimen de entrenamiento | 400K bilingüe + destilación cross-family Full55-v3 (BF16 puro a Q4_K_M + F16-PLE GGUF) |
| Hardware objetivo | GPU de consumo con 4 GB de VRAM (2,57 GiB en RTX 3050 4GB con `-ngl 99`) |
| Throughput medido | 63,4 tok/s (según el autor, +57 % frente a Qwen3.5-4B) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer de la familia Gemma 4 con aproximadamente 4,65 mil millones de parámetros totales. Sobre esa base se aplica una adaptación LoRA (69,25 MB) entrenada con un régimen de 400K ejemplos bilingües (vietnamita e inglés) y destilación cross-family desde un profesor mayor, Qwen3.5-122B-A10B, que actúa como "Teacher" del banco de oro Full55-v3. La destilación transfiere la capacidad de generar secuencias de control para un esqueleto de 55 huesos con restricciones físicas explícitas (pies plantados, ausencia de arrastre de pose entre turnos, flexión de muñeca, elevación de muslo).

La innovación técnica destacada por el autor es la preservación íntegra en F16 de las 70 compuertas Per-Layer Embedding (PLE) del modelo base, que en la cuantización Q4_K_M estándar se degradarían. Según la model card, esta preservación es la que permite mantener sin pérdida la flexión de muñeca de -25° y una métrica de suavidad F12 Jerk de 2.063. No se detalla en la información disponible la composición exacta del dataset, el número de tokens de entrenamiento, ni si hubo fases de RLHF o DPO; la model card solo menciona el régimen de destilación y el volumen de 400K ejemplos.

## Capacidades

- Generación de secuencias de movimiento para un esqueleto humanoide de 55 huesos (Full55-v3), orientadas a animación 3D VRM.
- Control cinemático de cuerpo completo: tren inferior, tren superior, manos y cara, con restricciones físicas verificables (F8 pies plantados, F10 sin arrastre de pose, F11 flexión de muñeca, F12 elevación de muslo).
- Evaluación de "RawStrict" y "JawLock" en 12 escenarios en vivo, con resultados reportados de 11/12 (91,7 %) y 12/12 (100,0 %) respectivamente.
- Generación de texto conversacional en vietnamita e inglés (pipeline text-generation, tag conversational).
- Capacidad de ejecución en modo "RAW LLM 100 %" con el grounder desactivado, según la demo de evaluación en vivo a 4 vistas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Animación 3D en tiempo real para compañeros virtuales: el modelo genera secuencias de 55 huesos con restricciones físicas (pies plantados, sin arrastre de pose) que pueden reproducirse directamente en un avatar VRM en una GPU de 4 GB, lo que lo hace adecuado para aplicaciones de escritorio y demos interactivas.
- Previsualización de movimiento en pipelines de animación: dado que produce keyframes con métricas de cinemática verificadas (MPJPE de 1,17 cm en dominio y 2,99 cm fuera de dominio), puede usarse como generador de borradores antes del trabajo manual de un animador.
- Prototipado de control motor para robótica humanoide de bajo coste: la representación de 55 huesos con compuertas físicas explícitas sirve como banco de pruebas para políticas de movimiento antes de trasladarlas a un robot real.
- Investigación en destilación cross-family: el artefacto incluye el LoRA y el informe de evaluación, por lo que es útil como caso de estudio reproducible de destilación desde un profesor MoE de 122B hacia un modelo de 4,65B.
- Evaluación comparativa de cuantizaciones: la preservación en F16 de las 70 compuertas PLE permite estudiar el impacto de la cuantización en tareas de control estructurado frente a la cuantización estándar.
- Despliegue en entornos con VRAM limitada: con 2,57 GiB y 63,4 tok/s en una RTX 3050, puede integrarse en estaciones de trabajo modestas o en portátiles con GPU de gama de entrada para tareas de generación de movimiento en vivo.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y no han sido verificados de forma independiente.

| Metrica | Resultado |
|---|---|
| RawStrict (12 escenarios en vivo) | 11/12 (91,7 %) |
| JawLock (12 escenarios en vivo) | 12/12 (100,0 %), JawLock 0.000 |
| MPJPE InDomain | 1,17 cm |
| MPJPE OOD_Hard | 2,99 cm |
| OOD_Hard E2E | 0,9257 |
| Error ocular | 0,048° |
| F8 pies plantados | 0,00° (pecho +46,8°) |
| F10 arrastre de pose | 0 % |
| F11 flexión de muñeca | -25° |
| F12 elevación de muslo | 35°, Jerk = 2.063 |
| Throughput | 63,4 tok/s |
| VRAM | 2,57 GiB en RTX 3050 4GB con `-ngl 99` |

## Requisitos de hardware

- VRAM estimada: 2,57 GiB con la cuantización Q4_K_M + F16-PLE y `-ngl 99` (medido en RTX 3050 4GB).
- GPU recomendadas: RTX 3050 4GB como objetivo declarado; cualquier GPU de consumo con al menos 4 GB de VRAM debería poder ejecutar el modelo.
- Cabe en GPU de consumo: sí, en tarjetas de gama de entrada con 4 GB o más.
- Opciones de despliegue: llama.cpp mediante `llama-server` (comando de inicio incluido en la model card); compatible con endpoints según los tags del repo. No se documentan otras opciones como vLLM, TGI u Ollama.
- Throughput: 63,4 tok/s medidos en RTX 3050 4GB con `-ngl 99`; el autor indica que es un 57 % más rápido que Qwen3.5-4B en el mismo escenario.
- Latencia: no disponible de forma desagregada (solo se reporta throughput).

## Comparativa con modelos similares

La model card incluye una comparativa de la familia HEF entre distintos tamaños. Se reproduce a continuación con los datos aportados por el autor.

| Modelo | Formato | VRAM objetivo | Throughput | RawStrict / JawLock | MPJPE InDomain / OOD_Hard |
|---|---|---|---|---|---|
| Qwen3.5-27B | NF4+BF16 LoRA | 24-32 GB | 3,9 tok/s | 100 % / 100 % | 1,07 / 1,03 cm |
| Qwen3.5-9B | BF16 LoRA | 12-16 GB | 10,0 tok/s | 100 % / 100 % | 2,60 / 4,25 cm |
| Qwen3.5-4B | Q3_K_M / Q4_K_M GGUF | 2,04 / 2,62 GiB | 40,0-40,4 tok/s | 100 % / 100 % | 1,02 / 2,93 cm |
| Gemma-4-E2B (este modelo) | Q4_K_M + F16-PLE GGUF | 2,57 GiB | 63,4 tok/s | 91,7 % / 100 % | 1,17 / 2,99 cm |
| Qwen3.5-2B | Q4_K_M GGUF | 1,23 GiB | 86,4 tok/s | 100 % / 100 % | 1,23 / 3,62 cm |
| Qwen3.5-0.8B | Q5_K_M GGUF | 0,55 GiB | 133,8 tok/s | 100 % / 100 % | 1,20 / 3,63 cm |
| Qwen3.5-122B-A10B | AWQ-4bit + LoRA | A100 40/80 GB | 284,0 tok/s | 100 % / 100 % | 3,13 / 6,74 cm |

Frente a Qwen3.5-4B, este modelo ofrece mayor throughput (63,4 frente a 40,0-40,4 tok/s) y menor VRAM que la variante Q4_K_M, a costa de un RawStrict inferior (91,7 % frente a 100 %) y un MPJPE OOD_Hard ligeramente peor (2,99 frente a 2,93 cm). Frente a Qwen3.5-2B, es más lento pero con mejor MPJPE en dominio (1,17 frente a 1,23 cm).

## Limitaciones y advertencias

- Modelo altamente especializado: está entrenado para generación de movimiento esquelético y conversación básica, no como asistente general; su uso fuera del dominio HEF probablemente degrade la calidad.
- Idiomas limitados a vietnamita e inglés; no se documenta soporte de castellano ni de otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Los benchmarks y métricas provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente.
- El nombre del archivo GGUF (`q3_k_s`) no coincide exactamente con la etiqueta declarada (Q4_K_M + F16-PLE); conviene verificar la cuantización real antes de desplegar.
- Riesgo de alucinación en las secuencias generadas fuera de distribución: el propio autor reporta una caída de calidad en OOD_Hard (MPJPE 2,99 cm frente a 1,17 cm en dominio).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-E2B-it puede estar sujeto a los términos de Google; conviene revisar la licencia del modelo base antes de un despliegue comercial.
- La fecha de creación del repositorio (diciembre de 2026) es posterior a la fecha actual, lo que debe tenerse en cuenta al evaluar la madurez y el soporte del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Gemma4-E2B-GGUF
- Código, gráficas, benchmarks y estudio 4-View: https://github.com/lecuong2512/Holistic-Embodied-Flow
- Namespace del autor en Hugging Face: https://huggingface.co/lecuong25
- Demo en vídeo (MP4): https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Gemma4-E2B-GGUF/resolve/main/demo_4view.mp4
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
