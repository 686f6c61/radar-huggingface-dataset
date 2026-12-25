# ar-mine/galbot-service-policy-v915

## Resumen

Galbot Service Policy v9.1.5 es una politica de control robótico de brazos bimanuales para una tarea de servicio en cámara cerrada, distribuida por el autor ar-mine como una imagen Docker `linux/amd64` de 423,9 MiB. No es un modelo de lenguaje, sino un paquete de inferencia de robótica que combina cinemática cerrada en Python/NumPy/SciPy con un detector de puntos clave MobileNetV3-Small ejecutado mediante `onnxruntime` en CPU.

El paquete resuelve la ejecución de una política de servicio de 6 etapas (Stage 1 a 6) de forma cerrada y reproducible: el contenedor se conecta como cliente gRPC a un evaluador externo, gestiona hasta 27 entornos simultáneos y opera sin GPU ni variables de entorno de ajuste. La versión v9.1.5 declara una mejora del ~33 % en tiempo de ciclo respecto a v9.1.4c manteniendo el 13/13 de completitud.

Su relevancia práctica radica en el despliegue CPU-only sobre hardware modesto (1–2 vCPU, 512 MiB de RAM para N=1) y en la certificación mediante 581 pruebas unitarias, comprobaciones de integridad SHA-256 y evaluaciones multi-semilla 20/20. Los pesos, sin embargo, viajan dentro de un archivo tar de Docker y no como safetensors o GGUF expuestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de control robótico de brazos bimanuales: cinemática cerrada Python/NumPy/SciPy + detector de puntos clave MobileNetV3-Small en ONNX Runtime |
| Parametros totales | No disponible (repo de 0,4 GB; imagen Docker de 423,9 MiB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; acción nativa de 19-D `float32`) |
| Tipos de cuantizacion | No disponible (se distribuye un ONNX para `onnxruntime==1.32.0` CPU) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Archivo Docker `galbot-service-policy-v915.tar` (423,9 MiB, SHA-256 `9b0bc69a854450ecf7c8b9d6262770a16883d89f54650d46f9c78e102131e8bf`), con pesos ONNX y 26 archivos de runtime verificados byte a byte |

## Arquitectura y entrenamiento

La política se estructura como un controlador de bucle cerrado para una tarea de servicio en cámara con brazos bimanuales, dividida en 6 etapas (Stage 1–6). La percepción se delega en un detector de puntos clave MobileNetV3-Small ejecutado con `onnxruntime==1.32.0` sobre CPU, con una latencia mediana de inferencia de 1,05 ms medida sobre 30 ejecuciones. La generación de acciones combina cinemática cerrada implementada en Python, NumPy y SciPy; el stack declarado es `python:3.12-slim` con `grpcio==1.85.4`, `protobuf==7.36.2`, `numpy==2.3.1`, `scipy==1.17.0`, `onnxruntime==1.32.0`, sin `torch`, `cv2`, `PIL` ni paquetes de simulador.

No se documenta el proceso de entrenamiento: no se indican tokens, número de episodios, composición del dataset, ni si hubo RLHF, DPO o aprendizaje por demostración. La innovación declarada es de despliegue y control: inferencia puramente CPU, una única sesión ONNX compartida en solo lectura entre todos los slots de entorno, fases de percepción escalonadas entre slots para admitir `N = 1..27`, aislamiento de excepciones por slot y recuperación de timeouts mediante `GetObservation` ante fallos `FAILED_PRECONDITION`. Las acciones son vectores de 19 dimensiones `float32` con comprobación de finitud, posiciones y velocidades de base recortadas a `[-10, 10]`, pinzas a `[-1, 1]` y cuaterniones de brazo normalizados en orden `[x, y, z, w]`.

## Capacidades

- Control robótico bimanual de bucle cerrado para una tarea de servicio en cámara con 6 etapas y 13 puntos de control.
- Detección de puntos clave sobre superficies mediante MobileNetV3-Small en ONNX Runtime CPU (1,05 ms medianos).
- Ejecución multiproceso lógica mediante slots independientes para `N = 1..27` entornos concurrentes.
- Comunicación cliente gRPC con el evaluador, con límites de 64 MiB para envío y recepción de mensajes.
- Gestión de reinicios y truncados por slot (`terminated[i]`, `truncated[i]`) y recuperación de reinicios `FAILED_PRECONDITION`.
- Cierre limpio con SIGTERM (`rc=0`).
- No dispone de generación de texto, razonamiento lingüístico, visión general, tool calling, capacidades de agente, soporte multilingüe ni modo de pensamiento.

## Casos de uso

