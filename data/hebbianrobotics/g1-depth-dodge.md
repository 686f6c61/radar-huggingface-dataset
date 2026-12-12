# hebbianrobotics/g1-depth-dodge

## Resumen

G1 Depth Dodge (checkpoint denominado π₂ en el artículo asociado) es una política de control para el robot humanoide Unitree G1 entrenada para jugar al dodgeball (esquivar balones) usando percepción de profundidad. Lo desarrolla Hebbian Robotics, con autores afiliados a Carnegie Mellon University y Stanford University, y se publica como artefacto de investigación para reproducir los experimentos de *Beyond Dodge Rate: Testing Humanoid Dodgeball Under Camera Failures* (CoRL 2026 Workshop on RoboLetics).

El modelo no es un modelo de lenguaje ni un modelo generativo de propósito general: es una política de aprendizaje por refuerzo (PPO) que mapea observaciones visuales de profundidad a acciones de control del robot. Se distribuye exclusivamente en formato ONNX, con dos ficheros principales (`actor.onnx` y `perception.onnx`) más un manifiesto que documenta la configuración de entrenamiento y el contrato de entrada/salida. El repositorio ocupa aproximadamente 0,1 GB.

Su relevancia es acotada pero específica: sirve como referencia reproducible para estudiar la robustez de políticas humanoides ante fallos de cámara (imágenes de profundidad obsoletas o en blanco) en simulación MuJoCo. No está validado en robots físicos ni para uso en seguridad crítica, y su licencia (NVIDIA Open Model License) condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control neuronal (actor PPO) con codificadores congelados SONIC (decodificador) y Theia (percepción); exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de observaciones por paso) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | NVIDIA Open Model License (license_name: nvidia-open-model-license) |
| Formato de pesos | ONNX (`actor.onnx`, `perception.onnx`, `manifest.json`); checkpoint PyTorch `model_4000.pt` no distribuido |

## Arquitectura y entrenamiento

La política π₂ se entrenó con el mismo método PPO, arquitectura y objetivo que la política de referencia π₁ (G1 Depth Dodge, de Martino Russi). El entrenamiento consistió en 4.000 actualizaciones con 512 entornos distribuidos en ocho GPUs, y los 60 campos de configuración registrados coinciden con la referencia, incluida la semilla 42. El historial completo de entrenamiento no está disponible, por lo que las diferencias entre π₁ y π₂ no deben atribuirse a ninguna diferencia concreta de entrenamiento.

El artefacto exportado combina un actor (`actor.onnx`) que contiene el decodificador SONIC de NVIDIA congelado con adaptadores LoRA plegados, y un módulo de percepción (`perception.onnx`) basado en Theia. Los codificadores congelados `sonic_plain.onnx` y `theia_image.onnx` son idénticos byte a byte a los de la versión π₁ y deben descargarse de esa revisión. Los ficheros ONNX se exportaron desde el checkpoint `model_4000.pt` (SHA-256 `23069f416d89f257c4ec889d47d9cac5f56570a2822f03e08bf9fc72f4d58714`). No se documentan innovaciones adicionales como decodificación especulativa o atención lineal, al no tratarse de un modelo de lenguaje.

## Capacidades

- Control de locomoción y esquiva para el humanoide Unitree G1 en simulación MuJoCo.
- Percepción basada en mapas de profundidad (depth) mediante el codificador Theia.
- Toma de decisiones reactiva ante balones entrantes (dodgeball) a partir de observaciones visuales.
- Robustez evaluada frente a fallos de cámara: respuestas a imágenes de profundidad obsoletas y en blanco, distintas de las de π₁.
- Integración mediante ONNX Runtime para inferencia del actor y del módulo de percepción.
- No soporta tool calling, function calling, agentes multi-paso, ni capacidades multilingües (no es un modelo de lenguaje).
- No incluye modo de razonamiento explícito, visión general, audio ni otras capacidades multimodales más allá de la profundidad.

## Casos de uso

