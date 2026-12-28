# mhrddmmz/r1pro-book-shelf-pi05

## Resumen
`mhrddmmz/r1pro-book-shelf-pi05` es una coleccion de veinte ajustes finos completos de `lerobot/pi05_base` (commit `22c30e5b`) orientados a la tarea robotica "colocar el libro en el estante superior o inferior" sobre el robot Galaxea R1 Pro. El autor, `mhrddmmz`, publica variantes que comparan politicas entrenadas solo con datos reales, solo con simulacion y con mezclas real+simulacion, organizadas en cuatro rondas controladas (R1 a R4) mas un control de escalado de pasos de SFT (M0) a 10k, 15k y 20k.

El modelo emplea la arquitectura pi05 de LeRobot orientada a politicas de actuacion (vision-language-action), derivada de `lerobot/pi05_base`, y se distribuye como un repositorio de 331,5 GB en formato safetensors compatible con la libreria LeRobot, etiqueta de pipeline `robotics`. Su relevancia ahora radica en que documenta de forma cuantitativa, con 1.344 ensayos cerrados en cinco baterias de evaluacion, el efecto de la mezcla sim-to-real y de los pasos de ajuste supervisado sobre la tasa de exito y el error articular, un protocolo que sirve a investigadores y equipos de robotica de manipulacion que quieran reproducir o superar esas cifras.

No obstante, ningun modelo del repositorio se ha ejecutado todavia en el robot fisico; todas las evaluaciones provienen de un entorno simulado (`brown_v34c`, `brown_v35f`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | politica pi05 basada en transformador vision-language-action, heredada de `lerobot/pi05_base` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio LeRobot, 331,5 GB) |

Detalles adicionales del repositorio: identificador `mhrddmmz/r1pro-book-shelf-pi05`, autor `mhrddmmz`, creado el 27 de noviembre de 2026, actualizado el 27 de diciembre de 2026, 0 descargas y 0 likes. Libreria `lerobot`, etiquetas `lerobot`, `safetensors`, `pi05`, `r1pro`, `book-to-shelf`, `sim-to-real`, `closed-loop-evaluation-handoff`, `robotics`.

## Arquitectura y entrenamiento
Se trata de politicas de manipulacion entrenadas como ajustes finos completos de `lerobot/pi05_base` (@ `22c30e5b`), es decir, la familia pi0.5 de LeRobot adaptada a control robotico de extremo a extremo a partir de observaciones visuales y el estado del robot. El repositorio agrupa veinte variantes entrenadas en cuatro rondas controladas:

- **R1 (27 de noviembre a 1 de diciembre)**: `arm_A` a `arm_E`, con linea base solo real (80 demos reales), demos simuladas de habitacion original y mezclas 50/50.
- **R2 (5 de diciembre)**: `arm_Dp` a `arm_Ca_s1`, con demos simuladas de habitacion fija, planas y con una "vista aleatoria" por movimiento, ademas de mezclas real+sim.
- **R3 (15 de diciembre)**: `arm_R3_*`, escalado triple de la distribucion de habitacion fija de R2 (250 y 500 episodios simulados, 5k pasos).
- **R4 (16 de diciembre)**: `arm_R4_*`, disposiciones remuestreadas de "hull ancho" sobre las 11 grabaciones inferiores y 33 superiores de entrenamiento, con 50 % de desorden de mesa disjunto y vistas planas mas dos vistas realistas por movimiento (720 episodios). Incluye controles de escalado SFT a 10k, 15k y 20k pasos (M0).
- **M0**: `arm_R4_real_sim_80_10k`, `arm_R4_real_sim_80_15k` y `arm_R4_real_sim_80_20k`, con 80 demo reales + 720 simuladas (20 % real / 80 % sim).

