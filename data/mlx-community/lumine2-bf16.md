# mlx-community/Lumine2-bf16

## Resumen

Lumine2-bf16 es la conversion a formato MLX del modelo Lumine2, un agente de videojuegos vision-lenguaje desarrollado por LumineResearch. El modelo recibe capturas de pantalla de un juego y genera acciones de teclado y raton, lo que lo convierte en un sistema completo de control de agente para entornos interactivos. Esta version concreta ha sido empaquetada por mlx-community para su ejecucion en Apple Silicon mediante la libreria mlx-vlm.

Tecnicamente se trata de un modelo multimodal de tipo image-text-to-text construido sobre la arquitectura qwen3_5, con aproximadamente 9.400 millones de parametros en precision BF16. El repositorio ocupa 18,8 GB en disco y soporta los idiomas ingles y chino. La salida del modelo no es texto libre, sino una secuencia estructurada de seis "slices" de accion delimitadas por tokens especiales, que codifican combinaciones de teclas y movimientos de raton.

Su relevancia radica en que representa un caso de uso especializado de los modelos vision-lenguaje: no la descripcion de imagenes, sino la traduccion de estado visual a acciones motoras discretas en tiempo real. La licencia Apache 2.0 y la disponibilidad de variantes de cuantizacion (bf16 y 8-bit) facilitan su experimentacion tanto en equipos Apple como en otros entornos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (vision-lenguaje, transformer multimodal) |
| Parametros totales | 9.409.813.744 (aprox. 9,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (esta version); variante 8-bit disponible en mlx-community/Lumine2-8bit |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en layout MLX (BF16 para pesos de lenguaje y vision) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura qwen3_5, un transformer multimodal que combina un codificador visual con un modelo de lenguaje para procesar pares imagen-texto. La entrada consiste en una captura de pantalla del juego redimensionada a 800x448 pixeles tras aplicar codificacion JPEG, junto con un prompt de sistema que describe el juego y el modo de operacion (por ejemplo, el modo "Instant"). La salida se estructura en seis slices de accion separados por tokens especiales, donde cada slice codifica una accion discreta de teclado o raton.

La model card no proporciona detalles sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La conversion a MLX omite los tensores draft del MTP (multi-token prediction) del modelo original, lo que sugiere que el checkpoint upstream incorporaba decodificacion especulativa mediante prediccion multi-token, aunque esta funcionalidad no se conserva en la version MLX. No se dispone de informacion sobre innovaciones adicionales de atencion o arquitectura mas alla de la designacion qwen3_5.

## Capacidades

- Generacion de acciones de teclado y raton a partir de capturas de pantalla de videojuegos, codificadas en seis slices estructurados.
- Procesamiento multimodal image-text-to-text: interpreta el estado visual del juego y lo combina con instrucciones textuales de sistema.
- Control de agente en tiempo real: el cliente oficial gestiona la captura de pantalla y la inyeccion de entrada con un servidor compatible.
- Soporte de modos de operacion configurables mediante prompts (por ejemplo, modo "Instant") y prompts especificos por juego (por ejemplo, cyberpunk_2077_en).
- Capacidades multilingues limitadas a ingles y chino.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso mas alla de la generacion de acciones frame a frame.
- No se documenta modo thinking; de hecho, el ejemplo de uso desactiva explicitamente el thinking con la opcion correspondiente.

## Casos de uso

- Automatizacion de pruebas de videojuegos: el modelo puede pilotar un personaje a traves de escenarios concretos (por ejemplo, avanzar por un pasillo manteniendo la tecla W) para validar que el juego responde correctamente, reduciendo la necesidad de testers manuales en pruebas de regresion.
- Agentes de juego en tiempo real: integrado con el cliente oficial de Lumine 2, captura la pantalla y emite las acciones de teclado y raton necesarias para jugar de forma autonoma en titulos compatibles.
- Investigacion en agentes visuales: sirve como banco de pruebas para estudiar como los modelos vision-lenguaje traducen percepcion visual en acciones motoras discretas, con una interfaz de salida bien definida y parseable.
- Generacion de demostraciones y replay automatizados: el modelo puede producir secuencias de acciones reproducibles a partir de estados visuales, utiles para generar datos sinteticos de gameplay o trayectorias de ejemplo.
- Asistencia a jugadores: en un escenario de copiloto, el modelo podria sugerir la siguiente accion a partir de la pantalla actual, aunque requeriria integracion adicional para presentar la sugerencia al usuario.
- Evaluacion comparativa de modelos multimodales en tareas de control: al tener una salida estructurada y un formato de entrada estandarizado (800x448), permite comparar el rendimiento de distintos modelos vision-lenguaje en la misma tarea de agente.
- Prototipado en Apple Silicon: gracias a la conversion MLX y a la variante 8-bit, desarrolladores con equipos Mac pueden experimentar con un agente de juego multimodal sin necesidad de GPUs dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la version BF16 ocupa aproximadamente 18,8 GB en disco, por lo que requiere al menos unos 20 GB de memoria unificada o VRAM para cargarse completa; la variante 8-bit reduce esta cifra aproximadamente a la mitad.
- GPU recomendadas: en el ecosistema MLX, el modelo esta pensado para Apple Silicon (verificado en un M3 Max con Python 3.12); para otras plataformas no se documentan GPUs concretas.
- Cabe en GPU de consumo: en equipos Apple con memoria unificada de 24 GB o superior es viable la version BF16; la variante 8-bit amplia la compatibilidad a equipos con menos memoria. No se documenta soporte para GPUs NVIDIA de consumo en esta conversion.
- Opciones de despliegue: mlx-vlm (version 0.8.2) con mlx 0.32.5, junto con opencv-python 5.1.0.95 y Pillow 13.0.0; el wheel de OpenCV fijado requiere macOS 15 o superior. Para juego en vivo se necesita el cliente oficial de Lumine 2 y un servidor compatible.
- Latencia y throughput estimados: no disponibles; el ejemplo de la model card usa temperature 0 y max-tokens 48, lo que sugiere generaciones cortas por frame, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2-bf16 | aprox. 9,4 mil millones | no disponible | imagen-texto a acciones | Apache 2.0 | MLX (esta version); original en LumineResearch/Lumine2 |
| Lumine2-8bit | aprox. 9,4 mil millones (cuantizado) | no disponible | imagen-texto a acciones | Apache 2.0 | MLX |
| Otros agentes de juego vision-lenguaje | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada, mas alla de la propia variante 8-bit del mismo modelo.

## Limitaciones y advertencias

- El modelo esta especializado en generacion de acciones de juego; no es un modelo de proposito general y su uso fuera de ese dominio no esta documentado.
- Solo soporta ingles y chino; no hay soporte documentado de castellano ni de otros idiomas.
- La salida depende de tokens especiales (delimitadores de accion) que deben conservarse y parsearse correctamente; un postprocesado incorrecto invalida las acciones.
- La conversion MLX omite los tensores draft del MTP, por lo que no se dispone de la decodificacion especulativa del checkpoint original en esta version.
- No se documentan sesgos conocidos ni tasas de alucinacion, pero al ser un modelo de accion, los errores se manifiestan como acciones incorrectas en el juego, no como texto erroneo.
- Los requisitos de entorno son estrictos: versiones fijadas de mlx-vlm, mlx, OpenCV y Pillow, y macOS 15 o superior para el wheel de OpenCV indicado.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el uso en juegos concretos puede estar sujeto a los terminos de servicio de cada titulo; conviene revisarlos antes de desplegar un agente automatizado.
- La fecha de creacion del repositorio (diciembre de 2026) y el bajo numero de descargas (13) indican que se trata de una publicacion muy reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/Lumine2-bf16
- Modelo original: https://huggingface.co/LumineResearch/Lumine2
- Checkpoint fuente: https://huggingface.co/LumineResearch/Lumine2/tree/64536d015fde3c5b519b05b314ada4c64beb646f
- Variante 8-bit: https://huggingface.co/mlx-community/Lumine2-8bit
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Proyecto upstream (cliente y servidor): https://github.com/LumineResearch/Lumine2
- Licencia: https://huggingface.co/mlx-community/Lumine2-bf16/blob/main/LICENSE
