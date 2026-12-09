# kratikl/Inkling-MuJoCo

## Resumen

Inkling-MuJoCo es un adaptador LoRA de rango 16 publicado por el usuario kratikl que convierte el modelo multimodal generalista Inkling 2 Mini (de Thinking Machines) en una política de control robótico de bucle cerrado para un brazo Franka Panda simulado en el benchmark LIBERO. El modelo recibe dos imágenes de cámara de 256 x 256 píxeles y una instrucción en lenguaje natural, y emite las siguientes 8 acciones como texto plano (56 enteros), sin cabeza de acción, sin tokenizador de acciones y sin decodificador de difusión o flow. Un único adaptador cubre las cuatro suites de LIBERO.

La relevancia del trabajo radica en que alcanza un 92,85 % de éxito medio en los 2.000 episodios oficiales de LIBERO sin preentrenamiento robótico previo: los 1.604 episodios de entrenamiento de LIBERO son los únicos datos de robot utilizados. El modelo base permanece congelado y el adaptador tiene 185.558.016 parámetros. El entrenamiento se realizó a través de la API Tinker sobre la variante gratuita del modelo, con un coste registrado de 0,0 USD.

Con estas restricciones supera los resultados publicados de OpenVLA afinado (76,5 %), Octo (75,1 %), Diffusion Policy (72,4 %), π0-FAST (85,5 %) y SmolVLA (87,3 %), y queda a 1,3 puntos de π0 afinado (94,15 %), un modelo preentrenado con datos robóticos a gran escala. El repositorio ocupa 0,7 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre el modelo multimodal Inkling 2 Mini (entrada de texto e imágenes, salida de texto) |
| Parámetros totales | 185.558.016 (adaptador); el modelo base está congelado |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 sobre Inkling 2 Mini, un modelo generalista de entrada texto e imágenes y salida de texto. No se introduce ninguna modificación arquitectónica: no hay cabeza de acción, ni tokenizador de acciones, ni decodificador de difusión o flow. Las acciones se representan como texto ordinario; el modelo escribe las siguientes 8 acciones como 56 enteros. La entrada se limita a dos imágenes de cámara de 256 x 256 píxeles (49 tokens cada una) y la instrucción de la tarea, sin estado del robot ni historial.

El entrenamiento utilizó los 1.604 episodios de demostración de LIBERO (dataset `physical-intelligence/libero`) y se ejecutó a través de la API Tinker sobre la variante gratuita del modelo base. El checkpoint publicado corresponde al paso 8104, con 8 pasadas sobre los datos. La decodificación se evalúa con dos estrategias: ensamblado temporal (C1) y decodificador de mediana. Los checkpoints y decodificadores se seleccionaron sobre estados de desarrollo que el benchmark nunca evalúa, y cada configuración se evaluó una sola vez sobre los estados iniciales oficiales.

## Capacidades

- Control robótico de manipulación en simulación: genera secuencias de 8 acciones a partir de dos imágenes y una instrucción.
- Comprensión de instrucciones en lenguaje natural para definir la tarea.
- Percepción visual a partir de dos cámaras de 256 x 256 píxeles.
- Política de bucle cerrado: recibe observaciones en cada paso y emite las acciones siguientes.
- Cobertura de las cuatro suites de LIBERO (Spatial, Object, Goal y Long) con un único adaptador.
- Salida de acciones como texto plano, lo que permite integrarlo en pipelines basados en modelos de lenguaje sin componentes adicionales.
- Capacidades multilingües: solo inglés.
- No se documentan tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación en políticas robóticas sin preentrenamiento específico: sirve como referencia de hasta dónde llega un modelo generalista multimodal adaptado con LoRA sobre datos limitados de demostración, útil para comparar con políticas entrenadas desde cero.
- Evaluación reproducible en LIBERO: el adaptador y los registros de evaluación publicados permiten reproducir los 2.000 episodios oficiales y comparar decodificadores (ensamblado temporal frente a mediana) con intervalos de confianza de Wilson.
- Prototipado rápido de manipulación simulada: al no requerir cabeza de acción ni tokenizador, se puede integrar en un bucle de control que llame al modelo base con el adaptador cargado y parsee los enteros de la salida.
- Estudio de decodificación de acciones: la diferencia entre ensamblado temporal (92,85 %) y decodificador de mediana (91,3 %) permite analizar el efecto del suavizado temporal en tareas de horizonte largo.
- Base para adaptaciones a otros entornos simulados: la metodología documentada en METHODOLOGY.md sirve de plantilla para entrenar adaptadores LoRA equivalentes sobre otros benchmarks o robots simulados.
- Docencia y divulgación: ejemplo compacto (0,7 GB) de cómo un modelo multimodal generalista puede convertirse en política de control con recursos mínimos y coste de entrenamiento nulo en la variante gratuita de Tinker.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre los 2.000 estados iniciales oficiales de LIBERO (4 suites x 10 tareas x 50 ensayos). Los valores no están verificados de forma independiente.

