# MemoryDP/MemoryDP

## Resumen

MemoryDP es un conjunto de checkpoints preentrenados para políticas de difusión aplicadas a manipulación robótica, publicado por el grupo MemoryDP y asociado al artículo "MemoryDP: Memory-Augmented Causal Diffusion Policy for State-Ambiguous Manipulation" (IEEE Robotics and Automation Letters, 2026). A diferencia de un modelo de lenguaje, se trata de un modelo de robótica de tipo diffusion policy que genera acciones motoras a partir de observaciones (nubes de puntos XYZ o imágenes RGB de una cámara montada en la cabeza del robot). Su propuesta técnica es incorporar memoria explícita para resolver tareas de manipulación en las que el estado actual del entorno es ambiguo (por ejemplo, saber qué bloque se movió antes o en qué orden se hicieron las acciones).

El repositorio contiene checkpoints de inferencia en formato PyTorch (`.pt`) para dos variantes: MemoryDP3, que consume nubes de puntos y ocupa unos 58 MB por checkpoint, y MemoryDP, que consume RGB y ocupa unos 135 MB. Los checkpoints están entrenados en los benchmarks de simulación RMBench M(1) y SABench (versiones clean y randomized), y se sirven mediante un servidor de políticas (`scripts/serve.py`) del repositorio de código. El tamaño total del repo es de 1,8 GB.