Los datos simulados provienen de `Roboresearch/r1pro-sim-demonstrations` @ `81e6bcb`, carpeta `book_to_shelf_v35_looks_200` (100 trayectorias, 50 superiores y 50 inferiores; episodios pares planos, impares con una vista aleatoria). No se informa en la model card de numero total de tokens, composicion detallada del dataset real, ni uso de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades
- Ejecucion de politicas de manipulacion robotica para la tarea "colocar el libro en el estante superior o inferior" con el robot Galaxea R1 Pro.
- Control de brazos con precision articular (error conjunto en test real de 0,04269 a 0,20043 rad segun variante).
- Generalizacion a condiciones visuales no vistas durante el entrenamiento: iluminacion oscura (~52 de brillo), colores realistas de cubierta, mesa y luz (116-127 frente a ~127 real), desorden en la mesa y desplazamientos mas amplios (±5 cm y ±0,2 rad).
- Evaluacion en bucle cerrado sobre arranques no vistos (48 arranques alrededor de grabaciones de validacion y test con 0 solapamiento).
- Capacidad de transferencia sim-to-real documentada de forma cuantitativa, aunque sin ejecucion en el robot fisico.
- No disponible: soporte de tool calling, razonamiento multietapa, capacidades multilingues, vision generativa de proposito general, audio o modo de pensamiento.

## Casos de uso
- **Evaluacion comparativa de estrategias sim-to-real**: usar las veinte variantes como linea base reproducible para comparar politicas entrenadas solo con datos reales frente a mezclas 20/80 o 50/50, midiendo exito en las cinco baterias de evaluacion (original, fija, iluminacion oscura, vistas realistas, desorden y desplazamientos).
- **Estudio de escalado de pasos SFT en politicas robotica**: los controles M0 a 10k, 15k y 20k permiten analizar el compromiso entre pasos de entrenamiento y tasa de exito; la variante de 10k lidera la suma de cinco baterias en habitacion fija con 85/168, mientras la de 20k obtiene el mejor error articular real (0,04269 rad) y 30/48 en grabaciones no vistas.
- **Transferencia de politicas de manipulacion antes de despliegue fisico**: usar `arm_R4_real_sim_80_20k` o `arm_R4_real_sim_80_10k` como candidatos para validacion en el robot R1 Pro real, dado que ninguna variante se ha probado aun en hardware y estas combinan bajo error articular con buen exito en condiciones ampliadas.
- **Robustez visual para robots de laboratorio**: entrenar o validar con variantes que toleran iluminacion oscura (~52 de brillo) y cambios de color de cubierta, mesa y luz, utiles en entornos donde las condiciones de camara no estan controladas.
- **Manipulacion con desorden**: escenarios con un objeto no visto (taza, caja y botella) en la mesa; se documentan metricas de exito con menos de 2 cm de movimiento del desorden, lo que permite filtraje estricto o permisivo para despliegue con entornos por limpiar.
- **Investigacion en LeRobot y pi05**: emplear las carpetas del repositorio como referencia para inicializar o ajustar otras tareas de manipulacion sobre `lerobot/pi05_base`, reutilizando el protocolo de evaluacion de 168 arranques en cinco baterias sin errores de infraestructura.

## Benchmarks y rendimiento
La model card no aporta un conjunto de benchmarks genericos (MMLU, HumanEval, GSM8K). Aporta, en cambio, resultados de evaluacion cerrada de la tarea robotica. Se resumen las variantes con mejores cifras documentadas junto a sus controles.

Evaluacion en sala fija (5 baterias, 168 arranques por variante; exito = libro liberado y estable en el tablero solicitado durante 2 s en un maximo de 90 s):

| Variante | Exito sala fija (/168) | Grabaciones no vistas (/48) | Desorden (/24) | Desplazamientos (/48) | Error articular real-test (rad) |
|---|---:|---:|---:|---:|---:|
| `arm_R4_real_sim_80_10k` | 85 (55U/30L) | 24 (13U/11L) | 12 (8U/4L; 11 limpios) | 22 (16U/6L) | 0,04355 |
| `arm_R4_real_sim_80_15k` | no disponible en el extracto | 31 (18U/13L) | 9 (6U/3L; 8 limpios) | 25 (17U/8L) | 0,04360 |
| `arm_R4_real_sim_80_20k` | no disponible en el extracto | 30 (10U/20L) | 14 (10U/4L; 12 limpios) | 27 (17U/10L) | 0,04269 |
| `arm_R3_sim` | 80 | 17 (15U/2L) | 10 | 27 | 0,19560 |
| `arm_R2_real_sim` | 47 | no disponible en el extracto | no disponible | no disponible | 0,04362 |
| `arm_R3_real_sim_50` | 59 | 10 (7U/3L) | 7 | 20 | 0,04380 |
| `arm_R2_sim` | 69 | 20 (18U/2L) | 8 | 19 | 0,19658 |
| `arm_R1_real` | referencia | no disponible | no disponible | no disponible | 0,04316 |

