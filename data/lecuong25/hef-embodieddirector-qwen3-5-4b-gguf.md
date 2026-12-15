# lecuong25/HEF-EmbodiedDirector-Qwen3.5-4B-GGUF

## Resumen

HEF-EmbodiedDirector-Qwen3.5-4B-GGUF es un ajuste fino del modelo base Qwen/Qwen3.5-4B, desarrollado por lecuong25 dentro del proyecto de investigación abierto Holistic-Embodied-Flow (HEF). Está especializado en la generación de dirección corporal y facial para animación 3D: produce secuencias de movimiento sobre un esqueleto de 55 huesos y 52 unidades de acción facial (FACS), pensadas para avatares VRM en tiempo real. El modelo se distribuye en formato GGUF cuantizado (Q3_K_M y Q4_K_M) y está optimizado para ejecutarse en GPUs de gama de entrada con 4 GB de VRAM, como la RTX 3050.

El problema que resuelve es la generación local de animación corporal y facial coherente a partir de instrucciones en lenguaje natural, sin depender de servicios en la nube ni de modelos de gran tamaño. Con 4.326.350.848 parámetros en el checkpoint base y una ventana de contexto no especificada en la información disponible, el modelo logra métricas de cinemática 3D (MPJPE de 1,02 cm en dominio) y un throughput medido de 40,0-40,4 tokens por segundo en la RTX 3050 4GB. Es relevante porque demuestra que un modelo de 4B cuantizado a 2-2,6 GiB puede ejecutar tareas de dirección embodied en hardware de consumo.

El modelo está entrenado con un paradigma bilingüe (vietnamita e inglés) y destilación multi-profesor sobre 55 huesos, exportado directamente de BF16 a GGUF en un solo paso. Se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-4B) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M (Slim, 2,04-2,09 GiB) y Q4_K_M (MaxPrec, 2,62-2,69 GiB) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien se incluye LoRA en .pt de 116,37 MB) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer de Qwen/Qwen3.5-4B y se ajusta mediante destilación multi-profesor sobre un esqueleto de 55 huesos y 52 unidades FACS. El paradigma de entrenamiento es bilingüe (vietnamita e inglés) y la exportación se realiza directamente de BF16 a GGUF en un solo paso, lo que evita pérdidas intermedias de precisión. El repositorio incluye dos artefactos GGUF (Slim Q3_K_M y MaxPrec Q4_K_M), un adaptador LoRA de 116,37 MB, un informe de evaluación en JSON y dos demos en vídeo MP4 de cuatro vistas.

Según la model card, el modelo se apoya en un banco de destilación dorado generado por el modelo profesor Qwen3.5-122B-A10B (MoE, 4 bits AWQ + LoRA) y se compara con otras variantes de la misma familia (Qwen3.5-27B, 9B, 2B, 0.8B) y con Gemma-4-E2B. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en vietnamita e inglés.
- Dirección de animación corporal sobre esqueleto de 55 huesos y 52 unidades FACS para avatares VRM.
- Generación de secuencias de movimiento con restricciones físicas verificadas: pies plantados (F8, 0,00°), postura de tres tiempos con signo de victoria (F9, jerk 6.319), ausencia de arrastre de pose entre turnos (F10, 0%), encogimiento de clavícula de +22° (F11) y control de amplitudes 34°/62°/18 cm (F12).
- Cumplimiento de restricciones estrictas de formato: 12/12 en RawStrict y 12/12 en JawLock con 0,000 de desviación.
- Capacidad de ejecución local en GPU de 4 GB con llama.cpp / llama-server.
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- **Animación de avatares VRM en tiempo real**: el modelo genera secuencias de huesos y expresiones faciales a partir de instrucciones de texto, con 40 tokens por segundo en una RTX 3050 4GB, lo que permite animar un avatar en una aplicación de escritorio o web sin servicios en la nube.
- **Dirección de escenas para personajes 3D**: con las restricciones físicas verificadas (pies plantados, clavícula, amplitudes), el modelo puede usarse para dirigir poses y gestos concretos en pipelines de animación procedural, reduciendo el trabajo manual de keyframing.
- **Evaluación de motores de animación**: las métricas MPJPE (1,02 cm en dominio, 2,93 cm fuera de dominio) y el cumplimiento 100% de restricciones permiten usar el modelo como referencia para validar otros sistemas de generación de movimiento.
- **Prototipado de compañeros virtuales**: el modelo está orientado a "3D companions" en tiempo real; puede integrarse en un bucle de conversación y animación donde el texto del usuario se traduce en gestos y expresiones del avatar.
- **Investigación en destilación multi-profesor**: el repositorio incluye el LoRA y el informe de evaluación, lo que permite reproducir el proceso de destilación desde el profesor MoE Qwen3.5-122B-A10B hacia estudiantes de menor tamaño.
- **Despliegue en hardware de consumo**: con 2,04-2,62 GiB de VRAM, el modelo cabe en GPUs de 4 GB y puede ejecutarse con llama-server en un equipo de escritorio, lo que facilita demos y pruebas sin infraestructura dedicada.
- **Generación bilingüe vietnamita-inglés**: para aplicaciones de animación o asistentes dirigidos a usuarios vietnamitas, el modelo cubre ambos idiomas sin necesidad de un modelo multilingüe de mayor tamaño.

## Benchmarks y rendimiento

