# learner1119/gr00t-n1.7-posco-r2s-v6-grp-loose-square-joint27-50k

## Resumen

`learner1119/gr00t-n1.7-posco-r2s-v6-grp-loose-square-joint27-50k` es un checkpoint de política de robot de una sola tarea, obtenido mediante ajuste fino del modelo fundacional de robótica GR00T N1.7 de NVIDIA (referencia `nvidia/GR00T-N1.7-3B`). La tarea consiste en trasladar una bandeja cuadrada (*square saggar*) con el brazo y la mano derechos hasta la bandeja derecha, en un escenario POSCO v6. El modelo no es un LLM de propósito general: es una política de control visuomotor que recibe observaciones de cámara y estado articular y emite objetivos articulares absolutos.

El entrenamiento se realizó sobre 50.000 pasos con un B200, con el VLM congelado y un horizonte de acción de 30 pasos. El espacio de estado y acción es `joint27` (7 articulaciones del brazo operativo más 20 de la mano), con objetivos articulares absolutos. El dataset combina episodios de MuJoCo con ruido gaussiano en la trayectoria (sigma 0,15 rad, escala de longitud 1 s) y episodios reales etiquetados, con 10 layouts reales reservados por tarea.

Es relevante como ejemplo de adaptación *sim-to-real* de un modelo fundacional de robótica a una tarea industrial concreta, con un pipeline reproducible (configuración, `modality.json`, semilla 42 y checkpoints cada 10.000 pasos). El repositorio ocupa 12,6 GB en formato safetensors y no registra descargas ni licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (modelo fundacional visuomotor con VLM congelado y cabeza de acción; detalles internos no disponibles) |
| Parametros totales | No disponible (el modelo base se referencia como `nvidia/GR00T-N1.7-3B`, es decir, 3B en el nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (horizonte de acción de 30 pasos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Espacio de estado/acción | joint27: brazo operativo 7 articulaciones + mano 20 articulaciones, objetivos absolutos |
| Entradas | Cámaras: cabeza + muñeca operativa (render MuJoCo) |
| Pasos de entrenamiento | 50.000 (checkpoint cada 10.000) |
| Semilla | 42 |
| Hardware de entrenamiento | 1x NVIDIA B200 |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7 (`nvidia/GR00T-N1.7-3B`), un modelo fundacional de robótica que combina un backbone VLM congelado con una cabeza de acción que predice secuencias de objetivos articulares. En este ajuste se mantiene el VLM congelado y se entrena la cabeza de acción con un horizonte de 30 pasos, tasa de aprendizaje 1e-4 y tamaño de lote 32, usando la configuración `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y un `modality.json` colocado en `meta/` del dataset.

Los datos de entrenamiento provienen de `MP_MuJoCo_GRP loose v6`: episodios de MuJoCo a los que se aplica una banda de trayectoria gaussiana (sigma 0,15 rad, escala de longitud 1 s) durante todo el episodio salvo en los instantes de cierre y apertura de la mano. La pose de agarre varía por episodio (apertura de palma medida en el agarre de aproximadamente 1 a 2 cm) y solo se conservan los episodios con éxito limpio. La etiqueta es el comando ejecutado (`posco_square_round_tray_mp_grp_loose_real2sim_mujoco_v6`). Se incorporan los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`, con bandejas y la pieza recogida en el marco del brazo) y los episodios cuadrados de los layouts compartidos (`meta/episodes.jsonl`, `real_episode`). Quedan reservados 10 layouts reales por tarea.

## Capacidades

- Control visuomotor de una sola tarea: trasladar la bandeja cuadrada con el brazo y la mano derechos hasta la bandeja derecha.
- Predicción de secuencias de acción con horizonte de 30 pasos sobre un espacio articular de 27 grados de libertad.
- Consumo de observaciones multimodales: imagen de cámara de cabeza e imagen de cámara de muñeca operativa.
- Emisión de objetivos articulares absolutos (no incrementales) para brazo y mano.
- Generalización a variaciones de trayectoria inyectadas durante el entrenamiento (ruido gaussiano con sigma 0,15 rad y escala de 1 s).
- No dispone de generación de texto, razonamiento lingüístico, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Automatización de manipulación en línea de producción: el modelo ejecuta la recogida y colocación de la bandeja cuadrada sobre la bandeja derecha a partir de las cámaras de cabeza y muñeca, adecuado para una celda fija con la disposición POSCO v6.
- Evaluación *sim-to-real* de políticas robóticas: sirve como punto de partida para medir la brecha entre el entrenamiento en MuJoCo con ruido de trayectoria y la ejecución en layouts reales reservados (10 por tarea).
- Generación de datos sintéticos aumentados: al haberse entrenado con bandas gaussianas de trayectoria, puede emplearse para comparar políticas entrenadas con y sin aumento de ruido en el mismo banco de pruebas.
- Integración en un pipeline de control de bajo nivel: los objetivos articulares absolutos de 27 dimensiones se envían directamente a un controlador de posición del brazo y de la mano, sin necesidad de un módulo de cinemática inversa adicional.
- Referencia reproducible para ajuste fino de GR00T N1.7: la configuración, el `modality.json`, la semilla y el plan de checkpoints permiten replicar el entrenamiento en un único B200.
- Investigación en agarre con mano articulada de 20 grados de libertad: el modelo aprende una apertura de palma de 1 a 2 cm en el agarre, útil para estudiar la sensibilidad al agarre en tareas de precisión.
- Punto de partida para *fine-tuning* multi-tarea: al ser un checkpoint de una sola tarea, puede servir como inicialización para ampliar el conjunto de tareas dentro de la misma familia POSCO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de agarre ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 12,6 GB en safetensors, por lo que la carga en precisión nativa requiere al menos ese orden de memoria; con cuantización no se dispone de datos.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200; para inferencia no se especifica hardware objetivo.
- Cabe en GPU de consumo: no disponible; no se documenta ningún despliegue en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al tratarse de una política robótica, el despliegue esperado es mediante el runtime de GR00T N1.7, aunque la model card no lo detalla.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-posco-r2s-v6-grp-loose-square-joint27-50k` | No disponible (base 3B por nombre) | Horizonte de acción 30 | No disponible | No disponible | Hugging Face, 0 descargas, 0 likes |
| `nvidia/GR00T-N1.7-3B` | 3B (según nombre) | No disponible | No disponible | No disponible | Modelo base referenciado |
| Otras políticas de una sola tarea de la familia POSCO v6 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas, objetos ni disposiciones fuera de la tarea POSCO v6 descrita.
- Sesgos conocidos: no disponibles; el entrenamiento se limita a los layouts v6 y a los episodios cuadrados de los layouts compartidos, por lo que el rendimiento fuera de esa distribución no está caracterizado.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de predicciones de acción incorrectas ante observaciones fuera de distribución.
- Limitaciones de contexto e idioma: no aplica; el modelo no procesa lenguaje. La ventana de observación y el horizonte de acción (30 pasos) limitan la planificación a corto plazo.
- Restricciones de licencia: la licencia no está declarada en el repositorio, por lo que no se puede confirmar el uso comercial; debe verificarse con el autor y con la licencia del modelo base `nvidia/GR00T-N1.7-3B`.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni documentación de evaluación; el ajuste se hizo sobre datos mayoritariamente sintéticos (MuJoCo) con solo 10 layouts reales reservados por tarea, y la apertura de palma en el agarre (1-2 cm) es un parámetro sensible que puede afectar a la tasa de éxito.
- El tamaño del repositorio (12,6 GB) implica requisitos de almacenamiento y de memoria considerables para su carga.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-loose-square-joint27-50k
- Modelo base referenciado: https://huggingface.co/nvidia/GR00T-N1.7-3B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