| Suite | Ensamblado temporal (C1) | Decodificador de mediana |
|---|---|---|
| Spatial | 485/500, 97,0 % (IC 95 %: 95,1-98,2 %) | 490/500, 98,0 % (96,4-98,9 %) |
| Object | 486/500, 97,2 % (95,4-98,3 %) | 485/500, 97,0 % (95,1-98,2 %) |
| Goal | 478/500, 95,6 % (93,4-97,1 %) | 463/500, 92,6 % (90,0-94,6 %) |
| Long (`libero_10`) | 408/500, 81,6 % (78,0-84,8 %) | 388/500, 77,6 % (73,7-81,0 %) |
| Media (2.000) | 1.857/2.000, 92,85 % (91,6-93,9 %) | 1.826/2.000, 91,3 % (90,0-92,5 %) |
| Llamadas al modelo | 169.557 | 87.373 |
| Tiempo de reloj | 52.655 s (14,6 h) | 32.078 s (8,9 h) |

El ensamblado temporal añade 31 éxitos sobre el decodificador de mediana en los mismos 2.000 inicios (113 inicios ganados, 82 perdidos; McNemar bilateral exacto p = 0,031), concentrados en Goal (+15) y Long (+20). Evaluaciones adicionales sobre inicios oficiales: un checkpoint anterior de la misma ejecución (paso 3039, 3 pasadas, no publicado) obtuvo 1.806/2.000 = 90,3 % con decodificador de mediana (Spatial 95,6; Object 99,4; Goal 88,2; Long 78,0); un adaptador solo para Spatial (`spatial_v1`, paso 1242, no publicado) obtuvo 464/500 = 92,8 % en Spatial.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador pesa 0,7 GB y requiere cargar el modelo base Inkling 2 Mini congelado, cuyo tamaño no se detalla en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la evaluación completa de 2.000 episodios requirió 169.557 llamadas al modelo y 14,6 h de reloj con ensamblado temporal, y 87.373 llamadas y 8,9 h con decodificador de mediana; no se publica latencia por llamada.

## Comparativa con modelos similares

Comparación con resultados publicados en LIBERO citados por el autor:

| Modelo | Preentrenamiento robótico | Éxito medio en LIBERO | Licencia |
|---|---|---|---|
| Inkling-MuJoCo (este) | No | 92,85 % | Apache 2.0 |
| π0 afinado | Sí, a gran escala | 94,15 % | no disponible |
| SmolVLA | Sí | 87,3 % | no disponible |
| π0-FAST | Sí | 85,5 % | no disponible |
| OpenVLA afinado | Sí | 76,5 % | no disponible |
| Octo | Sí | 75,1 % | no disponible |
| Diffusion Policy | No especificado | 72,4 % | no disponible |

## Limitaciones y advertencias

- Los resultados son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El alcance se limita a un brazo Franka Panda simulado en LIBERO; no se documenta transferencia a robot real.
- La entrada se restringe a dos imágenes de 256 x 256 y la instrucción, sin estado del robot ni historial, lo que puede limitar tareas que requieran propriocepción.
- Rendimiento notablemente inferior en la suite Long (81,6 % con ensamblado temporal), lo que indica dificultad con horizontes largos.
- Solo admite inglés.
- Riesgo de alucinación en la generación de acciones: al emitir texto libre, la salida puede no ser una secuencia válida de 56 enteros y requerir validación en el pipeline.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero conviene verificar las condiciones del modelo base Inkling 2 Mini.
- El coste de entrenamiento registrado (0,0 USD) depende de la variante gratuita de Tinker y puede no ser reproducible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kratikl/Inkling-MuJoCo
- Dataset de evaluación y estadísticas: https://huggingface.co/datasets/kratikl/Inkling-MuJoCo
- Código: https://github.com/kratik1/inkling-libero
- Metodología: https://huggingface.co/kratikl/Inkling-MuJoCo/blob/main/METHODOLOGY.md
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Model card del modelo base: https://thinkingmachines.ai/model-card/inkling-2-mini/
- Documentación de Tinker: https://tinker-docs.thinkingmachines.ai/
- Benchmark LIBERO: https://github.com/Lifelong-Robot-Learning/LIBERO
- Dataset LIBERO: https://huggingface.co/datasets/physical-intelligence/libero
- Papers referenciados en las etiquetas: arXiv 2502.19645, 2510.13054, 2611.13160, 2607.08974, 2506.01844, 2611.18562, 2306.03310
