# Dexverse-CSI/DexJoCo-X_XL-VLA_space_held-out

## Resumen

DexJoCo-X_XL-VLA_space_held-out es un conjunto de pesos de política de visión-lenguaje-acción (VLA) para manipulación diestra robótica, publicado por Dexverse-CSI bajo el marco DexJoCo-X. El modelo aprende un espacio latente compartido de 32 dimensiones por mano ("shared hand spaces") que permite transferir políticas entre distintas manos robóticas (allegro, inspire, leap, linkerhand_l20, sharpa_wave, wuji y xhand), lo que responde al problema de la fragmentación entre morfologías de mano en robótica.

La relevancia de esta publicación es que separa explícitamente celdas de entrenamiento y celdas *held-out*: las celdas retenidas no se usaron durante el entrenamiento, lo que permite medir la generalización del espacio latente a manos y tareas no vistas. Se distribuye en tres carpetas (`right_single/`, `right_bimanual/` y `left_bimanual/`), cada una con `model.pt`, `hands.json` y `settings.json`.

No se dispone de información sobre la arquitectura interna completa, el número de parámetros, la longitud de contexto ni la licencia; el repo ocupa 0.0 GB según los metadatos de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (visión-lenguaje-acción) con espacio latente compartido de mano de 32 dimensiones; estructura y pesos de pérdida según XL-VLA (detalle interno no disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en `model.pt`, formato PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`), acompañado de `hands.json` y `settings.json` |

## Arquitectura y entrenamiento

El modelo se basa en XL-VLA con un espacio latente compartido de 32 dimensiones por lado de mano, entrenado de forma independiente para mano derecha (tareas de un brazo y bimanuales) y mano izquierda (tareas bimanuales). Cada carpeta contiene 18 celdas de entrenamiento (combinaciones tarea × mano) y 3 celdas *held-out* no vistas durante el entrenamiento.

El entrenamiento usó las demos 0-49 de cada celda de entrenamiento, con cada batch compuesto al 50 % por poses de demostración y al 50 % por poses articulares aleatorias. Se ejecutaron 30000 pasos con batch de 1024 y tasa de aprendizaje 3e-4 (AdamW, OneCycle, 5 % de warmup), tomando el último paso. Las manos cubiertas son allegro, inspire, leap, linkerhand_l20, sharpa_wave, wuji y xhand. Las políticas bimanuales usan `right_bimanual/` para la mano derecha y `left_bimanual/` para la izquierda; las de un solo brazo usan `right_single/`.

## Capacidades

- Generación de acciones articulares para manos robóticas diestras a partir de observaciones visuales y de tarea (política VLA).
- Transferencia entre morfologías de mano mediante el espacio latente compartido de 32 dimensiones.
- Soporte de tareas de un solo brazo (`right_single/`) y bimanuales (`right_bimanual/`, `left_bimanual/`).
- Generalización a combinaciones tarea × mano no vistas (celdas *held-out*), con errores de codificación-decodificación medidos en grados.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modo de razonamiento.

## Casos de uso

- Evaluación de transferencia entre manos: usar las celdas *held-out* (por ejemplo `hammer_nail:xhand`, `pick_bucket:allegro`, `single_hand_hanoi:wuji`) para medir cuánto generaliza el espacio latente a una mano no vista en entrenamiento, comparando el error de encode-decode frente a las celdas de entrenamiento (0.41° de media en `right_single/` frente a 3.18°, 0.88° y 4.49° en las retenidas).
- Control bimanual en simulación: cargar `right_bimanual/` y `left_bimanual/` conjuntamente para tareas como `bimanual_microwave_cook`, `bimanual_photograph` o `bimanual_unlock_ipad`, usando `hands.json` para respetar el orden y los límites articulares de cada mano.
- Integración en pipelines de robótica diestra: como política de referencia en entornos tipo DexJoCo-X para comparar contra políticas entrenadas específicamente para una sola mano.
- Investigación en representaciones cross-embodiment: reutilizar el espacio latente de 32-D como capa de abstracción entre manos distintas (allegro, wuji, xhand, etc.) en nuevos experimentos.
- Selección de configuración de mano para una tarea: consultar los errores de encode-decode por celda para decidir qué mano (xhand, allegro, wuji) ofrece mejor fidelidad en una tarea concreta antes de desplegar.
- Análisis de degradación bimanual izquierda/derecha: comparar los errores de `right_bimanual/` (0.31° de media en entrenamiento) con `left_bimanual/` (0.38°) y sus celdas retenidas (hasta 11.12° en `bimanual_microwave_cook:xhand`) para diagnosticar asimetrías.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento es el error de encode-decode sobre acciones de demostración (error articular medio, en grados):

| Carpeta | Celdas de entrenamiento, media | Celdas de entrenamiento, peor | Celdas *held-out* |
|---|---|---|---|
| `right_single/` | 0.41 | 0.77 | hammer_nail:xhand 3.18; pick_bucket:allegro 0.88; single_hand_hanoi:wuji 4.49 |
| `right_bimanual/` | 0.31 | 0.62 | bimanual_microwave_cook:xhand 3.19; bimanual_photograph:allegro 1.32; bimanual_unlock_ipad:wuji 0.93 |
| `left_bimanual/` | 0.38 | 0.78 | bimanual_microwave_cook:xhand 11.12; bimanual_photograph:allegro 4.09; bimanual_unlock_ipad:wuji 2.54 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño de parámetros no se publica y el repo figura con 0.0 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: los pesos están en `model.pt` (PyTorch), por lo que el despliegue requiere cargar el estado del modelo en PyTorch junto con `hands.json` y `settings.json`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas VLA para manipulación diestra.

## Limitaciones y advertencias

- No se especifica licencia: no hay autorización explícita para uso comercial ni para redistribución de los pesos.
- El error de encode-decode se degrada notablemente en celdas *held-out*, especialmente en `left_bimanual/` (`bimanual_microwave_cook:xhand` alcanza 11.12°), lo que indica generalización limitada a combinaciones tarea × mano no vistas.
- El entrenamiento usa únicamente las demos 0-49 de cada celda y el último paso del entrenamiento (sin validación de checkpoint), lo que puede implicar sobreajuste a las demostraciones.
- No hay información sobre sesgos, idiomas, contexto ni comportamiento fuera de las tareas y manos documentadas.
- El modelo está orientado a simulación (DexJoCo-X); no se documenta transferencia a robots reales ni calibración de dominio real.
- Los archivos `hands.json` y `settings.json` son obligatorios para interpretar correctamente las acciones; ignorarlos puede producir comandos articulares inválidos.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_held-out
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
