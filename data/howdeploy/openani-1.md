# howdeploy/OpenANI-1

## Resumen

OpenANI-1 es un modelo de generación de movimiento y animación facial en tiempo real para avatares humanoides 3D en formato GLB y VRM, desarrollado por howdeploy como componente del proyecto de código abierto OpenANImates. El modelo genera movimiento esquelético corporal continuo a 30 fps y animación facial de 52 canales ARKit condicionada por audio de voz, estilo de movimiento, un perfil opcional de falda para prendas y gestos comandados.

La arquitectura combina un autoencoder de movimiento con dos transformadores de flow matching: uno para el cuerpo y otro para la cara. El generador corporal está destilado para funcionar en 4 pasos de Euler por ventana de 12 fotogramas (0,4 s), lo que permite inferencia local en tiempo real incluso en CPU. El modelo completo, incluyendo cuerpo y cara, suma 36,59 M de parámetros y ocupa aproximadamente 153 MB de VRAM en una RTX 4060.

Su relevancia actual radica en que ofrece una alternativa abierta (licencia Apache 2.0) a soluciones cerradas de animación en tiempo real, con soporte para prendas anchas, transiciones suaves entre habla e inactividad, y la posibilidad de ejecutarse en hardware de consumo. El repositorio tiene un tamaño de 0,1 GB y los pesos se distribuyen en formato Safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder de movimiento + dos transformadores de flow matching (cuerpo y cara) |
| Parametros totales | 36,59 M (cuerpo + cara); 30,96 M (cuerpo + autoencoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de 12 fotogramas / 0,4 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (condicionado por audio, no por texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo se compone de tres módulos. El `MotionAutoencoder` codifica ventanas de movimiento de 12 fotogramas (370 dimensiones de features) con 4 fotogramas de historial en 6 × 32 tokens latentes, con anchura 384, 4 capas y 6 cabezas de atención. El `Body FlowModel` es un transformador de flow matching latente (anchura 384, 8 capas, 6 cabezas, 84 embeddings de estilo) condicionado por audio log-mel de 80 bins a 24 kHz, estado de turno (SPEAKING, PAUSE, TAIL, LISTENING), tiempo restante de la locución, ancla de objetivo o comando de dirección, perfil de prenda (18 × 8) y señales de gesto. El `Face FlowModel` es otro transformador de flow matching (anchura 256, 5 capas, 4 cabezas) que predice 12 × 52 pesos de blendshapes ARKit por ventana.

Según la model card, todos los pesos se entrenaron desde inicialización aleatoria usando animaciones de Unity y generación neural sintética (el texto de la model card queda truncado en ese punto, por lo que no se detalla el volumen total de datos ni el uso de RLHF o DPO). La innovación principal es la destilación del generador corporal a 4 pasos de Euler por ventana, lo que reduce la latencia a 2,00 ms por fotograma en una RTX 4060 y 3,53 ms por fotograma en CPU. El modelo también incorpora un perfil de colisión de falda de 18 × 8 para evitar que las manos atraviesen prendas anchas.

## Capacidades

- Generación de movimiento esquelético corporal continuo a 30 fps para avatares humanoides de 61 articulaciones.
- Animación facial de 52 canales ARKit con sincronización labial y expresiones condicionadas por audio.
- Transición suave entre respiración y parpadeo en silencio (modo idle) y gesticulación de amplitud completa durante el habla.
- Condicionamiento por estilo de movimiento mediante 84 embeddings de estilo.
- Soporte de perfil de prenda (falda o vestido) de 18 × 8 para evitar el clipping de manos.
- Ocho presets de gestos comandados: `heart`, `heart-cheek`, `heart-send`, `wave`, `wave-high`, `wave-left`, `wave-both`, `hem`.
- Control de estado de turno conversacional (SPEAKING, PAUSE, TAIL, LISTENING) y tiempo restante de locución.
- Capacidad de dirección mediante ancla de objetivo o comando de steering.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües basadas en texto; el condicionamiento es puramente acústico.

## Casos de uso

- Avatares virtuales en tiempo real para transmisión o videollamadas: el modelo genera movimiento corporal y facial sincronizado con la voz del usuario a 30 fps, con una latencia de 2,00 ms por fotograma en GPU de consumo, lo que permite interacción fluida sin retardo perceptible.
- Asistentes conversacionales con representación visual: la gestión de estados de turno (SPEAKING, PAUSE, TAIL, LISTENING) permite que el avatar adopte una postura de escucha atenta y transicione a gesticulación cuando le toca hablar, mejorando la naturalidad de la interacción.
- Animación de avatares para VTubers o creadores de contenido: el modelo se integra en el pipeline de OpenANImates y descarga los pesos automáticamente en el primer arranque, generando animación facial ARKit compatible con modelos VRM estándar.
- Demostraciones de producto con personajes 3D: el soporte de perfil de falda permite animar avatares con vestidos anchos sin que las manos atraviesen la prenda, algo relevante para presentaciones comerciales o moda virtual.
- Prototipado de experiencias interactivas en Unity: al entrenarse con animaciones de Unity y ofrecer un productor NDJSON, el modelo puede integrarse en escenas de Unity para generar movimiento de personajes no jugadores condicionado por audio en tiempo real.
- Investigación en generación de movimiento audio-condicionado: la disponibilidad de pesos abiertos y un script de benchmark reproducible (`benchmark.py --cpu-bench`) facilita la comparación con modelos como EMAGE o StreamTalk en condiciones controladas.
- Sistemas de telepresencia con captura de voz: al ejecutarse en CPU a 189 FPS (cuerpo + cara), el modelo puede desplegarse en entornos sin GPU dedicada, como portátiles o dispositivos edge, para animar un avatar remoto a partir del audio del hablante.

## Benchmarks y rendimiento

Datos medidos con `python3 benchmark.py --cpu-bench` (PyTorch 2.11, 4 pasos de Euler, ventanas de 12 fotogramas / 0,4 s, objetivo 30 fps):

| Componente / modo | Parametros | Latencia / ventana | Latencia / fotograma | Throughput | Factor tiempo real | VRAM pico |
|---|---:|---:|---:|---:|---:|---:|
| Body + AE (RTX 4060) | 30,96 M | 23,98 ms | 2,00 ms | 500,3 FPS | 0,060× (16,7× más rápido) | 153,2 MB |
| Body + Face ARKit (RTX 4060) | 36,59 M | 37,50 ms | 3,13 ms | 320,0 FPS | 0,094× (10,7× más rápido) | 153,2 MB |
| Body + AE (CPU) | 30,96 M | 42,36 ms | 3,53 ms | 283,3 FPS | 0,106× (9,4× más rápido) | — |
| Body + Face ARKit (CPU) | 36,59 M | 63,48 ms | 5,29 ms | 189,0 FPS | 0,159× (6,3× más rápido) | — |

Desglose de parámetros: `MotionAutoencoder` 12,17 M, `Body FlowModel` 18,79 M, `Face FlowModel` 5,63 M.

Métricas de calidad de movimiento:

| Métrica | Habla (sin prenda) | Habla (con perfil de falda) | Silencio (idle) | 60 s continuos |
|---|---:|---:|---:|---:|
| Velocidad de mano (m/s) | 0,319 | 0,310 | 0,071 | 0,201 |
| Jerk de mano (m/s³) | 44,5 | 43,8 | 15,5 | 28,8 |
| Ratio de costura entre ventanas | 1,162 | 1,143 | 1,041 | 1,105 |
| Foot skating (cm/s) | 1,33 | 1,43 | 1,29 | 2,22 |
| Beat Consistency (BC) | 0,491 | 0,459 | — | 0,512 |
| Deriva de raíz P95 / máx (m) | 0,123 / 0,131 | 0,139 / 0,149 | 0,150 / 0,185 | 0,460 / 0,513 |
| Deriva de heading P95 (°) | 22,2 | 22,1 | 23,1 | 19,3 |
| Contacto de falda / penetración >2 cm | 26,7% / 0,0% | 19,7% / 0,0% | — | 21,4% / 0,0% |

Diversidad multi-semilla (4 semillas, mismo audio): 20,88 cm de distancia media por pares en trayectoria de manos.

Comparativa con modelos de movimiento 3D en tiempo real (cifras externas autodeclaradas en hardware y esqueletos distintos, según la model card):

| Modelo | Pesos | Salida | Velocidad de inferencia | Throughput tiempo real | Con soporte de prenda |
|---|---|---|---:|---:|---|
| OpenANI-1 (RTX 4060) | Abiertos | Cuerpo (61 articulaciones) + 52 ARKit | 2,00 ms/f (cuerpo) / 3,13 ms/f (todo) | 500 / 320 FPS | Sí (perfil 18×8) |
| OpenANI-1 (CPU) | Abiertos | Cuerpo (61 articulaciones) + 52 ARKit | 3,53 ms/f (cuerpo) / 5,29 ms/f (todo) | 283 / 189 FPS | Sí (perfil 18×8) |
| ANI-2 (Animation Inc.) | Cerrados | Cuerpo + cara | 2,50 ms/f (reportado) | ~400 FPS (implícito) | En el motor |
| RoboGesture (ECCV 2026) | Investigación | Cuerpo humanoide | ~8,3 ms/f (+5,6 ms MPC) | ~120 FPS | No |
| StreamTalk (2025–2026) | Investigación | Cuerpo (SMPL-X) | ~13,2 ms/f | ~76 FPS | No |
| EMAGE (CVPR 2024) | Abiertos | Cuerpo + cara (FLAME) | Ventanas offline | No streaming | No |

## Requisitos de hardware

- VRAM estimada: 153,2 MB en pico para cuerpo + cara en FP32 (según benchmark en RTX 4060); no se especifican requisitos para otras precisiones.
- GPU recomendadas: NVIDIA RTX 4060 (medida oficialmente); cualquier GPU con al menos 1 GB de VRAM libre debería ser suficiente, aunque no se han publicado mediciones en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, con margen amplio (153 MB de VRAM pico).
- Funciona en CPU: sí, con 283 FPS (cuerpo + autoencoder) y 189 FPS (cuerpo + cara) según el benchmark.
- Opciones de despliegue: el paquete de inferencia PyTorch `openani/` del repositorio de OpenANImates; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de movimiento).
- Latencia y throughput: 2,00 ms por fotograma en RTX 4060 y 3,53 ms por fotograma en CPU para el cuerpo; 3,13 ms y 5,29 ms respectivamente para cuerpo + cara.
- Almacenamiento: los pesos suman aproximadamente 141 MB (`openani-1-body.safetensors` ~119 MB y `openani-1-face.safetensors` ~22 MB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenANI-1 | 36,59 M (cuerpo + cara) | Ventanas de 12 fotogramas (0,4 s) | 2,00 ms/f en RTX 4060; 3,53 ms/f en CPU | Apache 2.0 | Pesos abiertos en Hugging Face y GitHub |
| ANI-2 (Animation Inc.) | no disponible | no disponible | 2,50 ms/f reportado | Cerrada | Comercial |
| RoboGesture (ECCV 2026) | no disponible | no disponible | ~8,3 ms/f + 5,6 ms MPC | Investigación | Paper |
| StreamTalk (2025–2026) | no disponible | no disponible | ~13,2 ms/f | Investigación | Paper |
| EMAGE (CVPR 2024) | no disponible | Ventanas offline | No streaming | Abierta | Pesos abiertos |

OpenANI-1 destaca por ser el único de la comparativa con pesos abiertos, licencia Apache 2.0, soporte de prenda y ejecución en tiempo real tanto en GPU como en CPU. ANI-2 es cerrado y RoboGesture y StreamTalk son trabajos de investigación sin pesos publicados. EMAGE, aunque abierto, no es streaming y no soporta prendas.

## Limitaciones y advertencias

- La model card está truncada en la sección de entrenamiento; no se detalla la composición del dataset, el volumen de tokens ni si se usó RLHF o DPO.
- No se especifican sesgos conocidos del modelo; al entrenarse con animaciones de Unity y datos sintéticos, puede reproducir sesgos de movimiento presentes en esos datos.
- Riesgo de alucinación no aplicable en el sentido de texto, pero sí de artefactos de movimiento: foot skating de hasta 2,22 cm/s en secuencias de 60 s y deriva de raíz de hasta 0,513 m en el percentil máximo.
- Deriva de heading de hasta 23,1° en P95 en modo silencio, lo que puede requerir corrección externa en sesiones largas.
- El ratio de costura entre ventanas (1,041–1,162) indica discontinuidades menores en las uniones de ventanas de 0,4 s.
- La penetración de falda es del 0,0% por encima de 2 cm, pero el contacto con la prenda se produce en el 19,7–26,7% de los casos, lo que puede requerir ajuste fino del perfil.
- Licencia Apache 2.0 permite uso comercial, pero se exige el aviso de atribución incluido en `NOTICE`.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso; su ámbito es exclusivamente la animación.
- No se han publicado mediciones en GPU de gama alta (A100, H100) ni en otras precisiones distintas de FP32.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/howdeploy/OpenANI-1
- Repositorio principal de OpenANImates: https://github.com/howdeploy/OpenANImates
- Directorio del modelo en el repositorio: https://github.com/howdeploy/OpenANImates/tree/main/models/openani-1
- Script de benchmark: `benchmark.py` dentro de `models/openani-1` (referenciado en la model card)
- Paper, blog o demo adicionales: no disponible
