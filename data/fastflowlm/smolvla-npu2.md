# FastFlowLM/smolvla-NPU2

## Resumen

SmolVLA-NPU2 es un paquete de despliegue del modelo SmolVLA (Vision-Language-Action) de LeRobot, preparado por FastFlowLM para ejecutarse sobre la NPU XDNA2 de los procesadores AMD Ryzen AI. SmolVLA es un modelo compacto de robotica que recibe imagenes de varias camaras, estado propioceptivo e instrucciones opcionales en lenguaje natural, y produce acciones continuas para controlar brazos roboticos. Su objetivo es ofrecer un VLA entrenable en una sola GPU y desplegable en hardware de consumo, con rendimiento comparable a VLAs mucho mayores gracias a datos comunitarios.

El modelo base es `lerobot/smolvla_base`, desarrollado por Hugging Face dentro del proyecto LeRobot, y este repositorio anade un paquete Python precompilado (`flm_vla.tar.gz`) que ejecuta la inferencia en la NPU AMD XDNA2 con bitstreams incluidos en el wheel. La relevancia actual radica en que demuestra que un VLA puede ejecutarse fuera de GPUs NVIDIA, con tiempos de forward de entre 184 y 257 ms segun el numero de camaras, lo que abre la robotica de bajo coste sobre portatiles y mini-PCs con Ryzen AI.

