# learner1119/gr00t-n1.7-posco-r2s-v6-grp-s030-l10-round-joint27-50k

## Resumen

`gr00t-n1.7-posco-r2s-v6-grp-s030-l10-round-joint27-50k` es una política de robótica de una sola tarea derivada de GR00T N1.7 (NVIDIA GR00T-N1.7-3B), publicada por el usuario `learner1119` en Hugging Face. El modelo resuelve una tarea concreta de manipulación bimanual: colocar el saggar redondo (un crisol cerámico usado en siderurgia) con el brazo y la mano izquierdos sobre la bandeja izquierda, en el contexto de los experimentos POSCO v6 (comparación entre TP, MP y GRP).

La política se ha entrenado sobre el conjunto de datos MP_MuJoCo_GRP v6, que contiene episodios del planificador MP v6 ejecutados con una banda de trayectoria gaussiana aleatoria (sigma 0,30 rad, longitud de escala 1,0 s), con etiqueta igual al comando ejecutado. El estado y la acción son objetivos articulares absolutos de 27 dimensiones (7 del brazo operativo más 20 de la mano), con un horizonte de acción de 30 pasos.

El interés de esta ficha es doble: por un lado, documenta un caso real de ajuste fino de un VLA (vision-language-action) de 3B parámetros sobre una tarea industrial concreta; por otro, sirve como referencia de las prácticas de entrenamiento (VLM congelado, learning rate 1e-4, batch 32, 50.000 pasos con checkpoints cada 10.000) en un único NVIDIA B200. El repositorio ocupa 12,6 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (VLA basado en VLM con cabecera de difusion para acciones); VLM congelado durante el ajuste fino |
| Parametros totales | 3B (modelo base NVIDIA GR00T-N1.7-3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | politica de una sola tarea (colocar saggar redondo con brazo izquierdo en bandeja izquierda) |
| Espacio de estado/accion | joint27: 7 articulaciones del brazo operativo + 20 de la mano, objetivos absolutos |
| Horizonte de accion | 30 pasos |
| Camaras | cabeza + muneca operativa (render de MuJoCo) |
| Entrenamiento | 50.000 pasos, lr 1e-4, batch 32, semilla 42, checkpoints cada 10.000 pasos, una NVIDIA B200 |
| Tamano del repositorio | 12,6 GB |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T-N1.7-3B, un modelo vision-language-action de 3B parámetros que combina un backbone VLM con una cabecera generativa de acciones. En este ajuste fino el VLM se mantiene congelado y solo se entrena la parte correspondiente a la política de acciones, una práctica habitual para reducir coste computacional y preservar las capacidades de representación visual y lingüística del modelo base. La configuración utilizada es `gr00t_ffw_sh5_posco_task_joint27_h30_config.py`, junto con un `modality.json` colocado en el directorio `meta/` del dataset.

Los datos de entrenamiento provienen de MP_MuJoCo_GRP v6: episodios del planificador MP v6 ejecutados en MuJoCo con una banda de trayectoria gaussiana aleatoria alrededor de la trayectoria planificada (sigma 0,30 rad, longitud de escala 1,0 s, con banda lejana y banda cercana al agarre). La etiqueta de cada episodio es el comando efectivamente ejecutado. Se emplean los layouts v6 (fichero `layout_real_v6.json` con sha256 `961b7a1b...`), con bandejas y el saggar recogido en el marco del brazo, y los episodios redondos de los layouts de entrenamiento compartidos (`meta/episodes.jsonl`, campo `real_episode`). Se reservan 10 layouts reales por tarea como conjunto de validación. Las observaciones visuales son renders de MuJoCo desde la cámara de cabeza y la cámara de la muñeca operativa. No se especifica en la información disponible el número total de tokens, la composición completa del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Manipulación robótica de una sola tarea: colocar el saggar redondo sobre la bandeja izquierda con el brazo y la mano izquierdos.
- Control articular de 27 dimensiones con objetivos absolutos (7 del brazo más 20 de la mano), lo que permite comandos directos de posición sin cinemática inversa adicional.
- Predicción de acciones con horizonte de 30 pasos, adecuada para ejecución en bucle cerrado con replanificación periódica.
- Percepción visual multimodal a partir de dos cámaras (cabeza y muñeca) en entornos renderizados con MuJoCo.
- Seguimiento de comandos condicionados por lenguaje, heredado del backbone VLM de GR00T N1.7.
- Generalización limitada a variaciones de trayectoria dentro de la banda gaussiana de entrenamiento (sigma 0,30 rad) y a los layouts v6 vistos.
- No se documentan capacidades de tool calling, razonamiento multi-paso, generación de código ni procesamiento de audio.

## Casos de uso

- Automatización de una celda de manipulación en laboratorio: la política se ejecuta en bucle cerrado sobre las observaciones de las cámaras de cabeza y muñeca para colocar el saggar en la bandeja, con replanificación cada 30 pasos.
- Evaluación comparativa de estrategias de planificación (TP, MP, GRP): al estar entrenada sobre los episodios MP v6 con banda gaussiana, sirve como referencia para medir la robustez de la política frente a variaciones de trayectoria.
- Pruebas de simulación a realidad (sim-to-real): el uso de renders de MuJoCo como observación permite evaluar la brecha de dominio antes de desplegar en hardware físico.
- Generación de datos sintéticos de validación: la política puede ejecutarse en los 10 layouts reales reservados por tarea para medir tasas de éxito sin contaminar el entrenamiento.
- Estudio de ajuste fino de VLAs con VLM congelado: el checkpoint permite reproducir el protocolo (lr 1e-4, batch 32, 50.000 pasos, semilla 42) y analizar el efecto del congelado del backbone.
- Prototipado de control bimanual asimétrico: aunque la tarea usa el brazo izquierdo, el formato joint27 y la configuración son reutilizables para tareas que requieran coordinación de mano y brazo con objetivos articulares absolutos.
- Docencia e investigación en robótica: como ejemplo reproducible de pipeline completo (dataset, configuración, entrenamiento en una B200, checkpoints intermedios).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia, un modelo de 3B parámetros en precisión completa requiere del orden de 12 GB solo para pesos, más memoria para activaciones y observaciones visuales.
- GPU de entrenamiento documentada: una NVIDIA B200 para 50.000 pasos con batch 32.
- GPU recomendadas: no disponibles; por tamaño del modelo base, cabría esperar GPUs de datacenter (A100, H100, B200) para entrenamiento y GPUs de gama alta para inferencia, pero no se confirma en la información.
- Compatibilidad con GPU de consumo: no confirmada; el repositorio de 12,6 GB sugiere pesos en precisión alta o múltiples checkpoints, lo que dificulta su uso directo en GPUs de consumo sin cuantización.
- Opciones de despliegue: no se documentan en la model card; el formato safetensors es compatible con el stack de NVIDIA GR00T, pero no se especifican vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLMs, no a políticas VLA).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-grp-s030-l10-round-joint27-50k | 3B (base) | no disponible | Politica de una tarea (saggar) | no disponible | Hugging Face, 0 descargas |
| NVIDIA GR00T-N1.7-3B | 3B | no disponible | VLA generalista | no disponible en esta ficha | Modelo base referenciado en la model card |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con otras políticas de manipulación; los datos de rendimiento del modelo base y de alternativas no se incluyen en la información proporcionada.

