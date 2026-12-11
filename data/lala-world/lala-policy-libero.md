# LaLa-World/lala-policy-libero

## Resumen

LaLa-Policy (LIBERO) es un modelo de política visuomotora (vision-language-action, VLA) desarrollado por LaLa-World, derivado del modelo de mundo latente LaLa-World presentado en el artículo arXiv:2610.27851. El modelo parte de un codificador visual SigLIP2-So400M/14 y de un predictor de 24 capas basado en Qwen3.5, y se ajusta finamente para predecir conjuntamente un chunk de acciones y la representación visual futura. Las acciones se generan mediante una cabeza de flow matching basada en el DiT de Isaac-GR00T.

El checkpoint publicado está especializado en el benchmark de manipulación robótica LIBERO, con cuatro suites de tareas, usando las vistas de cámara agentview y wrist y un horizonte de chunk de 16 pasos. Se entrenó durante 8 épocas con batch global de 256 sobre 8 GPU H100, partiendo del modelo `lala-world-siglip2-so400m`. Su relevancia radica en que combina un modelo de mundo latente con una política de acción, lo que permite al agente anticipar la evolución visual del entorno antes de actuar.

El modelo se distribuye bajo licencia CC BY-NC 4.0, lo que restringe el uso comercial, y está pensado para evaluación en simuladores de robótica (LIBERO) mediante el protocolo Cosmos Policy. No es un modelo de lenguaje general, sino un componente de control robótico que consume observaciones visuales y produce comandos de acción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en modelo de mundo latente: codificador SigLIP2-So400M/14, predictor de 24 capas Qwen3.5 y cabeza de acciones flow matching (DiT de Isaac-GR00T) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en `.pth.tar`) |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | `.pth.tar` (PyTorch) |

## Arquitectura y entrenamiento

LaLa-Policy se construye sobre LaLa-World, un modelo de mundo latente que combina un codificador visual SigLIP2-So400M/14 con un predictor de 24 capas basado en Qwen3.5. Sobre esta base se añade una cabeza de acciones de flow matching que reutiliza el DiT de Isaac-GR00T. La política se ajusta finamente para predecir de forma conjunta el chunk de acciones y la representación visual futura, de modo que el modelo aprende a anticipar la evolución del entorno mientras genera el control.

El entrenamiento se realizó sobre las cuatro suites de LIBERO usando repeticiones del protocolo Cosmos Policy, con vistas agentview y wrist, chunk de 16 pasos, 8 épocas y batch global de 256 sobre 8 GPU H100. La inicialización parte del checkpoint `lala-world-siglip2-so400m`. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Predicción de chunks de acciones robóticas de 16 pasos a partir de observaciones visuales (agentview y wrist).
- Predicción conjunta de la representación visual futura (modelo de mundo latente), decodificable a imágenes con el decodificador `lala-decoder-siglip2-so400m`.
- Control visuomotor para tareas de manipulación en el benchmark LIBERO (4 suites, 10 tareas por suite).
- Evaluación mediante el protocolo Cosmos Policy en simuladores.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad de lenguaje general.
- Capacidades multilingües: no disponible.
- Capacidades especiales: imaginación de frames futuros mediante decodificador separado y modo de guardado de frames imaginados (`--save-imagine`).

## Casos de uso

- Evaluación de políticas de manipulación en LIBERO: ejecutar las cuatro suites con `run_libero_all.sh` para medir la tasa de éxito del checkpoint en tareas estándar de robótica simulada.
- Investigación en modelos de mundo para robótica: usar la predicción de representación visual futura para estudiar cómo la anticipación del entorno mejora la selección de acciones.
- Comparación de políticas VLA: servir como referencia frente a otros checkpoints LaLa-Policy (robocasa50, robocasa300) en experimentos controlados.
- Generación de datos sintéticos visuales: decodificar los frames imaginados con el decodificador SigLIP2 para inspeccionar las predicciones del modelo de mundo.
- Desarrollo de cabezas de acción alternativas: reutilizar el predictor Qwen3.5 y el codificador SigLIP2 como base para nuevas políticas con flow matching.
- Reproducción de experimentos académicos: replicar el entrenamiento con `configs/lala_policy/base.yaml` y el batch global indicado en 8 GPU H100.
- Análisis de robustez ante vistas de cámara: evaluar el comportamiento con agentview y wrist por separado en entornos simulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el protocolo de evaluación (4 suites x 10 tareas x 50 episodios) pero no incluye cifras de tasa de éxito ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 5,2 GB en pesos, por lo que la inferencia requiere al menos esa cantidad más el overhead del runtime y del decodificador opcional.
- GPU recomendadas: el entrenamiento se realizó en 8 x H100; para inferencia se recomienda GPU de datacenter (A100, H100) por el tamaño del codificador SigLIP2-So400M y el predictor de 24 capas.
- Cabe en GPU de consumo: no confirmado; probablemente en GPU con 24 GB o más (RTX 4090) si se ejecuta en precisión reducida, aunque no se especifica.
- Opciones de despliegue: scripts de evaluación del repositorio LaLa-World (`evals/lala_policy/run_libero_all.sh`), con simuladores en entornos virtuales separados instalados mediante `scripts/install_sim_envs.sh`. No se indican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LaLa-Policy (LIBERO) | no disponible | no disponible | no disponible | CC BY-NC 4.0 | Hugging Face (LaLa-World) |
| LaLa-Policy (robocasa50) | no disponible | no disponible | no disponible | no disponible | Hugging Face (LaLa-World) |
| LaLa-Policy (robocasa300) | no disponible | no disponible | no disponible | no disponible | Hugging Face (LaLa-World) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los checkpoints alternativos en la información proporcionada, por lo que la comparación numérica no está disponible.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial sin autorización expresa del titular.
- Modelo especializado en robótica simulada (LIBERO); no es un modelo de lenguaje general ni un asistente conversacional.
- No se documentan sesgos, pero al entrenarse en un benchmark concreto puede no generalizar a entornos reales fuera de la distribución de LIBERO.
- Riesgo de alucinación no aplicable en el sentido de lenguaje; en cambio, la predicción visual futura puede divergir de la realidad y afectar a la política.
- No se especifican limitaciones de contexto ni de idioma porque el modelo no procesa texto libre como entrada principal.
- El checkpoint requiere el decodificador `lala-decoder-siglip2-so400m` para visualizar frames imaginados; sin él, la predicción visual no es inspeccionable directamente.
- La evaluación depende de simuladores instalados en entornos virtuales separados, lo que añade complejidad de despliegue.
- No hay datos publicados de latencia, throughput ni tasa de éxito, lo que dificulta estimar su viabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LaLa-World/lala-policy-libero
- Artículo (arXiv): https://huggingface.co/papers/2610.27851
- Repositorio GitHub: https://github.com/junha1125/LaLa-World
- README de evaluación de políticas: https://github.com/junha1125/LaLa-World/blob/main/evals/lala_policy/README.md
- Decodificador: https://huggingface.co/LaLa-World/lala-decoder-siglip2-so400m
- Checkpoint robocasa50: https://huggingface.co/LaLa-World/lala-policy-robocasa50
- Checkpoint robocasa300: https://huggingface.co/LaLa-World/lala-policy-robocasa300
- Isaac-GR00T (DiT de la cabeza de acciones): https://github.com/NVIDIA/Isaac-GR00T
