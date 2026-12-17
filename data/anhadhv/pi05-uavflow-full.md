# anhadhv/pi05-uavflow-full

## Resumen

UAV-Flow π0.5 es un modelo de robótica basado en el modelo fundacional OpenPI π0.5, ajustado a parámetros completos (full-parameter fine-tune) sobre el conjunto de datos UAV-Flow. Lo publica el usuario anhadhv en Hugging Face bajo licencia MIT, con el identificador `anhadhv/pi05-uavflow-full`. El modelo está orientado a la generación de acciones de control para vehículos aéreos no tripulados (UAV), tomando como entrada una imagen RGB de cámara frontal, el estado actual del dron y una instrucción en lenguaje natural.

La relevancia de este modelo radica en que aplica un modelo fundacional de robótica (π0.5) a un dominio específico como es la navegación de drones guiada por instrucciones. El repositorio contiene parámetros de inferencia en formato JAX/Orbax y los activos de normalización asociados, con un tamaño total de 12,4 GB. La inferencia se ejecuta a 5 Hz y produce incrementos de posición y yaw en el marco de referencia actual del dron.

El modelo se distribuye como un checkpoint de inferencia listo para usar con la librería OpenPI (revisión 215abfb217dbac7d5f1273282331b9b1866c0479), sin que el autor haya publicado métricas de rendimiento en datos de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de robótica OpenPI π0.5 (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (parámetros en formato JAX/Orbax) |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural, idioma no especificado) |
| Licencia | MIT |
| Formato de pesos | JAX/Orbax (parámetros de inferencia) |

## Arquitectura y entrenamiento

El modelo se inicializa a partir del checkpoint base OpenPI π0.5 y se somete a un ajuste de parámetros completos sobre el conjunto de datos `wangxiangyu0814/UAV-Flow`. La arquitectura interna concreta (tipo de transformer, número de capas, dimensión de las representaciones) no se detalla en la información disponible; el autor remite a la documentación de OpenPI para los detalles del modelo base.

El repositorio incluye un archivo `run_config.json` con la procedencia del entrenamiento y el horizonte de acciones, aunque sus valores concretos no están disponibles en la información proporcionada. No se especifica el número de tokens o episodios de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor advierte explícitamente de que este pipeline no mide rendimiento en datos reservados (held-out).

## Capacidades

- Generación de acciones de control para UAV: produce incrementos de posición (dx, dy, dz en metros) y de yaw (en radianes, con envoltura) en el marco de referencia actual del dron.
- Control a 5 Hz: las acciones generadas corresponden a pasos sucesivos a una frecuencia de 5 Hz.
- Entrada multimodal: acepta una imagen RGB uint8 en formato HWC como observación frontal (`observation.images.front`), un estado de cuatro flotantes (`observation.state`: posición x/y/z relativa a la pose inicial en metros y yaw en grados) y una instrucción en lenguaje natural (`prompt`).
- Navegación guiada por instrucciones: interpreta el prompt como una instrucción que condiciona la secuencia de acciones.
- Inferencia mediante OpenPI: se integra con la función `create_trained_policy` de la librería OpenPI.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Navegación autónoma de drones guiada por lenguaje: el modelo recibe una instrucción (por ejemplo, "avanza hacia la puerta") junto con la imagen frontal y el estado actual, y genera las acciones de movimiento necesarias a 5 Hz. Es adecuado porque el ajuste sobre UAV-Flow especializa el modelo base en este dominio.
- Control de vuelo en interiores: con la imagen frontal y la pose relativa a la posición inicial, el modelo puede generar trayectorias de corto horizonte para desplazamientos en espacios acotados.
- Investigación en modelos fundacionales de robótica: sirve como punto de partida para experimentos de ajuste fino adicional o para comparar el comportamiento de π0.5 en el dominio aéreo frente al terrestre.
- Integración en simuladores de UAV: las acciones generadas (dx/dy/dz y yaw a 5 Hz) pueden aplicarse directamente en un simulador que consuma incrementos en el marco actual del dron.
- Evaluación de políticas de imitación: el checkpoint permite reproducir la política entrenada sobre UAV-Flow para analizar su comportamiento cualitativo en episodios de prueba.
- Prototipado de interfaces lenguaje-acción para robótica aérea: útil para validar pipelines de observación (imagen + estado + prompt) antes de desplegar en hardware real.
- Base para despliegue en JAX: al estar en formato JAX/Orbax, puede integrarse en infraestructura de inferencia JAX existente sin conversión de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el pipeline no mide rendimiento en datos reservados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 12,4 GB en disco en formato JAX/Orbax, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos, más el overhead de inferencia.
- GPU recomendadas: no disponibles en la información proporcionada; al tratarse de pesos JAX, se requiere hardware compatible con JAX (GPU NVIDIA con CUDA o TPU).
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de 12,4 GB sugiere que podría cargar en GPUs con 16 GB o más de VRAM, pero no hay datos oficiales.
- Opciones de despliegue: inferencia mediante la librería OpenPI (revisión 215abfb217dbac7d5f1273282331b9b1866c0479) usando `create_trained_policy` y `policy.infer`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la frecuencia de control objetivo es de 5 Hz (200 ms por paso).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anhadhv/pi05-uavflow-full | Política robótica UAV (fine-tune de π0.5) | no disponible | no disponible | MIT | Hugging Face |
| OpenPI π0.5 base | Modelo fundacional de robótica | no disponible | no disponible | no disponible en la información | Checkpoint base de OpenPI |
| Otros fine-tunes de UAV-Flow | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas; la única referencia clara es el checkpoint base OpenPI π0.5 del que deriva este modelo.

## Limitaciones y advertencias

- Sin métricas de rendimiento: el autor advierte de que no se ha medido el rendimiento en datos reservados, por lo que no hay evidencia publicada de generalización.
- Dominio restringido: el modelo está ajustado específicamente sobre UAV-Flow; su comportamiento fuera de ese dominio (otros entornos, cámaras o instrucciones) no está garantizado.
- Dependencia de versión: la inferencia requiere una revisión concreta de OpenPI (215abfb217dbac7d5f1273282331b9b1866c0479); otras versiones pueden romper la compatibilidad.
- Formato de entrada estricto: la imagen debe ser RGB uint8 en formato HWC, el estado cuatro flotantes (x/y/z en metros relativos a la pose inicial y yaw en grados) y el prompt una instrucción; desviaciones pueden degradar el comportamiento.
- Marco de referencia de las acciones: las acciones se expresan en el marco de yaw actual del dron, no en un marco global; su aplicación incorrecta en un controlador puede producir movimientos erróneos.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento ni sobre la idoneidad para aplicaciones críticas.
- Sin información sobre sesgos, alucinación o cobertura lingüística: no disponible.
- Riesgo de seguridad en robótica aérea: no se documentan mecanismos de seguridad ni límites de acción; su uso en drones reales requiere capas de protección externas.

## Enlaces

- Hugging Face: https://huggingface.co/anhadhv/pi05-uavflow-full
- Dataset UAV-Flow: https://huggingface.co/datasets/wangxiangyu0814/UAV-Flow
- Librería OpenPI (requerida para inferencia, revisión 215abfb217dbac7d5f1273282331b9b1866c0479): no se proporciona URL en la información disponible.
