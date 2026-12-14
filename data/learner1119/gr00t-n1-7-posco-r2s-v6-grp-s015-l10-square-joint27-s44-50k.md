# learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-square-joint27-s44-50k

## Resumen

`gr00t-n1.7-posco-r2s-v6-grp-s015-l10-square-joint27-s44-50k` es un checkpoint de política robótica de una sola tarea (one-task policy) obtenido mediante ajuste fino de NVIDIA GR00T N1.7 (modelo base `nvidia/GR00T-N1.7-3B`). Lo publica el usuario `learner1119` en Hugging Face y resuelve una tarea concreta: depositar un "square saggar" en la bandeja derecha utilizando el brazo y la mano derechos.

El modelo se ha entrenado sobre el conjunto de datos sintéticos `MP_MuJoCo_GRP v6`, en el que las trayectorias planificadas se ejecutan con una banda aleatoria gaussiana alrededor de la ruta prevista (sigma 0,15 rad, escala de longitud 1,0 s, con banda lejana y banda cercana al agarre). La etiqueta de entrenamiento es el comando ejecutado, y las observaciones provienen de dos cámaras renderizadas en MuJoCo: la cámara de cabeza y la del puño de trabajo.

La relevancia de este checkpoint es acotada pero técnica: ilustra el flujo de ajuste fino de GR00T N1.7 para control de manipulación de precisión en espacio articular (27 articulaciones: 7 del brazo y 20 de la mano) con horizonte de acción 30, con el VLM congelado durante el entrenamiento. No es un modelo de propósito general, sino un artefacto de investigación reproducible con semilla fija (44) y 50.000 pasos de entrenamiento sobre una NVIDIA B200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (modelo base `nvidia/GR00T-N1.7-3B`) con VLM congelado y cabezal de acciones; política de una sola tarea |
| Parametros totales | No disponible (el modelo base se identifica como 3B; el checkpoint no declara recuento) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de política robótica, no de lenguaje general) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 12,6 GB |
| Espacio de estado / accion | joint27: 7 articulaciones del brazo de trabajo + 20 articulaciones de la mano de trabajo, objetivos articulares absolutos |
| Horizonte de accion | 30 |
| Camaras de entrada | Cabeza + puño de trabajo (render MuJoCo) |
| Configuracion de entrenamiento | lr 1e-4, batch 32, semilla 44, 50.000 pasos, checkpoint cada 10.000, VLM congelado, 1x NVIDIA B200 |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/GR00T-N1.7-3B`, un modelo fundacional de robótica que combina un VLM con un cabezal de generación de acciones. En este ajuste fino el VLM permanece congelado y solo se adapta el cabezal de acciones para la tarea concreta. La configuración usada es `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` junto con un `modality.json` colocado en `meta/` del dataset.

Los datos de entrenamiento proceden de `MP_MuJoCo_GRP v6`: episodios de movimiento planificado (MP) ejecutados con una banda de ruido gaussiano alrededor de la trayectoria planificada (sigma 0,15 rad, escala de longitud 1,0 s, con banda lejana y banda cercana al agarre). La etiqueta es el comando ejecutado. Se emplean los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`), con bandejas y el saggar recogido expresados en el marco del brazo, más los episodios "square" de los layouts compartidos de entrenamiento (`meta/episodes.jsonl real_episode`). Se reservan 10 layouts reales por tarea como conjunto de validación. El entrenamiento se ejecutó durante 50.000 pasos en una única NVIDIA B200, con learning rate 1e-4, batch 32 y semilla 44, guardando checkpoints cada 10.000 pasos.

## Capacidades

- Control de manipulación robótica de una sola tarea: colocar el "square saggar" en la bandeja derecha con brazo y mano derechos.
- Predicción de objetivos articulares absolutos en espacio `joint27` (7 articulaciones de brazo + 20 de mano) con horizonte de acción 30.
- Consumo de observaciones visuales desde dos cámaras (cabeza y puño de trabajo) renderizadas en MuJoCo.
- Ejecución de comandos de movimiento con robustez ante variaciones gaussianas de trayectoria (sigma 0,15 rad, escala 1,0 s).
- No dispone de capacidades de generación de texto, código, matemáticas, visión general ni tool calling: es una política de acción, no un modelo de lenguaje.
- No se declara soporte multilingüe ni capacidades de agente multi-paso.

