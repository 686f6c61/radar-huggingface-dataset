# lucaslim/policy-c-weights

## Resumen

`policy-c-weights` es una copia autocontenida y cargable sin conexión del checkpoint de visión-lenguaje-acción (VLA) SmolVLA, empleado por la política robótica `policy-c`. Lo publica el usuario `lucaslim` y no introduce pesos nuevos: el contenido es idéntico al checkpoint base `lerobot/smolvla_base` del equipo LeRobot de Hugging Face, redistribuido bajo licencia Apache 2.0.

El modelo resuelve el problema de desplegar una política robótica en entornos aislados (sin acceso a la red), ya que incluye en el subdirectorio `vlm/` la configuración, el tokenizer y los ficheros de procesador del backbone VLM (`HuggingFaceTB/SmolVLM2-500M-Video-Instruct`). Los pesos del backbone no se duplican: forman parte de `model.safetensors`, de modo que el repositorio ocupa 0,9 GB y suma 450.046.176 parámetros totales.

Es relevante para quienes necesitan reproducibilidad y despliegue offline de una política VLA ligera sobre LeRobot, sin depender de descargas en tiempo de ejecución. No obstante, al ser una réplica del modelo base sin fine-tuning declarado, su interés es fundamentalmente operativo (empaquetado y portabilidad), no de mejora de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en SmolVLA, con backbone VLM SmolVLM2-500M-Video-Instruct |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se declara configuración MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) con ficheros de configuración y pre/post-procesadores de LeRobot |

## Arquitectura y entrenamiento

La arquitectura es una política VLA de tipo SmolVLA: un backbone de visión-lenguaje (SmolVLM2-500M-Video-Instruct, ~500 M de parámetros) acoplado a una cabeza de acción que produce comandos motores a partir de observaciones visuales e instrucciones en lenguaje natural. El repositorio no aporta detalles sobre la composición del dataset de entrenamiento, el número de tokens, ni si hubo etapas de RLHF o DPO; la model card solo indica que el checkpoint es "unchanged from `lerobot/smolvla_base`".

La innovación técnica relevante aquí no está en el modelo sino en el empaquetado: el subdirectorio `vlm/` contiene configuración, tokenizer y procesadores del backbone, y el código de carga apunta el nombre del backbone y el tokenizer a `vlm/` cuando está presente. Esto permite construir el modelo y su tokenizer sin acceso a la red, sin duplicar los pesos del backbone.

## Capacidades

- Percepción visual y comprensión de instrucciones en lenguaje natural para generar acciones robóticas (visión-lenguaje-acción).
- Control de políticas robóticas en el ecosistema LeRobot, con pre y post-procesadores incluidos.
- Carga offline completa: modelo, tokenizer y procesadores disponibles localmente.
- Procesamiento de entrada de vídeo/imagen según el backbone SmolVLM2-500M-Video-Instruct.
- Integración con el pipeline `robotics` de Hugging Face y la librería `lerobot`.
- No se documentan capacidades de tool calling, agentes multi-paso, thinking mode, audio ni soporte multilingüe explícito.

## Casos de uso

- Despliegue en robots aislados de la red: el repositorio permite cargar la política sin descargas, útil en laboratorios con conectividad restringida o en producción con requisitos de reproducibilidad.
- Reproducción de experimentos: al ser una copia exacta de `lerobot/smolvla_base`, sirve para replicar resultados de la política `policy-c` con un artefacto versionado y autocontenido.
- Archivado a largo plazo: un único repositorio de 0,9 GB con pesos, tokenizer y procesadores evita la dependencia de múltiples repositorios upstream que podrían cambiar.
- Evaluación de políticas VLA ligeras: con 450 M de parámetros, es viable para pruebas de manipulación en bancos de trabajo con GPUs de gama media.
- Base para fine-tuning: al estar en formato LeRobot y licencia Apache 2.0, puede adaptarse a tareas específicas de manipulación sin restricciones de uso comercial.
- Integración en pipelines de CI: permite tests automatizados de carga e inferencia sin red, verificando que el checkpoint y el tokenizer se construyen correctamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parámetros en fp32 los pesos ocupan ~1,8 GB, y en fp16/bf16 ~0,9 GB, a lo que hay que sumar activaciones y buffers de vídeo.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, una GPU consumer con 8 GB o más debería ser suficiente para inferencia en precisión reducida.
- Cabe en GPU consumer: previsiblemente sí (RTX 3060/4060 y superiores), aunque no hay confirmación del autor.
- Opciones de despliegue: librería `lerobot` (formato nativo del checkpoint); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| policy-c-weights (este) | 450.046.176 | no disponible | Apache 2.0 | Hugging Face, offline-ready |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face |
| HuggingFaceTB/SmolVLM2-500M-Video-Instruct | ~500 M (backbone) | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: replica `lerobot/smolvla_base` sin fine-tuning declarado, por lo que no cabe esperar mejoras de capacidad frente al original.
- No se documentan sesgos, tasas de alucinación ni evaluación de robustez; al tratarse de una política robótica, los errores pueden traducirse en acciones físicas incorrectas.
- No hay información sobre idiomas soportados ni sobre el contexto máximo del backbone.
- El uso comercial está permitido por Apache 2.0, pero se debe mantener la atribución a SmolVLA (equipo LeRobot) y SmolVLM2 (equipo Hugging Face TB).
- El repositorio tiene 61 descargas y 0 likes, sin validación comunitaria; conviene verificar la integridad de los pesos antes de usarlo en producción.
- La fecha de creación indicada (2026-11-22) es posterior a la actual, lo que sugiere un posible error de metadatos; conviene contrastarlo con el repositorio original.

## Enlaces

- Repositorio del modelo: https://huggingface.co/lucaslim/policy-c-weights
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Backbone VLM: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
