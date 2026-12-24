# Dexverse-CSI/DexJoCo-X_single_DexFormer_smolvla_held-out

## Resumen

DexJoCo-X_single_DexFormer_smolvla_held-out es un checkpoint de política robótica creado por Dexverse-CSI que combina el modelo de visión-lenguaje-acción SmolVLA con DexFormer, un módulo de memoria de corto plazo basado en una ventana de 5 pasos. El modelo está entrenado sobre el benchmark DexJoCo-X de manipulación diestra con un solo brazo, cubriendo 18 celdas (tarea, mano), y se publica como experimento de generalización composicional: la evaluación se centra en 3 celdas retenidas (held-out) nunca vistas durante el entrenamiento.

El tejido de la propuesta es la transferencia entre morfologías de mano (cross-embodiment): incluye espacio de dedos fijo para varias manos diestras y se evalúa su capacidad de extrapolar a combinaciones tarea-mano no entrenadas. Los resultados son contundentes: 0/150 (0,0%) en las celdas held-out frente a 408/900 (45,3%) en las celdas entrenadas, lo que sugiere que el modelo acierta a reproducir familias de tareas conocidas pero no generaliza a combinaciones nuevas.

Su relevancia es doble: por un lado, documenta una línea de investigación sobre memoria gestual en políticas VLA para manipulación diestra; por otro, el riguroso protocolo de evaluación y la publicación de métricas por celda lo convierten en una referencia negativa útil para quienes trabajan en generalización composicional en robótica.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SmolVLA (política VLA) con módulo DexFormer de memoria de 5 pasos |
| Parámetros totales | 452.707.814 (metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El checkpoint integra una política SmolVLA (modelo visión-lenguaje-acción compacto) enriquecida con DexFormer, un módulo que mantiene un historial de 5 pasos para dotar de memoria temporal a la predicción de acciones. El espacio de acción se fija al definido en [DexJoCo-X_DexFormer_space_single_right_full](https://huggingface.co/Dexverse-CSI/DexJoCo-X_DexFormer_space_single_right_full) (slots de dedos fijos, no entrenados, compartidos entre entrenamiento y evaluación). El entrenamiento abarca 18 celdas (tarea, mano) dentro de DexJoCo-X con un solo brazo; no se documentan el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica principal es la inyección de memoria histórica vía DexFormer sobre una base SmolVLA. El diseño experimental está orientado a medir generalización composicional: las 3 celdas retenidas son `hammer_nail:xhand`, `pick_bucket:allegro` y `single_hand_hanoi:wuji`, que combinan tareas y manos no observadas durante el entrenamiento.

## Capacidades

- Predicción de acciones robóticas para manipulación diestra con un solo brazo.
- Integración de memoria de corto plazo (5 pasos) mediante DexFormer.
- Transferencia entre morfologías de mano con espacio de dedos fijo (XHand, Allegro, Wuji, entre otras del benchmark).
- Política multimodal visión-lenguaje-acción basada en SmolVLA.
- Compatibilidad con el ecosistema LeRobot para carga como `pretrained_model`.
- Normalización de tareas, escala de muñeca y estadísticas latentes incluidas en el repositorio.

## Casos de uso

- Investigación en generalización composicional: usar las 3 celdas held-out y las 18 entrenadas como protocolo reproducible para medir extrapolación tarea-mano en manipulación diestra.
- Punto de partida de fine-tuning sobre manos concretas: dado que el espacio de dedos es fijo y compartido, se puede reentrenar sobre una sola mano (p. ej. Allegro) aprovechando la inicialización.
- Línea base negativa en publicaciones: servir como comparación para metodologías que prometen transferencia cross-embodiment estricta.
- Benchmark de políticas VLA con memoria temporal: el par SmolVLA + DexFormer permite aislar el efecto del historial de 5 pasos frente a SmolVLA sin memoria.
- Integración en pipelines LeRobot: cargar el checkpoint como política `pretrained_model` para reproducción de métricas o para sustituir la cabeza de acciones en un robot de laboratorio.
- Análisis de fallos por celda: `eval/metrics.json` permite estudiar qué celdas entrenadas rinden mejor (hasta 45,3% agregado) y qué configuración tarea-mano concentra los fallos, guiando la recolección de demostraciones.
- Entorno educativo y de referencia: documentación (`CONVENTION.md`, `settings.json`, `hist.json`) útil para entender convenciones de espacios de acción y normalización en robótica diestra.

## Benchmarks y rendimiento

| Celdas | Resultado |
|---|---|
| Held-out (3): `hammer_nail:xhand`, `pick_bucket:allegro`, `single_hand_hanoi:wuji` | 0/150 (0,0%) |
| Entrenadas (18) | 408/900 (45,3%) |

50 episodios por celda. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,9 GB, lo que orienta a un checkpoint de política compacto manejable en una GPU de gama media.
- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; por tamaños relativos de políticas SmolVLA comparables, una GPU consumer reciente (RTX 3090/4090) debería ser suficiente, pero no está confirmado en la documentación.
- Opciones de despliegue: carga nativa como `pretrained_model` de LeRobot; conversión a otros runtimes (vLLM, llama.cpp, Ollama, TGI) no está documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexJoCo-X_single_DexFormer_smolvla_held-out | 452.707.814 | no disponible | 0,0% held-out / 45,3% entrenadas | no disponible | Hugging Face (0 descargas, 0 likes) |
| SmolVLA (base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros checkpoints DexJoCo-X de Dexverse-CSI | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos públicos comparables en la información proporcionada.

## Limitaciones y advertencias

- Generalización composicional nula en el experimento: 0,0% de éxito en las 3 celdas retenidas. No debe asumirse capacidad de extrapolar a combinaciones tarea-mano no vistas.
- Rendimiento limitado incluso en entrenamiento: 45,3% agregado en las 18 celdas, insuficiente para producción sin fine-tuning específico.
- Sesgos conocidos: no documentados; el modelo hereda los sesgos y sesgos de dominio de SmolVLA y del dataset DexJoCo-X.
- Riesgo de alucinación en texto: no disponible, ya que el checkpoint está orientado a acciones robóticas.
- Idiomas: no disponibles; no se documenta soporte multilingüe.
- Licencia no disponible: no se puede asumir uso comercial; conviene consultar al autor antes de cualquier despliegue productivo.
- Restricciones de hardware y runtime: la documentación solo cubre carga vía LeRobot.
- Repositorio sin tracción pública (0 descargas, 0 likes): ausencia de validación comunitaria externa.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_single_DexFormer_smolvla_held-out
- Espacio de dedos: https://huggingface.co/Dexverse-CSI/DexJoCo-X_DexFormer_space_single_right_full
