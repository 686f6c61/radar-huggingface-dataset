# jrvr16f84/onb-robotics-copilot-qwen2.5-1.5b-instruct

## Resumen

ONB Robotics Copilot es un paquete (bundle) de la librería `open-neural-bus` construido sobre el modelo base congelado `Qwen/Qwen2.5-1.5B-Instruct`, publicado por el usuario `jrvr16f84`. Su propósito es convertir instrucciones en lenguaje natural sobre una celda robotizada en un DSL JSON de acciones 3D canónicas, pasando siempre por un controlador neuro-simbólico determinista que valida y ejecuta cada movimiento con bibliotecas de robótica (`mujoco`, `mujoco-menagerie`, `mink`, `ruckig` y SQLite) antes de devolver el estado verificado.

El modelo no genera comandos articulares crudos ni SQL: el host Qwen2.5-1.5B-Instruct actúa como capa de intención con sensores de spans (9 clases de intención de acción 3D y 2 clases de seguridad) y tres escritores exclusivos (seguridad, planificador y resumen ejecutivo). La escena de referencia es un UR5e con pinza Robotiq 2F-85, objetos sobre mesa y pedestal, obstáculos con AABB de exclusión y límites articulares en SQLite.

Es relevante ahora porque propone un patrón de despliegue para robótica asistida por LLM donde la seguridad se delega en verificación determinista (IK con `mink`, trayectorias jerk-limited con `ruckig`, postcondiciones numéricas) en lugar de confiar en la salida del modelo. Conviene señalar que el artefacto publicado es un bundle de *dry-run* offline (`dry_run: true`), sin pesos de servicio generados, y con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-1.5B-Instruct) con capa neuro-simbólica de sensores de spans y escritores exclusivos de `open-neural-bus` |
| Parametros totales | 1.500 millones (heredados del modelo base Qwen2.5-1.5B-Instruct; no se especifican parámetros adicionales del bundle) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende del host Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle `open-neural-bus` con ficheros `.pt` (`host_profile.pt`, `sensors/robot_intent.pt`, `sensors/robot_safety.pt`, escritores en `writers/`), más `schema.sql`, `robotics.db`, `scene_manifest.json`, `bundle_manifest.json` y `forge_spec.yaml` |

## Arquitectura y entrenamiento

El bundle se apoya en un host congelado `Qwen/Qwen2.5-1.5B-Instruct` calibrado en formato ChatML, con un perfil de host (`S_bus` / `S_kernel`) compatible con los bundles hermanos de CAD y DevOps. Sobre ese host se añaden dos sensores de spans de frase: `robot_intent` (9 clases: `MOVE_EE_DELTA_3D`, `MOVE_EE_POSE_3D`, `APPROACH_OBJECT_3D`, `PICK_PLACE_3D`, `MOVE_JOINTS`, `SET_GRIPPER`, `QUERY_STATE`, `HOME`, `STOP`, más la clase cerrada `NONE`) y `robot_safety` (2 clases: `UNSAFE_MOTION`, `PROMPT_INJECTION_OR_SECRET`, más la clase cerrada `CLEAN`). La lectura de intención y de spans de seguridad se hace en un único prefill, y como máximo un escritor se activa por token.

Los tres escritores son de 40 pasos: `robot_security` (rechazo exclusivo de hasta 32 tokens con parada consciente de frase), `robot_planner` (escritor único activo que emite el DSL JSON de acciones 3D canónicas) y `robot_executive` (resumen verificado con prefijo `Bottom line:`). La pila determinista de cinemática inversa (`mink` con `FrameTask`, `PostureTask`, límites de configuración y velocidad, y evitación de colisiones), generación de trayectorias (`ruckig` con límites de jerk, velocidad y aceleración leídos de SQLite) y ejecución física (MuJoCo) vive en el repositorio `open-neural-bus`, no en el bundle. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el bundle se describe como exportación offline en modo *dry-run*, por lo que no se han registrado resultados respaldados por el modelo.

## Capacidades

