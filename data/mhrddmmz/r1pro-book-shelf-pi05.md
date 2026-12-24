# mhrddmmz/r1pro-book-shelf-pi05

## Resumen

`mhrddmmz/r1pro-book-shelf-pi05` es un repositorio de 18 ajustes finos completos (fine-tunes) del modelo de política robótica `lerobot/pi05_base` (commit `22c30e5b`) para la tarea "colocar el libro en el estante superior/inferior" sobre el robot Galaxea R1 Pro. Lo publica el usuario de Hugging Face `mhrddmmz` dentro de la librería LeRobot, con pipeline `robotics` y pesos en formato safetensors. El repositorio ocupa 298,4 GB y agrupa los experimentos de cuatro rondas controladas (R1 a R4) ejecutadas entre el 27 de noviembre y el 18 de diciembre de 2026.

El interés del repositorio no es un modelo único, sino el estudio sistemático de sim-to-real en políticas de imitación: compara entrenamiento solo con demostraciones reales, solo con simuladas y mezclas 50/50 y 20/80, con variaciones de iluminación, colores, clutter y desplazamientos espaciales. Según la model card, ningún modelo del repositorio se ha ejecutado todavía en el robot físico; toda la evaluación de bucle cerrado se realizó en Isaac Sim.

El brazo destacado es `arm_R4_real_sim_80_10k` (80 demostraciones reales + 720 simuladas de R4, 10 000 pasos de entrenamiento), que lidera la suma de cinco suites de sala fija con 85/168 inicios exitosos (55 en estante superior y 30 en inferior) y mantiene un error articular de 0,0435 rad en test real, comparable al baseline entrenado solo con datos reales (0,043 rad).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política robótica π0.5 de LeRobot (detalles internos de la arquitectura no disponibles en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin uso lingüístico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

Los 18 brazos parten del checkpoint base `lerobot/pi05_base` y se ajustan de forma completa (full fine-tune) para la tarea book-to-shelf del R1 Pro. El repositorio se organiza en cuatro rondas: R1 (del 27 de noviembre al 1 de diciembre, brazos `arm_A` a `arm_E`) con baseline solo real y demos simuladas de la sala original; R2 (5 de diciembre, brazos `arm_Dp`, `arm_Da`, `arm_Cp`, `arm_Ca_s0`, `arm_Ca_s1`) con demos simuladas de sala fija, planas y con un "look" aleatorio; R3 (15 de diciembre, brazos `arm_R3_*`) con escalado limpio 3× de la distribución de sala fija de R2 y apariencias realistas sin clutter; y R4 (16 de diciembre, brazos `arm_R4_*`) con diseños remuestreados (hull-resampled) sobre las 11 grabaciones inferiores y 33 superiores de entrenamiento, 50 % de clutter disjunto en mesa y 720 episodios (plano + 2 apariencias realistas por movimiento), incluido un brazo de 10 000 pasos.

Los brazos sim-only (`arm_D`, `arm_E`, `arm_Dp`, `arm_Da`, `arm_R3_sim_plain`, `arm_R3_sim`, `arm_R4_sim`) usan datos de `Roboresearch/r1pro-sim-demonstrations` en el commit `81e6bcb`, carpeta `book_to_shelf_v35_looks_200` (100 trayectorias, 50 superiores y 50 inferiores; episodios pares planos, impares con una apariencia aleatoria). Los brazos con datos reales usan 80 demostraciones reales. El "real-test joint error" se mide como error de acción sobre 10 grabaciones reales reservadas con trozos de 50 pasos (media de 3 semillas en R3 y R4); la model card advierte explícitamente de que no es éxito de tarea: los brazos A y B empatan en ese error y difieren entre 0 y 13 en bucle cerrado.

## Capacidades

- Ejecución de una política visuomotora de manipulación robótica para la tarea "colocar el libro en el estante superior o inferior" con el robot Galaxea R1 Pro.
- Generalización evaluada a cambio de iluminación (condiciones oscuras, brillo ~52), cambio de colores de mesa y cubierta, clutter en mesa (taza, caja y botella no vistos) y desplazamientos espaciales de hasta ±5 cm y ±0,2 rad.
- Evaluación en bucle cerrado dentro de Isaac Sim con una sola tentativa por inicio y presupuesto de 90 s; éxito = libro liberado y estable sobre la tabla solicitada durante 2 s.
- Dos variantes de destino por episodio: estante superior (U) e inferior (L).
- Mezcla configurable de datos reales y simulados (solo sim, 50/50, 20/80).
- No son capacidades del modelo: generación de texto, visión general, código, matemáticas, tool calling, agentes o multilingüismo.

## Casos de uso

- Implantación directa en el robot físico R1 Pro: los brazos con error articular de ~0,043 rad (`arm_A`, `arm_B`, `arm_C`, `arm_R2_real+sim`, `arm_R3_real_sim_*`, `arm_R4_real_sim_*`) son candidatos para transferir a hardware real, ya que reproducen de cerca el comportamiento de las demostraciones reales; el autor indica que ninguno se ha probado aún en el robot físico.
- Estudio académico de sim-to-real: comparar las cuatro rondas permite aislar el efecto de la fidelidad visual (sala original frente a sala fija, apariencias realistas frente a oscuras) y del escalado de datos (100 frente a 500 frente a 720 episodios) sobre la tasa de éxito en bucle cerrado.
- Planificación de presupuesto de datos reales: comparar `arm_A` (80 reales), `arm_R4_real_sim_80` (20 % real) y `arm_R4_real_sim_80_10k` (20 % real, 10 000 pasos) informa de si megustan más pasos de entrenamiento que más datos físicos, dado que el brazo de 10 000 pasos es el que más sube (85/168 frente a 41/168 de su gemelo de 5 000).
- Validación de políticas en simulación antes de riesgo en hardware: el pipeline uno-de-cada-ciento en Isaac Sim con 168 inicios (5 suites) y cero errores de infraestructura en 1 344 ensayos R3+R4 sirve como banco de pruebas reproducible para seleccionar un brazo antes de arriesgar hardware.
- Robustez ante perturbaciones de entorno: los brazos R3 y R4 están diseñados para medir resistencia a clutter no visto, cambios de iluminación y desplazamientos de ±5 cm; aptos para laboratorios que instalan cámaras y mesas con variabilidad real.
- Reproducibilidad y trazabilidad de experimentos: los identificadores de grupo, semillas y commits de datos permiten reproducir exactamente pares como `D'p`/`D'a` (mismos frames, distinto render) o `Ca_s0`/`Ca_s1` (mismos datos, semilla distinta).

## Benchmarks y rendimiento

Resultados de bucle cerrado en Isaac Sim extraídos de la model card (una tentativa por inicio; total de 168 inicios en 5 suites de sala fija, con 0 errores de infraestructura en 1 344 ensayos R3+R4):

| Brazo | Éxito total /168 | Real-test joint error (rad) |
|---|---:|---:|
| `R4-real+sim-80-10k` | 85 (55U / 30L) | 0,04350 |
| `R3-sim` | 80 | 0,19560 |
| `R2-sim` | 69 | 0,19658 |
| `R3-real+sim-50` | 59 | 0,04380 |
| `R2-real+sim` | 47 | 0,04362 |
| `R4-real+sim-80` | 41 | 0,04590 |

Diferencias de significación reportadas: `R4-real+sim-80-10k` frente a `R2-real+sim`, p < 0,0001; frente a `R3-real+sim-50`, p = 0,0029; frente a `R4-real+sim-80`, p < 0,0001; frente a `R2-sim`, p = 0,052.

Sub-suite de sala fija por brazo (unidades de éxito, base de cada test indicada por la model card):

| Brazo | Comprobación /24 | Apariencias oscuras /24 | Apariencias realistas /24 | Grabaciones no vistas /48 | Clutter /24 | Desplazamientos amplios /48 |
|---|---:|---:|---:|---:|---:|---:|
| `arm_A` (R1-real) | 1 | 2 | – | – | – | – |
| `arm_B` (R1-real+sim-superior) | 6 | 3 | – | 11 | 5 | 12 |
| `arm_C` (R1-real+sim) | 5 | 1 | – | – | – | – |
| `arm_D` (R1-sim) | 8 | 3 | – | 14 | 6 | 12 |
| `arm_E` (R1-sim-180) | 5 | 2 | – | – | – | – |
| `arm_Dp` (R2-sim) | 14 | 5 | 8 | 20 | 8 | 19 |
| `arm_Da` (R2-sim-looks) | 12 | 5 | – | – | – | – |
| `arm_Cp` (R2-real+sim) | 6 | 6 | 7 | 15 | 7 | 12 |
| `arm_Ca_s0` | 4 | 7 | – | – | – | – |
| `arm_Ca_s1` | 8 | 3 | – | – | – | – |
| `arm_R3_sim_plain` | 10 | – | 12 | 7 | 8 | 26 |
| `arm_R3_sim` | 13 | – | 13 | 17 | 10 | 27 |
| `arm_R3_real_sim_50` | 10 | – | 12 | 10 | 7 | 20 |
| `arm_R3_real_sim_80` | 11 | – | 6 | 12 | 8 | 19 |
| `arm_R4_sim` | 8 | – | 9 | 12 | 7 | 17 |
| `arm_R4_real_sim_50` | 5 | – | 5 | 5 | 3 | 12 |
| `arm_R4_real_sim_80` | 5 | – | 8 | 5 | 8 | 15 |
| `arm_R4_real_sim_80_10k` | 14 | – | 13 | 24 | 12 | 22 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, por no ser aplicables a este modelo.

## Requisitos de hardware

- El repositorio entero pesa 298,4 GB; cada brazo contiene un oberture completo (full fine-tune) de `pi05_base`, por lo que descargar un brazo individual requiere un tamaño inferior pero no cuantificado en la información disponible.
- VRAM estimada para inferencia: no disponible. La model card no reporta requisitos de memoria.
- GPU recomendada: no disponible. El consumo está condicionado por la política π0.5 base y no se documenta en la ficha.
- Despliegue en tiempo real sobre el Galaxea R1 Pro: no verificado. Según el autor, ningún brazo ha sido ejecutado en el robot físico; las medidas de bucle cerrado se hicieron en Isaac Sim.
- Infraestructura de evaluación usada: Isaac Sim (del 27 de noviembre al 18 de diciembre de 2026), una tentativa por inicio.
- Opciones de despliegue documentadas: librería `lerobot` (formato safetensors, pipeline `robotics`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, irrelevantes para un modelo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base / origen | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mhrddmmz/r1pro-book-shelf-pi05` | `lerobot/pi05_base` @ `22c30e5b` | no disponible | no disponible | 85/168 éxito en 5 suites (brazo R4 10k) | no disponible | Hugging Face (repo 298,4 GB) |
| `lerobot/pi05_base` | modelo base de política π0.5 para LeRobot | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| `Roboresearch/r1pro-sim-demonstrations` (datos, no modelo) | dataset de demostraciones simuladas R1 Pro (commit `81e6bcb`) | no aplica | no aplica | 720 episodios R4 usados por este repo | no disponible | Hugging Face |
| Alternativas de política generalista (π0, SmolVLA, otros fine-tunes LeRobot) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han detectado en la información proporcionada otros modelos comparables con la misma tarea (book-to-shelf en Galaxea R1 Pro) y datos de bucle cerrado publicados.

## Limitaciones y advertencias

- Ningún brazo se ha ejecutado todavía en el robot físico Galaxea R1 Pro: los resultados son 8 simulaciones en Isaac Sim, no validados en hardware.
- El "real-test joint error" (~0,043 rad para brazos con real, ~0,19–0,20 rad para sim-only) no es éxito de tarea; la model card advierte de que dos brazos pueden empatar en error articular y diferir enormemente en bucle cerrado (A frente a B: error 0,04316 frente a 0,04317; 0 frente a 13 inicios exitosos).
- Las evaluaciones usan una sola tentativa por inicio y bases pequeñas (24, 48 o 168 inicios); diferencias cercanas (entre R2-sim 69, R3-sim 80 y R4 10k 85) pueden no ser significativas.
- Solo se evaluó la tarea "book-to-shelf" del R1 Pro; el modelo no es un asistente de lenguaje ni un modelo generalista.
- Licencia no disponible: debe consultarse con el autor antes de cualquier uso comercial o de redistribución de pesos.
- Idiomas no aplicables. Sesgos asociados a la distribución de apariencias de mesa, cubierta y luz de los datos de entrenamiento; el rendimiento cae en condiciones de clutter no vistas (por ejemplo, `arm_R4_real_sim_50` baja a 3/24 en clutter).
- El tamaño del repositorio (298,4 GB) hace costosa la descarga y la gestión de versiones; conviene descargar brazos individuales en lugar del repositorio completo.
- No hay datos de latencia, throughput ni requisitos de VRAM; la viabilidad de inferencia en tiempo real sobre el robot no está documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mhrddmmz/r1pro-book-shelf-pi05
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de demostraciones simuladas: https://huggingface.co/datasets/Roboresearch/r1pro-sim-demonstrations
- Librería LeRobot: https://github.com/huggingface/lerobot
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información proporcionada.
