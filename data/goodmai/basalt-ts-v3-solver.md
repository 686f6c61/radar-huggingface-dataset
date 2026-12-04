# goodmai/basalt-ts-v3-solver

## Resumen

Basalt-ts-v3-solver es un modelo de investigación publicado por el usuario goodmai en Hugging Face, etiquetado como solver de propósito general dentro de un "world model" basado en la arquitectura propietaria TS-LAJEPA-MoE v3. No es un modelo de lenguaje conversacional al uso: se presenta como un solucionador entrenado para resolver tareas de planificación y búsqueda en dominios cerrados, concretamente cubos de Rubik (2x2, 3x3, 4x4 y 5x5), damas (draughts100), ajedrez y chess960. El modelo combina un núcleo neuronal con búsqueda clásica (Weighted A*/PUCT) para producir soluciones verificables.

Con 50.218.284 parámetros reales (según safetensors) y un tamaño de repositorio de 1,6 GB, es un modelo compacto en términos de cómputo neuronal, pero el tamaño del repo sugiere pesos en precisión alta (fp32) más artefactos de entrenamiento (curvas, matrices de checkpoints). La arquitectura declarada es TS-LAJEPA-MoE-v2 con dimensión D=512, 128 operaciones, 6 capas de condicionamiento, 3 capas de objetivo y una mezcla de 6+4 expertos.

Su relevancia actual es limitada fuera del ámbito de la investigación: el pipeline no está declarado, la librería "basalt" no es estándar y no hay información sobre idiomas ni sobre uso comercial más allá de la licencia Apache 2.0. Aun así, resulta interesante como ejemplo de modelo híbrido neuronal-simbólico con búsqueda integrada y como referencia de entrenamiento con replay anti-olvido y DAgger en múltiples dominios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TS-LAJEPA-MoE-v2 (D=512, op=128, cond_layers=6, goal_layers=3, experts=6+4) |
| Parámetros totales | 50.218.284 (dato real de safetensors) |
| Parámetros activos | no disponible (mezcla de 6+4 expertos, sin dato de activación por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; no se declaran variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería "basalt") |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) propietaria denominada TS-LAJEPA-MoE v2, con dimensión de modelo D=512, 128 operaciones internas, 6 capas de condicionamiento y 3 capas de objetivo, y una composición de 6+4 expertos. El modelo se describe como un "solver unificado" que cubre siete buckets de dominio: rubik_2x2, rubik_3x3, rubik_4x4, rubik_5x5, draughts100, chess y chess960. No se detalla la composición del dataset ni el número de tokens o episodios de entrenamiento, más allá de que se usó un benchmark fijo de 280 episodios retenidos.

El entrenamiento combina AdamW continuo con warmup y decaimiento coseno, replay anti-olvido ponderado por maestría y DAgger, además de búsqueda batched en GPU con Weighted A*/PUCT. La reducción del cubo de Rubik se describe como "staged" (por etapas), lo que sugiere un currículo de subobjetivos. Se reportan métricas internas de entrenamiento como "MoE Family Specialization Gap" (0,4872), "Subgoal Shift Recovery Rate" (0,7568) o "Dead Branch Prune Yield" (0,1137), que apuntan a un diseño orientado a la planificación jerárquica más que a la generación de lenguaje. No hay información sobre RLHF/DPO ni sobre innovaciones de atención o decodificación especulativa.

## Capacidades

- Resolución de cubos de Rubik de 2x2, 3x3, 4x4 y 5x5 mediante reducción por etapas.
- Resolución de damas (draughts100) con tasa de éxito del 100% en el benchmark retenido.
- Resolución de ajedrez y chess960 (62,5% y 67,5% en el benchmark retenido, respectivamente).
- Búsqueda integrada con Weighted A*/PUCT batched en GPU.
- Verificación de soluciones: el modelo reporta distancia de verificador (MAE 1,3854) y Brier de valor (0,0083).
- Planificación jerárquica con subobjetivos y recuperación ante cambios de subobjetivo.
- Especialización por familia de expertos MoE (gap reportado de 0,4872).
- No se declaran capacidades de generación de texto, código, matemáticas generales, visión, audio, tool calling ni agentes conversacionales.
- No se declaran capacidades multilingües.

## Casos de uso