Notas comparativas de la model card: `R4-real+sim-80-10k` supera a `R2-real+sim` (47/168, p < 0,0001), `R3-real+sim-50` (59/168, p = 0,0029), su gemela de 5k `R4-real+sim-80` (41/168, p < 0,0001) y a `R2-sim` (69/168, p = 0,052), y supera por margen estrecho a `R3-sim` (80/168). Las variantes `D`, `E`, `D'p`, `D'a`, `R3-sim-plain`, `R3-sim` y `R4-sim` se ajustaron solo con demos simuladas y nunca vieron datos reales.

## Requisitos de hardware
- **VRAM estimada para inferencia**: no disponible en la informacion proporcionada; el repositorio ocupa 331,5 GB en total, pero incluye veinte variantes, por lo que el tamano de un unico punto de control no se documenta.
- **GPU recomendadas**: no disponible; no se especifica hardware de referencia ni precision de pesos.
- **Viabilidad en GPU de consumo**: no disponible; no se indica que las variantes quepan en una RTX 4090 u otra GPU de consumo.
- **Opciones de despliegue**: la libreria declarada es `lerobot`, con pesos en `safetensors`; no se documenta soporte explicito de vLLM, llama.cpp, Ollama o TGI, que de todos modos estan orientados a modelos de lenguaje.
- **Latencia y throughput**: no disponibles; solo se informa de la duracion maxima de exito por episodio (90 s) y de una condicion de estabilidad de 2 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mhrddmmz/r1pro-book-shelf-pi05` | no disponible | no disponible | hasta 85/168 en sala fija y 31/48 en no vistas (mejores variantes) | no disponible | Hugging Face, repo LeRobot 331,5 GB |
| `lerobot/pi05_base` | no disponible | no disponible | linea base de la que parten todos los ajustes; sin cifras de esta tarea | no disponible | Hugging Face |
| `Roboresearch/r1pro-sim-demonstrations` @ `81e6bcb` | no aplica (dataset) | no aplica | datos simulados de entrenamiento (100 trayectorias en v35) | no disponible | Hugging Face |

No se han documentado otros modelos comparables en la informacion proporcionada; las cifras anteriores deben interpretarse con cautela porque la linea base `lerobot/pi05_base` y el dataset no tienen metricas de la tarea publicadas en este extracto.

## Limitaciones y advertencias
- **Sin validacion fisica**: ningun modelo del repositorio se ha ejecutado en el robot R1 Pro real; todas las tasas de exito proceden de simulacion (`brown_v34c` y `brown_v35f`), por lo que el rendimiento real puede diferir.
- **Exito modesto**: incluso la mejor variante alcanza 85 de 168 arranques en la suma de baterias en sala fija, y las variantes solo simuladas muestran errores articulares real-test de ~0,19 a ~0,20 rad frente a ~0,043 de las mezclas con datos reales.
- **Variabilidad por pasos de entrenamiento**: mas pasos no implica mas exito en todas las baterias; la variante de 20k mejora el error articular y las grabaciones superiores no vistas, pero puede caer en otras baterias respecto a 10k o 15k.
- **Licencia no disponible**: no se especifica licencia en la informacion, por lo que no puede asumirse su uso comercial sin confirmacion del autor.
- **Idiomas y sesgos**: no aplica en sentido convencional; no obstante, no se documentan analisis de sesgos visuales ni robustez fuero de las condiciones simuladas probadas.
- **Riesgo de alucinacion**: no aplica como en modelos de lenguaje, si bien una politica que falle puede emitir acciones inseguras; no se documentan paradas de seguridad ni limites de fuerza.
- **Gran tamano de repositorio**: 331,5 GB y veinte variantes en carpetas; la gestion de almacenamiento y la seleccion de una unica variante de ~16-17 GB equivalente no estan documentadas.
- **Idiomas soportados**: no disponible; el modelo no se orienta a texto multilingue.

## Enlaces
- [Hugging Face: mhrddmmz/r1pro-book-shelf-pi05](https://huggingface.co/mhrddmmz/r1pro-book-shelf-pi05)
- Modelo base: [lerobot/pi05_base](https://huggingface.co/lerobot/pi05_base) (commit `22c30e5b`)
- Dataset de simulacion: `Roboresearch/r1pro-sim-demonstrations` @ `81e6bcb`, carpeta `book_to_shelf_v35_looks_200` (sin URL directa en la informacion proporcionada)
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos.
