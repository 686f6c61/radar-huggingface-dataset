# Eurong2/cosmos3-policy-edge-openarm-render-current-rgb-fixed-slow07

## Resumen
`cosmos3-policy-edge-openarm-render-current-rgb-fixed-slow07` es un modelo de política robótica (visión-lenguaje-acción) publicado por Eurong2 en Hugging Face, derivado de Cosmos3-Edge y ajustado (fine-tuning) para el robot bimanual OpenArm. Genera comandos de articulación de 28 dimensiones en bloques (chunks) de 32 acciones a 20 Hz, tomando como entrada una vista RGB de la cámara de cabeza, un render del robot, el estado articular y una instrucción en lenguaje natural.

El modelo predice conjuntamente el futuro RGB, el futuro render y las acciones. Su rasgo distintivo frente a versiones anteriores es que las acciones pueden leer el flujo de render y el frame RGB actual, pero se bloquea la atención desde las acciones hacia el RGB futuro. Esta variante corrige un bug de entrenamiento presente en las versiones anteriores (`render-current-rgb` y `rgb-render`) relativo al nivel de ruido aplicado a las acciones. Además, el modelo se entrenó con movimientos ralentizados al 0,7x respecto a la velocidad original.

Se trata de un modelo de nicho y de publicación reciente (creado el 1 de enero de 2027) con cero descargas y cero likes, entrenado únicamente en simulación (7.069 episodios de pick-and-place, más 343 de validación) y sin evaluación todavía: no hay datos de error offline ni pruebas en lazo cerrado ni de ejecución real en el robot. Su relevancia radica en ser un experimento reproducible de política robótica abierta sobre OpenArm con Cosmos3-Edge, con código de servicio disponible en GitHub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política visión-lenguaje-acción basada en Cosmos3-Edge (modelo de difusión para generación conjunta de vídeo RGB, render y acciones; detalles internos no disponibles) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en bfloat16 y EMA en float32) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch distributed checkpoint (DCP) con dos copias: `net.*` (bfloat16) y `net_ema.*` (EMA, float32); sin estado del optimizador |

## Arquitectura y entrenamiento
El modelo parte de Cosmos3-Edge y aprende una política para OpenArm que predice de forma conjunta frames RGB futuros, renders futuros y comandos de articulación (28-D) en bloques de 32 acciones a 20 Hz. Las entradas son una vista RGB de cámara de cabeza, un render del robot desde la misma cámara, el estado articular y una instrucción de texto. Las acciones atienden al flujo de render y al frame RGB actual, pero la atención hacia el RGB futuro está explícitamente bloqueada, un diseño que evita que la política dependa de información futura no accesible en tiempo de ejecución.

El entrenamiento se realizó desde el modelo base corregido, con 60.000 pasos y batch de 32, sobre 7.069 episodios simulados de pick-and-place (343 reservados para validación), sin ningún dato de robot real. Los movimientos se grabaron a 0,7x de la velocidad original, desacelerados mediante interpolación de las mismas trayectorias. Para cada bloque de 32 acciones se usan 9 frames de vídeo RGB y 9 de render con resolución 256. La innovación principal respecto a versiones previas (`render-current-rgb` y `rgb-render`) es la corrección del bug de nivel de ruido en las acciones durante el entrenamiento; la versión solo-RGB nunca sufrió dicho bug.

## Capacidades
- Predicción de comandos articulares para robot bimanual OpenArm (28-D) con horizonte de 32 acciones (action chunk) a 20 Hz.
- Generación conjunta de vídeo RGB futuro y render del robot, condicionada a cámara de cabeza, estado articular y texto.
- Condicionamiento por instrucción en lenguaje natural.
- Control de flujo de atención entre modalidades: bloqueo de atención de acciones a RGB futuro.
- Normalización articular incluida (`openarm_index/oa_v5sq20_hand.npz`) para convertir salidas del modelo en comandos de articulación.
- No se documenta soporte de tool calling, agentes, modo de pensamiento ni capacidades multilingües.