- Investigación en planificación jerárquica: el modelo sirve como banco de pruebas para estudiar cómo una MoE con subobjetivos y replay anti-olvido generaliza entre dominios de búsqueda, gracias a sus métricas de especialización y recuperación.
- Benchmarking de búsqueda neuronal-simbólica: permite comparar Weighted A*/PUCT batched frente a solvers clásicos en cubos de Rubik de 2x2 a 5x5, con tasas de resolución reportadas por bucket (80,0% a 62,5%).
- Estudio de transferencia entre juegos: los buckets de ajedrez, chess960 y damas permiten analizar transferencia positiva o negativa entre dominios con reglas distintas pero estructura de tablero similar.
- Evaluación de técnicas anti-olvido: el uso de replay ponderado por maestría y DAgger lo convierte en un caso práctico para medir olvido catastrófico al añadir dominios secuencialmente.
- Reproducción de experimentos de world models: investigadores pueden reentrenar o inspeccionar los checkpoints (matriz de checkpoints publicada) para validar las curvas de aprendizaje reportadas.
- Docencia y divulgación: como ejemplo compacto (50M parámetros) de integración de búsqueda en GPU con un núcleo neuronal, útil en cursos de búsqueda heurística y aprendizaje por refuerzo.
- No se recomienda su uso en producción para atención al cliente, generación de código, asistentes conversacionales ni tareas de lenguaje, porque no se declaran esas capacidades.

## Benchmarks y rendimiento

Datos del benchmark fijo de 280 episodios retenidos (último/mejor snapshot), según la model card:

| Métrica | Valor |
|---|---|
| Tasa de resolución solo neuronal (global) | 72,50% |
| Velocidad de resolución | 345,13 ms/episodio (2,10 sol/s) |
| Ratio de optimalidad de ruta | 0,9427 |
| MAE de distancia del verificador | 1,3854 |
| Brier de valor del verificador | 0,0083 |
| Ganancia KL de la política de búsqueda | 0,9990 |
| Deriva del árbol latente | 0,8312 |
| Gap de especialización de familias MoE | 0,4872 |
| Tasa de recuperación ante cambio de subobjetivo | 0,7568 |
| Correlación profundidad-dificultad | 0,4730 |
| Rendimiento de poda de ramas muertas | 0,1137 |

| Bucket | Resolución solo neuronal | Episodios | ms/episodio |
|---|---:|---:|---:|
| rubik_2x2 | 80,0% | 40 | 149,9 |
| rubik_3x3 | 67,5% | 40 | 161,0 |
| rubik_4x4 | 67,5% | 40 | 176,4 |
| rubik_5x5 | 62,5% | 40 | 186,2 |
| draughts100 | 100,0% | 40 | 251,5 |
| chess | 62,5% | 40 | 783,6 |
| chess960 | 67,5% | 40 | 707,2 |

No se han publicado comparaciones con MMLU, HumanEval, GSM8K ni otros benchmarks estándar de lenguaje en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 50,2M parámetros, los pesos en fp32 ocupan aproximadamente 200 MB; en fp16, unos 100 MB. El repo de 1,6 GB incluye artefactos adicionales (curvas, matrices de checkpoints), no solo pesos.
- GPU recomendadas: el autor entrenó en una NVIDIA L4. Para inferencia, cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente para los pesos; la búsqueda batched A*/PUCT puede requerir más memoria según el tamaño del batch y la profundidad del árbol.
- GPU de consumo: cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y similares, siempre que la librería "basalt" sea compatible con CUDA.
- Opciones de despliegue: no se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI. La librería requerida es "basalt", no estándar, lo que limita el despliegue sin código propio.
- Latencia y throughput: reportados 345,13 ms/episodio de media (2,10 sol/s) en el benchmark retenido con L4; por bucket, de 149,9 ms/episodio (rubik_2x2) a 783,6 ms/episodio (chess).

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (solvers neuronales con MoE y búsqueda integrada para Rubik, damas y ajedrez). Los solvers clásicos de Rubik (por ejemplo, Kociemba o Thistlethwaite) y los motores de ajedrez (Stockfish, Leela Chess Zero) no son comparables directamente en parámetros ni en formato, y no se dispone de datos de benchmarks cruzados.

## Limitaciones y advertencias

- Modelo de nicho: no es un modelo de lenguaje; no genera texto, código ni respuestas conversacionales.
- Sin información sobre sesgos: no se documentan sesgos, pero al ser un solver de dominios cerrados el riesgo de sesgo social es bajo y el de sobreajuste a los buckets de entrenamiento es alto.
- Riesgo de alucinación: no aplica en el sentido habitual, pero las soluciones generadas deben verificarse; el propio modelo reporta un MAE de verificador de 1,3854, lo que indica error no nulo en la estimación de distancia.
- Contexto e idiomas: no disponibles; no se declara ventana de contexto ni soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero la dependencia de la librería "basalt" (no estándar) y la ausencia de pipeline declarado complican la integración en producción.
- Reproducibilidad: el autor reporta métricas internas propias (KL de política, deriva latente, gap MoE) sin definiciones públicas, lo que dificulta la comparación independiente.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; sin comunidad ni soporte documentado.
- Fecha de creación futura (2026-12-03) en los metadatos, lo que sugiere posible error de fecha o un repositorio de prueba.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/basalt-ts-v3-solver
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