- Reproducción de experimentos del artículo: ejecutar las evaluaciones de fallo de cámara descritas en *Beyond Dodge Rate* usando `actor.onnx` y `perception.onnx` junto con los codificadores de la revisión π₁.
- Investigación en robustez de políticas: comparar el comportamiento de π₂ frente a π₁ ante entradas de profundidad corruptas (obsoletas o en blanco) para estudiar la degradación del control.
- Benchmarking de percepción para humanoides: usar el módulo `perception.onnx` como referencia de un pipeline depth-to-action en simulación MuJoCo.
- Docencia y divulgación en robótica: demostrar un caso completo de política PPO exportada a ONNX para un humanoide Unitree G1 en un entorno simulado controlado.
- Validación de pipelines de exportación ONNX: verificar la integridad de los ficheros mediante los SHA-256 publicados y el contrato de entrada/salida del `manifest.json`.
- Estudio de licencias en robótica open source: analizar las implicaciones de la NVIDIA Open Model License en un artefacto derivado de SONIC con adaptadores LoRA plegados.
- Base para experimentos de sim-to-real (con cautela): servir como punto de partida para investigar transferencia a robot físico, sabiendo que el modelo no está validado fuera de simulación.

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| Éxito con cámara sana (192 ensayos) | 161 éxitos |
| Respuesta a profundidad obsoleta | Diferente de π₁ (ver artículo) |
| Respuesta a profundidad en blanco | Diferente de π₁ (ver artículo) |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros), al no ser un modelo de lenguaje. Los datos de evaluación por ensayo están en el dataset `hebbianrobotics/beyond-dodge-rate`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB y los ficheros ONNX son ligeros, por lo que la inferencia cabe holgadamente en GPU de consumo, aunque no se documenta un mínimo oficial.
- GPU recomendadas: no disponible en la información proporcionada; al ser un artefacto ONNX de simulación, cualquier GPU compatible con ONNX Runtime debería bastar.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño del repositorio; sin cifras oficiales de VRAM.
- Opciones de despliegue: ONNX Runtime (formato nativo); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrenamiento | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G1 Depth Dodge π₂ (este) | Política PPO ONNX para Unitree G1 | 4.000 updates, 512 entornos, 8 GPUs, seed 42 | no aplica | NVIDIA Open Model License | Hugging Face (hebbianrobotics/g1-depth-dodge) |
| G1 Depth Dodge π₁ (nepyope/g1_depth_dodge) | Política PPO ONNX para Unitree G1 | Mismo método, arquitectura y objetivo | no aplica | Según revisión original | Hugging Face (nepyope/g1_depth_dodge) |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación fijo: su propósito es reproducir las evaluaciones de fallo de cámara del artículo, no el despliegue general.
- Evaluado únicamente en simulación MuJoCo; no validado en robots físicos ni para uso en seguridad crítica.
- El historial completo de entrenamiento no está disponible, por lo que no pueden atribuirse diferencias con π₁ a causas concretas.
- El checkpoint PyTorch (`model_4000.pt`) y su estado del optimizador no se distribuyen; solo se ofrecen los ONNX exportados.
- Los codificadores congelados (`sonic_plain.onnx`, `theia_image.onnx`) no se incluyen en este repositorio y deben descargarse de la revisión π₁.
- Los pesos de Theia no se redistribuyen y conservan su licencia original.
- `actor.onnx` es un derivado de SONIC (decodificador NVIDIA congelado con LoRA plegados), sujeto a la NVIDIA Open Model License; revisar condiciones para uso comercial.
- Riesgo de alucinación y sesgos lingüísticos: no aplica (no es un modelo de lenguaje).
- Sin datos de benchmarks estándar ni de latencia/throughput; no apto para planificación de producción sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/hebbianrobotics/g1-depth-dodge
- Modelo base π₁: https://huggingface.co/nepyope/g1_depth_dodge/tree/10e207cb734a6c3edf792d4995ca59ae4641bf29
- Repositorio del artículo y código: https://github.com/Hebbian-Robotics/beyond-dodge-rate
- Dataset de evaluación: https://huggingface.co/datasets/hebbianrobotics/beyond-dodge-rate
- Licencia NVIDIA Open Model License: https://huggingface.co/hebbianrobotics/g1-depth-dodge/blob/main/NVIDIA-OPEN-MODEL-LICENSE.txt
