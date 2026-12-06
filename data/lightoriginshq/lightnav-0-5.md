# LightOriginsHQ/LightNav-0.5

## Resumen

LightNav-0.5 es un modelo de navegacion encarnada (embodied navigation) desarrollado por LightOriginsHQ, construido sobre el backbone Qwen3.5 de 4B parametros. Resuelve el problema de la navegacion generalista en robots: un unico conjunto de pesos es capaz de seguir instrucciones de lenguaje natural de forma extensa, buscar objetos de vocabulario abierto y rastrear personas, funcionando a traves de distintas configuraciones de camara, velocidades de desplazamiento y morfologias de robot. Es la evolucion de LightNav-0, que ya demostro generalizacion zero-shot entre cuerpos, tareas y escenas mediante experiencia sintetizada en simulacion.

La innovacion central de esta version es el llamado Light World Engine, que anade generacion procedural de escenas al pipeline Real2Sim2Real junto con la reconstruccion basada en escaneos. En tres meses, los entornos de entrenamiento pasaron de mas de 2.000 a mas de diez mil, y los datos de post-entrenamiento crecieron de mas de 4.000 horas a aproximadamente 20.000 horas repartidas en millones de episodios de navegacion.

El modelo consume una historia de fotogramas RGB egocentricos a 10 Hz junto con una instruccion en lenguaje natural, y emite waypoints locales al robot en forma de tokens de accion RVQ. Con 4.549.853.696 parametros y pesos en bf16, es relevante ahora porque demuestra que escalar entornos de entrenamiento (y no solo episodios) mejora de forma sostenida la generalizacion en navegacion, un cuello de botella clasico del campo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language-action) sobre backbone Qwen3.5 (4B) |
| Parametros totales | 4.549.853.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos publicados); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | light-license (license: other) |
| Formato de pesos | safetensors (bf16), con index de shards |
| Entrada | Historia de fotogramas RGB egocentricos a 10 Hz + instruccion en lenguaje natural |
| Camaras soportadas | Pinhole frontal, ojo de pez, panorama y rigs multicamara calibrados |
| Salida | Tokens de pointing + 3 tokens de accion RVQ que decodifican a (10, 3) waypoints locales |
| Tokenizador de accion | RVQ, 3 x 256 codebook residual, horizonte 10 |
| Libreria | transformers (5.9), compatible con vLLM (0.19.1) |
| Tamano del repo | 9.1 GB |

## Arquitectura y entrenamiento

LightNav-0.5 emplea un backbone Qwen3.5 de 4B parametros en bf16 al que se anaden embeddings de tokens de navegacion. Los tokens de pointing y de accion son filas ordinarias de la tabla de embeddings, lo que permite cargar el checkpoint con transformers estandar y con vLLM sin modificaciones. La entrada combina una secuencia de fotogramas RGB egocentricos a 10 Hz con una instruccion en lenguaje natural; cada fotograma entra al encoder de vision con su propia relacion de aspecto bajo un presupuesto de pixeles por camara. El prompt incluye el cuerpo del robot (tipo de base, radio, altura, velocidad lineal maxima y velocidad de giro maxima), y los tokens de accion se expresan relativos a esos limites.

La salida se compone de tokens de pointing (un punto de affordance y un punto de objeto, dos tokens de eje cada uno, o un estado de giro/parada/espera/no visible) seguidos de tres tokens de accion RVQ. El bundle del tokenizador de accion decodifica esos tokens en un chunk (10, 3) de waypoints locales al robot con formato [forward_m, lateral_m (+izquierda), yaw_rad (+antihorario)], escalados por los limites de velocidad del cuerpo. El entrenamiento se apoya en el pipeline Real2Sim2Real ampliado con el Light World Engine, que combina generacion procedural de escenas con reconstruccion basada en escaneos, alcanzando mas de diez mil entornos y aproximadamente 20.000 horas de datos de post-entrenamiento en millones de episodios. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Seguimiento de instrucciones de navegacion de forma extensa (long-form language instructions) en entornos interiores.
- Busqueda de objetos de vocabulario abierto (open-vocabulary object navigation).
- Rastreo de personas (visual tracking / person following).
- Navegacion zero-shot entre morfologias de robot, configuraciones de camara y velocidades de desplazamiento.
- Procesamiento de multiples tipos de camara: pinhole frontal con cualquier relacion de aspecto, ojo de pez, panorama y rigs multicamara calibrados.
- Emision de waypoints locales al robot mediante tokens de accion RVQ con horizonte de 10 pasos.
- Estados de accion explicitos: giro, parada, espera y objeto no visible.
- Salida de tokens de pointing para affordance y localizacion de objeto.
- Integracion con vLLM para servicio y con un protocolo WebSocket para control en tiempo real.

