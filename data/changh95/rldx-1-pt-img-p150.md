# changh95/RLDX-1-PT-IMG-p150

## Resumen

RLDX-1-PT-IMG-p150 es un paquete de despliegue del modelo RLDX-1 PT-IMG de RLWRLD, una política visión-lenguaje-acción (VLA) de 6.900 millones de parámetros preentrenada sobre conjuntos públicos de manipulación robótica. El paquete, publicado por el usuario changh95, no modifica los pesos originales: los sirve empaquetados con tt-model-manager 0.1.0 para ejecutarse sobre hardware Tenstorrent p150, con el objetivo de facilitar la evaluación de la política preentrenada sin depender de GPUs.

La arquitectura combina un backbone visión-lenguaje Qwen3-VL-8B truncado a 18 capas del modelo de lenguaje, que codifica tres cámaras, la instrucción de tarea y 64 tokens de cognición aprendidos, con un Multi-Stream Action Transformer (MSAT) de 4 bloques multi-stream y 8 single-stream que genera, mediante flow matching en 4 pasos de Euler, un chunk de 16 acciones futuras. La variante servida corresponde al embodiment DROID (brazo Franka Panda).

Su relevancia actual es doble: por un lado, ofrece una política VLA preentrenada y reproducible para investigación en robótica; por otro, demuestra la portabilidad de cargas de trabajo de inferencia robótica a aceleradores Tenstorrent, con un servidor HTTP propio (no compatible con la API de chat de OpenAI) que incluye preprocesado y postprocesado del autor original. La licencia es no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA híbrida: backbone Qwen3-VL-8B truncado a 18 capas de lenguaje + Multi-Stream Action Transformer (MSAT) con flow matching |
| Parámetros totales | 6.900 millones (6,9B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; presupuesto de instrucción de hasta 61 tokens tras el formateo de lenguaje de RLDX |
| Tipos de cuantización | no disponible (el paquete sirve pesos en el formato del dispositivo para p150) |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural; el paquete no declara lista de idiomas) |
| Licencia | RLWRLD Model License v1.0 (uso no comercial) |
| Formato de pesos | pesos originales de RLWRLD/RLDX-1-PT-IMG (commit d67fc642) más tensores listos para dispositivo y kernels compilados; el repo ocupa 7,4 GB y las cachés en disco requieren unos 19 GB adicionales |
| Hardware de destino | Tenstorrent p150 (mesh P150) |
| Entrada | 3 frames RGB de 320x180 (primary, secondary, wrist), estado del efector final (posición, rotación, pinza) e instrucción |
| Salida | chunk de 16 pasos de velocidad del efector final (3 posición + 3 rotación en [-1, 1]) y objetivos de pinza en [0, 1] |
| Pasos de muestreo | 4 pasos de Euler (flow matching) |

## Arquitectura y entrenamiento

El modelo parte de un backbone visión-lenguaje Qwen3-VL-8B al que se le truncan las capas del modelo de lenguaje hasta 18. Este backbone procesa las tres vistas de cámara, la instrucción de tarea y 64 tokens de cognición aprendidos, que actúan como representación intermedia de la escena y la tarea. Sobre esas características, el MSAT (4 bloques multi-stream y 8 bloques single-stream) fusiona la información de cognición con el estado del robot y genera un chunk de 16 acciones mediante flow matching con 4 pasos de Euler. El paquete incluye el preprocesado del autor: redimensionado y recorte de imagen a 160x256, troceado en parches, formato de prompt y tokenizador, y normalización de estado y acciones con las estadísticas DROID del checkpoint; estas operaciones se ejecutan en CPU del host, mientras que la torre de visión, el modelo de lenguaje y la cabeza de acción se ejecutan en el dispositivo.

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La model card indica que el preentrenamiento se realizó sobre conjuntos públicos de manipulación robótica y remite al informe técnico (arXiv:2605.03269) y al repositorio RLWRLD/RLDX-1 (tag v1.0.2) para los detalles de entrenamiento y evaluación. La innovación destacable del paquete es de despliegue: compilación de kernels para p150 en el primer arranque (varios minutos), tensores preparados para dispositivo y un servidor HTTP con endpoints propios (`/predict`, `/health`, `/info`, `/demo`).

## Capacidades

- Generación de chunks de acción robótica: a partir de tres frames de cámara, el estado del efector final y una instrucción, produce 16 pasos de comandos de velocidad y objetivos de pinza.
- Percepción visual multi-cámara: procesa simultáneamente vistas exterior primaria, exterior secundaria y de muñeca, con redimensionado y recorte internos a 160x256.
- Comprensión de instrucciones en lenguaje natural: acepta la instrucción como cadena o en el formato de anotación de RLDX, con un presupuesto de 61 tokens.
- Control de flujo matching determinista o estocástico: permite fijar la semilla del ruido inicial (por defecto 1000) o pasar el ruido explícitamente (16x64 flotantes).
- Salida normalizada opcional: el campo `return_normalized` devuelve también el chunk en espacio del modelo.
- Servicio HTTP propio con endpoints de salud, información del modelo y observación de demostración con acciones esperadas en fp32.
- Protocolo cliente ZeroMQ de RLDX, además de HTTP.
- No expone una API de chat compatible con OpenAI; `/v1/models` es un stub.

