# allenai/maniflow-tb

## Resumen

ManiFlow-tb es un modelo de accion de bajo nivel (low-level action model) desarrollado por el Allen Institute for AI (AI2) dentro del proyecto ToyBlocks, un sistema robotico de apilamiento de bloques. El modelo traduce observaciones visuales y estado del robot en secuencias de acciones motoras para un brazo Franka en simulacion, resolviendo tareas de pick-and-place y rotacion en el sitio de tres bloques sobre una mesa. Se publica como el componente de control motor del pipeline ToyBlocks, que combina una politica de alto nivel (que genera un plan y un mapa de calor objetivo) con este modelo de bajo nivel que ejecuta las acciones.

Tecnicamente es un modelo multimodal de tipo ManiFlowMultiModal con una cabeza de accion DiTX de 12 capas, 8 cabezas de atencion y anchura 768, con 322,5 millones de parametros almacenados en bf16. Utiliza flow matching con entrenamiento de consistencia y 12 pasos de integracion en inferencia. Acepta imagenes RGB frontales y de la pinza a 224x224 procesadas por un encoder CLIP ViT-B/16, un vector de estado del robot de 9 dimensiones, el nombre de la tarea codificado con T5-small y un token de mapa de calor objetivo inyectado desde la politica de alto nivel.