## Casos de uso

- Navegacion por instrucciones en robots de servicio: el modelo recibe una instruccion como "pasa la cocina, gira a la derecha al salon y detente junto a la silla roja" y emite waypoints locales, adecuado por su soporte de instrucciones extensas y su capacidad de operar a 10 Hz.
- Busqueda de objetos en almacenes o hogares: con ObjectNav de vocabulario abierto, el robot puede localizar objetos no vistos en entrenamiento, util para tareas de recogida o inventario.
- Rastreo de personas en entornos interiores: el prompt de tracking permite seguir a un usuario a traves de pasillos y salas, apropiado para robots de asistencia o acompanamiento.
- Robots con configuraciones de camara heterogeneas: al soportar pinhole, ojo de pez, panorama y rigs multicamara, un mismo modelo sirve para flotas con hardware distinto sin reentrenamiento.
- Despliegue en plataformas con distintos cuerpos: el prompt codifica radio, altura y limites de velocidad, de modo que el mismo checkpoint controla robots con base diferencial o point-turn y distintas velocidades maximas.
- Evaluacion y simulacion en Habitat: las recetas de VLN-CE, ObjectNav, HM3D-OVON y EVT-Bench del repositorio permiten validar el modelo en simulacion antes de desplegarlo en hardware real.
- Prototipado rapido con inferencia offline: el comando lightnav-predict permite ejecutar predicciones sobre un clip de video sin montar el stack completo de robotica.

## Benchmarks y rendimiento

Tasa de exito (%) con un unico conjunto de pesos y sin fine-tuning por benchmark. Los datos de SPL y las tablas completas con baselines estan en el repositorio de codigo.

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

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.549.853.696 parametros en bf16, los pesos ocupan aproximadamente 9,1 GB; anadiendo cache KV y buffers de vision, se recomienda un minimo de 12-16 GB de VRAM para bf16.
- GPU recomendadas: A100, H100 o L40S para servicio con vLLM; RTX 4090 (24 GB) para inferencia en bf16 con margen.
- Cabe en GPU de consumo: si, en RTX 4090 y modelos con 16 GB o mas en bf16; en GPUs de 8-12 GB requeriria cuantizacion, que no esta documentada en la informacion disponible.
- Opciones de despliegue: transformers (5.9), vLLM (0.19.1), servidor WebSocket propio (lightnav-serve) y cliente lightnav-ws-client; el paquete se instala con el extra [vllm,video].
- Latencia y throughput: no disponibles en la informacion proporcionada; el modelo opera sobre historia de fotogramas a 10 Hz, lo que fija el ritmo de inferencia en tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightNav-0.5 | 4,55B | no disponible | Navegacion VLA sobre Qwen3.5 | light-license | Hugging Face + GitHub |
| LightNav-0 | no disponible | no disponible | Navegacion VLA (version previa) | no disponible | Hugging Face |
| Modelos VLA genericos (p. ej. basados en Qwen-VL) | variable | no disponible | Vision-language-action general | variable | variable |

La comparacion cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada mas alla de la evolucion respecto a LightNav-0, cuyos resultados se recogen en la tabla de benchmarks.

## Limitaciones y advertencias

- La licencia light-license es de tipo "other"; es necesario revisar el archivo LICENSE del repositorio para conocer las restricciones de uso comercial antes de desplegar en produccion.
- No se especifican los idiomas soportados; el rendimiento multilingue de las instrucciones no esta garantizado mas alla de lo documentado.
- No se detalla la longitud de contexto del backbone, lo que limita la planificacion de historias de fotogramas largas.
- Riesgo de alucinacion en la localizacion de objetos y en la interpretacion de instrucciones ambiguas, inherente a los modelos de lenguaje subyacentes.
- El rendimiento depende de la calibracion de la camara y del cuerpo del robot declarado en el prompt; configuraciones erroneas pueden degradar la navegacion.
- Los benchmarks se han obtenido en simulacion (Habitat, EVT-Bench); el comportamiento en hardware real puede diferir y requiere validacion.
- No se han publicado datos de sesgos, cuantizaciones alternativas ni latencias de produccion en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LightOriginsHQ/LightNav-0.5
- Version previa LightNav-0: https://huggingface.co/LightOriginsHQ/LightNav-0
- Repositorio de codigo (inferencia, serving y evaluacion): https://github.com/lightorigins/LightNav-0.5
- Licencia: LICENSE (referenciada en el repositorio del modelo)
