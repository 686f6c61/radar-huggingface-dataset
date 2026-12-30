# 1c99/tapnextpp-p150

## Resumen

TAPNext++ en Tenstorrent Blackhole p150a es un port del modelo de seguimiento de puntos en vídeo TAPNext++, desarrollado originalmente por Google DeepMind dentro del proyecto TAPNet, a la tarjeta aceleradora Tenstorrent Blackhole p150a. El modelo sigue puntos seleccionados a lo largo de un vídeo, procesando un fotograma por llamada mediante un bucle recurrente que mantiene el estado entre fotogramas. Esta implementación ejecuta en la tarjeta los 12 bloques TRecViT y su estado recurrente, mientras que el preprocesado de fotogramas y las cabezas de salida se ejecutan en el host.

El repositorio publicado contiene únicamente código: los pesos del checkpoint no se redistribuyen y deben descargarse desde el enlace indicado en el README de TAPNet. La relevancia de esta ficha es limitada pero concreta: documenta un port no oficial a hardware de Tenstorrent, con una validación de precisión frente a ejecuciones en CPU, y sirve como referencia para quienes evalúan despliegues de modelos de visión en aceleradores Blackhole mediante TTNN y tt-metal.

La arquitectura se basa en 12 bloques TRecViT con estado recurrente, perfil de precisión `accurate` (matmuls en bfloat16 y estado en fp32), lote de tamaño 1 y fotograma de 256 x 256 píxeles. El número de puntos de consulta queda fijado en tiempo de compilación (la validación usó 144 puntos). No se han publicado cifras de velocidad ni resultados sobre vídeo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TRecViT recurrente (12 bloques) portada a TTNN sobre Tenstorrent Blackhole p150a |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de vídeo procesada fotograma a fotograma con estado recurrente |
| Tipos de cuantizacion | no disponible; perfil `accurate` con matmuls en bfloat16 y estado en fp32 |
| Idiomas soportados | no disponible (modelo de visión, sin salida de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | checkpoint `tapnextpp_ckpt.pt` (PyTorch), no redistribuido en el repositorio |

## Arquitectura y entrenamiento

El modelo subyacente es TAPNext++ de Google DeepMind, un sistema de seguimiento de puntos en vídeo que sigue puntos elegidos por el usuario a través de una secuencia de fotogramas. En esta port, los 12 bloques TRecViT y su estado recurrente se ejecutan en la tarjeta Blackhole p150a mediante TTNN y tt-metal, mientras que el preprocesado de los fotogramas y las cabezas de salida permanecen en el host. La configuración compilada fija el perfil `accurate` (matmuls en bfloat16, estado en fp32), lote 1, fotograma de 256 x 256 píxeles y el número de puntos de consulta (144 en la validación). Por petición se suministran los fotogramas y las posiciones iniciales de los puntos de consulta junto al primer fotograma.

No se dispone de información sobre el entrenamiento del modelo original en la documentación proporcionada: no se indican número de tokens, composición del dataset, ni si hubo etapas de ajuste con RLHF o DPO. Tampoco se documentan innovaciones de entrenamiento específicas del port. El código del port es Apache-2.0 y se apoya en tt-metal/TTNN (Apache-2.0) y en el código upstream de TAPNet; el checkpoint se descarga desde el enlace del README de tapnet y sus pesos publicados están bajo Apache-2.0.

## Capacidades

- Seguimiento de puntos en vídeo de forma online: procesa un fotograma por llamada y mantiene el estado recurrente entre fotogramas.
- Detección de puntos clave (pipeline `keypoint-detection` en Hugging Face) sobre fotogramas de 256 x 256 píxeles.
- Salida de trayectorias por punto con estimación de visibilidad (la validación reporta acuerdo de visibilidad del 100 % frente a fp32 en CPU).
- Ejecución en acelerador Tenstorrent Blackhole p150a con tt-metal v0.81.0-rc1 (`18b718f8`) y TTNN.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de visión especializado.
- No dispone de capacidades multilingües ni de generación de texto.
- No se documentan modos especiales como thinking, audio o visión de propósito general más allá del seguimiento de puntos.

## Casos de uso

- Seguimiento de puntos en clips de robótica o manipulación: el modelo recibe fotogramas de 256 x 256 y posiciones iniciales de puntos, y devuelve trayectorias con visibilidad, útil para analizar el movimiento de objetos o extremidades en secuencias cortas.
- Investigación en hardware de Tenstorrent: permite evaluar el rendimiento y la fidelidad numérica de un modelo de visión recurrente sobre Blackhole p150a con TTNN, comparando frente a ejecuciones en CPU.
- Análisis de movimiento en vídeo científico o industrial: al seguir puntos concretos fotograma a fotograma, se puede medir desplazamiento y trayectorias en secuencias controladas, siempre que se acepte la validación limitada a movimiento sintético.
- Prototipado de pipelines de visión en producción: el repositorio incluye scripts (`dev/fetch_inputs.sh`, `dev/env.sh`, `dev/m3_run.sh`) para reproducir la validación, sirviendo de base para integrar el seguimiento de puntos en un pipeline mayor.
- Validación de ports a TTNN: el código y las métricas de la puerta de precisión sirven como referencia para otros desarrolladores que porten bloques TRecViT o modelos recursivos a Blackhole.
- Docencia y experimentación con modelos de tracking: el checkpoint oficial de TAPNext++ se descarga desde TAPNet y el port permite estudiar el seguimiento online de puntos con estado recurrente en un acelerador dedicado.

## Benchmarks y rendimiento

La model card reporta una validación de precisión con movimiento sintético (una barra en movimiento, un cambio de iluminación y ruido) aplicado a dos fotogramas reales de `knot_tying.mp4` (fotogramas 0 y 144). Se comparan las salidas de la p150a y de una ejecución en CPU en bfloat16 frente a una ejecución de referencia en CPU en fp32. Distancias en píxeles del fotograma de 256 x 256, con 144 puntos y dos secuencias de 60 fotogramas:

| Metrica | p150a | CPU bfloat16 | Limite | Veredicto |
|---|---|---|---|---|
| Distancia mediana de trayectoria | 0,0089 px | 0,0191 px | <= 0,1286 px | PASS |
| Distancia percentil 95 | 0,0222 px | 0,0496 px | <= 0,1744 px | PASS |
| Acuerdo de visibilidad | 100 % | 99,988 % | desacuerdo <= 0,00117 | PASS |

La mayor distancia individual en la tarjeta fue 0,1495 px, por encima de la de la ejecución bfloat16 en CPU (0,1408 px); se reporta sin criterio de aceptación. Cada límite se fijó antes de la ejecución como 1,5 veces la distancia bfloat16 más un margen base. No se han publicado resultados de benchmarks estándar (TAP-Vid, MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco se ha medido la velocidad en un host en reposo, por lo que no hay cifras de latencia ni throughput.

## Requisitos de hardware

- Acelerador: una tarjeta Tenstorrent Blackhole p150a. El port está diseñado específicamente para esta tarjeta.
- Software: Linux con tt-metal v0.81.0-rc1 (`18b718f8`) compilado en `$HOME/tt-metal`.
- VRAM estimada para inferencia: no disponible. No se documentan requisitos de memoria ni tamaño del checkpoint más allá de que la descarga ronda los 2,5 GB.
- GPU recomendadas: no aplica; el objetivo es Blackhole p150a. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; el port está orientado a hardware Tenstorrent, no a GPU de consumo.
- Opciones de despliegue: scripts del repositorio (`dev/fetch_inputs.sh`, `dev/env.sh`, `dev/m3_run.sh`) sobre tt-metal/TTNN. No hay servidor, herramienta de línea de comandos ni contenedor.
- Latencia y throughput: no medidos en un host en reposo; no se reclama ninguna aceleración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TAPNext++ en p150a (este port) | no disponible | Fotograma 256 x 256, estado recurrente entre fotogramas | Solo validación sintética: 0,0089 px mediana frente a fp32 en CPU; sin TAP-Vid | Apache-2.0 (código y checkpoint original) | Repositorio de código; pesos descargables desde TAPNet |
| TAPNext++ original (Google DeepMind, TAPNet) | no disponible | Seguimiento online por fotogramas | Referencia oficial; no se reportan cifras en la información disponible | Apache-2.0 | Repositorio tapnet de Google DeepMind |
| TAPIR / TAP-Net (familia TAPNet) | no disponible | Seguimiento de puntos en vídeo | no disponible | Apache-2.0 (según el proyecto TAPNet) | Repositorio tapnet |

No se dispone de cifras comparativas de rendimiento entre estas variantes en la documentación proporcionada. La diferencia principal de este port es el destino de ejecución (Blackhole p150a con TTNN) frente a las implementaciones en CPU/GPU del proyecto original.

## Limitaciones y advertencias

- Validación muy limitada: la precisión solo se comprobó con movimiento sintético sobre dos fotogramas de un único clip. No hay resultados sobre vídeo real ni sobre el benchmark TAP-Vid.
- La puerta de precisión compara la tarjeta con ejecuciones en CPU del mismo modelo, no con la verdad de referencia en vídeos del usuario.
- Se ejecutó una sola configuración: lote 1 y 144 puntos. El número de puntos queda fijado en tiempo de compilación.
- La llamada de atención no se comprobó de forma aislada en la tarjeta.
- El código del dispositivo cambió después de la ejecución de la puerta; la repetición en la tarjeta fue bit-idéntica en ambas secuencias.
- Velocidad no medida en un host en reposo; no se reclama ninguna aceleración.
- No incluye servidor, herramienta de línea de comandos ni contenedor.
- El script de descarga de entradas no se ha ejecutado de principio a fin desde una carpeta vacía.
- Los pesos no se redistribuyen en el repositorio; deben descargarse desde el enlace del README de tapnet (los checkpoints publicados están bajo Apache-2.0).
- Aviso explícito del autor: uso exclusivo en investigación, no es un dispositivo médico y no debe usarse para diagnóstico ni tratamiento.
- Port no oficial: no está afiliado ni respaldado por Tenstorrent, Google DeepMind ni NVIDIA.
- No se documentan sesgos específicos ni riesgos de alucinación de texto, al no ser un modelo generativo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/1c99/tapnextpp-p150
- Repositorio del port: https://github.com/1c99/tapnextpp-p150
- Proyecto TAPNet (Google DeepMind): https://github.com/google-deepmind/tapnet
- Clip de ejemplo `knot_tying.mp4` (Cosmos-H-Dreams, NVIDIA): https://github.com/isaac-for-healthcare/Cosmos-H-Dreams
- Documentación de TAPNext++ y tablas completas de precisión: https://github.com/1c99/tapnextpp-p150