## Casos de uso

- Evaluación offline de la política preentrenada: enviar observaciones grabadas de DROID al endpoint `/predict` y comparar los chunks generados con las acciones registradas, aprovechando que el paquete incluye el preprocesado y las estadísticas de normalización originales.
- Verificación de implementaciones: usar `GET /demo` y su campo `expected` (acciones calculadas en fp32 por el código de RLWRLD) como referencia para validar portes a otros backends o frameworks.
- Inspección del comportamiento del modelo ante instrucciones: probar distintas descripciones de tarea con la misma observación y semilla para analizar la sensibilidad de la política al lenguaje.
- Investigación en hardware alternativo: estudiar el rendimiento y la fidelidad numérica de la inferencia VLA sobre aceleradores Tenstorrent p150 frente a GPU, con kernels compilados específicamente.
- Integración en bancos de pruebas de robótica: conectar el servidor por HTTP o ZeroMQ a un simulador o a un entorno de grabación para generar acciones de forma iterativa, una petición a la vez.
- Reproducibilidad de experimentos: fijar semilla o ruido inicial para obtener chunks deterministas y comparar resultados entre ejecuciones o entre versiones del paquete.
- Docencia y divulgación: demostrar el ciclo completo de una política VLA (percepción, instrucción, estado, acción) con una única llamada y datos de ejemplo incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p150 (mesh P150); no se describe soporte para GPU en este paquete.
- Espacio en disco: imagen Docker de 4,4 GB más unos 19 GB de cachés (13,8 GB de pesos, 5,0 GB de tensores para dispositivo y 0,4 GB de kernels compilados).
- VRAM: no aplica; el cómputo se ejecuta en el acelerador Tenstorrent y el preprocesado en CPU del host.
- Primer arranque: la compilación de kernels tarda varios minutos; el servidor está listo cuando registra `Application startup complete`.
- Despliegue: `tt serve changh95/RLDX-1-PT-IMG-p150` (Tenstorrent CLI, instalable con `uv tool install tenstorrent`) o `tt-model serve` sin la CLI; requiere Docker.
- Puerto: 20000 por defecto, o el siguiente libre.
- Latencia y throughput: no disponibles; el servicio está pensado para una petición a la vez.
- Alternativas de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles para este paquete.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLDX-1-PT-IMG-p150 (este paquete) | 6,9B | no disponible; instrucción de hasta 61 tokens | VLA para DROID (Franka Panda) | RLWRLD Model License v1.0, no comercial | Hugging Face, requiere p150 |
| RLWRLD/RLDX-1-PT-IMG (modelo base) | 6,9B | no disponible | VLA para DROID | RLWRLD Model License v1.0, no comercial | Hugging Face |
| Otros modelos VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Licencia no comercial: la RLWRLD Model License v1.0 restringe el uso comercial de los pesos; cualquier despliegue en producción requiere revisar el texto de la licencia.
- Un solo embodiment: únicamente se sirve DROID (brazo Franka Panda); no hay soporte para otras morfologías en este paquete.
- Entrada rígida: tres cámaras concretas (primary, secondary, wrist) a 320x180, estado del efector final con posición, rotación y pinza, e instrucción de hasta 61 tokens; desviarse de este formato provoca errores o degradación.
- Servicio de una petición a la vez: no está diseñado para alto throughput ni para concurrencia.
- API no estándar: no es compatible con OpenAI Chat Completions; las integraciones deben adaptarse a los esquemas propios de `/predict`.
- Dependencia de hardware específico: requiere Tenstorrent p150 y Docker; no se documenta una ruta de ejecución en GPU para este paquete.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al tratarse de una política entrenada con datos públicos de manipulación, su comportamiento fuera de la distribución DROID es incierto.
- Idiomas: no se declara lista de idiomas soportados; el rendimiento multilingüe de las instrucciones no está verificado.
- Reproducibilidad: los resultados dependen de la semilla o del ruido inicial; sin fijarlos, los chunks pueden variar.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changh95/RLDX-1-PT-IMG-p150
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1-PT-IMG
- Licencia del modelo base: https://huggingface.co/RLWRLD/RLDX-1-PT-IMG/blob/d67fc642a7e768049ba41ff8cf0dfe0ff17f556b/LICENSE.md
- Informe técnico (arXiv): https://arxiv.org/abs/2605.03269
- Código upstream: https://github.com/RLWRLD/RLDX-1/tree/v1.0.2
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