Su relevancia es acotada pero concreta: es un ejemplo abierto (licencia Apache 2.0) de modelo de politica visomotora para manipulacion robotica, con codigo de entrenamiento y datos publicados, lo que lo hace util como referencia reproducible para investigacion en imitation learning y flow matching aplicado a control. No es un modelo de lenguaje ni un modelo de proposito general; su ambito es estrictamente la simulacion ToyBlocks con un brazo Franka.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ManiFlowMultiModal con cabeza de accion DiTX (12 capas, 8 cabezas, anchura 768) |
| Parametros totales | 322,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; horizonte de prediccion de 50 pasos, ejecuta chunks de 25 acciones) |
| Tipos de cuantizacion | no disponible (pesos en bf16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (el nombre de tarea se codifica con T5-small en `language_mode: action_only`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ManiFlowMultiModal, un transformer multimodal que fusiona observaciones visuales (dos camaras RGB: frontal y de pinza, codificadas con CLIP ViT-B/16), estado propioceptivo del robot (vector de 9 dimensiones), la descripcion textual de la tarea (T5-small con `language_mode: action_only`) y un token de mapa de calor objetivo procedente de la politica de alto nivel (`target_injection_mode: token`, codificado por el encoder RGB compartido con `heatmap_encoder_type: shared_rgb`). La salida es una cabeza de accion DiTX que genera un chunk de 25 acciones ejecutadas de 9 dimensiones en modo absoluto (`action_mode: abs`), con horizonte de prediccion de 50. La ultima dimension codifica el modo de juego (1 play, 0 pause, -1 skill done), entrenado con `pause_on_attempt: true`, y debe realimentarse al modelo cuando vale 1 o 0.

El entrenamiento usa flow matching con consistency training e integracion en 12 pasos durante inferencia. Se entreno durante 200.000 pasos en 8 GPUs con batch por dispositivo de 128, optimizador AdamW (lr 1e-4, betas 0.9/0.95, weight decay 1e-3), scheduler coseno con 500 pasos de warmup y precision mixta bf16. Los datos son tres datasets LeRobot generados por ToyBlocks de manipulacion de bloques sobre mesa. Los pesos publicados son los pesos online (no EMA) del paso final 200.000. El repositorio replica el directorio de un run de entrenamiento e incluye `checkpoints/steps_200000_model.safetensors`, `config.yaml` (del que ToyBlocks lee ajustes de modelo y accion) y `stats.json` con las estadisticas de normalizacion de los datos de entrenamiento.

## Capacidades

- Generacion de acciones motoras de 9 dimensiones para un brazo Franka en simulacion (chunks de 25 acciones, horizonte de prediccion 50).
- Manipulacion de bloques: pick-and-place y rotacion en el sitio de tres bloques sobre una mesa.
- Percepcion visomotora multimodal: procesa imagenes RGB frontales y de pinza a 224x224 mediante CLIP ViT-B/16.
- Condicionamiento por tarea: acepta el nombre de la tarea codificado con T5-small.
- Integracion con politica jerarquica: consume un token de mapa de calor objetivo generado por una politica de alto nivel.
- Control de modo de ejecucion: predice modo play/pause/skill done, permitiendo pausas durante el intento.
- No soporta tool calling, function calling, agentes de texto, razonamiento simbolico, matematicas, codigo ni capacidades multilingues en el sentido de un LLM.

## Casos de uso

- Investigacion en imitation learning: usar el modelo y su codigo de entrenamiento como referencia reproducible para estudiar flow matching con consistency training aplicado a control motor, partiendo de los pesos y configuracion publicados.
- Benchmark de politicas de bajo nivel: evaluar en el simulador ToyBlocks la tasa de exito de un modelo de accion dado frente a este, con el pipeline `scripts/launch_eval.py --policy maniflow` y condiciones controladas (128 episodios, politica de alto nivel oraculo).
- Desarrollo de sistemas jerarquicos de robotica: integrar este modelo como capa de ejecucion motora bajo una politica de alto nivel que genere planes y mapas de calor objetivo, validando la interfaz de inyeccion de token.
- Estudio de robustez en simulacion: analizar la variabilidad entre ejecuciones (los runs difieren por falta de determinismo bit a bit en simulacion e inferencia por lotes) para caracterizar la fiabilidad de politicas visomotoras.
- Generacion de datos sinteticos de manipulacion: usar el modelo dentro de ToyBlocks para producir trayectorias de bloques que alimenten datasets LeRobot adicionales.
- Prototipado de tareas de pick-and-place en mesa: adaptar el pipeline a variantes de la tarea de tres bloques para validar rapidamente cambios en la politica de alto nivel sin reentrenar el modelo de bajo nivel.
- Docencia y divulgacion: emplear un modelo abierto y de tamano moderado (322,5 M) con datos y codigo publicados para explicar pipelines completos de robotica aprendida de extremo a extremo.

## Benchmarks y rendimiento

Evaluacion en bucle cerrado en simulacion ToyBlocks con politica de alto nivel oraculo, 128 episodios de un conjunto de validacion retenido de tareas de tres bloques, limite de tiempo de 3x la demostracion experta mas larga (194 s):

| Run | Exito | Exito al final del episodio | Colision |
|---|---|---|---|
| 1 | 73/128 (57 %) | 64 | 32 |
| 2 | 75/128 (59 %) | 67 | 32 |
| 3 | 76/128 (59 %) | 66 | 30 |
| 4 | 69/128 (54 %) | 63 | 38 |

Los cuatro runs usan los mismos episodios y ajustes; los runs 1, 2 y 4 reparten episodios en 7 GPUs de evaluacion y el run 3 en 1. Las diferencias se deben a que la simulacion y la inferencia por lotes no son deterministas bit a bit: dos runs coinciden en 82 a 97 de los 128 episodios. Con el limite de tiempo por defecto de 30 s, la mayoria de episodios expira antes de completar la tarea (26 a 28 de 128 tienen exito), lo que mide el limite y no el modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 322,5 M de parametros en bf16 los pesos ocupan aproximadamente 0,65 GB, por lo que el modelo cabe holgadamente en GPUs de consumo, aunque el consumo real depende de los encoders CLIP ViT-B/16 y T5-small y del pipeline de ToyBlocks.
- GPU recomendadas: no se especifican en la informacion disponible; el entrenamiento uso 8 GPUs y la evaluacion se ejecuto en 1 o 7 GPUs de evaluacion (modelos no detallados).
- Cabe en GPU de consumo: si, por tamano de pesos; no se confirma en la documentacion.
- Opciones de despliegue: ToyBlocks como servidor de politica (`scripts/launch_eval.py --policy maniflow`), con el paquete `baselines/hvla` del codigo de ToyBlocks para cargar el modelo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencias del mismo ambito podrian considerarse otras politicas visomotoras para manipulacion (por ejemplo, variantes de diffusion policy o VLA como OpenVLA), pero no se dispone de datos de rendimiento comparables en la documentacion proporcionada, por lo que la comparacion cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Ambito restringido: entrenado solo con datos simulados de un brazo Franka y tres bloques sobre mesa; no se ha validado en robot real ni en otras tareas.
- No determinismo: la simulacion y la inferencia por lotes no son deterministas bit a bit; el mismo episodio puede pasar de exito a fallo entre runs.
- Dependencia de la politica de alto nivel: la evaluacion usa un plan oraculo; el rendimiento real con una politica de alto nivel imperfecta no esta caracterizado.
- Sensibilidad al limite de tiempo: con el limite por defecto de 30 s la mayoria de episodios expira; es necesario ajustar `--expert-timeout-scale` para medir el modelo y no el limite.
- Sin benchmarking de seguridad: el modelo no ha pasado evaluaciones de seguridad y debe usarse exclusivamente conforme al protocolo de investigacion indicado.
- Sin capacidades de lenguaje, codigo, matematicas ni tool calling; no es adecuado para tareas de NLP.
- Sesgos conocidos: no documentados; al entrenarse en simulacion, la brecha sim a real (sim-to-real gap) es un riesgo relevante no cuantificado.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de validacion fuera de simulacion desaconseja su uso en produccion robotica sin evaluacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/maniflow-tb
- Blog de ToyBlocks: https://allenai.org/blog/toyblocks
- Codigo de ToyBlocks: https://github.com/allenai/toyblocks
- Codigo de entrenamiento ManiFlow: https://github.com/allenai/maniflow-tb
- Datos de ToyBlocks: https://huggingface.co/datasets/allenai/toyblocks-data