La model card incluye métricas propias del proyecto HEF (no benchmarks estándar como MMLU o HumanEval). Se presentan a continuación:

| Metrica | Valor |
|---|---|
| Throughput (Slim Q3_K_M) | 40,0 tok/s |
| Throughput (MaxPrec Q4_K_M) | 40,4 tok/s |
| RawStrict (12 escenarios) | 12/12 (100,0%) |
| JawLock (12 escenarios) | 12/12 (100,0%, desviación 0,000) |
| InDomain MPJPE | 1,02 cm |
| OOD_Hard MPJPE | 2,93 cm |
| OOD_Hard E2E | 0,9396 |
| OOD_Hard CE | 0,0230 |
| F8 pies plantados | 0,00° (pecho +67,2°) |
| F9 V-sign de tres tiempos | Jerk 6.319 |
| F10 arrastre de pose | 0% |
| F11 encogimiento de clavícula | +22° |
| F12 amplitudes | 34°/62°/18 cm |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: 2,04 GiB (Slim Q3_K_M) o 2,62 GiB (MaxPrec Q4_K_M) con `-ngl 99`.
- **GPU objetivo declarada**: RTX 3050 4GB, con margen para renderizado WebGL de un VRM de cuatro vistas.
- **GPU recomendadas**: RTX 3050 4GB o superiores; el modelo cabe en GPUs de consumo con 4-6 GB de VRAM.
- **Opciones de despliegue**: llama.cpp / llama-server (comando de ejemplo en la model card), compatible con el ecosistema GGUF.
- **Latencia y throughput**: 40,0 tok/s (Slim) y 40,4 tok/s (MaxPrec) medidos en RTX 3050 4GB.

## Comparativa con modelos similares

La model card incluye una comparativa entre variantes del mismo proyecto HEF:

| Modelo | Formato | VRAM objetivo | Throughput | RawStrict / JawLock | InDomain / OOD_Hard MPJPE |
|---|---|---|---|---|---|
| Qwen3.5-27B | NF4+BF16 LoRA (400 capas) | 24-32 GB | 3,9 tok/s | 100% / 100% | 1,07 / 1,03 cm |
| Qwen3.5-9B | BF16 LoRA (200 capas) | 12-16 GB | 10,0 tok/s | 100% / 100% | 2,60 / 4,25 cm |
| **Qwen3.5-4B (este modelo)** | Slim Q3_K_M y MaxPrec Q4_K_M GGUF | 2,04 / 2,62 GiB | 40,0-40,4 tok/s | 100% / 100% | 1,02 / 2,93 cm |
| Gemma-4-E2B | Q4_K_M + F16-PLE GGUF | 2,57 GiB | 63,4 tok/s | 91,7% / 100% | 1,17 / 2,99 cm |
| Qwen3.5-2B | Q4_K_M GGUF | 1,23 GiB | 86,4 tok/s | 100% / 100% | 1,23 / 3,62 cm |
| Qwen3.5-0.8B | Q5_K_M GGUF | 0,55 GiB | 133,8 tok/s | 100% / 100% | 1,20 / 3,63 cm |
| Qwen3.5-122B-A10B | AWQ-4bit + LoRA (MoE profesor) | A100 40/80GB | 284,0 tok/s | 100% / 100% | 3,13 / 6,74 cm |

El modelo de 4B destaca por combinar el mejor MPJPE en dominio (1,02 cm) con un consumo de VRAM de 2-2,6 GiB, a costa de un MPJPE fuera de dominio (2,93 cm) superior al del Qwen3.5-27B (1,03 cm). Frente a Gemma-4-E2B, ofrece mayor cumplimiento RawStrict (100% frente a 91,7%) con VRAM similar. Frente a Qwen3.5-2B y 0.8B, es más lento pero con mejor precisión cinemática en dominio.

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos específicos en la información disponible.
- **Riesgo de alucinación**: no se documenta evaluación de alucinación textual; el modelo está orientado a la generación de movimiento y no a tareas de conocimiento general.
- **Limitaciones de contexto e idioma**: solo se declaran vietnamita e inglés; no se especifica la longitud de contexto.
- **Restricciones de licencia**: el modelo se publica bajo Apache 2.0, pero las demos visuales utilizan el personaje Mornye de Wuthering Waves (© Kuro Games) y se presentan solo para evaluación académica no comercial; los modelos `.vrm` propietarios no se redistribuyen.
- **Caveats para producción**: las métricas de rendimiento (MPJPE, RawStrict, JawLock) son propias del proyecto HEF y no equivalen a benchmarks estándar de LLM; el modelo está especializado en dirección embodied y puede no rendir como un LLM generalista en tareas de código, matemáticas o razonamiento abierto.
- **Hardware**: el rendimiento medido (40 tok/s) corresponde a una RTX 3050 4GB; en GPUs distintas el throughput puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-4B-GGUF
- Repositorio de investigación Holistic-Embodied-Flow: https://github.com/lecuong2512/Holistic-Embodied-Flow
- Perfil de Hugging Face del autor: https://huggingface.co/lecuong25
- Demo 4 vistas: https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-4B-GGUF/resolve/main/demo_4view.mp4
- Demo MaxPrec Q4_K_M 4 vistas: https://huggingface.co/lecuong25/HEF-EmbodiedDirector-Qwen3.5-4B-GGUF/resolve/main/demo_maxprec_q4km_4view.mp4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
