# ipplab/WAM-vs-VLA

## Resumen

WAM-vs-VLA es una colección de checkpoints publicada por el laboratorio iPPLab que documenta un estudio controlado sobre manipulación robótica: compara una política de tipo world-action model (W-WAM, construida sobre el backbone de vídeo Wan2.2-TI2V-5B) frente a una política vision-language-action clásica (Q-VLA M30, construida sobre Qwen3-VL-8B-Instruct). Ambas se emparejan con un mismo diseño de "expertos de acción" de 638M de parámetros y se entrenan por separado sobre demostraciones y planificaciones equivalentes.

El modelo aborda la pregunta de qué gana un robot al aprender a predecir vídeo futuro de forma conjunta con la predicción de acciones. Según la model card, en 114 tareas simuladas W-WAM gana 62, empata 20 y pierde 32; además, al eliminar el co-entrenamiento con vídeo en las seis ablaciones realizadas, W-WAM queda por detrás de Q-VLA, lo que apunta a que el objetivo de vídeo es el componente que aporta la ventaja.

Es relevante ahora por su foco en reproducibilidad: los checkpoints se distribuyen por tarea de entrenamiento (LIBERO, RoboTwin 2.0, RoboCasa 100, LIBERO+51 y RoboCasa 200), con comandos de descarga individuales y una evaluación simulada estandarizada con 100 ensayos válidos por tarea. El repositorio tiene un tamaño total de 99,1 GB y la librería declarada es JAX (Flax/Orbax).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action / world-action; expertos de acción de 638M de parámetros emparejados sobre dos backbones: W-WAM sobre Wan2.2-TI2V-5B (flow matching, vídeo) y Q-VLA sobre Qwen3-VL-8B-Instruct (toma características multimodales de las capas 4–33) |
| Parametros totales | No disponible de forma explícita; el backbone de vídeo es de 5B (Wan2.2-TI2V-5B) y el backbone de lenguaje-visión es de 8B (Qwen3-VL-8B-Instruct), más 638M de expertos de acción en ambos casos |
| Parametros activos | No disponible (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | Pesos JAX/Flax gestionados con Orbax; descarga vía Hugging Face CLI |

## Arquitectura y entrenamiento

El estudio empareja dos políticas con el mismo diseño de expertos de acción de 638M de parámetros. W-WAM Standard parte de Wan2.2-TI2V-5B, emplea flow matching y aprende a predecir acciones y vídeo futuro de forma conjunta; en inferencia, el experto de acción usa la observación actual sin generar vídeo. Q-VLA M30 parte de Qwen3-VL-8B-Instruct y lee características multimodales de las capas 4 a 33, aprendiendo únicamente a predecir acciones. Ambos backbones son preentrenados y cada política se entrena de manera independiente sobre demostraciones y planificaciones de entrenamiento emparejadas.

Los conjuntos de entrenamiento cubren LIBERO, RoboTwin 2.0 (pesos compartidos para limpio y aleatorizado), RoboCasa 100 y RoboCasa 200, además de una variante LIBERO+51 con 17 demostraciones adicionales por tarea en tres grupos (entorno, pose de cámara y ruido de sensor). Los epochs y pasos finales varían por conjunto: 10 epochs y 21.700 pasos en LIBERO, 5 epochs y 29.365 pasos en RoboTwin, 10 epochs y 50.850 pasos en RoboCasa 100, 10 epochs y 48.380 pasos en LIBERO+51, y 5 epochs y 52.220 pasos en RoboCasa 200. RoboCasa combina unas 50 demostraciones humanas por tarea con 50 o 150 demostraciones generadas, bajo el protocolo de objetos retenidos Kitchen-24. No se mencionan fases de RLHF ni DPO, ya que el entrenamiento es de imitación sobre demostraciones.

## Capacidades

- Predicción de acciones para manipulación robótica en entornos simulados (LIBERO, RoboTwin 2.0, RoboCasa).
- Co-entrenamiento con predicción de vídeo futuro (W-WAM), desacoplada en inferencia para no requerir generación de vídeo.
- Política vision-language-action con lectura de características multimodales internas (Q-VLA, capas 4–33 de Qwen3-VL).
- Generalización a tareas retenidas: protocolo Kitchen-24 en RoboCasa y LIBERO-Plus/LIBERO-Pro a partir de los pesos de LIBERO.
- Robustez frente a variaciones de entorno, pose de cámara y ruido de sensor (variante LIBERO+51).
- Evaluación reproducible por semilla con 100 ensayos válidos por tarea.
- Capacidades de agente, tool calling, pensamiento extendido o multimodalidad generativa fuera del dominio robótico: no disponibles en la información proporcionada.

## Casos de uso

- Investigación comparativa sobre world models en robótica: replicar la comparación WAM frente a VLA bajo condiciones controladas usando los pesos de LIBERO y las configuraciones de evaluación del repositorio, lo que permite reproducir las cifras de 62 victorias, 20 empates y 32 derrotas sobre 114 tareas.
- Benchmark de manipulación en LIBERO, LIBERO-Plus y LIBERO-Pro: desplegar los checkpoints `libero-w-wam-standard-e10` o `libero-q-vla-m30-e10` con `configs/eval/libero.yaml` y la variante `plus51` cuando se quiera medir robustez ante cambios de entorno, cámara y ruido.
- Evaluación de manipulación bimanual o de destreza en RoboTwin 2.0: usar los pesos `robotwin-*-e5` tanto para condiciones limpias como aleatorizadas, aprovechando la selección independiente de semillas hasta completar 100 ensayos por tarea.
- Planificación en cocina doméstica con RoboCasa: emplear `rc100-*-e10` (50 demostraciones humanas + 50 generadas por tarea) o `rc200-*-e5` (50 humanas + 150 generadas) para medir generalización a objetos retenidos en Kitchen-24.
- Estudio de escalado de datos sintéticos en robótica: comparar los resultados de RoboCasa 100 frente a RoboCasa 200 para cuantificar cuánto aporta añadir 100 demostraciones generadas adicionales por tarea.
- Análisis ablativo de predicción de vídeo: eliminar el objetivo de co-entrenamiento de vídeo en W-WAM y medir la caída de rendimiento frente a Q-VLA, como se hace en las seis ablaciones documentadas en el artículo.
- Integración en pipelines de investigación en IA encarnada: reutilizar el experto de acción de 638M de parámetros sobre un backbone diferente, puisque el diseño está emparejado entre ambas políticas.

## Benchmarks y rendimiento

No se publican tablas por tarea con métricas numéricas en la información disponible. La única cifra de rendimiento proporcionada es el recuento agregado del experimento principal:

| Métrica | W-WAM Standard frente a Q-VLA M30 |
|---|---|
| Tareas simuladas evaluadas | 114 |
| Victorias de W-WAM | 62 |
| Empates | 20 |
| Derrotas de W-WAM | 32 |
| Ablaciones sin co-entrenamiento de vídeo | W-WAM queda por detrás de Q-VLA en las 6 realizadas |

## Requisitos de hardware

- Tamaño por checkpoint (excluyendo ficheros compartidos): W-WAM Standard ocupa aproximadamente 8,19–8,21 GiB por carpeta; Q-VLA M30 ocupa aproximadamente 12,82–12,83 GiB por carpeta.
- El repositorio completo suma 99,1 GB, por lo que conviene descargar únicamente la carpeta de la política y el conjunto de entrenamiento necesarios con `hf download ... --include`.
- Entorno indicado por el autor: Linux x86-64, Python 3.12 y `uv`; grupos CUDA 13 disponibles mediante `uv sync --frozen --no-default-groups --extra cuda13`.
- Memoria de vídeo (VRAM) exacta para inferencia: no disponible. Por tamaño de pesos, un checkpoint de 8 GiB cabe en GPU de consumo de 12–16 GB o superior si se dispone de espacio para activaciones; los checkpoints de 12,8 GiB quedan fuera de las GPU de consumo de 12 GB y requieren 16 GB o más.
- GPU recomendadas: no disponibles de forma explícita; el autor documenta ejecución en CPU y en GPU NVIDIA con CUDA 13.
- Opciones de despliegue: el flujo propio del repositorio, basado en JAX/Flax con pesos Orbax y configuración YAML por benchmark (`configs/eval/libero.yaml`, `robotwin-clean.yaml`, `robocasa.yaml`, `libero-plus.yaml`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Experto de acción | Contexto | Rendimiento en el estudio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| W-WAM Standard (este repositorio) | Wan2.2-TI2V-5B (vídeo, flow matching) | 638M | No disponible | 62 victorias / 20 empates / 32 derrotas sobre 114 tareas | No disponible | 5 checkpoints publicados (8,2 GiB cada uno) |
| Q-VLA M30 (este repositorio) | Qwen3-VL-8B-Instruct | 638M | No disponible | Queda por delante de W-WAM en las 6 ablaciones sin vídeo | No disponible | 4 checkpoints publicados (12,8 GiB cada uno); RoboCasa 200 en subida |
| Qwen3-VL-8B-Instruct | Modelo base de visión-lenguaje | No aplica | No disponible | No aplica | No disponible | Base pública de Qwen |
| Wan2.2-TI2V-5B | Modelo base de generación de vídeo | No aplica | No disponible | No aplica | No disponible | Base pública de Wan-AI |

No se han identificado otras políticas robóticas comparables en la información proporcionada más allá de las dos variantes del propio estudio y sus backbones base.

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible: no se puede asumir uso comercial sin consultar al autor.
- Todos los resultados proceden de simulación (LIBERO, RoboTwin 2.0, RoboCasa); no se reportan despliegues en robot real ni métricas de transferencia sim-to-real.
- El aviso de la model card indica que los checkpoints de RoboCasa 200 para Q-VLA M30 estaban en proceso de subida, por lo que la matriz de comparación no está completa.
- Los pesos de LIBERO se usan simultáneamente para LIBERO, LIBERO-Plus y LIBERO-Pro, de modo que esas cifras no provienen de entrenamientos independientes.
- Los resultados agregados (62/20/32) no vienen acompañados de métricas por tarea en la información disponible, lo que limita el análisis fino del margen de mejora.
- La evaluación de RoboTwin exige conservar ambos ficheros JSONL y filtrar semillas hasta completar 100 ensayos válidos por tarea; interpretar resultados parciales puede sesgar la comparación.
- El idioma declarado es únicamente inglés.
- La ventaja de W-WAM depende del co-entrenamiento con vídeo: sin él, el modelo rinde peor que Q-VLA en las seis ablaciones documentadas.
- Requiere JAX/Flax y pesos Orbax, lo que excluye los ecosistemas habituales de despliegue (vLLM, llama.cpp, Ollama, TGI) y complica la integración en producción.
- El consumo de disco es alto: 99,1 GB para el repositorio completo y unos 8–13 GiB por checkpoint individual.

## Enlaces

- Hugging Face: https://huggingface.co/ipplab/WAM-vs-VLA
- Artículo (arXiv:2612.41454): https://arxiv.org/abs/2612.41454
- Código: https://github.com/iPPLab/WAM-vs-VLA
- Resultados y ablaciones: https://github.com/iPPLab/WAM-vs-VLA#results
- Documentación de datos y reglas de selección: https://github.com/iPPLab/WAM-vs-VLA/blob/119d5cbebf911f9fe488a1d17c1d52aeca0673cf/docs/data.md#training-pools
- Evaluación en RoboTwin (driver): https://github.com/iPPLab/WAM-vs-VLA/blob/119d5cbebf911f9fe488a1d17c1d52aeca0673cf/simulation/README.md#robotwin
- Revisión fijada del repositorio: https://github.com/iPPLab/WAM-vs-VLA/tree/119d5cbebf911f9fe488a1d17c1d52aeca0673cf
- Checkpoint W-WAM Standard LIBERO: https://huggingface.co/ipplab/WAM-vs-VLA/tree/main/libero-w-wam-standard-e10
- Checkpoint W-WAM Standard RoboTwin: https://huggingface.co/ipplab/WAM-vs-VLA/tree/main/robotwin-w-wam-standard-e5
- Checkpoint W-WAM Standard RoboCasa 100: https://huggingface.co/ipplab/WAM-vs-VLA/tree/main/rc100-w-wam-standard-e10
- Checkpoint W-WAM Standard LIBERO+51: https://huggingface.co/ipplab/WAM-vs-VLA/tree/main/plus51-w-wam-standard-e10
- Checkpoint W-WAM Standard RoboCasa 200: https://huggingface.co/ipplab/WAM-vs-VLA/tree/main/rc200-w-wam-standard-e5
- Checkpoint Q-VLA M30 LIBERO: https://huggingface.co/ipplab/WAM-vs-VLA/tree/main/libero-q-vla-m30-e10
- Checkpoint Q-VLA M30 RoboTwin: https://huggingface.co/ipplab/WAM-vs-VLA/tree/main/robotwin-q-vla-m30-e5
- Checkpoint Q-VLA M30 RoboCasa 100: https://huggingface.co/ipplab/WAM-vs-VLA/tree/main/rc100-q-vla-m30-e10
- Checkpoint Q-VLA M30 LIBERO+51: https://huggingface.co/ipplab/WAM-vs-VLA/tree/main/plus51-q-vla-m30-e10