La informacion disponible no detalla el numero de parametros, la longitud de contexto ni la composicion del dataset de entrenamiento; estos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) con objetivo de entrenamiento flow matching |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el paquete NPU usa safetensors; el repo base admite bfloat16 en entrenamiento) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` + `config.json`), empaquetado en `flm_vla.tar.gz` |

## Arquitectura y entrenamiento

SmolVLA es un modelo de tipo Vision-Language-Action que combina una torre de vision, un modelo de lenguaje y un experto de acciones. La entrada consiste en imagenes de multiples vistas de camara, estado propioceptivo del robot e instruccion opcional en lenguaje natural; la salida son acciones continuas. El objetivo de entrenamiento es flow matching, y la representacion de acciones es continua, con un chunk de acciones por paso de inferencia. El modelo esta pensado como checkpoint base para fine-tuning sobre casos de uso concretos mediante `lerobot-train`.

En la variante de FastFlowLM para NPU AMD XDNA2, la torre de vision se ejecuta sobre 8 columnas de NPU con atencion de 32 nucleos conmutada mediante paquetes de control, mientras que el modelo de lenguaje y el experto de acciones usan flujos de comandos fusionados y en cache. Los bitstreams de la NPU se distribuyen dentro del wheel. El numero de imagenes de camara y la longitud del prompt pueden variar entre llamadas dentro del mismo proceso, y el resultado de una llamada ya no depende de ejecuciones previas. La concordancia con la referencia en PyTorch es de coseno 0,999 o superior en la primera accion del chunk. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Generacion de acciones continuas para control roboticos a partir de observaciones visuales multi-vista y estado propioceptivo.
- Comprension de instrucciones en lenguaje natural (en ingles) como condicionamiento de la politica.
- Procesamiento de una, dos o tres imagenes de camara por paso de inferencia.
- Ejecucion de inferencia en NPU AMD XDNA2 (Ryzen AI) mediante el paquete `flm_vla`, con verificacion automatica frente a la referencia PyTorch (`smolvla-verify`).
- Fine-tuning sobre datasets propios con `lerobot-train`, incluyendo opciones de `chunk_size`, `n_action_steps`, `max_action_tokens` y `gradient_checkpointing`.
- Evaluacion en robot real mediante `lerobot-record` con brazos como el SO-100.
- No soporta tool calling, agentes multi-paso ni capacidades de vision generativa; su proposito es exclusivamente la politica robotica.

## Casos de uso

- Manipulacion de brazos roboticos de bajo coste: el modelo puede controlar un brazo SO-100 en tareas como introducir un ladrillo de Lego en una caja transparente, usando imagenes de camaras OpenCV e Intel RealSense y el script `lerobot-record` para grabar episodios de evaluacion.
- Despliegue en portatiles y mini-PCs con Ryzen AI: al ejecutarse en la NPU XDNA2 con tiempos de forward de 184-257 ms, permite robotica de escritorio sin GPU dedicada, cumpliendo los requisitos de Linux x86-64, glibc 2.38+, Python 3.12, CPU con AVX-512 bf16 (Zen 4 o superior), driver XDNA y XRT.
- Fine-tuning de politicas especificas de tarea: partiendo de `lerobot/smolvla_base`, un equipo puede entrenar en una sola GPU con `lerobot-train` sobre su propio dataset LeRobot y desplegar despues el checkpoint resultante en NPU.
- Investigacion en aprendizaje por imitacion: el modelo sirve como base reproducible para comparar tecnicas de flow matching y representaciones continuas de acciones en entornos de laboratorio con datasets como `lerobot/libero`.
- Prototipado rapido de aplicaciones de robotica asistida: la inferencia con una o varias camaras y prompt variable entre llamadas permite iterar sobre instrucciones en lenguaje natural sin reiniciar el proceso.
- Evaluacion comparativa de hardware de inferencia: el paquete incluye mediciones con 1, 2 y 3 camaras y con hilos por defecto frente a 2 nucleos de CPU, lo que facilita analizar el impacto de la configuracion en la latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica tabla de rendimiento proporcionada corresponde a tiempos de forward en la NPU AMD XDNA2 con `lerobot/smolvla_base` (mediana de ejecuciones repetidas, FastFlowLM v1.0.14):

| Imagenes de camara | Hilos por defecto | 2 nucleos de CPU | Version anterior |
|---|---|---|---|
| 1 | 186 ms | 184 ms | 298 ms |
| 2 | 216 ms | 215 ms | 363 ms |
| 3 | 254 ms | 257 ms | 430 ms |

La concordancia con la referencia PyTorch es de coseno 0,999 o superior en la primera accion del chunk.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 4,3 GB y el paquete NPU se ejecuta sobre XDNA2, no sobre GPU.
- GPU recomendadas: no disponibles para la variante NPU; el entrenamiento del modelo base se documenta con `--policy.device=cuda` y `dtype=bfloat16`, sin GPU concreta especificada.
- Cabe en GPU de consumo: no hay datos especificos; el modelo se describe como entrenable en una sola GPU y desplegable en hardware de consumo, pero no se indican modelos concretos.
- Despliegue en NPU: Linux x86-64 (glibc 2.38+), Python 3.12, CPU con AVX-512 bf16 (Zen 4 o superior), driver XDNA y XRT; instalacion con `./setup.sh` y verificacion con `smolvla-verify`.
- Despliegue en GPU/CPU: `pip install "lerobot[smolvla]"` y ejecucion con PyTorch (`SmolVLAPolicy.from_pretrained`).
- Latencia: 186 ms (1 camara), 216 ms (2 camaras) y 254 ms (3 camaras) en NPU con hilos por defecto; 184, 215 y 257 ms con 2 nucleos de CPU.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni benchmarks de SmolVLA en la informacion proporcionada, por lo que no es posible construir una comparativa cuantitativa fiable con otros VLA. La unica referencia interna es la comparacion entre la version actual del paquete NPU y la version anterior de FastFlowLM, con reducciones de latencia de 298 a 186 ms (1 camara), de 363 a 216 ms (2 camaras) y de 430 a 254 ms (3 camaras).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SmolVLA-NPU2 (FastFlowLM) | no disponible | no disponible | apache-2.0 | Hugging Face, paquete NPU |
| lerobot/smolvla_base | no disponible | no disponible | apache-2.0 | Hugging Face, LeRobot |
| Otros VLA | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el riesgo relevante es la ejecucion de acciones incorrectas en robot real, por lo que se recomienda evaluar con `lerobot-record` antes de produccion.
- Limitaciones de idioma: solo ingles (`en`).
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin garantia; el modelo base es `lerobot/smolvla_base` bajo la misma licencia.
- Dependencia de hardware especifico: la variante NPU requiere Linux x86-64, glibc 2.38+, Python 3.12, CPU Zen 4 o superior con AVX-512 bf16, driver XDNA y XRT; no funciona en otras plataformas.
- El modelo esta pensado como base para fine-tuning, no como politica lista para produccion sin adaptacion al caso de uso.
- No se documentan el numero de parametros, la longitud de contexto ni la composicion del dataset de entrenamiento, lo que dificulta estimar costes de entrenamiento y limites de generalizacion.
- El campo `inference: false` en la model card indica que no se ofrece una demo de inferencia alojada en Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FastFlowLM/smolvla-NPU2
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://arxiv.org/abs/2506.01844
- Implementacion de referencia LeRobot: https://github.com/huggingface/lerobot
- Documentacion de instalacion de LeRobot: https://huggingface.co/docs/lerobot/installation
- Script de evaluacion `lerobot-record`: https://github.com/huggingface/lerobot/blob/main/src/lerobot/scripts/lerobot_record.py
