# Dexverse-CSI/DexVerse_single_XL-VLA_smolvla_held-out

## Resumen

DexVerse_single_XL-VLA_smolvla_held-out es un checkpoint de política de visión-lenguaje-acción (VLA) para manipulación robótica diestra, desarrollado por Dexverse-CSI. Está construido sobre la base de SmolVLA y corresponde a la variante XL-VLA del conjunto de experimentos DexVerse, orientada a generalización composicional entre tareas y manos robóticas.

El modelo se entrenó sobre 54 celdas de la combinación (tarea, mano) y se evalúa en 6 celdas retenidas (held-out) que combinan tareas y manos no vistas conjuntamente, como FunctionalHammerStrike con la mano shadow o GraspPot con la mano leap. Los resultados publicados muestran una tasa de éxito del 32,0 % en las celdas retenidas y del 67,3 % en las entrenadas, lo que lo convierte en una referencia útil para medir hasta qué punto un VLA transfiere habilidades entre efector finales distintos.

El checkpoint tiene 450.067.785 parámetros en pesos completos y un tamaño de repositorio de 0,9 GB. Se distribuye en formato safetensors como checkpoint de política compatible con LeRobot (`pretrained_model`), con archivos auxiliares `settings.json` y `CONVENTION.md`, además de métricas por celda en `eval/metrics.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en SmolVLA, variante XL-VLA |
| Parametros totales | 450.067.785 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

La model card identifica el modelo como una política VLA de la familia SmolVLA, en su variante XL-VLA, dentro del marco DexVerse para manipulación diestra y cross-embodiment. El entrenamiento cubre 54 celdas de la matriz (tarea, mano) del conjunto DexVerse de un solo brazo. El espacio de manos utilizado se corresponde con el repositorio `DexVerse_XL-VLA_space_held-out`, carpeta `right/`.

Las celdas retenidas en la evaluación son seis combinaciones de tarea y mano: FunctionalHammerStrike con shadow, FunctionalPourCan con allegro, GraspPot con leap, LiftLid con sharpa, OpenMicrowave con wuji y PickCube con inspire. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas concretas más allá de la propia formulación VLA y el enfoque de generalización composicional.

## Capacidades

- Control robótico de manipulación diestra a partir de observaciones visuales y consignas de tarea, en el marco de políticas VLA.
- Generalización composicional entre tareas y manos robóticas: el modelo se evalúa en combinaciones (tarea, mano) no vistas durante el entrenamiento.
- Transferencia cross-embodiment entre distintas manos diestras (shadow, allegro, leap, sharpa, wuji, inspire).
- Ejecución de tareas concretas del conjunto DexVerse: FunctionalHammerStrike, FunctionalPourCan, GraspPot, LiftLid, OpenMicrowave y PickCube.
- Integración con el ecosistema LeRobot mediante el formato de checkpoint `pretrained_model`.
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de generalización composicional en robótica: usar el checkpoint como referencia para medir la tasa de éxito en las 6 celdas retenidas (32,0 %) frente a las 54 entrenadas (67,3 %), con 50 episodios por celda y layouts de inicio nuevos.
- Benchmark de cross-embodiment: comparar el rendimiento de una misma política sobre manos diestras distintas (shadow, allegro, leap, sharpa, wuji, inspire) para estudiar la transferencia entre efectores finales.
- Línea base para investigación en VLA: servir como punto de partida para experimentos que añadan datos de las celdas retenidas y midan la mejora en generalización.
- Integración en pipelines LeRobot: cargar el checkpoint `pretrained_model` junto con `settings.json` y `CONVENTION.md` para reproducir la evaluación publicada en `eval/metrics.json`.
- Estudio de tareas de manipulación específicas: analizar el comportamiento en tareas como FunctionalPourCan o OpenMicrowave, donde la precisión de la mano y la secuencia de acciones son críticas.
- Validación de protocolos de evaluación: emplear las métricas por celda y el protocolo de 50 episodios por celda con layouts nuevos como plantilla para comparar futuros checkpoints de la misma familia.

## Benchmarks y rendimiento

| Celdas | Tasa de éxito |
|---|---|
| Held-out (6 celdas) | 96/300 (32,0 %) |
| Entrenadas (54 celdas) | 1816/2700 (67,3 %) |

Protocolo: 50 episodios por celda, con layouts de inicio nuevos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el checkpoint ocupa 0,9 GB en el repositorio y tiene 450.067.785 parámetros, por lo que en precisión completa (fp32) rondaría los 1,8 GB de pesos, y en fp16/bf16 aproximadamente 0,9 GB, sin contar el resto del pipeline VLA (codificador visual y de lenguaje).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño de pesos es plausible en GPU de consumo con suficiente VRAM, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: checkpoint LeRobot (`pretrained_model`); no se especifican otros motores (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexVerse_single_XL-VLA_smolvla_held-out | 450.067.785 | no disponible | 32,0 % held-out / 67,3 % entrenadas | no disponible | Hugging Face (Dexverse-CSI) |
| SmolVLA (base) | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Otros VLA de DexVerse | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La tasa de éxito en celdas retenidas es del 32,0 %, muy inferior al 67,3 % en celdas entrenadas, lo que indica una generalización composicional limitada.
- El modelo está especializado en el conjunto DexVerse de un solo brazo y en las manos del espacio `DexVerse_XL-VLA_space_held-out` (carpeta `right/`); su comportamiento fuera de ese dominio no está caracterizado.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Idiomas soportados no disponibles.
- No se han publicado detalles sobre sesgos, riesgo de alucinación en la componente de lenguaje ni limitaciones de contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- La evaluación se limita a 50 episodios por celda con layouts nuevos; no hay datos sobre robustez ante perturbaciones visuales, cambios de iluminación o variaciones de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_single_XL-VLA_smolvla_held-out
- Espacio de manos asociado: https://huggingface.co/Dexverse-CSI/DexVerse_XL-VLA_space_held-out
