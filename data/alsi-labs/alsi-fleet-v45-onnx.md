# alsi-labs/alsi-fleet-v45-onnx

## Resumen

ALSI Fleet APEX v4.5 es un paquete de 15 políticas de control robótico certificadas, más 2 políticas adicionales de locomoción "Torture-DR", distribuidas en formato ONNX y desarrolladas por alsi-labs. No se trata de un modelo de lenguaje, sino de una colección de redes neuronales de pequeño tamaño entrenadas por refuerzo (reinforcement learning) para controlar 14 plataformas robóticas comerciales (humanoides Unitree G1, cuadrúpedos Unitree Go2, brazos Franka FR3, SO-101, drones, ROV submarinos, grúas, exoesqueletos, etc.) en 9 sectores industriales.

El valor fundamental del paquete es la portabilidad y la latencia: todas las políticas son ONNX de un solo hilo de CPU, con latencias p95 entre 0,0055 ms y 0,2727 ms, muy por debajo del objetivo de tiempo real de 0,50 ms. Además, se distribuyen con hashes SHA-256 versionados y protocolos de evaluación bloquedados ("60 protocolos inmutables"), lo que permite auditar de forma reproducible el rendimiento sim2real.

Es relevante ahora porque propone un sello de certificación auditable (APEX v4.5) con evaluación out-of-distribution (OOD) sellada y verificación entre cuatro motores de física (MuJoCo 4.2, Genesis 1.7, NVIDIA Newton MJWarp y Skild AI SolverSteel), un intento de estandarizar la validación de políticas robóticas antes de su despliegue en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política por refuerzo (reinforcement learning), exportada a ONNX; arquitectura interna concreta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (políticas de control sin ventana de contexto textual; observación de 103 dimensiones en el ejemplo de Unitree G1) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | inglés (metadatos del modelo); el modelo no procesa lenguaje natural |
| Licencia | Apache-2.0 (paquete); licencias por política: Apache-2.0, MIT y BSD-3-Clause (todas con uso comercial permitido) |
| Formato de pesos | ONNX |
| Tamaño del repo | 0,0 GB (según metadatos de Hugging Face) |
| Pipeline | reinforcement-learning |
| Latencia CPU determinista (OMP_NUM_THREADS=1) | 0,0055 ms a 0,2727 ms p95 según política |
| Número de políticas | 15 certificadas + 2 Torture-DR |
| Plataformas soportadas | 14 (Unitree G1 29-DoF, Unitree Go2 12-DoF, Franka FR3, ORCA Hand v2, SO-101, M1 drone, M2 dVRK, M3 vehículo autónomo, M4a ROV, M4b robot doméstico LiDAR, M5 cosechadora agrícola, M6 UR10e, M7 grúa torre, M8 exoesqueleto 6-DoF) |

## Arquitectura y entrenamiento

Cada política es una red neuronal entrenada mediante aprendizaje por refuerzo (RL) y exportada como grafo ONNX para inferencia determinista en CPU. La model card no documenta la arquitectura interna de las redes (número de capas, tipo de capa, parámetros), pero sí detalla el régimen de entrenamiento: las políticas Torture-DR v4.5 se entrenan con domain randomization agresiva frente a fallos de par del actuador del -20%, latencias estocásticas de 20-60 ms, fricción extrema hielo/caucho y cargas sorpresa del +40%, con semillas disjuntas [100001..104000].

La innovación técnica destacada es el proceso de certificación APEX v4.5: 60 protocolos inmutables bloqueados con SHA-256, verificación 100% en física real ("neq=0", sin soldaduras cinemáticas, sin teletransportes y sin poses privilegiadas de objetos expuestas al actor) y evaluación sellada OOD con intervalos de confianza de Wilson. Se reporta portabilidad entre cuatro motores de física (MuJoCo 4.2, Genesis 1.7, NVIDIA Newton MJWarp y Skild AI SolverSteel) con Unitree G1 verificado 40/40 (100,0%) zero-shot y obs0_diff = 0.0.

## Capacidades

- Control motor de cuerpo completo en tiempo real (locomoción, manipulación, locomoción-manipulación) para humanoides de 29 DoF y cuadrúpedos de 12 DoF.
- Manipulación diestra con mano de cinco dedos y sensibilidad táctil (ORCA Hand v2, matriz táctil 8x8) sobre brazo Franka FR3.
- Manipulación multi-tarea bimanual VLA sobre SO-101 con servos STS3215.
- Control de vehículos no aéreos: cuadricóptero 6-DOF resistente a ráfagas, ROV submarino 6-DOF frente a corrientes hidrodinámicas, vehículo de movilidad autónoma con evitación dinámica OOD.
- Navegación doméstica con LiDAR sin información privilegiada del entorno.
- Operaciones industriales específicas: ensamblaje force-compliant con UR10e, elevación anticbalanceo con grúa torre, cosecha agrícola con limitación de fuerza, robótica quirúrgica dVRK con precisión sub-milimétrica de RCM.
- Asistencia de marcha con exoesqueleto médico 6-DoF.
- Célula logística multi-AGV con tres AGV y manipulación multipaquete.
- Determinismo total en CPU de un solo hilo (configuración OMP_NUM_THREADS=1), apto para sistemas empotrados embarcados.
- No dispone de capacidades de lenguaje natural, visión generalista, tool calling ni razonamiento multi-paso: es exclusivamente control robótico.

