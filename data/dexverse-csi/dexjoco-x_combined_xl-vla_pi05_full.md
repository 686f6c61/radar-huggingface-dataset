# Dexverse-CSI/DexJoCo-X_combined_XL-VLA_pi05_full

## Resumen

DexJoCo-X_combined_XL-VLA_pi05_full es un checkpoint de política robótica (visión-lenguaje-acción, VLA) desarrollado por Dexverse-CSI, construido sobre la base pi0.5 y orientado a manipulación diestra con un solo brazo y con dos brazos en un único modelo. El repositorio corresponde a una ejecución de prueba de convergencia entrenada durante 40.000 iteraciones, no al resultado principal de la tabla del proyecto, que se fija en 30.000 iteraciones y que, según la model card, se publicará más adelante.

El modelo pesa unos 3.616 millones de parámetros según los metadatos del Hub y el repositorio ocupa 14,5 GB. Su interés radica en que unifica las 42 celdas de tarea y mano del conjunto DexJoCo-X en una sola política, lo que permite evaluar la transferencia entre configuraciones de mano y entre escenarios de uno y dos brazos sin mantener un modelo por celda.

La información pública disponible es limitada: no se declara licencia, no se indican idiomas soportados ni se documentan hiperparámetros de entrenamiento o requisitos de cómputo. Los únicos resultados publicados corresponden a la ejecución de prueba de 40.000 iteraciones: 451/1050 episodios en un brazo (43,0 %) y 281/1050 en dos brazos (26,8 %), con un total de 732/2100 (34,9 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política VLA (visión-lenguaje-acción) sobre base pi0.5; detalles arquitectónicos no disponibles |
| Parametros totales | 3.616.769.814 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint de política en formato LeRobot `pretrained_model`) |

El repositorio incluye, además del checkpoint raíz, un archivo `settings.json`, un `CONVENTION.md` con las convenciones de uso y un archivo `eval/metrics.json` con resultados celda a celda.

## Arquitectura y entrenamiento

El modelo es una política VLA construida sobre la base pi0.5, diseñada para tareas de manipulación diestra con espacio de mano combinado derecho e izquierdo. Según la model card, una única política cubre las 42 celdas de tarea y mano del conjunto DexJoCo-X, incluyendo tanto tareas de un solo brazo como tareas bimanuales. Los espacios de mano de referencia se documentan en dos repositorios enlazados desde la model card.

El entrenamiento de la ejecución publicada se realizó durante 40.000 iteraciones, frente a las 30.000 iteraciones de la convención de la tabla principal del proyecto. La evaluación emplea 50 episodios por celda, una ronda y una única semilla de entrenamiento (42). No se documentan en la información disponible el número de tokens o episodios de entrenamiento, la composición del dataset, la metodología de optimización (RLHF, DPO u otra) ni innovaciones técnicas concretas más allá de la propia base pi0.5.

## Capacidades

- Política robótica de manipulación diestra en escenarios de un solo brazo y bimanuales con un mismo modelo.
- Cobertura multi-tarea: las 42 combinaciones de tarea y mano del conjunto DexJoCo-X.
- Condicionamiento multimodal de visión y lenguaje propio de una política VLA (la model card no detalla modalidades concretas).
- Transferencia entre configuraciones de mano: el modelo se apoya en espacios de mano combinados izquierdo y derecho.
- Soporte de tool calling o function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de convergencia en investigación: la ejecución publicada sirve para estudiar cómo evoluciona el rendimiento entre 30.000 y 40.000 iteraciones antes de fijar la configuración definitiva de la tabla principal.
- Manipulación bimanual en entornos simulados: usar la misma política para tareas que coordinan dos brazos, evitando mantener un checkpoint independiente por configuración.
- Manipulación con un solo brazo con distintas manos: las 42 celdas permiten comparar el rendimiento del modelo con la mano derecha frente a la izquierda en las mismas tareas.
- Base para ajuste fino (fine-tuning): un checkpoint de 3,6 miles de millones de parámetros sobre pi0.5 puede servir como punto de partida adaptado a un conjunto de tareas propio.
- Referencia externa (baseline) para nuevas políticas: el rendimiento documentado de 732/2100 episodios facilita comparar arquitecturas o estrategias de entrenamiento alternativas en DexJoCo-X.
- Validación de pipelines de evaluación robótica: el archivo `eval/metrics.json` con resultados por celda permite verificar que un entorno de evaluación reproduce las métricas publicadas.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card corresponden a la ejecución de prueba de 40.000 iteraciones, con 50 episodios por celda, una ronda y semilla 42. No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la información disponible.

| Iteraciones | Un brazo | Bimanual | Total |
|---|---|---|---|
| 30.000 (tabla principal) | pendiente | pendiente | pendiente |
| 40.000 (esta ejecución de prueba) | 451/1050 (43,0 %) | 281/1050 (26,8 %) | 732/2100 (34,9 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia, un checkpoint de 3.616 millones de parámetros en precisión de 16 bits requiere del orden de 7-8 GB solo para los pesos, más el estado de la política y el cómputo de visión y lenguaje, aunque no se documenta el modo de inferencia real.
- GPUs recomendadas: no disponibles.
- Encaje en GPU de consumo: no documentado; el tamaño de pesos es compatible en principio con GPUs de consumo de gama alta, pero no hay confirmación del autor.
- Opciones de despliegue: el checkpoint sigue el formato LeRobot (`pretrained_model`) del ecosistema pi0.5 y distribuye pesos en safetensors. No se documenta soporte de vLLM, llama.cpp, Ollama u otros servidores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se identifican en la información proporcionada modelos comparables con datos verificables (ni pi0.5 base ni otras políticas VLA presentan cifras en este repositorio). Se indica "no disponible".

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexJoCo-X_combined_XL-VLA_pi05_full | 3.616.769.814 | no disponible | 732/2100 (34,9 %) en 42 celdas | no disponible | Hugging Face, 26 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint es explícitamente una ejecución de prueba de convergencia: la propia model card indica que no es un resultado de la tabla principal, que usa 30.000 iteraciones.
- Los resultados se han obtenido con una única semilla de entrenamiento (42), 50 episodios por celda y una sola ronda de evaluación, por lo que la varianza estadística es alta.
- El rendimiento en tareas bimanuales (26,8 %) es notablemente inferior al de un solo brazo (43,0 %).
- La licencia no está declarada: no debe asumirse uso comercial ni redistribución sin contactar con el autor.
- No hay información sobre sesgos, alucinación ni comportamiento fuera de distribución, aunque al tratarse de una política robótica el riesgo relevante es de fallo físico en manipulación real.
- No se documentan idiomas, contexto ni cuantizaciones, lo que dificulta planificar su integración en producción.
- El estado de la tabla principal a 30.000 iteraciones está pendiente según el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_combined_XL-VLA_pi05_full
- Espacio de mano combinado derecho: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_combined_right_full
- Espacio de mano combinado izquierdo: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_combined_left_full
