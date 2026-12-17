# mimikHF/so101-motion-planner-onnx

## Resumen

SO-101 Motion Planner (ONNX) es un planificador de movimiento para el brazo robótico SO-101 empaquetado como un único grafo ONNX por el autor mimikHF. No es una red neuronal entrenada: se trata de un algoritmo determinista y exacto de cinemática inversa resuelto mediante optimización sobre el modelo cinemático del brazo, escrito como operaciones ONNX (opset 17, float32). El grafo planifica una transferencia completa de un cubo en una sola llamada: agarre, elevación, transporte y colocación, eligiendo dentro del propio grafo la cara de agarre y el par de inclinaciones.

Su relevancia radica en que demuestra un caso poco habitual: un modelo de Hugging Face con 664 parámetros, ninguno aprendido de datos, y unas 22.264 operaciones, que sustituye a un planificador de referencia basado en SciPy y MuJoCo con latencias inferiores (27 ms por transferencia en CPU frente a 64-88 ms del planificador de referencia) y resultados bit-idénticos. El repositorio ocupa 0,0 GB según los metadatos de Hugging Face, aunque la model card indica que el grafo pesa 1,0 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX de operaciones deterministas (no es una red neuronal entrenada); cinemática directa e inversa por optimización Levenberg-Marquardt |
| Parametros totales | 664 (constantes del modelo cinemático y del planificador, ninguno aprendido) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica; entradas tensoriales de tamaño fijo) |
| Tipos de cuantizacion | No disponible; el grafo usa float32 (opset 17) |
| Idiomas soportados | No disponible (no aplica; no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17, float32, 1,0 MB) |

## Arquitectura y entrenamiento

El grafo implementa la cinemática directa de la cadena cinemática del SO-101 como operaciones tensoriales y resuelve la cinemática inversa con un número fijo de iteraciones de Levenberg-Marquardt: 20 desde la pose inicial y 12 desde el waypoint anterior, con el jacobiano de rotación exacto y los límites articulares impuestos. Todas las candidatas se evalúan en un único batch: 4 caras de agarre por cada par de inclinaciones (pick, place). El grafo selecciona la cara con menor giro de muñeca, aplica los tests de aceptación y elige el primer par de inclinaciones que planifica.

No hay entrenamiento ni datos de entrenamiento: los 664 parámetros son los offsets de eslabones, ejes articulares y límites articulares leídos del modelo MuJoCo del SO-101, más las constantes del planificador. El grafo está construido para el cubo de espuma real de 3,5 cm (GRASP_SIDE 0,0265 m). Las 22.264 operaciones provienen de 20 iteraciones desenrolladas del solver, 4 caras de agarre y 6 pares de inclinaciones.

## Capacidades

- Planificación completa de transferencia de cubo en una sola llamada: pick, lift, carry y place.
- Cinemática directa e inversa del brazo SO-101 con límites articulares impuestos.
- Selección automática de la cara de agarre con menor giro de muñeca entre 4 candidatas.
- Evaluación en batch de 6 pares de inclinaciones (pick, place) y selección del primero que planifica.
- Soporte de puntos de aproximación opcionales fuera de objetivo (approach y place_approach) controlados por flags.
- Salida de residuales (pos_err, rot_err) y de las constantes embebidas (consts) para verificar que el grafo coincide con la configuración del llamador.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Control de brazo robótico SO-101 en producción: el grafo recibe las articulaciones iniciales, la posición del cubo y el punto de colocación, y devuelve las 8 poses clave (Q) para ejecutar la transferencia completa en una sola inferencia de 27 ms en CPU.
- Integración en nodos mimOE KServe: la model card documenta que cada brazo lo sirve como `so101-planner` en su nodo mimOE y el nodo de habilidad lo invoca con `PLANNER=onnx`; verificado con 24/24 planes bit-idénticos respecto a ONNX Runtime directo.
- Sustitución del planificador de referencia SciPy/MuJoCo en lazos de control: reduce la latencia de 64-88 ms a 27 ms (p95 32 ms) en un AMD Ryzen AI Max+ 395, lo que permite replanificar con más frecuencia.
- Validación de configuración de célula: la salida `consts` permite al llamador comprobar que los parámetros cinemáticos embebidos coinciden con su propia configuración antes de ejecutar.
- Simulación y pruebas de banco: los tests de referencia cubren 1.500 posiciones de cubo (1.000 en el tablero, 300 lejanas, en borde o inalcanzables, 200 desde poses iniciales con jitter) con acuerdo 1500/1500 en veredicto y par de inclinaciones.
- Detección de objetivos inalcanzables: la salida `first` devuelve −1 cuando ningún par de inclinaciones planifica, y `ok` indica por par si es viable, útil para rechazar posiciones fuera del espacio de trabajo.
- Despliegue en hardware de bajo coste: al ser un grafo de 1,0 MB en float32 y ejecutarse en CPU, no requiere GPU ni aceleradores dedicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye, no obstante, verificaciones frente al planificador de referencia:

| Prueba | Resultado |
|---|---|
| 1.500 posiciones de cubo (veredicto y par de inclinaciones) | 1500/1500 de acuerdo |
| Diferencia articular frente a la referencia | Mediana 5e-7 rad, máxima 1,85e-3 rad |
| Posición del gripper frente a la referencia | Dentro de 0,03 mm |
| mimOE KServe (CPU, ONNX Runtime 1.23) | 24/24 planes bit-idénticos a onnxruntime directo |
| Latencia por transferencia (Ryzen AI Max+ 395, CPU) | 27 ms (p95 32 ms) frente a 64-88 ms de la referencia |
| Latencia en GPU (MIGraphX) | Aproximadamente 700 ms; correcto pero lento |

## Requisitos de hardware

- VRAM estimada: no aplica; el grafo pesa 1,0 MB y se ejecuta en CPU.
- GPU recomendadas: ninguna; la model card indica explícitamente que se ejecute en CPU. En GPU con MIGraphX es correcto pero tarda unos 700 ms porque el grafo son miles de pasos diminutos.
- Cabe en cualquier CPU consumer; el dato de referencia es un AMD Ryzen AI Max+ 395 con 27 ms por transferencia.
- Opciones de despliegue: ONNX Runtime 1.23 (proveedor de ejecución CPU) y mimOE KServe como servicio `so101-planner`.
- Latencia y throughput: 27 ms por transferencia completa (p95 32 ms) en CPU con el hardware citado.
- Restricción de precisión: usar float32 con ONNX Runtime 1.23, porque su proveedor de ejecución CPU no tiene `Cos` en float64.

## Comparativa con modelos similares

No hay modelos comparables publicados en la información disponible. La alternativa de referencia es el planificador SciPy de mínimos cuadrados acotados sobre el modelo MuJoCo del SO-101, que produce resultados equivalentes (acuerdo 1500/1500, diferencias articulares de mediana 5e-7 rad) pero con mayor latencia (64-88 ms frente a 27 ms).

## Limitaciones y advertencias

- No es un modelo aprendido: no generaliza a otros robots ni a otros objetos; el grafo está construido para el cubo de espuma de 3,5 cm (GRASP_SIDE 0,0265 m) y la cinemática del SO-101.
- Las constantes cinemáticas están embebidas en el grafo; si el brazo o su modelo MuJoCo cambian, hay que reexportar y verificar con la salida `consts`.
- Ejecutarlo en GPU es contraintuitivo: con MIGraphX tarda alrededor de 700 ms frente a 27 ms en CPU.
- Requiere float32 y ONNX Runtime 1.23; el proveedor CPU de esa versión no dispone de `Cos` en float64.
- No procesa lenguaje, imágenes ni audio; no tiene capacidades de razonamiento, código ni tool calling.
- Licencia Apache 2.0 con Copyright 2026 mimik; las constantes cinemáticas proceden del modelo MuJoCo del proyecto SO-ARM100 de The Robot Studio (Apache-2.0), por lo que las obligaciones de atribución de ambas fuentes aplican en uso comercial.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de 0,0 GB en los metadatos de Hugging Face, lo que puede indicar que el peso no está subido o que los metadatos no lo reflejan; conviene verificar la disponibilidad real de los ficheros antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/mimikHF/so101-motion-planner-onnx
- Proyecto SO-ARM100 (The Robot Studio): https://github.com/TheRobotStudio/SO-ARM100
- Repositorio roboarm101 (citado en la model card, sin URL directa): ficheros `sim/onnx_motion_planner.py`, `deploy/node/export-planner.sh` y `docs/dev/onnx-motion-planner.md`