## Casos de uso
- Automatización de pick-and-place en simulación: el modelo ejecuta tareas de recogida y colocación sobre OpenArm entrenado íntegramente en simulación, útil como baseline reproducible para comparar políticas antes de transferir a robot real.
- Evaluación de diseño sensorial en robótica: sirve para comparar el efecto de condicionar las acciones con render, RGB actual o ambos, dado que el autor publica versiones hermanas con distintas combinaciones.
- Investigación en atención multimodal para políticas: el bloqueo de atención hacia RGB futuro es un mecanismo concreto para estudiar dependencias de información futura en modelos de vídeo-acción.
- Generación de vídeo sintético de referencia: la predicción conjunta de RGB futuro y render permite validar visualmente si la política está consistente con el entorno simulado antes de mover el robot.
- Plataforma de pruebas de velocidad de ejecución: al estar entrenado con movimientos a 0,7x, permite analizar cómo la ralentización de trayectorias afecta a la precisión de las políticas en simulación.
- Desarrollo de servidores de política: el repositorio `openarm-mine/cosmos3_policy` ofrece un servidor (`policy_server_c3policy.py`) que sirve el checkpoint para integraciones experimentales en pipelines de control.
- Base para fine-tuning en robot real: al partir de Cosmos3-Edge con checkpoint abierto y script de descarga, sirve de punto de partida para experimentos de adaptación a datos reales de OpenArm.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el modelo no ha sido evaluado: no hay error offline, ni prueba en lazo cerrado, ni ejecución sobre el robot.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el repositorio ocupa 20,2 GB y el checkpoint incluye pesos en bfloat16 y EMA en float32, lo que sugiere un modelo de tamaño considerable pero sin cifra confirmada.
- GPU recomendadas: no disponible.
- Uso en consumer GPU: no disponible; no se ha confirmado que quepa en GPUs de consumo.
- Opciones de despliegue: servidor propio `policy_server_c3policy.py` del repositorio `EuroMinyoung186/openarm-mine` (ruta `cosmos3_policy`), con dependencias de VAE (`Wan2.2_VAE.pth`) y tokenizador de texto de Cosmos3-Edge. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Evaluación | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (`...render-current-rgb-fixed-slow07`) | Política VLA sobre Cosmos3-Edge para OpenArm | No disponible | No disponible | Sin evaluar | No disponible | Pública en Hugging Face (0 descargas) |
| `Eurong2/cosmos3-policy-edge-openarm-render-current-rgb` | Versión previa con bug de ruido en acciones | No disponible | No disponible | No disponible | No disponible | Referenciada en la model card |
| `Eurong2/cosmos3-policy-edge-openarm-render-only-fixed` | Variante con la corrección; acciones leen solo render | No disponible | No disponible | No disponible | No disponible | Referenciada en la model card |
| `Eurong2/cosmos3-policy-edge-openarm-rgb-render` | Versión previa con bug de ruido en acciones | No disponible | No disponible | No disponible | No disponible | Referenciada en la model card |

## Limitaciones y advertencias
- Sin evaluación: no existen métricas de error offline, pruebas en lazo cerrado ni despliegue sobre robot real; no debe asumirse fiabilidad en producción.
- Entrenado exclusivamente en simulación: 7.069 episodios simulados de pick-and-place; la transferencia a robot real no está verificada y probablemente requiera adaptación.
- Movimientos a 0,7x: las trayectorias fueron ralentizadas mediante interpolación, por lo que el modelo puede no replicar velocidades de operación estándar.
- Licencia no disponible: no se especifica término de uso comercial, redistribución ni condiciones de atribución; usar en producción conlleva riesgo legal.
- Idiomas no documentados: las instrucciones en lenguaje natural podrían estar limitadas al idioma de entrenamiento, no confirmado.
- Tarea acotada: pick-and-place en un único robot (OpenArm) y una única configuración de cámara de cabeza; no es un modelo generalista.
- Riesgo de alucinación no caracterizado: al predecir vídeo y render futuros, puede generar representaciones inconsistentes con el estado real del robot.
- Checkpoint en formato DCP con dos copias de pesos (bfloat16 y float32 EMA), lo que incrementa el tamaño y complica la conversión a formatos de inferencia habituales.
- Configuración de entrenamiento con rutas de clúster: `config.yaml` no es portable directamente.

## Enlaces
- Hugging Face: https://huggingface.co/Eurong2/cosmos3-policy-edge-openarm-render-current-rgb-fixed-slow07
- Repositorio de código y despliegue: https://github.com/EuroMinyoung186/openarm-mine/tree/main/cosmos3_policy
- Guía de configuración: `cosmos3_policy/OPENARM.md` (dentro del repositorio anterior)
- Versiones relacionadas mencionadas en la model card: `Eurong2/cosmos3-policy-edge-openarm-render-current-rgb`, `Eurong2/cosmos3-policy-edge-openarm-rgb-render`, `Eurong2/cosmos3-policy-edge-openarm-render-only-fixed`
- Ficheros de índice y normalización: `openarm_index/oa_v5sq20.json`, `openarm_index/oa_v5sq20_hand.npz`
