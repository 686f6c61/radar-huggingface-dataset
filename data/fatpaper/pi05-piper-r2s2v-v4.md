# Fatpaper/pi05-piper-r2s2v-v4

## Resumen

π₀.₅ (pi05) aplicado a robótica de manipulación bimanual sobre el robot Piper. Este repositorio, publicado por el usuario Fatpaper, contiene tres checkpoints de inferencia derivados del modelo base `pi05_base` de openpi, afinados por imitación para la tarea de ordenar un escritorio (papeles arrugados y bolígrafos) con dos brazos. No es un modelo de lenguaje general, sino una política visuomotora que mapea observaciones (tres cámaras de 224 × 224 y un vector de estado de 14 dimensiones) a secuencias de 50 acciones de articulaciones.

La cuarta versión incorpora dos cambios respecto a la v3: una corrección de la señal de cierre de pinza (los segmentos de agarre se etiquetan como completamente cerrados, 0.0, alineándose con la captura real del brazo maestro) y una ampliación con Domain Randomization en el renderizado (materiales, iluminación, colores de bolígrafos y pequeñas perturbaciones de pose de cámara) sobre 65 nuevos layouts. Los tres modelos se entrenaron con ajuste fino de todos los parámetros de π₀.₅, batch 64, 30 000 pasos, sobre una única máquina de 4 × GB300.

