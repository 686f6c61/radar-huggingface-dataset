# Dexverse-CSI/DexJoCo-X_single_Joint_smolvla_held-out

## Resumen

DexJoCo-X_single_Joint_smolvla_held-out es un checkpoint de política robótica (visión-lenguaje-acción) publicado por Dexverse-CSI, entrenado sobre el modelo base SmolVLA dentro del banco de evaluación DexJoCo-X para manipulación diestra de un solo brazo. El modelo aborda el problema de la generalización composicional: se entrena en 18 celdas (combinaciones de tarea y mano) y se evalúa en 3 celdas retenidas (held-out), midiendo la capacidad de transferir a combinaciones de tarea y efector nunca vistas.

Su relevancia actual es como evidencia negativa reproducible: la model card reporta una tasa de éxito de 0/150 (0,0%) en las 3 celdas retenidas frente a 402/900 (44,7%) en las 18 celdas de entrenamiento. Esto cuantifica que la política aprendida no generaliza composicionalmente en el espacio articular conjunto.

El checkpoint tiene 450.046.176 parámetros, ocupa 0,9 GB en el repositorio y se distribuye en safetensors bajo el pipeline `robotics`, con 26 descargas y sin licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como smolvla en tags; política VLA de LeRobot) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como SmolVLA aplicado al dominio de manipulación diestra y generalización por composición, en el marco DexJoCo-X de un solo brazo. El checkpoint se almacena como política de LeRobot en la raíz del repositorio, acompañado de `settings.json` y `CONVENTION.md`, más un directorio `normalization/` con normalización de tareas, escala de muñeca y estadísticas latentes.

El entrenamiento cubre 18 celdas de la forma (tarea, mano) en el espacio articular conjunto («hand space: none (joint space)»). Las 3 celdas retenidas son hammer_nail con xhand, pick_bucket con allegro y single_hand_hanoi con wuji. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales.

## Capacidades

- Generación de acciones motoras para un brazo robótico desde observaciones visuales, en el formato de política LeRobot.
- Manipulación diestra expresada en espacio articular conjunto (no en espacio de mano semántico).
- Ajuste a tareas concretas de DexJoCo-X: hammer_nail, pick_bucket y single_hand_hanoi entre otras.
- Evaluación de generalización composicional por celdas (tarea, mano).
- No disponible: soporte de tool calling, agentes, capacidades multilingües, modo de razonamiento, visión genérica fuera del bucle de política o audio.

## Casos de uso

- Reproducción de experimentos de generalización composicional: el checkpoint sirve como referencia para comparar políticas entrenadas en 18 celdas frente a variantes con más datos o con representación en espacio de mano.
- Línea base negativa en benchmarks robóticos: la tasa 0,0% en celdas retenidas permite calibrar métricas de evaluación y detectar fugas de datos en pipelines propios.
- Estudio de fallos de transferencia entre efectores: analizando `eval/metrics.json` por celda se puede aislar en qué combinación (tarea, mano) falla la política y diseñar ablaciones.
- Investigación sobre normalización de tareas y estadísticas latentes: el directorio `normalization/` documenta el tratamiento de escala de muñeca, útil para replicar el pipeline en otros conjuntos.
- Integración en LeRobot como policy loader: el formato `pretrained_model` permite cargar el checkpoint directamente en los scripts de evaluación del ecosistema.
- Docencia y publicación técnica: ejemplo reproducible de composición fallida en políticas VLA con métricas por celda (150 episodios en held-out, 900 en entrenamiento, 50 episodios por celda).
- No recomendado: despliegue en producción sobre las tareas retenidas, dado el 0,0% de éxito reportado.

## Benchmarks y rendimiento

| Conjunto | Celdas | Episodios | Exitos | Tasa de exito |
|---|---|---|---|---|
| Held-out (hammer_nail:xhand, pick_bucket:allegro, single_hand_hanoi:wuji) | 3 | 150 | 0 | 0,0% |
| Entrenamiento | 18 | 900 | 402 | 44,7% |

50 episodios por celda. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 450 millones de parámetros en precisión de 32 bits el peso ocupa aproximadamente 1,8 GB, y en 16 bits alrededor de 0,9 GB, coherente con el tamaño del repositorio.
- GPU recomendadas: no disponibles en la información del modelo; por tamaño, cabe en GPUs de consumo con al menos 4-8 GB de VRAM, incluida una RTX 4090 sobradamente.
- Opciones de despliegue: carga como política LeRobot desde `pretrained_model`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexJoCo-X_single_Joint_smolvla_held-out | 450.046.176 | no disponible | 0,0% held-out, 44,7% entrenamiento | no disponible | Hub de Hugging Face |
| SmolVLA (base) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |
| Otras variantes DexJoCo-X | no disponibles | no disponibles | no disponibles | no disponibles | no disponibles |

No se dispone de datos comparativos de más modelos en la información proporcionada.

## Limitaciones y advertencias

- Generalización composicional nula: 0/150 episodios exitosos en las 3 celdas retenidas, lo que invalida su uso directo fuera de las celdas de entrenamiento.
- Rendimiento limitado incluso en entrenamiento: 44,7% de éxito en 18 celdas, insuficiente para aplicaciones reales de manipulación diestra.
- Alcance restringido a un solo brazo y a un conjunto específico de tareas del benchmark DexJoCo-X.
- Sin licencia declarada: no se puede asumir permiso de uso comercial sin consultar al autor.
- Sin idiomas declarados ni documentación de sesgos; el modelo no procesa texto libre más allá de lo que requiera el pipeline de SmolVLA.
- No se documentan requisitos de hardware, cuantizaciones ni formato GGUF para despliegue fuera de LeRobot.
- La model card no incluye papers, hiperparámetros ni granola de entrenamiento, lo que dificulta la reproducción exacta.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_single_Joint_smolvla_held-out
- Repositorio y archivos de evaluación: `settings.json`, `CONVENTION.md`, `normalization/`, `eval/metrics.json` dentro del repositorio del modelo.
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada.
