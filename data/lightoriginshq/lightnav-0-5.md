# LightOriginsHQ/LightNav-0.5

## Resumen

LightNav-0.5 es un modelo de navegacion encarnada (embodied navigation) desarrollado por LightOriginsHQ que combina un backbone de lenguaje y vision Qwen3.5 de 4B parametros con un sistema de tokens de accion especificos para control de robots. El modelo resuelve el problema de la navegacion generalista en entornos reales: un unico conjunto de pesos es capaz de seguir instrucciones de lenguaje de forma larga, buscar objetos de vocabulario abierto y rastrear personas, funcionando a traves de distintas configuraciones de camara, velocidades de desplazamiento y morfologias de robot.

La propuesta central del trabajo es el concepto de Real2Sim2Real con "codigo como mundo": Light World Engine anade generacion procedural de escenas junto a la reconstruccion basada en escaneos, lo que permitio escalar los entornos de entrenamiento de mas de 2.000 a mas de diez mil en tres meses, y los datos de post-entrenamiento de mas de 4.000 horas a aproximadamente 20.000 horas repartidas en millones de episodios de navegacion. Segun el autor, la mejora del modelo proviene de nuevos entornos de entrenamiento mas que de mas episodios en los existentes.

El modelo tiene 4.549.853.696 parametros totales (bf16, safetensors) y se distribuye bajo la licencia propietaria "light-license". Es relevante ahora porque demuestra generalizacion zero-shot entre morfologias, tareas y escenas con un solo conjunto de pesos, algo poco habitual en el estado del arte de vision-language-action aplicado a navegacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen3.5 4B) con embeddings de tokens de navegacion y accion RVQ |
| Parametros totales | 4.549.853.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | light-license (licencia "other", propietaria) |
| Formato de pesos | safetensors (bf16), con `model.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo parte de un backbone Qwen3.5 de 4B parametros en bf16. Los tokens de apuntado (pointing) y de accion son filas ordinarias de la tabla de embeddings, lo que permite cargar el checkpoint con `transformers` estandar (version 5.9) y con vLLM (0.19.1) sin modificaciones. La entrada es un historial de fotogramas RGB egocentricos a 10 Hz junto con una instruccion en lenguaje natural; cada fotograma entra en el codificador visual con su propia relacion de aspecto bajo un presupuesto de pixeles por camara. Se soportan camaras pinhole frontal (cualquier relacion de aspecto), ojo de pez, panorama y rigs multicamara calibrados.

La salida combina tokens de apuntado (un punto de affordance y un punto de objeto, dos tokens de eje cada uno, o un estado de giro/parada/espera/no visible) seguidos de tres tokens de accion RVQ. El decodificador de acciones usa un codebook residual de 3 x 256 con horizonte 10, que se decodifica en un chunk de `(10, 3)` waypoints locales al robot `[forward_m, lateral_m (+izquierda), yaw_rad (+antihorario)]`, escalados por los limites de velocidad del cuerpo del robot. El prompt incluye el tipo de cuerpo, radio, altura, velocidad maxima y tasa de giro maxima.

El entrenamiento se basa en el pipeline Real2Sim2Real del autor: Light World Engine combina reconstruccion basada en escaneos con generacion procedural de escenas para producir mas de diez mil entornos y aproximadamente 20.000 horas de datos de post-entrenamiento en millones de episodios. No se detalla en la informacion disponible si hubo RLHF o DPO, ni el numero exacto de tokens de texto empleados.

## Capacidades

- Navegacion por instrucciones de lenguaje de forma larga (VLN-CE): sigue descripciones multi-clausula como "pasa la cocina, gira a la derecha al salon y detente junto a la silla roja".
- Busqueda de objetos de vocabulario abierto (ObjectNav, HM3D-OVON), incluyendo sinonimos y objetos no vistos en entrenamiento.
- Rastreo visual de personas (visual tracking) mediante el bundle de action-tokenizer `trackvla`.
- Ejecucion de tareas de navegacion y seguimiento con un unico conjunto de pesos, sin fine-tuning por benchmark.
- Soporte de multiples morfologias de robot: el prompt declara tipo de base, radio, altura y limites de velocidad, y las acciones se expresan relativas a esos limites.
- Soporte de multiples configuraciones de camara: pinhole, ojo de pez, panorama y rigs multicamara calibrados.
- Salida de waypoints locales al robot a 10 Hz, con horizonte de 10 pasos.
- Capacidad de emitir estados de giro, parada, espera y objeto no visible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Navegacion por instrucciones en robots moviles de interior: el modelo recibe el flujo de camara a 10 Hz y una instruccion en lenguaje natural y emite waypoints locales que el stack de control del robot ejecuta, sin necesidad de mapas previos ni fine-tuning por edificio.
- Busqueda de objetos en almacenes y hogares: con ObjectNav y HM3D-OVON, el robot puede localizar objetos descritos por el usuario (incluidos sinonimos) en entornos no vistos, lo que resulta adecuado para tareas de picking asistido o inventario.
- Rastreo de personas en entornos dinamicos: usando la tarea `tracking`, el robot puede seguir a un usuario que se desplaza por un pasillo o una sala manteniendo la persona en el campo de vision.
- Robots con configuraciones de camara heterogeneas: al soportar pinhole, ojo de pez, panorama y rigs multicamara, el mismo checkpoint sirve para flotas con hardware distinto sin reentrenar.
- Evaluacion y benchmarking en simulacion: el repositorio incluye recetas para Habitat VLN-CE, ObjectNav, HM3D-OVON y EVT-Bench, lo que permite reproducir resultados y comparar variantes de camara y cuerpo.
- Despliegue en produccion con vLLM: al cargar con vLLM 0.19.1 y exponer un servidor WebSocket (`lightnav-serve`), se puede integrar en un pipeline de inferencia remota donde el robot envia fotogramas y recibe waypoints.
- Prototipado rapido offline: el comando `lightnav-predict` permite evaluar el modelo sobre un clip de video sin montar el robot, util para validar instrucciones y comportamientos antes del despliegue fisico.

## Benchmarks y rendimiento

Tasa de exito (%) con un unico conjunto de pesos y sin fine-tuning por benchmark, segun la model card:

| Benchmark | LightNav-0 (pinhole) | LightNav-0.5 (pinhole) | LightNav-0.5 (panorama) |
|---|---|---|---|
| R2R-CE val-unseen | 68.5 | 76.0 | 79.5 |
| RxR-CE val-unseen | 73.6 | 82.2 | 85.3 |
| ObjectNav MP3D | 53.3 | 62.2 | 65.8 |
| ObjectNav HM3D v1 | 74.5 | 78.6 | 80.1 |
| ObjectNav HM3D v2 | 79.5 | 82.3 | 83.8 |
| HM3D-OVON val-seen | 55.3 | 60.3 | 63.0 |
| HM3D-OVON val-seen-synonyms | 54.6 | 61.3 | 65.3 |
| HM3D-OVON val-unseen | 47.0 | 53.8 | 58.0 |
| EVT-Bench STT | 91.7 | 90.6 | 91.2 |
| EVT-Bench DT | 82.6 | 81.7 | 82.8 |
| INSIGHT-Bench v2 | 58.4 | 69.6 | no disponible |
| LightWorld-Bench (media) | 22.9 | 72.6 | no disponible |

Las tablas completas con baselines, SPL y otras metricas estan en el repositorio de codigo, segun indica el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.549.853.696 parametros en bf16, los pesos ocupan aproximadamente 9,1 GB (tamano del repo), por lo que se necesita algo mas de 9 GB de VRAM solo para pesos; el margen adicional depende del codificador visual, el buffer de fotogramas y el backend.
- GPU recomendadas: A100, H100 o L40S para despliegue con vLLM y procesamiento de video a 10 Hz; RTX 4090 (24 GB) es suficiente para cargar los pesos en bf16 con margen.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM en bf16; en GPUs con menos memoria seria necesario cuantizar, aunque no se documentan tipos de cuantizacion en la informacion disponible.
- Opciones de despliegue: vLLM 0.19.1 y `transformers` 5.9 (segun la model card), con el paquete `lightnav[vllm,video]` que incluye `lightnav-predict`, `lightnav-serve` y `lightnav-ws-client`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightNav-0.5 | 4,55B | no disponible | Navegacion VLN/ObjectNav/tracking | light-license (propietaria) | Hugging Face + repo GitHub |
| LightNav-0 | no disponible | no disponible | Navegacion VLN/ObjectNav/tracking | no disponible | Hugging Face |
| Alternativas de navegacion VLA de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos sobre otros modelos comparables de la misma categoria (navegacion encarnada con backbone VLM de ~4B) para establecer una comparativa con parametros, contexto y rendimiento verificables.

## Limitaciones y advertencias

- Licencia propietaria "light-license": es necesario revisar el archivo `LICENSE` del repositorio antes de cualquier uso comercial; la model card no detalla las condiciones.
- No se documentan los idiomas soportados; las instrucciones de ejemplo estan en ingles y no hay evidencia de soporte multilingue.
- No se publica la longitud de contexto del backbone, lo que dificulta planificar instrucciones muy largas o historiales de video extensos.
- Riesgo de alucinacion de objetos y waypoints: el modelo puede emitir un estado de "objeto no visible" o apuntar a ubicaciones erroneas en escenas fuera de la distribucion de entrenamiento; los resultados en HM3D-OVON val-unseen (58,0% en panorama) indican que el rendimiento cae en objetos no vistos.
- La evaluacion se realiza principalmente en simulacion (Habitat, EVT-Bench, LightWorld-Bench); el rendimiento en robots fisicos no se cuantifica en la informacion disponible.
- El rendimiento depende de la calibracion de la camara y de la declaracion correcta del cuerpo del robot en el prompt (radio, altura, limites de velocidad); errores en estos parametros degradan la ejecucion de waypoints.
- No se detallan sesgos demograficos ni de otro tipo del backbone Qwen3.5 en la informacion proporcionada.
- El modelo requiere un stack especifico (`lightnav`, vLLM 0.19.1, transformers 5.9) y bundles de action-tokenizer referenciados por `eval_config.json`; un empaquetado incorrecto rompe la decodificacion de acciones.

## Enlaces

- Hugging Face: https://huggingface.co/LightOriginsHQ/LightNav-0.5
- Modelo predecesor: https://huggingface.co/LightOriginsHQ/LightNav-0
- Repositorio de codigo (inferencia, serving, evaluacion): https://github.com/lightorigins/LightNav-0.5
- Licencia: archivo `LICENSE` dentro del repositorio de Hugging Face
