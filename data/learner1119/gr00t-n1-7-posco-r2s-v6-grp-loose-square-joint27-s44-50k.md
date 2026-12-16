# learner1119/gr00t-n1.7-posco-r2s-v6-grp-loose-square-joint27-s44-50k

## Resumen

`learner1119/gr00t-n1.7-posco-r2s-v6-grp-loose-square-joint27-s44-50k` es un checkpoint de política robótica de una sola tarea derivado de GR00T N1.7 (NVIDIA), orientado a manipulación bimanual de precisión: coger una pieza cuadrada (saggar) con el brazo y la mano derechos y depositarla sobre la bandeja derecha. El modelo ha sido ajustado por el usuario `learner1119` sobre un conjunto de datos sintéticos de MuJoCo (`MP_MuJoCo_GRP loose v6`) con perturbaciones gaussianas en la trayectoria y variación de la pose de agarre entre episodios.

El repositorio contiene pesos en formato safetensors con un tamaño aproximado de 12,6 GB, lo que es coherente con un backbone vision-language-action de escala 3B de parámetros (GR00T N1.7-3B) más cabezas de acción. El interés práctico del checkpoint radica en que documenta un procedimiento completo de ajuste fino (learning rate 1e-4, batch 32, 50 000 pasos, VLM congelado, horizonte de acción 30, semilla 44, entrenado en una NVIDIA B200) y una representación de estado/acción de 27 articulaciones (7 del brazo + 20 de la mano) con objetivos absolutos, útil como referencia reproducible para políticas de manipulación de una sola tarea.

No hay información publicada sobre licencia, idiomas, pipeline ni resultados de benchmarks, y el modelo no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (GR00T N1.7, backbone `nvidia/GR00T-N1.7-3B` con VLM congelado y cabeza de acción) |
| Parametros totales | Aproximadamente 3B en el backbone VLM (GR00T N1.7-3B); el total exacto del checkpoint no está disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo solo declara safetensors) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 12,6 GB |
| Espacio de estado/accion | joint27: 7 articulaciones del brazo activo + 20 de la mano activa, objetivos articulares absolutos |
| Horizonte de accion | 30 |
| Entrada sensorial | Cámaras: cabeza + muñeca activa (render MuJoCo) |
| Tarea | Una sola tarea: coger el saggar cuadrado con brazo/mano derechos y colocarlo en la bandeja derecha |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7 (`nvidia/GR00T-N1.7-3B`), una arquitectura vision-language-action en la que un VLM procesa observaciones visuales (cámara de cabeza y de muñeca) y se acopla a una cabeza que predice secuencias de acciones articulares. En este ajuste el VLM se mantiene congelado y solo se entrena la parte de acción, con un horizonte de predicción de 30 pasos y configuración `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` junto con `modality.json` copiado a `meta/` del dataset.

