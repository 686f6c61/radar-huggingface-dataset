# learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l05-square-joint27-50k

## Resumen

`gr00t-n1.7-posco-r2s-v6-grp-s015-l05-square-joint27-50k` es un fine-tuning de política robótica de una sola tarea sobre el modelo base GR00T N1.7 de NVIDIA (variante 3B). Lo publica el usuario `learner1119` en Hugging Face y resuelve una tarea concreta de manipulación: colocar con el brazo y la mano derechos un saggar cuadrado (bandeja refractaria de proceso siderúrgico, en el contexto POSCO) sobre la bandeja derecha. No es un modelo de lenguaje general, sino una política visuomotora entrenada con datos de demostración en simulación MuJoCo.

El modelo parte de la arquitectura GR00T N1.7, un modelo fundacional visión-lenguaje-acción (VLA) de NVIDIA con backbone VLM congelado durante el fine-tuning y una cabeza de acción entrenada para predecir secuencias de acciones. En este caso el espacio de acción es `joint27`: 7 articulaciones del brazo de trabajo más 20 articulaciones de la mano de trabajo, con objetivos articulares absolutos y un horizonte de acción de 30 pasos.

La relevancia es acotada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados, y sin benchmarks publicados. Su interés es el de un ejemplo reproducible de cómo se especializa un modelo fundacional robótico para una tarea industrial concreta mediante fine-tuning supervisado sobre datos sintéticos con aumento de ruido gaussiano en la trayectoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (modelo fundacional visión-lenguaje-acción, VLM + cabeza de acción); backbone VLM congelado |
| Parametros totales | 3B (según el modelo base nvidia/GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de política robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Espacio de estado/acción | joint27: 7 articulaciones del brazo de trabajo + 20 de la mano de trabajo, objetivos articulares absolutos |
| Horizonte de acción | 30 pasos |
| Pasos de entrenamiento | 50.000 (checkpoint cada 10.000) |
| Tamaño del repo | 12,6 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del GR00T N1.7-3B de NVIDIA, un VLA que combina un backbone visión-lenguaje congelado con una cabeza de acción que predice trayectorias articulares. Durante el entrenamiento solo se actualiza la cabeza de acción (VLM frozen), con learning rate 1e-4, batch de 32, semilla 42 y 50.000 pasos sobre una única NVIDIA B200. La configuración usada es `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` junto con el `modality.json` correspondiente, depositado en el directorio `meta/` del dataset.

Los datos de entrenamiento son episodios sintéticos de MuJoCo generados con el pipeline MP_MuJoCo_GRP v6: los episodios de movimiento planificado (MP) v6 se ejecutan con una banda de ruido gaussiano alrededor de la trayectoria planificada (sigma 0,15 rad, escala de longitud 0,5 s, con banda lejana y banda cercana al agarre), y la etiqueta es el comando efectivamente ejecutado. Se emplean los layouts v6 (`layout_real_v6.json`, sha256 961b7a1b…), con bandejas y el saggar recogido en el marco del brazo, más los episodios cuadrados de los layouts de entrenamiento compartidos registrados en `meta/episodes.jsonl`. Se reservan 10 layouts reales por tarea como conjunto de evaluación. Las cámaras de entrada son la de cabeza y la de la muñeca de trabajo (render de MuJoCo).

## Capacidades

- Ejecución de una única tarea de manipulación: colocar un saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha.
- Control articular absoluto de 27 articulaciones (7 de brazo + 20 de mano) con horizonte de predicción de 30 pasos.
- Percepción visual desde dos cámaras (cabeza y muñeca de trabajo).
- Política condicionada por el estado articular y la observación visual; no se documenta condicionamiento por lenguaje.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.
- No se documentan modos especiales (thinking, visión general, audio).

## Casos de uso

- Automatización de una celda de manipulación industrial concreta: el modelo ejecuta la colocación del saggar en la bandeja derecha en un entorno simulado MuJoCo, sirviendo como política de referencia para esa tarea antes de trasladarla a un gemelo digital.
- Generación de datos sintéticos aumentados: al haberse entrenado con bandas gaussianas alrededor de trayectorias planificadas, puede usarse para producir rollouts con variabilidad controlada que alimenten posteriores entrenamientos o validaciones.
- Evaluación de robustez ante ruido de ejecución: la inclusión de bandas lejana y cercana al agarre permite estudiar cómo degrada la política ante desviaciones de trayectoria de distinta magnitud.
- Benchmark interno de fine-tuning de VLAs: sirve como punto de comparación reproducible (semilla 42, 50k pasos, B200) frente a otras variantes de la misma tarea.
- Prototipado de control articular de mano de 20 articulaciones: el espacio joint27 documenta cómo mapear una política VLA a un efector final complejo, útil para equipos que integren manos antropomórficas.
- Docencia e investigación en robótica: ejemplo completo y trazable de pipeline MP + GRP + fine-tuning de GR00T N1.7 para una tarea de pick-and-place con agarre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo base es de 3B parámetros; el repo pesa 12,6 GB, lo que sugiere pesos en precisión de 16 bits o similar. No se especifican cuantizaciones.
- Entrenamiento realizado en una única NVIDIA B200 según la model card; no se documenta el tiempo total de entrenamiento.
- Para inferencia, un modelo de 3B en FP16 requiere aproximadamente 6-8 GB de VRAM solo para pesos, más memoria para activaciones y búferes de observación; no se dispone de cifras oficiales.
- Cabe previsiblemente en GPUs de consumo con 16 GB o más (RTX 4080, 4090, RTX 5090), aunque no se confirma en la información disponible.
- Opciones de despliegue: no se documentan explícitamente; al ser un fine-tuning de GR00T N1.7, se esperaría usar el stack de NVIDIA para GR00T, pero no se detalla en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-grp-s015-l05-square-joint27-50k (este) | 3B (base) | no disponible | Colocación de saggar cuadrado, joint27 | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B (modelo base) | 3B | no disponible | Modelo fundacional VLA general | no disponible en la información | Hugging Face (NVIDIA) |
| Otras variantes POSCO v6 del mismo autor | 3B (base) | no disponible | Variantes de la misma tarea (TP, MP, GRP) | no disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas. La comparación se limita a parámetros, tarea y disponibilidad.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulación ni a otros objetos distintos del saggar cuadrado.
- Entrenado íntegramente en simulación MuJoCo; el gap sim-to-real no está cuantificado en la información disponible.
- Sin licencia declarada: no puede asumirse uso comercial; es necesario contactar con el autor.
- Sin benchmarks publicados, sin descargas y sin likes: no hay evidencia externa de rendimiento.
- El backbone VLM está congelado, por lo que el modelo hereda las limitaciones del base sin adaptación lingüística.
- Dependencia del layout v6 y de las cámaras concretas (cabeza y muñeca); cambios en la configuración física pueden invalidar la política.
- Riesgo de sobreajuste a la distribución de ruido gaussiano usado en entrenamiento (sigma 0,15 rad, escala 0,5 s); fuera de esa banda el comportamiento no está caracterizado.
- No se documentan sesgos, pero al ser un modelo visual puede heredar sesgos del render sintético y de la iluminación/texturas de MuJoCo.
- El checkpoint publicado corresponde a 50.000 pasos; no se indica cuál de los checkpoints intermedios es el mejor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l05-square-joint27-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales.
