# learner1119/gr00t-n1.7-posco-r2s-v6-mp-mujocodr-square-joint27-50k

## Resumen

`learner1119/gr00t-n1.7-posco-r2s-v6-mp-mujocodr-square-joint27-50k` es una política robótica de una sola tarea derivada de NVIDIA GR00T N1.7 (modelo base `nvidia/GR00T-N1.7-3B`), ajustada por el usuario `learner1119`. El objetivo de la política es trasladar el "square saggar" con el brazo y la mano derechos hasta la bandeja derecha, dentro de un entorno de simulación real2sim en MuJoCo.

El interés técnico está en el pipeline de entrenamiento: los episodios se generan mediante planificación de movimiento en un modelo MuJoCo real2sim derivado de layouts y estados iniciales reales, con re-renderizado de imágenes bajo domain randomization (colores e iluminación tomados de los datos de Isaac DR) y estados/acciones idénticos a los datos MuJoCo v6. El modelo consume observaciones de cámara (cabeza y muñeca activa) y produce objetivos absolutos de articulación para 27 joints (7 del brazo + 20 de la mano).

Se trata de un checkpoint de investigación de un autor individual, con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada y sin resultados de benchmarks publicados. Su relevancia es acotada: sirve como ejemplo reproducible de ajuste de GR00T N1.7 sobre datos sintéticos real2sim con domain randomization, no como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (base `nvidia/GR00T-N1.7-3B`), política visuomotora con VLM congelado y cabezal de acción; horizonte de acción 30 |
| Parámetros totales | no disponible (el repo ocupa 27,8 GB en safetensors; el modelo base se denomina 3B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible (modelo de acción robótica, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La política se construye sobre GR00T N1.7 (`nvidia/GR00T-N1.7-3B`) con el VLM congelado y un cabezal de predicción de acciones con horizonte 30. La configuración de entrenamiento es `gr00t_ffw_sh5_posco_task_joint27_h30_config.py`, acompañada de un `modality.json` que se coloca en `meta/` del dataset. La representación de estado y acción es `joint27`: 7 articulaciones del brazo activo más 20 de la mano activa, con objetivos absolutos de articulación. Las entradas visuales provienen de dos cámaras: cabeza y muñeca de trabajo, renderizadas en MuJoCo con domain randomization.

Los datos de entrenamiento son episodios planificados por movimiento en el modelo real2sim de MuJoCo (`posco_square_round_tray_mp_real2sim_mujoco_dr_v6`), construidos a partir de los mismos layouts y estados iniciales reales, con cada mano planificada por su propio brazo. Los layouts v6 se identifican por `layout_real_v6.json` (sha256 `961b7a1b...`) e incluyen bandejas y el saggar recogido en el marco del brazo. Las imágenes se re-renderizan en MuJoCo con la domain randomization de colores y luces de los datos Isaac DR, manteniendo estado y acción idénticos a los datos MuJoCo v6. Se añaden los episodios cuadrados de los layouts de entrenamiento compartidos (`meta/episodes.jsonl`, `real_episode`) y se reservan 10 layouts reales por tarea como conjunto de evaluación.

Hiperparámetros: semilla 42, 50.000 pasos de entrenamiento con checkpoint cada 10.000, learning rate 1e-4, batch 32, entrenado en una única NVIDIA B200. No se documenta en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables a una política de acción).

## Capacidades

- Generación de acciones de control robótico: objetivos absolutos de articulación para 27 joints (7 de brazo + 20 de mano) con horizonte de 30 pasos.
- Política de una sola tarea: trasladar el square saggar con el brazo y la mano derechos a la bandeja derecha.
- Percepción visual desde dos cámaras (cabeza y muñeca activa) renderizadas en MuJoCo.
- Robustez a variaciones visuales gracias a domain randomization de colores e iluminación en el entrenamiento.
- Planificación de movimiento implícita en los datos de entrenamiento (episodios motion-planned), no como capacidad de razonamiento multi-paso en inferencia.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión general, audio): no disponibles; la visión se limita a las dos cámaras del entorno simulado.

## Casos de uso

- Evaluación de pipelines real2sim: usar el checkpoint como referencia para medir la brecha entre políticas entrenadas en MuJoCo con domain randomization y su transferencia a layouts reales, aprovechando los 10 layouts reales reservados por tarea.
- Generación de datos sintéticos para manipulación: emplear la política para rodar episodios en MuJoCo y aumentar el dataset de entrenamiento de otras políticas con trayectorias de joint27 etiquetadas.
- Estudio de domain randomization: comparar el efecto de las luces y colores de Isaac DR sobre la robustez visual de una política de brazo y mano de 27 joints.
- Reproducción de experimentos de ajuste de GR00T N1.7: el repo documenta configuración, `modality.json`, semilla y número de pasos, lo que permite replicar el ajuste con VLM congelado sobre una B200.
- Benchmark interno de políticas de una tarea: servir como línea base para comparar variantes (TP vs MP vs GRP) en la tarea del saggar cuadrado sobre bandeja redonda.
- Prototipado de control de mano de 20 articulaciones: el espacio de acción joint27 con objetivos absolutos es útil para probar controladores de mano completa en simulación antes de pasar a hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 27,8 GB en safetensors, por lo que la carga en precisión nativa requiere del orden de 28 GB de VRAM solo para pesos, más overhead de activaciones y buffers de cámara.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia se requiere una GPU con al menos ~32 GB de VRAM en precisión nativa (A100 40/80 GB, H100, B200). No hay datos de cuantización para reducir requisitos.
- Cabe en consumer GPU: no de forma directa en precisión nativa; no se documentan versiones GGUF ni cuantizadas.
- Opciones de despliegue: no disponibles en la información proporcionada; el stack de GR00T N1.7 no se detalla en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-posco-r2s-v6-mp-mujocodr-square-joint27-50k` | no disponible (base 3B) | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 0 descargas |
| `nvidia/GR00T-N1.7-3B` | 3B (según nombre) | no disponible | no disponible en esta ficha | no disponible | Hugging Face (modelo base) |
| Otras políticas de una tarea derivadas de GR00T N1.7 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Política de una sola tarea: no generaliza a otras tareas, objetos ni configuraciones de bandeja fuera del saggar cuadrado sobre bandeja redonda.
- Entrenada íntegramente en simulación (MuJoCo real2sim con domain randomization); el gap sim-to-real no está cuantificado en la información disponible.
- Licencia no declarada: no se puede asumir uso comercial; además, el modelo base `nvidia/GR00T-N1.7-3B` tiene sus propias condiciones que deben verificarse.
- Sin benchmarks ni métricas de éxito publicadas: no hay evidencia numérica de rendimiento en los 10 layouts reales reservados.
- Repo de 27,8 GB en safetensors sin versiones cuantizadas documentadas, lo que limita el despliegue en hardware de consumo.
- Autor individual con 0 descargas y 0 likes: no hay validación comunitaria ni mantenimiento garantizado.
- El espacio de acción está fijado a joint27 (7 + 20) y a las dos cámaras del entorno; cualquier cambio de robot, mano o configuración de sensores invalida la política.
- Riesgo de sobreajuste a los layouts v6 y a la distribución de domain randomization de Isaac DR utilizada en el re-renderizado.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-mp-mujocodr-square-joint27-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