El entrenamiento se realizó durante 50 000 pasos (checkpoint cada 10 000), con learning rate 1e-4, batch 32, semilla 44 y una única NVIDIA B200. Los datos provienen del conjunto `MP_MuJoCo_GRP loose v6`: episodios de MuJoCo ejecutados con una banda de trayectoria gaussiana (sigma 0,15 rad, escala de longitud 1 s) aplicada a todo el episodio salvo durante el cierre y apertura de la mano, de modo que la pose de agarre varía por episodio (dispersión medida de la palma en el agarre de aproximadamente 1 a 2 cm, conservando solo episodios con éxito limpio). La etiqueta corresponde al comando ejecutado (`posco_square_round_tray_mp_grp_loose_real2sim_mujoco_v6`), con layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`) que definen bandejas y la pieza en el marco del brazo, más los episodios cuadrados de los layouts de entrenamiento compartidos (`meta/episodes.jsonl real_episode`). Se reservaron 10 layouts reales por tarea como conjunto de evaluación.

## Capacidades

- Generación de acciones articulares absolutas para un brazo de 7 grados de libertad y una mano de 20 grados de libertad (espacio joint27).
- Política de una sola tarea: agarre y colocación del saggar cuadrado en la bandeja derecha.
- Condicionamiento multimodal: imágenes de cámara de cabeza y de muñeca activa.
- Predicción de trayectorias con horizonte de acción de 30 pasos.
- Robustez a variaciones de trayectoria y de pose de agarre aprendida mediante aumentación gaussiana (sigma 0,15 rad, escala 1 s).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües, modo de pensamiento, visión general fuera del dominio robótico ni audio.

## Casos de uso

- Automatización de pick-and-place industrial de precisión: el modelo ejecuta el agarre de una pieza cuadrada y su depósito en bandeja con objetivos articulares absolutos, adecuado para celdas donde la geometría de la pieza y la bandeja es fija y se requiere repetibilidad.
- Simulación a realidad (sim-to-real) en MuJoCo: entrenado sobre episodios MuJoCo con layouts reales (`layout_real_v6.json`), sirve como política base para transferir a un manipulador físico tras validar en los 10 layouts reales reservados.
- Generación de datos sintéticos aumentados: la política entrenada con banda gaussiana puede usarse para rodar episodios adicionales con variación de agarre y ampliar el dataset de una tarea concreta.
- Benchmark interno de ajuste fino: el checkpoint documenta una receta reproducible (lr 1e-4, batch 32, 50k pasos, VLM congelado, semilla 44) que sirve como línea base para comparar configuraciones alternativas de la misma tarea.
- Control de mano antropomórfica de 20 articulaciones: el espacio joint27 incluye la mano completa, por lo que es aplicable a tareas que requieren cierre y apertura controlados de dedos durante el agarre.
- Evaluación de robustez a perturbaciones: al haberse entrenado con dispersión de palma de 1 a 2 cm en el agarre, es útil para medir la sensibilidad de la política a errores de posicionamiento del efector final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 12,6 GB en safetensors, por lo que se requiere al menos esa cantidad de memoria más el overhead de activaciones y del render de cámaras.
- GPU de entrenamiento documentada: una NVIDIA B200 para 50 000 pasos con batch 32.
- GPU recomendadas para inferencia: no disponible; por el tamaño del checkpoint (12,6 GB) no cabe en GPUs de consumo con menos de 16 GB en precisión completa, y requeriría cuantización para GPUs de gama media.
- Cabe en GPU de consumo: no disponible; no se documenta ninguna cuantización ni despliegue en GPUs de consumo.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el modelo es una política robótica, no un LLM de texto).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-posco-r2s-v6-grp-loose-square-joint27-s44-50k` | ~3B (backbone GR00T N1.7-3B) | No disponible | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) |
| `nvidia/GR00T-N1.7-3B` (modelo base) | 3B | No disponible | No disponible | No disponible | Hugging Face (referenciado en la model card) |
| Otros checkpoints GR00T N1.7 ajustados por la comunidad | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es con el modelo base `nvidia/GR00T-N1.7-3B`, del que este checkpoint deriva mediante ajuste fino supervisado con el VLM congelado. No se dispone de datos de benchmarks ni de otros checkpoints comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: solo cubre el agarre y depósito del saggar cuadrado en la bandeja derecha; no generaliza a otras piezas, bandejas ni tareas.
- Entrenado exclusivamente en datos sintéticos de MuJoCo; el rendimiento en un robot físico no está documentado y requiere validación en los 10 layouts reales reservados.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido, lo que es un bloqueo para producción.
- Ausencia total de benchmarks, métricas de éxito y curvas de entrenamiento publicadas; no hay evidencia cuantitativa de la tasa de éxito de la política.
- El checkpoint corresponde al paso 50 000 sin indicación de cuál de los checkpoints intermedios (cada 10 000 pasos) es el mejor; no se documenta selección por validación.
- Dependencia de la configuración exacta de entrenamiento (`gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y `modality.json`): un cambio en el espacio de acciones, el horizonte o las cámaras invalida la política.
- Riesgo de sobreajuste a los layouts de entrenamiento: la aumentación gaussiana se aplica a la trayectoria pero la pose de agarre solo se conserva cuando el episodio tiene éxito limpio, lo que puede sesgar la distribución hacia agarres fáciles.
- No se documentan sesgos, idiomas ni capacidades de texto; el modelo no debe emplearse como LLM general.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-loose-square-joint27-s44-50k
- Modelo base referenciado en la model card: https://huggingface.co/nvidia/GR00T-N1.7-3B
