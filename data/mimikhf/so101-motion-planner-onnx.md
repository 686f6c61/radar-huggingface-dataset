# mimikHF/so101-motion-planner-onnx

## Resumen

SO-101 Motion Planner (ONNX) es un planificador de movimiento para el brazo robótico SO-101, empaquetado como un único grafo ONNX por el autor mimikHF dentro del showcase mimik mimOE RoboPro. No es una red neuronal entrenada: es un algoritmo determinista y exacto que resuelve cinemática inversa mediante optimización sobre el modelo cinemático del SO-101 y planifica una transferencia completa de un cubo (pick, lift, carry y place) en una sola llamada, eligiendo dentro del grafo la cara de agarre y el par de inclinaciones.

El grafo contiene 664 parámetros (ninguno aprendido: offsets de eslabones, ejes y límites articulares leídos del modelo MuJoCo del SO-101 más las constantes del planificador) y unas 22.264 operaciones en opset 17 y float32, con un tamaño de 1,0 MB. Es, por tanto, un modelo intensivo en cómputo y muy ligero en parámetros, pensado para ejecutarse embebido en el nodo de cada brazo robótico.

El repositorio incluye un segundo grafo, `so101-midair-pick.onnx` (0,6 MB), que planifica un agarre en el aire para entregas entre dos brazos. Ambos grafos están verificados frente a un planificador de referencia (SciPy con mínimos cuadrados acotados sobre el modelo MuJoCo) con coincidencia total en 1.500 posiciones de cubo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX determinista (cinemática directa + cinemática inversa por Levenberg-Marquardt desenrollado); no es una red entrenada |
| Parametros totales | 664 (ninguno aprendido) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; el grafo está en float32 |
| Idiomas soportados | No aplica |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17, float32); 1,0 MB el planificador de movimiento y 0,6 MB el de pickup en el aire |

## Arquitectura y entrenamiento

El grafo implementa la cinemática directa de la cadena del SO-101 como operaciones tensoriales y resuelve la cinemática inversa con un número fijo de iteraciones de Levenberg-Marquardt (20 desde la pose inicial y 12 desde el waypoint anterior), usando el jacobiano de rotación exacto y respetando los límites articulares. Todas las candidatas se evalúan en un único batch: las 4 caras de agarre por cada par (pick, place) de inclinaciones; el grafo selecciona la cara con menor roll de muñeca, aplica los tests de aceptación y elige el primer par de inclinaciones que planifica.

El grafo de movimiento produce 8 poses clave por par con sus residuos de posición y rotación, y está construido para el cubo de espuma real de 3,5 cm (`GRASP_SIDE` 0,0265 m). El segundo grafo, `so101-midair-pick.onnx`, reutiliza la misma cinemática y añade la lógica de pickup: cara de agarre más cercana a 90°, y poses above, grasp y lift, eligiendo la primera inclinación que planifica. No hay datos de entrenamiento ni RLHF/DPO: todo el contenido es algorítmico y determinista.

## Capacidades

- Planificación completa de transferencia de cubo (pick, lift, carry, place) en una sola llamada al grafo.
- Cinemática inversa con límites articulares aplicados y jacobiano de rotación exacto.
- Evaluación en batch de 4 caras de agarre y todos los pares de inclinaciones (pick, place).
- Selección automática de la cara de agarre con menor roll de muñeca y del primer par de inclinaciones válido.
- Test de aceptación y salida explícita de alcanzabilidad (`ok`, `first`, con −1 para inalcanzable).
- Residuos de posición y rotación por pose clave (`pos_err`, `rot_err`).
- Exportación de todas las constantes internas (`consts`) para que el llamante verifique que coinciden con su setup.
- Planificación de pickup en el aire para entrega entre dos brazos (`so101-midair-pick.onnx`).
- Ejecución determinista y bit-idéntica entre onnxruntime directo y mimOE KServe (24/24 planes verificados).

## Casos de uso