## Limitaciones y advertencias

- Política de una sola tarea: no es un modelo generalista; solo está entrenada para colocar el saggar redondo con el brazo izquierdo en la bandeja izquierda.
- Sesgos de datos: el entrenamiento se limita a los layouts v6 y a la banda gaussiana de trayectorias (sigma 0,30 rad), por lo que la generalización fuera de esa distribución no está garantizada.
- Riesgo de sobreajuste al simulador: las observaciones son renders de MuJoCo; el rendimiento en el mundo real puede degradarse por la brecha sim-to-real.
- Sin métricas publicadas: no hay tasas de éxito, benchmarks ni curvas de aprendizaje en la información disponible, lo que impide evaluar su calidad objetivamente.
- Licencia no especificada: no se indica la licencia del modelo ni la del modelo base, por lo que el uso comercial queda sin clarificar.
- Idiomas no documentados: al ser una política robótica, el soporte multilingüe depende del backbone VLM y no se detalla.
- Repositorio de 12,6 GB con 0 descargas y 0 likes: sin validación por parte de la comunidad; conviene tratar los pesos como no verificados.
- Dependencia de la configuración exacta (`gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y `modality.json`): sin ellos, la interpretación de las 27 dimensiones de estado y acción puede ser incorrecta.
- Fecha de creación futura en los metadatos (2026-12-13): posible inconsistencia en el registro del repositorio que conviene verificar antes de confiar en los metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-s030-l10-round-joint27-50k
- Modelo base referenciado: https://huggingface.co/nvidia/GR00T-N1.7-3B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
