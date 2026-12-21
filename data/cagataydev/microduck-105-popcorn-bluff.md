# cagataydev/microduck-105-popcorn-bluff

## Resumen

Microduck-105-popcorn-bluff es una política de control entrenada con aprendizaje por refuerzo (PPO) para un robot bípedo de pequeño tamaño denominado "Duck the Mini", desarrollado por el usuario cagataydev y publicado en Hugging Face bajo el pipeline de robótica. El modelo no es un modelo de lenguaje, sino una política neuronal que genera comandos de articulación (rodilla y tobillo) para ejecutar una rutina de movimiento concreta: una flexión de rodillas seguida de un salto con elevación de talones y cabeza. Se distribuye en formato ONNX y está pensada exclusivamente para simulación en MuJoCo/mjlab.

La relevancia del artefacto reside en su carácter experimental y reproducible: incluye el código de entrenamiento, los datos de las pruebas de validación cruzada, el checkpoint seleccionado (p96) y una comparativa frente a un control sin corrección aprendida. Los resultados publicados son honestos y acotados: 99 de 100 ensayos superados en el criterio principal, pero el objetivo de "cero tiempo en el aire" no se cumple (un ensayo perdió contacto con el suelo durante una muestra de 5 ms) y la corrección aprendida empeora ligeramente la tasa de éxito frente al control (-1,0 puntos porcentuales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control (actor PPO con estado recurrente LSTM: entradas `h_in` y `c_in` de 1×1×1 float32) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de observación de 65 observaciones a 50 Hz |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX) |
| Idiomas soportados | No aplica (política de robótica); la model card está en inglés |
| Licencia | Apache 2.0 para código y política; medios renderizados bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La política es un actor PPO recurrente que recibe 65 observaciones a 50 Hz y produce 15 salidas a escala de acción 1,0. El estado recurrente se inicializa con `h_in` y `c_in` a ceros (1×1×1 float32) y se realimenta en cada paso. La política ajusta una secuencia temporizada de offsets de rodilla y tobillo sobre un controlador congelado, penalizando la pérdida de soporte durante el entrenamiento.

El entrenamiento se ejecutó en un job de Hugging Face: primero un smoke test de 64 mundos y después 128 actualizaciones PPO en mjlab sobre 1.024 mundos, con 32 decisiones por rollout. El checkpoint desplegado (p96) se congeló sobre 16 semillas de desarrollo y una prueba de ensayo en el dashboard antes de abrir el conjunto de test fresco. Las pruebas se midieron sobre el modelo CAD completo en MuJoCo con retrasos de motor simulados, alimentación de 6,8–8,1 V y fricción del suelo variada hasta un 12 %. El control utiliza las mismas señales, temporización y pesos congelados, pero con la corrección aprendida desactivada.

## Capacidades

- Generación de comandos de articulación para una rutina de salto con flexión de rodillas, elevación de talones y "pop" de cabeza.
- Control en bucle cerrado a 50 Hz con estado recurrente (LSTM) realimentado paso a paso.
- Ejecución de una secuencia temporizada de tres tiempos sobre un controlador congelado.
- Evaluación automática de criterios: soporte en el suelo cada 5 ms, rangos articulares nominales, techo de inclinación de 15°, ausencia de caída y soporte de ambos pies al finalizar.
- Puntuación de estilo adicional (elevación de talón ≥ 3 mm por lado, flexión de 4 mm, elevación de cabeza de 12 mm).
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es una política de control específica.

## Casos de uso

- Validación de pipelines de RL en simulación: el repositorio incluye código de entrenamiento (`nextgen_b_task.py`), recompensas y evaluación, lo que permite reproducir el experimento y comprobar la reproducibilidad de PPO en mjlab con 1.024 mundos.
- Investigación en control de bípedos con controlador congelado: sirve como caso de estudio de ajuste fino de offsets articulares sobre una base fija, con métricas de deriva, inclinación y margen articular.
- Benchmark de técnicas de corrección aprendida: la comparativa PPO frente a control (99/100 vs 100/100 en criterio principal) documenta un caso donde la corrección aprendida no aporta mejora, útil para discutir metodología de evaluación.
- Rehearsal de movimiento en la app "Duck the Mini": la política se integra en el modo walk a velocidad normal con comando Forward `[0.10, 0, 0]` durante cuatro segundos, y se resetea con `[0, 0, 0]`.
- Generación de datos sintéticos de movimiento para entrenamiento de políticas de locomoción posteriores o para aumentar datasets de robótica simulada.
- Análisis de robustez ante perturbaciones físicas: las pruebas con variación de fricción (±12 %) y tensión (6,8–8,1 V) permiten estudiar sensibilidad del controlador a condiciones de simulación.
- Docencia y demostraciones de PPO recurrente en robótica: el artefacto ONNX y los datos de ensayos (trial 1405044, trial 1405077) ofrecen material trazable para explicar el flujo completo entrenamiento-evaluación-despliegue.

## Benchmarks y rendimiento