Es relevante porque aborda un problema clásico de las políticas de imitación: la no markovianidad de tareas de manipulación donde la observación actual no determina la acción correcta. La licencia MIT facilita su reutilización en investigación y en prototipos de robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion policy con aumento de memoria (Memory-Augmented Causal Diffusion Policy); detalles internos de la red no disponibles en la información proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de robótica; ventana de memoria no especificada en la información disponible) |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante PyTorch, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de robótica; no procesa texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (inference-only, compatible con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

MemoryDP es una política de difusión (diffusion policy) para imitación en manipulación robótica. La innovación declarada en el título es el componente de memoria, que permite condicionar la generación de acciones en el historial de observaciones y acciones para desambiguar estados. El modelo se exporta como un `state_dict` de la política EMA (media móvil exponencial de los pesos), empaquetado junto con la modalidad de entrada (`point_cloud` o `rgb`) en un único archivo `.pt` de inferencia.

No se dispone en la información proporcionada del número de parámetros, la arquitectura exacta del backbone (por ejemplo, tipo de encoder de nubes de puntos o de imágenes, número de pasos de difusión), el volumen de datos de entrenamiento ni si se emplearon técnicas de refuerzo o ajuste fino adicionales. Los checkpoints están entrenados en simulación sobre los benchmarks RMBench M(1) y SABench, con variantes clean y randomized. La evaluación se realiza con 100 rollouts por tarea.

## Capacidades

- Generación de acciones motoras para manipulación robótica a partir de nubes de puntos XYZ (MemoryDP3) o imágenes RGB de cámara en la cabeza (MemoryDP).
- Resolución de tareas con ambigüedad de estado mediante el componente de memoria (tareas de tipo "put back", "swap", "rearrange" con dependencia del historial).
- Ejecución en simulación sobre los benchmarks RMBench M(1) y SABench.
- Servido como política remota mediante un servidor HTTP (`scripts/serve.py`) que expone las predicciones de acción.
- No soporta generación de texto, razonamiento simbólico, código, matemáticas, visión general ni tool calling; es un modelo específico de robótica.
- No dispone de capacidades multilingües ni de modo de razonamiento explícito.

## Casos de uso

- Investigación en políticas de imitación con memoria: usar los checkpoints como línea base para comparar métodos que abordan la no markovianidad en manipulación, ejecutando las tareas de SABench y RMBench con 100 rollouts por tarea.
- Evaluación reproducible de manipulación en simulación: el par de scripts `serve.py` y `evaluate.py` permite lanzar evaluaciones estandarizadas en los entornos sabench y rmbench sin reentrenar.
- Prototipado de políticas basadas en nubes de puntos: MemoryDP3 consume XYZ y ofrece tasas de éxito altas en tareas como Put Back Block (100 %), Rearrange Blocks (100 %) o Swap Blocks (99 %) en RMBench M(1) clean, lo que lo hace adecuado como punto de partida para experimentos con sensores de profundidad.
- Prototipado con entrada RGB: MemoryDP permite evaluar el impacto de usar una cámara monocular en la cabeza del robot frente a nubes de puntos, con tasas de éxito de hasta el 98 % en Rearrange Blocks (RMBench M(1)).
- Estudio de robustez ante aleatorización: los checkpoints MemoryDP3(r) en SABench randomized permiten analizar la degradación del rendimiento bajo variaciones de escena (por ejemplo, Swap T Restore cae del 87 % en clean al 4 % en randomized).
- Integración en pipelines de robótica simulada: el servidor de políticas en el puerto 8765 puede conectarse a un entorno de simulación externo que envíe observaciones y reciba acciones, facilitando la integración con frameworks de evaluación propios.
- Docencia y formación en aprendizaje por imitación: los checkpoints y el código asociado sirven para ilustrar el flujo completo de una diffusion policy, desde la carga del `state_dict` hasta la evaluación en bucle cerrado.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a tasas de éxito (%) sobre 100 rollouts de simulación por tarea (Tabla I del artículo).

MemoryDP3 (nube de puntos XYZ), RMBench M(1) clean:

| Tarea | Tasa de éxito (%) |
|---|---:|
| Observe And Pick Up | 3 |
| Put Back Block | 100 |
| Rearrange Blocks | 100 |
| Swap T | 98 |
| Swap Blocks | 99 |

MemoryDP3 (nube de puntos XYZ), SABench clean:

| Tarea | Tasa de éxito (%) |
|---|---:|
| Put Back Opposite | 100 |
| Block Mat Branch | 100 |
| Rearrange Blocks Cycle | 100 |
| Swap T Restore | 87 |

MemoryDP3(r) (nube de puntos XYZ), SABench randomized:

| Tarea | Tasa de éxito (%) |
|---|---:|
| Put Back Opposite | 94 |
| Block Mat Branch | 79 |
| Rearrange Blocks Cycle | 79 |
| Swap T Restore | 4 |

MemoryDP (RGB de cámara en la cabeza), RMBench M(1) y SABench clean:

| Benchmark | Tarea | Tasa de éxito (%) |
|---|---|---:|
| RMBench M(1) | Put Back Block | 59 |
| RMBench M(1) | Rearrange Blocks | 98 |
| RMBench M(1) | Swap T | 97 |
| RMBench M(1) | Swap Blocks | 38 |
| SABench Clean | Put Back Opposite | 20 |
| SABench Clean | Block Mat Branch | 47 |
| SABench Clean | Rearrange Blocks Cycle | 39 |
| SABench Clean | Swap T Restore | 21 |

No se han publicado en la información disponible resultados comparativos frente a otros métodos (por ejemplo, políticas de difusión sin memoria) más allá de lo que pueda contener el artículo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los checkpoints pesan aproximadamente 58 MB (MemoryDP3) y 135 MB (MemoryDP), por lo que el modelo cabe holgadamente en cualquier GPU con varios GB de VRAM.
- GPU recomendadas: no se especifican en la información proporcionada; por el tamaño de los pesos, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente para la inferencia, aunque el cuello de botella puede estar en el entorno de simulación.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño de los checkpoints.
- Opciones de despliegue: servidor de políticas propio del repositorio (`scripts/serve.py`) sobre PyTorch; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos comparativos con otras políticas de manipulación (por ejemplo, Diffusion Policy estándar, ACT, RVT o variantes con memoria). La model card únicamente reporta las tasas de éxito propias en RMBench M(1) y SABench.

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| MemoryDP3 | Diffusion policy con memoria | Nube de puntos XYZ | MIT | Checkpoints en Hugging Face |
| MemoryDP | Diffusion policy con memoria | RGB (cámara en cabeza) | MIT | Checkpoints en Hugging Face |
| Otras políticas de manipulación | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los checkpoints están entrenados y evaluados en simulación (RMBench M(1) y SABench); no hay evidencia en la información disponible de transferencia a robots reales.
- El rendimiento es muy sensible a la tarea y a la aleatorización: Swap T Restore cae del 87 % en SABench clean al 4 % en SABench randomized con MemoryDP3(r), y varias tareas RGB en SABench clean se quedan entre el 20 % y el 47 %.
- Observe And Pick Up con MemoryDP3 obtiene solo un 3 % de éxito; el checkpoint RGB correspondiente se omite.
- Los checkpoints RGB de `rearrange_blocks` y `block_mat_branch` son checkpoints con early stopping que coinciden con la Tabla I del artículo, según indica la model card.
- No se especifican sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no procesa texto; las advertencias relevantes son de dominio robótico (variabilidad de escena, generalización a objetos y configuraciones no vistas).
- La licencia MIT permite uso comercial, pero la ausencia de datos sobre rendimiento fuera de simulación desaconseja su uso directo en producción sin validación adicional.
- No se publican detalles de arquitectura, número de parámetros ni datos de entrenamiento en la información disponible, lo que limita la reproducibilidad del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/MemoryDP/MemoryDP
- Paper (IEEE Xplore): https://ieeexplore.ieee.org/document/11843945
- Paper (arXiv): https://arxiv.org/abs/2612.20459
- Project Page: https://memorydp.github.io/
- Código: https://github.com/MemoryDP/MemoryDP
- Dataset SABench: https://huggingface.co/datasets/MemoryDP/SABench