## Casos de uso

- **Control de locomoción en humanoides Unitree G1**: la política `S02_G1_LOCO_APEX` (93,5% en OOD sellado) y la variante Torture-DR (95,2% nominal, 73,2% en tortura real) permiten pilotar el G1 en terrenos irregulares con 0,0171 ms p95 de latencia, integrándolas en un bucle de control de 1 kHz sin GPU.
- **Locomoción de cuadrúpedos Unitree Go2**: `S03_GO2_LOCO_APEX` logra 98,5% en 200 episodios OOD y 100/100 en la prueba de tortura nominal, con 0,0248 ms p95, apta para inspección industrial o patrullaje embarcado en la propia unidad.
- **Manipulación diestra con tacto**: `S05_FR3_ORCAHAND_INHAND` (90% OOD) permite tareas within-hand con sensor táctil 8x8 sobre Franka FR3, útil en laboratorios que investigan manipulación en mano con retroalimentación táctil.
- **Ensamblaje industrial force-compliant**: `S14_M6_UR10E_ASSEMBLY` (90% OOD, 0,0123 ms p95) encaja piezas con conformidad de fuerza sobre un UR10e sin controlador externo, al ejecutarse en la propia CPU del robot.
- **Robótica quirúrgica experimental**: `S09_M2_SURGICAL_DVRK` obtiene 100/100 con 0,0094 ms p95 y precisión sub-milimétrica de centro de movimiento remoto (RCM), adecuada como capa de asistencia en simuladores de dVRK.
- **Célula logística multi-AGV**: `S06_LOGISTICS_3AGV` coordina tres AGV y manipulación multipaquete (93% OOD) con latencia de 0,1843 ms p95, suficiente para un bucle de control descentralizado en almacén.
- **Inspección aérea resistente a ráfagas**: `S08_M1_DRONE` (100/100, 0,0117 ms p95) controla un cuadricóptero 6-DOF en condiciones de viento, pensado para inspecciones de estructuras.
- **Inspección submarina**: `S11_M4A_MARINE_ROV` (95% OOD) maneja corrientes hidrodinámicas en un ROV 6-DOF con 0,0305 ms p95, ideal para mantenimiento offshore.
- **Cosecha agrícola de precisión**: `S13_M5_AGRI_HARVESTER` (94% OOD) realiza recolección con limitación de fuerza para no dañar el producto, con 0,0148 ms p95.
- **Asistencia de marcha médica**: `S16_M8_EXOSKELETON` (100/200, es decir 100,0%, 0,0192 ms p95) controla un exoesqueleto 6-DoF portátil, con la ventaja de ejecutarse en CPU de bajo consumo.

## Benchmarks y rendimiento

Resultados declarados por el autor (métricas OOD selladas y latencia CPU determinista con OMP_NUM_THREADS=1):

| Suite | Plataforma | OOD sellado | CPU p50 / p95 (ms) |
|---|---|---|---|
| S01_P2B_G1_LOCOMANIP | Unitree G1 29-DoF | 175/200 (87,5%) | 0,2461 / 0,2727 |
| S02_G1_LOCO_APEX | Unitree G1 29-DoF | 187/200 (93,5%) | 0,0166 / 0,0171 |
| S03_GO2_LOCO_APEX | Unitree Go2 12-DoF | 197/200 (98,5%) | 0,0184 / 0,0248 |
| S05_FR3_ORCAHAND_INHAND | Franka FR3 + ORCA Hand v2 | 90/100 (90,0%) | 0,0378 / 0,0733 |
| S06_LOGISTICS_3AGV | FR3 + ORCA + 3 AGV | 93/100 (93,0%) | 0,0687 / 0,1843 |
| S07_SO101_VLA_MULTITASK | SO-101 bimanual | 88/100 (88,0%) | 0,0952 / 0,1016 |
| S08_M1_DRONE | Cuadricóptero 6-DOF | 100/100 (100,0%) | 0,0075 / 0,0117 |
| S09_M2_SURGICAL_DVRK | dVRK quirúrgico | 100/100 (100,0%) | 0,0083 / 0,0094 |
| S10_M3_AUTONOMY | Vehículo autónomo M3 | 100/100 (100,0%) | 0,0070 / 0,0082 |
| S11_M4A_MARINE_ROV | ROV submarino 6-DOF | 95/100 (95,0%) | 0,0059 / 0,0305 |
| S12_M4B_HOME_LIDAR | Robot doméstico LiDAR | 95/100 (95,0%) | 0,0467 / 0,0524 |
| S13_M5_AGRI_HARVESTER | Cosechadora M5 | 94/100 (94,0%) | 0,0101 / 0,0148 |
| S14_M6_UR10E_ASSEMBLY | UR10e industrial | 90/100 (90,0%) | 0,0112 / 0,0123 |
| S15_M7_TOWER_CRANE | Grúa torre M7 | 99/100 (99,0%) | 0,0055 / 0,0061 |
| S16_M8_EXOSKELETON | Exoesqueleto 6-DoF | 200/200 (100,0%) | 0,0117 / 0,0192 |
| Agregado | 15 políticas | 1.803/1.900 (94,9%; IC Wilson 95%: 93,8%-95,8%) | — |
| Torture-DR G1 | Unitree G1 29-DoF | 95,2% nominal (476/500) / 73,2% tortura real (+27,2 pp, p<0,05) | no disponible |
| Torture-DR Go2 | Unitree Go2 12-DoF | 100,0% nominal (500/500) / 89,2% tortura real (+15,4 pp, p<0,05) | no disponible |

