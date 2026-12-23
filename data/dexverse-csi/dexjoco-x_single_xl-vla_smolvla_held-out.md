# Dexverse-CSI/DexJoCo-X_single_XL-VLA_smolvla_held-out

## Resumen

DexJoCo-X_single_XL-VLA_smolvla_held-out es un checkpoint de política robótica (policy checkpoint) publicado por Dexverse-CSI, orientado a manipulación diestra con un solo brazo en el entorno de simulación DexJoCo-X. Está construido sobre SmolVLA, una arquitectura de visión-lenguaje-acción (VLA) ligera pensada para control robótico en tiempo real, y se enmarca en un experimento de generalización composicional: el modelo ha sido entrenado sobre 18 celdas de la forma (tarea, mano) y se evalúa en celdas retenidas (*held-out*) que combinan tareas y manos no vistas conjuntamente durante el entrenamiento.

El checkpoint pesa aproximadamente 0,9 GB y contiene 450.060.582 parámetros según los metadatos del Hub. Su pipeline declarado es `robotics` y los tags incluyen `safetensors`, `dexterous-manipulation`, `cross-embodiment` y `smolvla`. La relevancia de esta ficha es limitada pero concreta: documenta un artefacto de investigación sobre transferencia entre morfologías de mano (cross-embodiment) y composición de tareas, un área activa en robótica de manipulación. No hay resultados de evaluación publicados todavía, la licencia no está declarada y el modelo no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Lenguaje-Accion (VLA) basada en SmolVLA |
| Parametros totales | 450.060.582 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma VLA de SmolVLA: un codificador visual y un codificador de lenguaje que condicionan un decodificador de acciones, entrenado para mapear observaciones (imágenes de cámara, estado del robot y consigna de tarea) a comandos motores de un brazo robótico. El checkpoint se distribuye en formato LeRobot `pretrained_model`, con ficheros auxiliares `settings.json` y `CONVENTION.md`, además de un directorio `normalization/` que contiene normalización de tarea, escala de muñeca (*wrist scale*) y estadísticas de variables latentes.

El entrenamiento se realizó sobre 18 celdas (tarea, mano) del entorno DexJoCo-X para un solo brazo, con el objetivo declarado de medir generalización composicional. Las celdas retenidas para evaluación son `hammer_nail:xhand`, `pick_bucket:allegro` y `single_hand_hanoi:wuji`. El espacio de manos asociado está publicado en el repositorio `DexJoCo-X_XL-VLA_space_held-out`, carpeta `right_single/`. No se especifican en la información disponible el número de tokens, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales.

## Capacidades

- Generación de acciones de manipulación diestra para un brazo robótico en el simulador DexJoCo-X.
- Condicionamiento por tarea y por morfología de mano (cross-embodiment), con espacio de manos definido externamente.
- Generalización composicional a combinaciones (tarea, mano) no vistas durante el entrenamiento.
- Integración con el ecosistema LeRobot mediante el formato `pretrained_model`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de generalización composicional en investigación: el checkpoint sirve para medir si un VLA entrenado en 18 celdas (tarea, mano) transfiere a celdas retenidas como `hammer_nail:xhand` o `pick_bucket:allegro`, comparando la tasa de éxito frente a modelos entrenados con las celdas incluidas.
- Estudio de transferencia entre morfologías de mano: al compartir espacio de manos con el repositorio `DexJoCo-X_XL-VLA_space_held-out`, permite analizar cómo el modelo adapta sus comandos a manos con cinemática distinta (xhand, allegro, wuji).
- Línea base en experimentos de ablación: su tamaño de 450 millones de parámetros y su formato LeRobot lo hacen adecuado como referencia frente a variantes más grandes o entrenadas con más celdas.
- Reproducción de pipelines LeRobot: el checkpoint se carga directamente con `pretrained_model`, `settings.json` y `CONVENTION.md`, lo que facilita integrarlo en scripts de evaluación existentes sin conversión de formato.
- Análisis de normalización de acciones: el directorio `normalization/` permite inspeccionar la escala de muñeca y las estadísticas latentes usadas durante el entrenamiento, útil para depurar desviaciones en la política.
- Prototipado en simulación antes de transferencia a hardware: al tratarse de un entorno simulado, se puede usar para validar consignas de tarea y convenciones de observación antes de llevar la política a un brazo físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de evaluación se añadirán más adelante.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,8 GB solo para pesos (450 millones de parámetros), más overhead de activaciones y búferes de observación.
- En fp16/bf16: aproximadamente 0,9 GB para pesos, lo que coincide con el tamaño del repositorio.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPU de consumo como RTX 3090, RTX 4090 o RTX 4080 en fp16, y también en GPUs de datacenter (A100, H100) si se requiere paralelizar evaluaciones.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM en fp16, aunque no hay mediciones publicadas.
- Opciones de despliegue: el formato LeRobot `pretrained_model` sugiere uso con la librería LeRobot; no se documentan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexJoCo-X_single_XL-VLA_smolvla_held-out | 450.060.582 | no disponible | sin resultados publicados | no disponible | Hugging Face, 0 descargas |
| SmolVLA (base) | no disponible en la informacion | no disponible | no disponible | no disponible | referencia arquitectonica |
| Otros checkpoints Dexverse-CSI (p. ej. `DexJoCo-X_XL-VLA_space_held-out`) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No hay resultados de evaluación publicados, por lo que no se puede afirmar su rendimiento en las celdas retenidas.
- La licencia no está declarada: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- El modelo está entrenado para un entorno concreto (DexJoCo-X, un solo brazo) y un espacio de manos específico; su uso fuera de ese entorno no está validado.
- El número de descargas y likes es cero, lo que indica que es un artefacto de investigación sin validación comunitaria.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma; al ser un modelo de robótica, el riesgo relevante es de fallo físico en caso de transferencia a hardware real sin validación previa.
- La ausencia de información sobre cuantización y contexto limita las estimaciones de despliegue en producción.
- El checkpoint se etiqueta como *held-out*, lo que sugiere que su propósito principal es evaluación, no despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_single_XL-VLA_smolvla_held-out
- Espacio de manos asociado: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_held-out
- Repositorio del autor: https://huggingface.co/Dexverse-CSI
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