| Prueba held-out | Passes primarios | Incluyendo estilo | Inclinación máxima | Margen articular mínimo |
|---|---:|---:|---:|---:|
| PPO | 99/100 | 81/100 | 9,2° | 13,07° |
| Misma rutina sin corrección aprendida (control) | 100/100 | 86/100 | 8,1° | 13,03° |

Datos adicionales publicados: la corrección aprendida cambió la tasa de éxito en -1,0 puntos porcentuales; solo la versión PPO superó 0 ensayos emparejados y solo el control superó 1. El ensayo 1405077 perdió soporte durante una muestra de 5 ms (objetivo de cero tiempo en el aire no cumplido); la deriva hacia atrás mediana fue de 6,5 cm. La inclinación máxima en la prueba de ensayo del dashboard fue de 7,9° con el comando por defecto, y la prueba de comando cero se mantuvo dentro de 1,3 mm de su posición inicial.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y la política es un ONNX pequeño, por lo que la inferencia es viable en CPU.
- GPU recomendadas: no se especifican; el entrenamiento requiere un dispositivo CUDA (el README indica "With a CUDA device").
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer o incluso en CPU, dado el tamaño reducido del artefacto.
- Opciones de despliegue: runtime ONNX (onnxruntime) para la política; MuJoCo/mjlab para la simulación; la app "Duck the Mini" para el rehearsal.
- Latencia y throughput estimados: no disponibles; la política se ejecuta a 50 Hz (paso de 20 ms).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / observación | Rendimiento publicado | Licencia |
|---|---|---|---|---|---|
| microduck-105-popcorn-bluff | Política PPO recurrente (ONNX) | No disponible | 65 obs. a 50 Hz | 99/100 (primario), 81/100 (con estilo) | Apache 2.0 (medios CC BY-NC-SA 4.0) |
| Control sin corrección aprendida (misma rutina) | Controlador congelado | No disponible | 65 obs. a 50 Hz | 100/100 (primario), 86/100 (con estilo) | No aplica (parte del mismo repo) |
| Otras políticas de locomoción bípeda en mjlab | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada modelos comparables de otros autores para esta tarea concreta.

## Limitaciones y advertencias

- Solo simulación: el propio autor indica "Simulation only" y que no se usó ninguna prueba en hardware ni entrada Bluetooth; no se puede establecer beneficio en hardware real.
- El objetivo de cero tiempo en el aire no se cumple: un ensayo perdió soporte durante una muestra de 5 ms.
- La corrección aprendida no mejora al control en el conjunto de test: -1,0 puntos porcentuales en la tasa de éxito y 81/100 frente a 86/100 incluyendo estilo.
- Deriva hacia atrás: la rutina puede desplazarse hacia atrás (mediana de 6,5 cm) y no garantiza colocación fija.
- Carácter experimental y de configuración estrecha: los resultados caracterizan un entorno de simulación muy acotado y no son extrapolables.
- La puntuación de estilo estima la posición del talón a partir de la forma de colisión CAD, no de una medición directa.
- Licencia: el código y la política son Apache 2.0, pero los medios renderizados (vídeo, imágenes) están bajo CC BY-NC-SA 4.0, lo que restringe su uso comercial.
- Componentes upstream (geometría 3D de Pollen Robotics) mantienen sus propios términos; hay que revisar `NOTICE.md`.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código ni multilingües.
- Resultados no deterministas entre ejecuciones de entrenamiento, según advierte el README.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-105-popcorn-bluff
- Política ONNX: https://huggingface.co/cagataydev/microduck-105-popcorn-bluff/blob/main/policy.onnx
- Vídeo de previsualización: https://huggingface.co/cagataydev/microduck-105-popcorn-bluff/blob/main/media/preview.mp4
- Ensayo 1405044: https://huggingface.co/cagataydev/microduck-105-popcorn-bluff/blob/main/clip.json
- Manifiesto del dashboard: https://huggingface.co/cagataydev/microduck-105-popcorn-bluff/blob/main/manifest.json
- Datos de ensayo PPO: https://huggingface.co/cagataydev/microduck-105-popcorn-bluff/blob/main/evidence/fresh-p96.json
- Datos del control: https://huggingface.co/cagataydev/microduck-105-popcorn-bluff/blob/main/evidence/fresh-base.json
- Selección de checkpoint: https://huggingface.co/cagataydev/microduck-105-popcorn-bluff/blob/main/evidence/selection.json
- Código fuente de entrenamiento: https://huggingface.co/cagataydev/microduck-105-popcorn-bluff/tree/main/evidence/source
- Créditos: https://huggingface.co/cagataydev/microduck-105-popcorn-bluff/blob/main/NOTICE.md
- Checksums: https://huggingface.co/cagataydev/microduck-105-popcorn-bluff/blob/main/SHA256SUMS
- Licencia Apache 2.0: https://huggingface.co/cagataydev/microduck-105-popcorn-bluff/blob/main/LICENSE-APACHE-2.0.txt
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