- Evaluación estandarizada de una política de manipulación: el contenedor se conecta al servidor gRPC de evaluación y ejecuta las 6 etapas; la suite offline reporta 20/20 semillas con 13/13 puntos de control (260/260) y media de 196,54 s.
- Pruebas de robustez ante perturbaciones: la evaluación offline con 14 perturbaciones de escena y objeto obtiene 14/14 con 13/13 puntos de control (182/182), media de 193,08 s, sin caídas de esponja ni reintentos de agarre en la etapa 4a, lo que permite usarla como referencia de aceptación.
- Despliegue en laboratorios sin GPU: con 1–2 vCPU y 512 MiB de RAM, y sin paquetes GPU, encaja en máquinas Linux modestas o VM de integración continua.
- Ejecución multi-entorno en paralelo: con `N = 27` y 2–4 vCPU recomendados, permite evaluar 27 episodios a la vez compartiendo una única sesión ONNX de solo lectura.
- Integración en red de evaluador: en una red Docker compartida o con `--network host`, se conecta al endpoint del evaluador y no escucha puertos entrantes, lo que simplifica las reglas de red.
- Auditoría de integridad en producción: la verificación `sha256sum -c` del archivo de 423,9 MiB (444.450.816 bytes) y el self-check del contenedor con 26 archivos de runtime y pesos ONNX verificados byte a byte facilitan la repatriación de artefactos.
- Escenario operativo de cámara de servicio: el paquete cubre las 5 superficies de limpieza de la tarea declarada, útil en pruebas de referencia de un robot bimanual real o simulado mediante el evaluador.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Suite unitaria CPU | 581 passed, 0 failed (128 subtests passed) |
| Inferencia ONNX CPU (mediana) | 1,05 ms sobre 30 ejecuciones |
| E2E gRPC N=1, sin variables de ajuste | 13/13 checkpoints; 9.596 pasos / 191,92 s de simulación; 97,60 s más rápido que v9.1.4c |
| Smoke multi-entorno gRPC N=2 | Arranque limpio, 60 pasos, salida rc=0 |
| Evaluación offline 20 semillas | 20/20 con 13/13 (260/260); media 196,54 s, mediana 187,16 s |
| Perturbaciones de escena/objeto | 14/14 con 13/13 (182/182); media 193,08 s, mediana 190,32 s |
| Robustez específica | Cero caídas de esponja y cero reintentos de agarre en Stage 4a |

No se han publicado benchmarks con métricas estándar de modelos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU: no requerida; el contenedor es CPU-only, sin CUDA (0 MiB de VRAM).
- CPU para `N=1`: 1–2 vCPU; 2–4 vCPU recomendados para `N=27`.
- Memoria incremental: >= 512 MiB para `N=1`; >= 1 GiB para `N=27`, con una única sesión ONNX compartida entre slots.
- GPU de consumo: encaja en cualquier máquina Linux amd64 sin GPU dedicada; no se especifican modelos concretos tipo RTX/A100 porque no se usa CUDA.
- Plataforma: imagen Docker `linux/amd64`, base `python:3.12-slim`.
- Despliegue: `docker load -i galbot-service-policy-v915.tar` y `docker run` contra el servidor de evaluación gRPC, con red compartida o `--network host`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: inferencia del detector 1,05 ms medianos; ciclo completo de 9.596 pasos en 191,92 s de tiempo de simulación (media de 196,54 s en 20 semillas).
- Red: cliente gRPC saliente con límites de mensaje de 64 MiB, sin puertos entrantes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / accion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Galbot Service Policy v9.1.5 | No disponible | Acción nativa 19-D `float32` | 20/20 semillas, 13/13 checkpoints | No disponible | Imagen Docker en HF (`ar-mine/galbot-service-policy-v915`) |
| Galbot Service Policy v9.1.4c | No disponible | Acción nativa 19-D `float32` | 13/13 checkpoints en ~97,60 s más de simulación | No disponible | Versión anterior referenciada en la model card |
| Otras políticas de manipulación de la misma tarea | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay en la información disponible otros modelos comparables en la misma categoría (políticas de manipulación bimanual de servicio en cámara) con datos de parámetros o benchmarks.

## Limitaciones y advertencias

- Sesgos: no hay información sobre sesgos, dominios de entrenamiento ni sesgos de percepción de superficies; los 14 escenarios de perturbación probados son limitados frente a variabilidad real.
- Alucinación y fallos de percepción: el detector MobileNetV3-Small es de tipo puntos clave; no se documentan tasas de falso positivo/negativo fuera de las pruebas declaradas.
- Generalización: la evaluación offline se limita a 20 semillas y 14 perturbaciones; el cero de caídas de esponja y el cero de reintentos de agarre corresponden solo a esas pruebas.
- Licencia: no disponible; no se aclara nada sobre uso comercial, redistribución ni atribución, por lo que producción requiere consultar al autor.
- Restricción de plataforma: solo `linux/amd64`; no hay build arm64 ni soporte oficial para Windows o macOS.
- Dependencia de red: requiere un servidor evaluador gRPC accesible; sin él, el contenedor no tiene utilidad autónoma.
- Acoplamiento a la tarea: la política está especializada en la secuencia Stage 1–6 y 13 checkpoints de una cámara de servicio concreta; no es una política generalista reutilizable en otras tareas sin cambio de pesos.
- Dependencias fijadas: `grpcio==1.85.4`, `protobuf==7.36.2`, `numpy==2.3.1`, `scipy==1.17.0`, `onnxruntime==1.32.0`; reproducir el entorno fuera del contenedor requiere respetar esas versiones.
- Sin pesos separados: el artefacto no expone safetensors ni GGUF; la carga del modelo implica cargar una imagen Docker de 423,9 MiB, lo que complica auditorías parciales o cuantizaciones posteriores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ar-mine/galbot-service-policy-v915
- Archivo Docker: https://huggingface.co/ar-mine/galbot-service-policy-v915/resolve/main/galbot-service-policy-v915.tar
- Checksum SHA-256: https://huggingface.co/ar-mine/galbot-service-policy-v915/resolve/main/galbot-service-policy-v915.tar.sha256
- No se encontraron papers, blogs, demos ni repositorios adicionales en la búsqueda web.
