# ar-mine/galbot-service-policy-v101

## Resumen

Galbot Service Policy v10.1 es una política de control cerrado (closed-loop) para un robot móvil bimanual que ejecuta una tarea de servicio en seis etapas dentro de una cámara: desplazamiento con servocontrol de chasis limitado en jerk, limpieza continua de cinco superficies en cavidad y verificación de contacto en bucle cerrado. El autor es `ar-mine` y se distribuye como imagen Docker `linux/amd64` para CPU pura (`onnxruntime` 1.32.0 con un detector de keypoints MobileNetV3-Small y cinemática NumPy/SciPy), sin dependencias de GPU.

El problema que resuelve es la evaluación reproducible de una política de manipulación bimanual coordinada en un entorno de simulación basado en gRPC, con soporte para múltiples entornos en paralelo (N=1..27) y aislamiento de excepciones por slot. Su relevancia radica en que se entrega como artefacto autocontenido (423,9 MiB, checksum SHA-256) que arranca sin argumentos CLI ni variables de ajuste, y en que la model card reporta 260/260 episodios con puntuación completa en 20 semillas, un tiempo medio de ciclo de 34,55 s y una mejora declarada de ~5,6x frente a v9.1.5.

No se dispone de información sobre la arquitectura interna de la política más allá del pipeline de percepción (MobileNetV3-Small para keypoints) y del control cinemático, ni sobre datos de entrenamiento, parámetros totales o licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control cerrado bimanual (stage 1-6) con pipeline de percepción MobileNetV3-Small para detección de keypoints, cinemática en bucle cerrado con NumPy/SciPy y verificación de contacto; arquitectura interna de la política no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (política de control continuo por pasos, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible; el runtime declara inferencia ONNX en CPU pura (`onnxruntime==1.32.0`) |
| Idiomas soportados | no disponibles (el artefacto no procesa texto ni lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX, empaquetados dentro de una imagen Docker `linux/amd64` (`galbot-service-policy-v101.tar`) |

## Arquitectura y entrenamiento

La model card describe un sistema de dos capas. Por un lado, un módulo de percepción basado en una MobileNetV3-Small exportada a ONNX que estima keypoints, ejecutada en CPU mediante `onnxruntime==1.32.0` (sin `torch`, `cv2`, `PIL` ni paquetes de simulador). Por otro, un controlador de cinemática en bucle cerrado implementado en Python con NumPy y SciPy, que genera acciones `float32` de 19 dimensiones con posiciones y velocidades de base limitadas a `[-10, 10]`, pinzas en `[-1, 1]` y cuaterniones de brazo normalizados a unidad en orden `[x, y, z, w]`. La salida se valida finitud y se envía al evaluador mediante gRPC saliente, con límites de mensaje de 64 MiB por sentido.

El comportamiento se organiza en seis etapas (Stage 1–6) que cubren el servicio en cámara: coordinación bimanual en pipeline, servocontrol de chasis con limitación de jerk, limpieza continua de cinco superficies en cavidad y verificación de contacto en bucle cerrado. El contenedor soporta N=1..27 entornos por proceso, con instancias independientes por slot, fases de percepción escalonadas, reinicio por slot ante `terminated[i]` o `truncated[i]`, aislamiento de excepciones por slot y recuperación de timeouts tipo `FAILED_PRECONDITION` mediante `GetObservation`. No se proporciona número de tokens ni composición del dataset de entrenamiento, ni si se empleó RLHF/DPO; al tratarse de una política robotica, esas magnitudes no son aplicables en los términos habituales de LLM.

La validación reportada incluye una suite unitaria de CPU con 843 pruebas superadas (128 subtests), verificación byte a byte de 31 archivos de runtime y de los pesos ONNX, una prueba gRPC extremo a extremo con N=1 (9/9 episodios completos, 13/13, media 34,39 s, rango 33,46–36,18 s) y un smoke multi-entorno N=2 con 60 pasos. La evaluación offline de 20 semillas dio 20/20 con 13/13 (260/260, media 34,55 s, mediana 34,29 s, rango 33,70–38,22 s, contacto mínimo en la cara de 0,64 s frente a un suelo de >=0,78 s), y 4 perturbaciones de caja de ±4 cm dieron 4/4 con 13/13 (media 33,97 s, cero caídas de esponja).

## Capacidades

- Control cerrado de manipulación bimanual coordinada con pipeline entre ambas extremidades.
- Servocontrol de chasis con limitación de jerk para el desplazamiento del robot móvil.
- Limpieza continua de cinco superficies dentro de una cavidad, con seguimiento de cada superficie.
- Verificación de contacto en bucle cerrado y detección de finalización de las 13 etapas/condiciones evaluadas.
- Detección de keypoints en imagen mediante MobileNetV3-Small sobre ONNX en CPU.
- Ejecución determinista por slot en entornos paralelos N=1..27, con aislamiento de excepciones y reinicio independiente.
- Recuperación de errores de protocolo (`FAILED_PRECONDITION`, timeouts) mediante relectura de observación.
- Cliente gRPC saliente con límites de mensaje de 64 MiB; no abre puertos entrantes.
- No implementa generación de texto, razonamiento simbólico, visión general, tool calling ni capacidades multilingües.

## Casos de uso

- Evaluación reproducible de una política antetocada en simulación: el contenedor se levanta con `docker load` y se conecta al servidor gRPC de evaluación con `--network host` o una red bridge compartida, sin argumentos CLI ni variables de ajuste, lo que permite comparar runs byte a byte mediante el SHA-256 incluido.
- Despliegue en centros de datos sin GPU: al ser CPU pura con `>= 512 MiB` de RAM para N=1 y `1–2 vCPU`, se puede ejecutar en nodos estándar o instancias CPU y reservar las GPU para otras cargas.
- Barrido de semillas y perturbaciones: la evaluación offline de 20 semillas y 4 perturbaciones de caja de ±4 cm muestra cómo usar el artefacto para pruebas de robustez sistemáticas de la política antes de publicar resultados.
- Evaluación multi-entorno en paralelo: con N=27 y `2–4 vCPU`, el contenedor escala con instancias por slot y fases de percepción escalonadas, útil para bases de pruebas de RL o comparativas masivas en un solo proceso.
- Integración en pipelines de validación de robots bimanuales: como cliente gRPC que solo consume `host:port` del evaluador, encaja en un servicio de CI que lanza episodios, registra tiempos de ciclo (media 34,55 s en 20 semillas) y comprueba las 13 condiciones de éxito.
- Verificación de limpieza de superficies en cavidades: las capacidades de seguimiento continuo de cinco superficies y de verificación de contacto en bucle cerrado permiten usarla como referencia para tareas de fregado/limpieza de cámaras y hornos en robots de servicio.
- Control de servocontroller con jerk limitado para plataformas móviles: sirve como base para probar algoritmos de servocontrol que prioricen suavidad en lugar de velocidad, con métricas de ciclo y de contacto mínimo reportadas por episodio.
- Reutilización del módulo de percepción: el detector MobileNetV3-Small ONNX incluido puede aislarse para prototipos de estimación de keypoints en CPU cuando no se dispone de CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en el sentido de MMLU, HumanEval o GSM8K (el artefacto no es un modelo de lenguaje). Los únicos datos de rendimiento reportados son de tarea específica:

| Metrica | Resultado v10.1 |
|---|---|
| Suite unitaria CPU | 843 passed, 0 failed, 0 skipped; 128 subtests |
| gRPC extremo a extremo N=1 | 9/9 episodios completos, 13/13 condiciones, media 34,39 s (rango 33,46–36,18 s) |
| Evaluación offline, 20 semillas | 20/20 con 13/13 (260/260), media 34,55 s, mediana 34,29 s, rango 33,70–38,22 s |
| Contacto mínimo de cara | 0,64 s (suelo >= 0,78 s) |
| Perturbaciones de caja ±4 cm | 4/4 con 13/13, media 33,97 s, cero caídas de esponja |
| Mejora frente a v9.1.5 | ~5,6x en tiempo de ciclo, manteniendo 100 % de finalización con puntuación completa (declarado) |
| Smoke multi-entorno N=2 | 60 pasos, arranque y salida limpios (`rc=0`) |

## Requisitos de hardware

- Inferencia en CPU exclusivamente: 0 GPU, 0 MiB de memoria gráfica; no requiere CUDA.
- CPU: 1–2 vCPU para N=1 (recomendado 2–4 vCPU para N=27); arquitectura `linux/amd64`.
- RAM: `>= 512 MiB` para N=1 y `>= 1 GiB` para N=27, con una única sesión ONNX compartida en solo lectura entre todos los slots.
- Consumo de disco: imagen Docker de 423,9 MiB (`444533248` bytes), verificable con la suma SHA-256 `13fbd3a571cc1710ed75930d7d390a1429db5eeab54c2159fdd8a3b421d3cb67`.
- Opciones de despliegue: `docker load -i galbot-service-policy-v101.tar` y ejecución con `docker run --rm --network <red> -e <EVAL_ENDPOINT_ENV>=<host>:50000 galbot-service-policy:latest`; red bridge compartida o `--network host`. Base `python:3.12-slim`.
- Dependencias de runtime fijadas: `grpcio==1.85.4`, `protobuf==7.36.2`, `numpy==2.3.1`, `scipy==1.17.0`, `onnxruntime==1.32.0`.
- Latencia y throughput: tiempo de ciclo medio de 34,55 s por episodio en la evaluación de 20 semillas; no se reporta throughput de inferencia por paso ni latencia del detector ONNX.
- Red: cliente gRPC saliente únicamente (puerto destino típico 50000); no abre puertos entrantes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad | Ejecución |
|---|---|---|---|---|---|---|
| Galbot Service Policy v10.1 | no disponible | no aplicable | 20/20 semillas, 13/13, media 34,55 s | no disponible | imagen Docker GPU: 2018-2024 Varios; 0.4 GB | GPU: 2018-2024 Varios; 0.4 GB | CPU pura |
| Galbot Service Policy v9.1.5 | no disponible | no disponible | ~5,6x más lento en ciclo según el autor | no disponible | no disponible | no disponible |
| Otros modelos de la misma categoría (políticas de manipulación bimanual) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No disponible: no se han encontrado en la información proporcionada otros modelos comparables con datos verificables, ni especificaciones de modelos de la familia Galbot distintos de la referencia a v9.1.5.

## Limitaciones y advertencias

- La licencia no está indicada en la model card ni en los metadatos de Hugging Face; no hay autorización explícita para uso comercial ni para redistribución, por lo que debe considerarse uso no verificado hasta aclararlo con el autor.
- No se documenta la arquitectura interna de la política, el número de parámetros, ni el dataset de entrenamiento; no es posible evaluar el riesgo de sobreajuste o de generalización fuera del entorno de simulación descrito.
- El artefacto está orientado a un evaluador gRPC concreto y a una tarea fija de seis etapas; no se ha validado en robots reales, solo en el entorno de simulación del autor.
- Los resultados de éxito (100 % en 20 semillas) proceden del propio autor en su entorno; no hay replicación independiente en la información disponible.
- El rendimiento se degrada o falta de batería en la intersección de la tarea, y no se reporta varianza en la latencia del detector ONNX ni comportamiento ante imágenes degradadas.
- Las perturbaciones evaluadas se limitan a cajas de ±4 cm; no hay datos de robustez ante cambios de iluminación, textura de la esponja, distinta cámara o versiones de `onnxruntime` diferentes de 1.32.0.
- La imagen fija versiones exactas de `grpcio`, `protobuf`, `numpy`, `scipy` y `onnxruntime`; cambiar cualquiera de ellas invalida las verificaciones SHA-256 de los pesos y del runtime interno.
- Solo arquitectura `linux/amd64`; no se mencionan builds para `arm64` ni macOS/Windows.
- El contenedor depende de la variable de entorno del endpoint del evaluador (`<EVAL_ENDPOINT_ENV>`); no se publica la variable en concreto y la ejecución falla si no se nombra correctamente.
- La salida de acciones está acotada y normalizada (`[-10, 10]` en posiciones y velocidades, `[-1, 1]` en pinzas, cuaterniones normalizados); cualquier uso fuera de este formato requiere adaptación.
- No hay soporte declarado de texto, tool calling, agentes en el sentido de LLM ni capacidades multilingües.

## Enlaces

- [Modelo en Hugging Face: ar-mine/galbot-service-policy-v101](https://huggingface.co/ar-mine/galbot-service-policy-v101)
- No se han encontrado en la información disponible otros enlaces a paper, blog, repositorio de código o demos.