No se han publicado benchmarks estandar de la categoría (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es de lenguaje. No se dispone de comparaciones con modelos alternativos de políticas robóticas en la información proporcionada.

## Requisitos de hardware

- **VRAM/CPU**: no requiere GPU; las políticas están diseñadas para inferencia ONNX en CPU de un solo hilo (`intra_op_num_threads = 1`, `inter_op_num_threads = 1`). El tamaño del repo se declara en 0,0 GB, lo que refleja que los pesos son del orden de kilobytes a pocos megabytes.
- **GPU recomendadas**: no disponibles ni necesarias; el perfil declarado es una única CPU determinista.
- **Consumer GPU**: el modelo cabe en cualquier sistema, incluidos SoC de robot, Raspberry Pi y microcontroladores con runtime ONNX completo.
- **Opciones de despliegue**: `onnxruntime` (incluido en el quickstart con `pip install onnxruntime numpy`), ejecución determinista en CPU; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- **Latencia**: 0,0055 ms a 0,2727 ms p95 según la política, siempre por debajo del objetivo de tiempo real de 0,50 ms.
- **Throughput**: no disponible; se puede inferir a partir de la latencia, pero no está declarado.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables de la misma categoría (políticas de control robótico certificadas en ONNX). Los únicos puntos de referencia presentes son las propias políticas del paquete entre sí (por ejemplo, S01 con 0,2727 ms p95 frente a S02 con 0,0171 ms p95).

| Modelo | Plataforma | Políticas | Latencia p95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ALSI Fleet APEX v4.5 (este paquete) | 14 plataformas | 15 + 2 Torture-DR | 0,0055-0,2727 ms | Apache-2.0 / MIT / BSD-3-Clause | ONNX en Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Techo de madurez (TRL 4.0)**: el propio autor indica que todas las métricas certificadas están limitadas a TRL 4.0 (física real multi-motor) hasta que se complete la validación hardware-in-the-loop en los robots físicos SO-101 y Unitree.
- **Casos límite declarados**: el Go2 logra 30/30 (100%) en tres motores, pero la model card documenta de forma transparente un caso de fracaso de 0/10 en la prueba con esfera/espuma; conviene revisar la versión completa del README para la descripción íntegra.
- **Alucinación**: no aplica en el sentido de LLM, pero sí existe riesgo de políticas que fallan fuera de la distribución de entrenamiento; los números OOD son los que hay que usar para evaluar fiabilidad.
- **Idioma y modalidad**: el paquete no procesa lenguaje natural ni visión generalista; el campo `language: en` es informativo.
- **Licencias**: todas las licencias son permisivas (Apache-2.0, MIT, BSD-3-Clause) y el autor declara "100% commercially cleared", pero algunas políticas combinan varias licencias (por ejemplo, `Apache-2.0 AND BSD-3-Clause` en S01, `MIT AND Apache-2.0 AND BSD-3-Clause` en S05 y S06), por lo que conviene revisar los términos acumulados antes de su uso comercial.
- **Repositorio prácticamente vacío**: 0 descargas y 0 "likes" en el momento de la consulta, con estado del repo en 0,0 GB; verificar la integridad de los archivos con el script de verificación SHA-256 antes de usarlos.
- **Verificación de hashes**: se recomienda ejecutar `python3 verify_onnx_quickstart.py` y comprobar los hashes publicados en la tabla de políticas; la cadena de certificación depende de los protocolos bloqueados del dataset benchmark asociado.
- **Producción**: no desplegar estas políticas en hardware real sin validación adicional HIL; las métricas son de simulación multi-motor y de bancos de pruebas de tortura controlados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alsi-labs/alsi-fleet-v45-onnx
- Dataset benchmark y protocolos bloqueados: https://huggingface.co/datasets/alsi-labs/alsi-apex-v45-benchmark
- Repositorio de auditoría abierta (MIT): https://github.com/alsi-labs/alsi-gauntlet-public
- Portal de verificación en vivo: https://certify.alsilabs.com
- Script de verificación: `verify_onnx_quickstart.py` (rapidstart local, 10 segundos, incluido en el repositorio)
- Motor de inferencia: `onnxruntime` (https://onnxruntime.ai)