- Control de brazo SO-101 en producción: el nodo del brazo sirve el grafo como `so101-planner` y la skill lo invoca con `PLANNER=onnx`, obteniendo las 8 poses clave de la transferencia en una única llamada sin dependencias de Python.
- Automatización de picking y placing en célula robotizada: el grafo planifica pick, lift, carry y place para posiciones dadas del cubo y del punto de destino, con selección automática de la cara de agarre y la inclinación.
- Entrega entre dos brazos (hand-over en el aire): el segundo grafo planifica el agarre superficial con presentación del cubo al otro brazo, con poses above, grasp y lift.
- Integración en pipelines CI de robótica: al ser un grafo ONNX de 1 MB y 664 parámetros, se puede versionar, validar y desplegar como cualquier artefacto; la salida `consts` permite comprobar que las constantes cinemáticas coinciden con el modelo MuJoCo del robot.
- Simulación y validación offline: los residuos `pos_err` y `rot_err` y el flag `ok` permiten filtrar poses inalcanzables antes de enviar comandos al hardware.
- Prototipado rápido con onnxruntime: no requiere entrenamiento ni GPU; el coste computacional es de ~22.264 operaciones por llamada, adecuado para portátil o nodo edge.
- Verificación de calibración: comparar `consts` con las constantes del modelo SO-101 en MuJoCo permite detectar desalineaciones entre el firmware del brazo y el planificador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Sí se documentan pruebas de equivalencia funcional con el planificador de referencia (SciPy bounded least squares sobre el modelo MuJoCo):

| Prueba | Resultado |
|---|---|
| 1.500 posiciones de cubo (1.000 en el tablero, 300 lejanas, de borde o inalcanzables, 200 con poses iniciales con jitter) | Veredicto de planificabilidad y par de inclinación coinciden en 1500/1500 |
| Diferencia articular frente a la referencia | Mediana 5e-7 rad; máximo 1,85e-3 rad |
| Posición del gripper frente a la referencia | Dentro de 0,03 mm |
| Planes bit-idénticos vía mimOE KServe frente a onnxruntime directo | 24/24 |
| `so101-midair-pick.onnx` frente a la referencia | Coincide en 1500/1500 posiciones de cubo |
| Hash del segundo grafo | sha256 `68a0edd59c4160010c6e9594971f62b2d93d7cebfa111b176a2e4bb8885e527a` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el grafo es de 1,0 MB en float32 y la carga del planificador de movimiento cabe en cualquier nodo con onnxruntime. No se publican requisitos de memoria.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecutarse en CPU con onnxruntime o en el nodo mimOE de cada brazo.
- Si cabe en consumer GPU: sí, en cualquier GPU consumer o incluso en CPU, dado el tamaño del grafo (664 parámetros y ~22.264 operaciones).
- Opciones de despliegue: onnxruntime 1.23 (obligatorio, su execution provider de CPU no tiene `Cos` en float64), mimOE KServe en el nodo del brazo, y exportación del grafo mediante `deploy/node/export-planner.sh`.
- Latencia y throughput estimados: no disponibles como cifras absolutas; la model card indica que los tiempos coinciden con los del planificador de referencia en las 1.500 posiciones de prueba.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de planificación de movimiento para el SO-101 empaquetados como grafo ONNX. Como referencia funcional del propio autor se cita el planificador de referencia (SciPy bounded least squares sobre el modelo MuJoCo), respecto al cual se verifica la equivalencia.

## Limitaciones y advertencias

- No es una red entrenada: no generaliza a objetos ni robots distintos del SO-101; las constantes cinemáticas están horneadas en el grafo y el cubo asumido es el de espuma de 3,5 cm (`GRASP_SIDE` 0,0265 m).
- Restricción de runtime: debe usarse float32 con ONNX Runtime 1.23, porque su execution provider de CPU no dispone de `Cos` en float64.
- Los inputs `approach`, `place_approach` y `flags` son entradas fijas a cero mantenidas por estabilidad de la firma del grafo; cambiar su significado exigiría reexportar el grafo.
- Verificación limitada a la referencia y a 1.500 posiciones de cubo; no hay métricas de robustez frente a errores de calibración del hardware real.
- No se han publicado datos de sesgos ni de alucinación en el sentido habitual de modelos de lenguaje, pero sí hay riesgo de que la salida quede inválida si las constantes del robot real no coinciden con las del modelo MuJoCo: se recomienda comparar `consts` antes de operar.
- Licencia Apache-2.0, permisiva para uso comercial; las constantes cinemáticas proceden del proyecto SO-ARM100 de The Robot Studio (Apache-2.0) y se incluye NOTICE con copyright 2026 mimik.
- El repositorio figura con 0 descargas y 0 likes y ocupa 0,0 GB (el tamaño de los grafos es 1,0 MB y 0,6 MB según la model card); no hay indicación de soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mimikHF/so101-motion-planner-onnx
- Proyecto SO-ARM100 (The Robot Studio): https://github.com/TheRobotStudio/SO-ARM100
- Repositorio del showcase RoboPro (rutas `arm/planning/onnx_motion_planner.py` y `deploy/node/export-planner.sh`): no disponible como enlace directo en la información proporcionada.