## Casos de uso

- Investigación en manipulación de precisión: reproducir el ajuste fino de GR00T N1.7 sobre una tarea de colocación con espacio articular de 27 grados de libertad, usando la semilla 44 y los 50.000 pasos documentados para comparar curvas de aprendizaje entre checkpoints (cada 10.000 pasos).
- Evaluación de robustez ante ruido de trayectoria: el entrenamiento con banda gaussiana (sigma 0,15 rad) permite medir la degradación de la política cuando las trayectorias de ejecución se desvían de la planificación nominal, útil para estudiar sim-to-real.
- Banco de pruebas de políticas one-task en MuJoCo: el checkpoint sirve como referencia para comparar configuraciones de horizonte de acción (h30) y de congelación del VLM frente a alternativas con ajuste completo.
- Generación de datos sintéticos etiquetados: al estar entrenado con "label = executed command" sobre layouts v6, puede emplearse para validar pipelines de etiquetado automático de episodios de manipulación.
- Estudio de generalización a layouts retenidos: con 10 layouts reales por tarea reservados, el checkpoint permite medir la brecha entre layouts de entrenamiento y layouts no vistos.
- Integración en simulaciones de pick-and-place con dos cámaras: la política consume cámara de cabeza y de puño, por lo que encaja en entornos MuJoCo que reproduzcan esa configuración de sensores para tareas de colocación en bandeja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 12,6 GB en safetensors, lo que da una cota inferior del espacio en disco; la VRAM real depende del modelo base de 3B y del estado de las cámaras.
- GPU de entrenamiento declarada: 1x NVIDIA B200 para 50.000 pasos con batch 32.
- GPU recomendadas para inferencia: no disponibles. Por el tamaño del modelo base (3B) y el formato safetensors, es razonable esperar que quepa en GPU de gama alta de consumo, pero no hay datos publicados que lo confirmen.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: no disponibles (no se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser una política robótica, el despliegue típico sería mediante el stack de GR00T N1.7, no documentado en la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-square-joint27-s44-50k` | No disponible (base 3B) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, 0 descargas, 0 likes |
| `nvidia/GR00T-N1.7-3B` (modelo base) | 3B (según identificador) | No disponible | No disponible | No disponible | Modelo base referenciado en la model card |
| Otras políticas one-task de manipulación | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de una sola tarea: solo está entrenado para colocar el "square saggar" en la bandeja derecha con brazo y mano derechos; no generaliza a otras tareas ni objetos.
- Entrenamiento exclusivamente en simulación (MuJoCo): no hay evidencia en la model card de validación en robot real ni de transferencia sim-to-real.
- Licencia no declarada: no se puede asumir uso comercial; debe consultarse con el autor antes de cualquier despliegue.
- Repositorio sin descargas ni likes y creado en diciembre de 2026: sin validación comunitaria ni mantenimiento conocido.
- El VLM está congelado durante el ajuste fino, por lo que la política hereda las limitaciones de representación del modelo base sin adaptación visual específica.
- La etiqueta de entrenamiento es el comando ejecutado con ruido gaussiano añadido; el rendimiento fuera de la banda de ruido (sigma 0,15 rad, escala 1,0 s) no está caracterizado.
- No hay información sobre sesgos, alucinación (no aplica a un modelo de acción) ni sobre el conjunto de layouts retenidos más allá de los 10 por tarea.
- Requiere reproducir la configuración exacta (`gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y `modality.json`) para que las dimensiones de entrada y salida coincidan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-square-joint27-s44-50k
- Modelo base referenciado: `nvidia/GR00T-N1.7-3B` (no se proporciona URL en la información disponible)
