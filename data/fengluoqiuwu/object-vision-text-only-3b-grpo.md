# fengluoqiuwu/Object-Vision-Text-Only-3B-GRPO

## Resumen

Object-Vision-Text-Only-3B-GRPO es un checkpoint de investigación publicado por el usuario fengluoqiuwu como parte del trabajo *Re-encode the Mention* (Object Vision). Se trata de un ajuste fino del modelo vision-language Qwen2.5-VL-3B-Instruct mediante SFT seguido de GRPO (Group Relative Policy Optimization), y representa la condición de control "text-only" del estudio: el modelo sigue recibiendo la imagen de entrada, pero no realiza inserciones visuales regionales durante la generación.

El modelo parte de la arquitectura Qwen2.5-VL de 3.000 millones de parámetros, un transformer decoder-only con encoder visual y atención multimodal basada en M-RoPE (Multimodal Rotary Position Embedding). El checkpoint corresponde al paso 100 del entrenamiento descrito en el paper y se distribuye en formato nativo del proyecto (`model.pt` + `config.json`), no como checkpoint estándar de Transformers.

Su relevancia es fundamentalmente académica: sirve como referencia de ablación para medir el efecto del mecanismo Object Vision frente a un baseline entrenado con el mismo pipeline de RL pero sin re-codificación regional. No está pensado como modelo de producción, y su licencia restringe el uso a investigación no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Qwen2.5-VL) con encoder visual y M-RoPE |
| Parametros totales | 3B (aproximado, heredado de Qwen2.5-VL-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos nativos en `model.pt`, sin versiones GGUF/AWQ publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License (uso no comercial, solo investigación) |
| Formato de pesos | `model.pt` + `config.json` (formato nativo del proyecto, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-VL-3B-Instruct: un transformer decoder-only con un encoder visual ViT que proyecta parches de imagen al espacio de embeddings del modelo de lenguaje, usando M-RoPE para codificar posiciones multimodales (temporales, de altura y anchura). Sobre esta base, el pipeline de Object Vision descrito en el paper entrena únicamente el modelo de lenguaje, manteniendo congelado el encoder visual.

El entrenamiento consta de dos fases: primero SFT y después GRPO (optimización de política con recompensas relativas por grupo). En la variante "text-only" que representa este checkpoint, el mecanismo Object Vision no inserta features regionales re-codificadas, aunque el modelo sigue recibiendo la imagen. El checkpoint publicado corresponde al paso 100 del entrenamiento. La evaluación del paper usa un presupuesto de región K=100; con `record_pastes=True` pueden inspeccionarse las regiones insertadas en las variantes que sí las usan.

## Capacidades

- Generación de texto e imagen-a-texto: pipeline `image-text-to-text`, puede responder preguntas sobre imágenes de entrada.
- Razonamiento multimodal: al derivar de Qwen2.5-VL, conserva capacidad de describir, responder y razonar sobre contenido visual.
- Comprensión de menciones de objetos: el pipeline Object Vision está diseñado para activarse ante menciones de objetos durante la generación, aunque en esta variante no se insertan regiones re-codificadas.
- Entrenamiento con RL: el ajuste GRPO está orientado a mejorar el seguimiento de instrucciones y la calidad de respuesta en tareas de grounding.
- Tool calling / function calling: no confirmado en la información disponible para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponible.
- Capacidad especial: condición de control/ablación del método Object Vision (sin inserciones visuales regionales).

## Casos de uso

- Investigación en grounding visual: usar el checkpoint como baseline de control para comparar el efecto del mecanismo Object Vision frente a variantes con inserción regional, midiendo diferencias en precisión de menciones de objetos.
- Reproducción de experimentos del paper *Re-encode the Mention*: cargar el checkpoint con `load_engine_from_checkpoint` y evaluar con el presupuesto K=100 para replicar los resultados del paso 100.
- Ablación de RL multimodal: comparar este modelo (SFT + GRPO, text-only) con el modelo base Qwen2.5-VL-3B-Instruct para aislar la contribución del entrenamiento GRPO sin inserción visual.
- Estudio de atención a menciones: con `record_pastes=True` en las variantes correspondientes, analizar cómo el modelo selecciona regiones a partir de la atención sobre menciones, usando este checkpoint como referencia sin selección.
- Docencia e investigación académica: material para cursos o trabajos sobre RL aplicado a modelos vision-language y sobre técnicas de re-codificación de regiones.
- Desarrollo de métodos derivados: servir de punto de partida para investigadores que quieran extender el pipeline Object Vision con sus propias modificaciones, dado que el código de carga es específico del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 3B en precisión completa se requieren aproximadamente 6-8 GB solo para pesos, más overhead del encoder visual y del motor de inferencia del proyecto.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una GPU con 16-24 GB (RTX 4090, A10, L4) sería suficiente en fp16.
- Cabe en GPU de consumo: probablemente sí en tarjetas de 16 GB o más, aunque no hay confirmación oficial.
- Opciones de despliegue: el checkpoint no es compatible con `transformers.AutoModel` ni con `generate()` estándar; requiere el helper `load_engine_from_checkpoint` del paquete del proyecto. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Object-Vision-Text-Only-3B-GRPO | 3B | no disponible | Qwen Research (no comercial) | `model.pt` nativo | Hugging Face, código de carga propio |
| Qwen2.5-VL-3B-Instruct | 3B | no disponible en la información | Qwen Research / Apache 2.0 según variante | safetensors, Transformers | Hugging Face, ecosistema estándar |
| Variantes Object Vision con inserción regional | 3B | no disponible | Qwen Research | `model.pt` nativo | Mismo repositorio del autor |

La comparación directa con otros modelos de 3B multimodales (p. ej. PaliGemma, Phi-3-Vision) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: Qwen Research License, solo para investigación no comercial. Cualquier uso comercial requiere revisar los términos del modelo base.
- Formato no estándar: no funciona con `from_pretrained()` ni con herramientas habituales de inferencia; requiere el código del proyecto, cuyos helpers públicos aún no se han publicado según la model card.
- Checkpoint intermedio: corresponde al paso 100 del entrenamiento, no necesariamente al mejor punto del pipeline.
- Condición de control: por diseño no realiza inserciones visuales regionales, por lo que su rendimiento en tareas de grounding puede ser inferior al de las variantes completas de Object Vision.
- Riesgo de alucinación: inherente a los modelos de 3B; no se han publicado evaluaciones específicas de fidelidad.
- Idiomas y sesgos: no hay información publicada sobre cobertura lingüística ni sesgos conocidos.
- Sin datos de benchmarks: no es posible evaluar su calidad relativa sin ejecutar los experimentos del paper.
- No redistribuye imágenes de entrenamiento: el repositorio solo contiene pesos y configuración.

## Enlaces

- Hugging Face: https://huggingface.co/fengluoqiuwu/Object-Vision-Text-Only-3B-GRPO
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Paper de referencia: *Re-encode the Mention* (Object Vision); enlace no disponible en la información proporcionada.