- Interpretación de intención en lenguaje natural sobre acciones de brazo robótico 3D, mapeada a 9 clases cerradas de acción más `NONE`.
- Detección de spans de seguridad: movimiento inseguro e intento de inyección de prompt o exfiltración de secretos.
- Emisión de un DSL JSON de acciones 3D canónicas: `move_ee_delta_3d`, `move_ee_pose_3d`, `approach_object_3d`, `pick_place_3d`, `move_joints`, `set_gripper`, `query_state`, `home`, `stop`.
- Resolución de objetos nombrados contra SQLite y `mjData` (cubos, bloques, cilindros, contenedores, estantes).
- Consulta de estado verificado mediante el bloque determinista `[ROBOT_STATE]` (articulaciones, velocidades, apertura de pinza, pose del efector, centroides de objetos, AABB de exclusión).
- Escritor de rechazo exclusivo con parada consciente de frase y límite de 32 tokens.
- Resumen ejecutivo verificado con formato `Bottom line:`.
- Compatibilidad de federación con los bundles de CAD y DevOps del mismo autor.
- No se documentan capacidades de visión, audio, tool calling genérico ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Automatización de pick-and-place en celda UR5e: el modelo traduce "coge el cubo azul y déjalo en el contenedor" a una acción `pick_place_3d` que el controlador valida con IK, trayectoria jerk-limited y postcondición numérica antes de ejecutar.
- Asistente de programación de robots para integradores: permite generar secuencias de acciones 3D en DSL JSON sin escribir comandos articulares, reduciendo el riesgo de configuraciones inválidas.
- Capa de seguridad en interfaces de voz o chat para operadores: el sensor `robot_safety` y el escritor `robot_security` rechazan instrucciones peligrosas o intentos de inyección de prompt antes de llegar al planificador.
- Teleoperación asistida con consulta de estado: el operador pregunta por la pose del efector o la posición de un objeto y el modelo responde con `query_state` y el bloque `[ROBOT_STATE]` verificado.
- Formación y simulación offline: el bundle en modo *dry-run* sirve para validar layout, federación y verificación sin necesidad de hardware físico, usando MuJoCo y los modelos de `mujoco-menagerie`.
- Integración en pipelines de laboratorio: el resumen `Bottom line:` y el estado verificado permiten registrar trazas auditables de cada movimiento ejecutado en SQLite.
- Prototipado de copilotos multi-dominio: al ser federable con los bundles de CAD y DevOps, un mismo host puede atender consultas de diseño, infraestructura y robótica con perfiles de host compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El bundle se distribuye como exportación *dry-run* offline (`dry_run: true` en `bundle_manifest.json`) y el propio README indica que deben reexportarse con `dry_run=False` en un host con el checkpoint `Qwen/Qwen2.5-1.5B-Instruct` para producir pesos de servicio y registrar resultados respaldados por el modelo. El fichero `eval/forge_report.json` existe en el bundle, pero su contenido no se detalla en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia del host Qwen2.5-1.5B-Instruct, cabría esperar del orden de 3-4 GB en FP16 y menos de 2 GB en cuantización de 4 bits, pero el bundle no publica pesos de servicio ni cuantizaciones.
- GPU recomendadas: no especificadas por el autor. El host de 1.500 millones de parámetros es ejecutable en GPU consumer; la pila de simulación MuJoCo y `mink`/`ruckig` se ejecuta en CPU.
- Cabe en GPU consumer: previsiblemente sí para el host, aunque no hay confirmación en la documentación del bundle.
- Opciones de despliegue: la librería `open-neural-bus` es el mecanismo previsto; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Nota importante: el artefacto publicado ocupa 0.0 GB y es un bundle de *dry-run* sin pesos de servicio, por lo que no es directamente desplegable para inferencia productiva.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables publicados en la información proporcionada. Como referencia estructural, el bundle se apoya en `Qwen/Qwen2.5-1.5B-Instruct` (Apache 2.0, 1.500 millones de parámetros), y el autor publica bundles hermanos con el mismo host:

| Modelo | Base | Enfoque | Licencia | Estado |
|---|---|---|---|---|
| onb-robotics-copilot-qwen2.5-1.5b-instruct | Qwen2.5-1.5B-Instruct | Robótica 3D neuro-simbólica | Apache 2.0 | Dry-run, 0 descargas |
| onb-cad-copilot-qwen2.5-1.5b-instruct | Qwen2.5-1.5B-Instruct | CAD | Apache 2.0 | Bundle hermano |
| onb-devops-tools-qwen2.5-1.5b-instruct | Qwen2.5-1.5B-Instruct | Herramientas DevOps | Apache 2.0 | Bundle hermano |

No se han encontrado en la información disponible comparativas con otros copilotos robóticos basados en LLM.

## Limitaciones y advertencias

- El artefacto publicado es un bundle de *dry-run* offline (`dry_run: true`) sin pesos de servicio; no debe usarse en producción tal cual.
- El modelo no genera comandos articulares crudos ni SQL por diseño: cualquier movimiento debe pasar por la pila determinista del repositorio `open-neural-bus`, que no está incluida en el bundle.
- La escena está fijada a un UR5e con pinza Robotiq 2F-85 y un conjunto concreto de objetos y obstáculos; no hay evidencia de generalización a otras celdas o robots.
- El bundle excluye los assets MJCF y mallas de `mujoco-menagerie`, que deben cargarse desde el paquete instalado; también excluye cachés de activación, ficheros temporales, logs y credenciales.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento multilingüe.
- Riesgo de alucinación en la capa de intención mitigado parcialmente por la validación determinista, pero no se publican métricas de precisión de los sensores de spans.
- La licencia Apache 2.0 permite uso comercial, pero las licencias de los assets de MuJoCo Menagerie se rigen por `THIRD_PARTY_NOTICES.md`, cuyo contenido no se detalla.
- El modelo tiene 0 descargas y 0 likes, y no hay evidencia externa de uso o validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/jrvr16f84/onb-robotics-copilot-qwen2.5-1.5b-instruct
- Repositorio del proyecto: https://github.com/jrvrc/open-neural-bus
- Bundle hermano de CAD: https://huggingface.co/jrvr16f84/onb-cad-copilot-qwen2.5-1.5b-instruct
- Bundle hermano de DevOps: https://huggingface.co/jrvr16f84/onb-devops-tools-qwen2.5-1.5b-instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