El interés es doble: por un lado demuestra un flujo de trabajo reproducible de simulación a realidad con SANE y openpi sobre hardware Piper; por otro, documenta con métricas offline concretas el efecto de parches de datos (cierre de pinza) y de aumentación visual sobre la generalización en mesa real. El repositorio pesa 37,3 GB y solo contiene pesos de inferencia en formato JAX/Orbax, no estados de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π₀.₅ (pi05) de openpi, transformer visuomotor de difusión/flow matching; no disponible el detalle exacto de capas en la informacion proporcionada |
| Parametros totales | no disponible (los pesos EMA de cada checkpoint ocupan aproximadamente 12 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de accion de 50 pasos, prefijo RTC de hasta el 30 % |
| Tipos de cuantizacion | no disponible; pesos en JAX/Orbax sin cuantizar |
| Idiomas soportados | no disponible; la unica instruccion de tarea es en ingles: "Tidy up the crumpled papers and pens on the desk." |
| Licencia | other (ver limitaciones) |
| Formato de pesos | JAX/Orbax (`params/`), con `norm_stats.json` y `_CHECKPOINT_METADATA`; no incluye `train_state/` |

## Arquitectura y entrenamiento

Se parte del checkpoint oficial `pi05_base` de openpi (π₀.₅, 32 dimensiones, 50 fotogramas) y se hace ajuste fino de todos los parámetros para la tarea de ordenar el escritorio. El entrenamiento usa el framework SANE en un commit fijado (`c9d724ac…`) más un parche de RTC en tiempo de entrenamiento: prefijo de hasta el 30 % de la secuencia, con un 25 % de muestras sin prefijo. Batch 64, 30 000 pasos, EMA 0,99, semilla 42, sobre un nodo de 4 × GB300; se entrega el paso 29999.

Los datos de entrenamiento son renderizados de simulador (no pasan por MiniMax-H3). El modelo `original` usa 50 episodios (89 240 fotogramas) de un experto a velocidad original, con duración mediana de unos 57 s. El modelo `acc` usa 42 episodios (27 508 fotogramas) de un experto paralelo que ejecuta ambos brazos simultáneamente a 1,5 × de velocidad, con límite de 2,95 rad/s por articulación y duración mediana de 20,1 s (2,74 × más rápido que el experto original). El modelo `acc_aug` añade 65 layouts nuevos con Domain Randomization puramente de renderizado (materiales de mesa, pared, dirección y temperatura de luz, combinación de colores de bolígrafos, textura del bolígrafo y jitter de pose de cámara de 5–7 %), verificando que `states.json` es idéntico byte a byte, es decir, sin cambios físicos; total 107 episodios y 73 400 fotogramas.

La innovación principal documentada es el parche de cierre de pinza, compartido por los tres modelos: sobre los dos canales de pinza de `observation.state` y `action` se aplica un mapeo lineal por tramos que lleva lecturas ≤ 0,036 a 0,0 (cierre total), mantiene ≥ 0,05 sin cambios y transiciona linealmente entre ambos; articulaciones e imágenes no se tocan. También se emplea RTC (real-time chunking) para el troceado de acciones en inferencia.

## Capacidades

- Generación de trayectorias de acción bimanual: devuelve 50 × 14 acciones absolutas de articulación (6 articulaciones más pinza por brazo), con inversa de delta ya aplicada en el servidor.
- Percepción visual multi-cámara: consume tres imágenes de 224 × 224 (`cam_high`, `cam_left_wrist`, `cam_right_wrist`).
- Ejecución paralela de ambos brazos en los modelos `acc` y `acc_aug` (97,5–98,9 % de los fragmentos con ambos brazos en movimiento).
- Cierre de pinza fiable tras el parche: 80–88 % de comandos de cierre (≤ 0,005) en el brazo izquierdo y 82–93 % en el derecho durante el agarre, frente a 14 % / 0 % en la v3.
- Generalización visual a materiales, iluminación y combinaciones de bolígrafos no vistas, gracias al Domain Randomization del modelo `acc_aug`.
- Seguimiento de una instrucción de tarea fija en inglés; no se documenta soporte de tool calling, agentes multi-paso ni capacidades multilingües.
- No se documentan capacidades de visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Ordenación de escritorio en producción de laboratorio: el modelo ejecuta la tarea completa de recoger papeles arrugados y bolígrafos y colocarlos en el bolígrafo, con instrucción fija y retorno de 50 acciones por inferencia; adecuado para ciclos repetidos sobre una mesa calibrada.
- Comparación controlada de variantes de política: los tres checkpoints (`original`, `acc`, `acc_aug`) permiten medir en la misma batería de posiciones aleatorias el efecto del cierre de pinza y del Domain Randomization, alternando modelos entre ensayos.
- Validación de velocidad de ejecución: `acc` y `acc_aug` operan a aproximadamente 2,6 × la velocidad de la demostración humana, útiles para estimar tiempos de ciclo en células de montaje o empaquetado ligero.
- Estudio de simulación a realidad: el repositorio sirve como base reproducible (parche SANE, checksums, `norm_stats` por modelo) para investigar transferencia de políticas entrenadas solo con renderizado.
- Prueba de robustez ante variaciones de cámara: el jitter de pose de 5–7 % calibrado en `acc_aug` permite evaluar la tolerancia a desviaciones de calibración en la cámara de cabeza.
- Integración en bucle cerrado con ROS 2: el servicio `serve_policy.py` expone un protocolo de petición/respuesta compatible con el servicio π₀.₅ de SANE, lo que facilita conectarlo a un cliente que limite velocidad y aceleración articular y disponga de parada de emergencia.
- Docencia e investigación en robótica bimanual: el conjunto de configuraciones y datos permite reproducir el pipeline de entrenamiento y las métricas offline sin partir de cero.

## Benchmarks y rendimiento

Resultados offline del autor sobre 5 episodios reales reservados (7, 17, 27, 37 y 47) del conjunto `piper_dual_tidy_desk_ros2_shifted`, muestreando 1 de cada 10 fotogramas (900 fotogramas en total):

| Modelo | Error de brazo a 50 pasos | Cierre comandado en agarre (≤ 0,005) izq. / der. | Tasa de suelta prematura izq. / der. | Proporción de brazos en movimiento simultáneo |
|---|---:|---:|---:|---:|
| `tidy_desk/original` | 0,072 | 88 % / 93 % | 11,3 % / 5,3 % | 3,0 % |
| `tidy_desk/acc` | 0,145 | 82 % / 83 % | 11,9 % / 7,1 % | 98,9 % |
| `tidy_desk/acc_aug` | 0,156 | 80 % / 82 % | 14,6 % / 12,4 % | 97,5 % |
| Referencia: v3 velocidad original (sin parche) | 0,072 | 81 % / 3 % | 11,3 % / 5,3 % | 3,3 % |
| Referencia: v3 acelerado (sin parche) | 0,146 | 14 % / 0 % | 11,9 % / 5,9 % | 98,6 % |
| Referencia: datos reales 45 episodios / quieto | 0,029 / 0,053 | 14 % / 0 % (datos antiguos, no brazo maestro) | – | 0,0 % / – |

El autor advierte que el error offline de las variantes paralelas no es comparable con el de `original`, porque el operador humano casi nunca mueve ambos brazos a la vez; la referencia válida es la tasa de éxito y el tiempo de finalización en máquina real. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- Cada checkpoint ocupa aproximadamente 12 GB en pesos EMA JAX/Orbax; los tres suman 37,3 GB de repositorio.
- Al no haber cuantización documentada, la inferencia requiere cargar los pesos en formato JAX; no se dispone de estimación de VRAM para cuantizaciones GGUF o de 4/8 bits.
- El entrenamiento se realizó en un nodo de 4 × GB300; para inferencia se recomienda GPU de centro de datos (A100, H100, GB200/GB300) por la carga del modelo π₀.₅ y el procesamiento de tres cámaras.
- No hay datos publicados sobre si cabe en GPU de consumo (RTX 4090, etc.); no disponible.
- Despliegue mediante `scripts/serve_policy.py` de SANE en el puerto 8000, con `policy:checkpoint` y la configuración correspondiente; requiere el entorno de SANE instalado con `uv` y el parche `r2s2v_configs.patch` aplicado sobre el commit fijado más el parche RTC de entrenamiento.
- Latencia y throughput no disponibles en la información proporcionada; el autor recomienda limitar velocidad y aceleración en el cliente y supervisión humana en la primera ejecución.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Fatpaper/pi05-piper-r2s2v-v4` (este) | no disponible (≈12 GB por checkpoint) | 50 acciones, prefijo RTC 30 % | Error de brazo 0,072–0,156; cierre de pinza 80–93 % | other | Hugging Face, 0 descargas, 0 likes |
| `Fatpaper/pi05-piper-r2s2v-v3` | no disponible | 50 acciones | Error 0,072–0,146; cierre de pinza 14 % / 0 % en `acc` | other | Hugging Face (versión anterior) |
| `Fatpaper/motionforcing-piper-rtc` (`tidy_desk/pi05/29999`) | no disponible | 50 acciones | Referencia de datos reales en la comparación del autor | other | Hugging Face |
| `pi05_base` (openpi) | no disponible | 50 acciones | Modelo base sin afinar para esta tarea | no disponible | openpi |

No se dispone de comparación con políticas bimanuales de otros autores (por ejemplo, RT-2, OpenVLA o π₀ original) en la información proporcionada.

## Limitaciones y advertencias

- Licencia `other`: no se detallan los términos; es imprescindible revisar las condiciones del autor y de openpi antes de cualquier uso comercial.
- Solo se distribuyen pesos de inferencia; no hay `train_state/`, por lo que no es posible reanudar el entrenamiento desde estos checkpoints.
- La tarea está fijada a una única instrucción en inglés y a un escritorio concreto; no hay evidencia de generalización a otras tareas, objetos o idiomas.
- Los modelos se entrenaron exclusivamente con imágenes de simulador; el Domain Randomization de `acc_aug` mitiga pero no elimina la brecha de dominio con la mesa real.
- El error offline de las variantes paralelas está inflado por la diferencia de estilo de movimiento respecto a las demostraciones humanas; no debe usarse como métrica de calidad sin validación en máquina real.
- Riesgo de fallo en agarre de objetos blandos o finos: aunque el parche de cierre eleva el cierre comandado, la tasa de suelta prematura es del 11–15 %, mayor en `acc_aug` (14,6 % / 12,4 %) que en `original`.
- Los modelos `acc` y `acc_aug` mueven ambos brazos simultáneamente; el autor exige limitación de velocidad y aceleración en el cliente, supervisión humana y parada de emergencia accesible en la primera ejecución.
- El servicio lee `norm_stats` del directorio `assets/<repo_id>/`; arrancar con una configuración antigua o de línea base provoca fallo por ausencia de estadísticas.
- No se documentan sesgos sociales ni de idioma porque el modelo no genera lenguaje; el riesgo relevante es de seguridad física en el robot.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación independiente de la comunidad en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fatpaper/pi05-piper-r2s2v-v4
- Versión anterior v3: https://huggingface.co/Fatpaper/pi05-piper-r2s2v-v3
- Repositorio de referencia con datos reales y parche RTC: https://huggingface.co/Fatpaper/motionforcing-piper-rtc
- Framework SANE: https://github.com/Linux-2023/SANE
- Commit fijado de SANE: `c9d724acd746dc521a748577ebe97ec1aa133f66`
