# Ch1ppyone/Kimodo-SOMA-RP-v1.2-MLX

## Resumen

Kimodo-SOMA-RP-v1.2-MLX es un port independiente a MLX del checkpoint NVIDIA Kimodo-SOMA-RP-v1.2, orientado a la generación de movimiento humano 3D a partir de prompts en inglés y ejecutable en Apple Silicon. No es un modelo de lenguaje: se trata de un modelo de generación de movimiento que representa la trayectoria con una ruta raíz suavizada y un desplazamiento de cadera independiente, con 369 características por fotograma y una salida de 77 articulaciones a 30 Hz. Lo publica el usuario Ch1ppyone dentro del proyecto Kimodo MLX (versión 0.3.0), que aporta inferencia nativa con Metal, cuantización y exportación a GLB y Mixamo.

El modelo base pertenece a NVIDIA y se distribuye bajo la NVIDIA Open Model License. Esta ficha describe específicamente la variante MLX, que reutiliza el checkpoint original de NVIDIA y añade la infraestructura de ejecución en Mac (Python 3.12 o 3.13, librería `kimodo-mlx` en PyPI y scripts opcionales para Blender y Unity). Su relevancia actual radica en que permite ejecutar generación de movimiento condicionada por texto en hardware de consumo Apple Silicon sin GPU NVIDIA, con un footprint de memoria medido de 0,950–0,957 GB en modo de baja memoria.

No hay resultados de benchmarks de lenguaje ni de movimiento publicados en la información disponible, y el repositorio no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de generación de movimiento condicionado por texto (no es un transformer de lenguaje; detalles de la arquitectura interna no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se generan secuencias de decenas de fotogramas: los ejemplos usan entre 40 y 50 pasos para clips de 3 a 5 segundos a 30 Hz) |
| Tipos de cuantizacion | Cuantización de adaptador y de movimiento en 8 bits (opciones `--adapter-bits 8` y `--motion-bits 8`, esta última experimental) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | NVIDIA Open Model License (`nvidia-open-model-license`, catalogada como `other`) |
| Formato de pesos | Pesos MLX; exportación de resultados a GLB y soporte de FBX de Mixamo con skin a través de Blender |
| Representación de salida | 369 características por fotograma; 77 articulaciones a 30 Hz (el renderizador mostrado dibuja 30 articulaciones) |
| Codificador de texto | Llama BF16 por defecto; alternativa Qwen3-Embedding-0.6B con LoRA y proyector de Ubaada |

## Arquitectura y entrenamiento

La variante MLX es un port, no un reentrenamiento: emplea el checkpoint original `nvidia/Kimodo-SOMA-RP-v1.2` subido al repositorio de NVIDIA (revisión 0e3c89024d896064b6851201373f7834784a386b). El modelo genera movimiento humano condicionado por prompts en inglés, con una representación SOMA RP que combina una ruta raíz suavizada y un desplazamiento de cadera separado, produciendo 369 características por fotograma sobre un esqueleto de 77 articulaciones muestreado a 30 Hz. El trabajo de Ch1ppyone se centra en la implementación en MLX, la integración, el streaming, la cuantización y las pruebas en Apple Silicon.

El pipeline admite dos codificadores de texto: Llama en BF16, que es el camino por defecto, y Qwen3-Embedding-0.6B mediante un LoRA y un proyector entrenados por el proyecto Ubaada (`ubaada/kimodo-qwen3-0.6b-adapter`). También ofrece decodificación en streaming con el codificador (`--stream-encoder`), cuantización experimental del movimiento y exportación a personajes GLB con rig, además de scripts para transferencia Humanoid experimental y colocación de pies en escaleras en Unity. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si el checkpoint original de NVIDIA empleó RLHF o DPO; esos datos no están disponibles.

## Capacidades

- Generación de movimiento humano 3D condicionado por texto en inglés, con clips de 3 a 5 segundos y entre 40 y 50 pasos de muestreo en los ejemplos.
- Salida esquelética de 77 articulaciones a 30 Hz con representación SOMA RP (ruta raíz suavizada y desplazamiento de cadera independiente).
- Reproducción determinista por semilla: los ejemplos publicados fijan seeds concretas (21, 42, 13, 87, 95) y publican hashes del movimiento.
- Animación de personajes ya montados: aplicación del movimiento sobre un GLB con rig, con opción `--foot-lock` para bloquear los pies.
- Flujo Mixamo: uso de un FBX de Mixamo con skin mediante una instalación local de Blender y exportación de acciones de juego con nombre.
- Utilidades de postproceso: repetición de ciclos de marcha en el sitio, generación de variantes por semilla y ordenación por deriva de contactos y suavidad.
- Codificación de texto intercambiable: Llama BF16 o Qwen3-Embedding-0.6B con LoRA y proyector, además de modo de streaming del codificador.
- Cuantización en 8 bits del adaptador y del movimiento, pensada para reducir memoria.
- Integración con Unity mediante scripts opcionales con transferencia Humanoid experimental y colocación de pies en escaleras regulares.
- No dispone de capacidades de generación de texto, código, razonamiento, matemáticas, visión ni audio: es un modelo exclusivamente de movimiento.

## Casos de uso

- Previsualización rápida de animaciones en macOS: un desarrollador de juegos describe la acción en inglés y obtiene un clip de 3 a 5 segundos en segundos, sin salir de su Mac Apple Silicon, gracias a la ejecución nativa en Metal y a los 369 rasgos por fotograma del modelo.
- Prototipado de personajes en Blender: con `kimodo-mlx animate --character hero.glb --prompt "A person waves." --foot-lock`, el modelo anima un GLB con rig directamente y bloquea los pies, lo que evita ediciones manuales de claves durante las iteraciones iniciales de diseño.
- Producción de acciones de juego para motores: la exportación de acciones con nombre y el pipeline Mixamo permiten generar un conjunto de clips reutilizables (caminar, correr y detenerse, saltar) que se importan como animaciones de Humanoid en Unity.
- Iteración de ciclos de locomoción: la repetición de la marcha en el sitio y la ordenación de semillas por deriva de contactos y suavidad permiten seleccionar el clip con menos deslizamiento de pies antes de llevarlo a un motor o a un render final.
- Investigación con memoria limitada: la cuantización en 8 bits del adaptador y del movimiento reduce el pico de memoria en macOS a 0,950–0,957 GB medidos en tres procesos frescos sobre un M4 Max con 90 fotogramas y 30 pasos, lo que permite experimentar en equipos con poca RAM unificada.
- Integración de codificadores alternativos: con Qwen3-Embedding-0.6B y el adaptador de Ubaada se puede ejecutar el pipeline sin descargar Llama, útil en entornos con espacio de disco o memoria restringidos y en validaciones comparativas de codificador.
- Evaluación de calidad numérica en portes: el proyecto publica una comprobación de referencia en la que 13 de 50 clips alcanzan la tolerancia de 1 mm con texto BF16 y 50 de 50 con texto FP32 en ambos runtimes, un caso de uso directo para verificación de implementaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos recogidos son de verificación numérica y de memoria:

| Medicion | Resultado |
|---|---|
| Clips dentro de la tolerancia de 1 mm (texto BF16) | 13 de 50 |
| Clips dentro de la tolerancia de 1 mm (texto FP32, ambos runtimes) | 50 de 50 |
| Pico de memoria del proceso en macOS (modo de baja memoria, cuantización 8 bits) | 0,950–0,957 GB en tres procesos frescos sobre un M4 Max, 90 fotogramas y 30 pasos |
| Duraciones y pasos de los ejemplos publicados | 3 s / 50 pasos (saludo y salto), 5 s / 50 pasos (caminata), 4 s / 40 pasos (carrera y parada), 4 s / 45 pasos (baile) |

## Requisitos de hardware

- Hardware objetivo: Mac con Apple Silicon y Metal; se indican Python 3.12 o 3.13 y un entorno virtual.
- Memoria: el modo de baja memoria con cuantización de adaptador y movimiento en 8 bits alcanzó un pico de 0,950–0,957 GB de footprint en macOS sobre un M4 Max; no se han publicado cifras para el modo BF16 completo ni para el tamaño del checkpoint.
- VRAM estimada: no disponible para GPU dedicadas; el proyecto está orientado a memoria unificada de Apple Silicon.
- GPU recomendadas: no disponible. La única configuración medida es un Apple M4 Max; no hay datos de rendimiento en A100, H100 ni RTX 4090.
- Cabida en GPU de consumo: sí en Apple Silicon con memoria unificada según la medición citada; no hay datos para GPU de consumo NVIDIA o AMD.
- Opciones de despliegue: paquete `kimodo-mlx` 0.3.0 desde PyPI o wheel de GitHub, ejecución por línea de comandos (`demo`, `animate`), API de Python, integración con Blender mediante su ejecutable local y scripts opcionales para Unity. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Solo se documentan el número de pasos (40–50) y la duración de los clips, sin tiempos de ejecución por hardware.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única alternativa referenciada dentro del mismo proyecto es el checkpoint hermano `Ch1ppyone/Kimodo-SOMA-RP-ArdyRep-v1.2-MLX`, cuya ficha comparativa no está detallada en los datos disponibles.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimodo-SOMA-RP-v1.2-MLX | no disponible | no disponible | 13/50 a 1 mm con BF16, 50/50 con FP32 | NVIDIA Open Model License | Hugging Face, PyPI `kimodo-mlx` |
| Kimodo-SOMA-RP-ArdyRep-v1.2-MLX | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| nvidia/Kimodo-SOMA-RP-v1.2 (original) | no disponible | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (NVIDIA) |

## Limitaciones y advertencias

- Licencia: NVIDIA Open Model License, marcada como `other`; es obligatorio revisar los términos del enlace de licencia del repositorio base antes de cualquier uso comercial. El proyecto incluye además un archivo `ATTRIBUTION.md` con términos de componentes que hay que revisar para la instalación.
- Dependencia de terceros: el pipeline con Qwen descarga Qwen, el adaptador de Ubaada y los activos de movimiento de sus publicadores originales; solo la segunda ejecución del ejemplo funciona sin conexión.
- Cuantización experimental: la model card califica explícitamente la cuantización del movimiento como experimental, por lo que no debe asumirse calidad equivalente a BF16 en producción.
- Precisión numérica: con texto en BF16 solo 13 de 50 clips cumplen la tolerancia de 1 mm, frente a 50 de 50 con texto FP32; para usos que exijan exactitud de contacto hay que considerar FP32 en el codificador.
- Integración con Unity experimental: la transferencia Humanoid y la colocación de pies en escalas regulares se describen como experimentales en Unity.
- Idiomas: el condicionamiento por texto está declarado únicamente en inglés.
- Datos de entrenamiento y sesgos: no hay información sobre el dataset, la composición demográfica ni posibles sesgos del checkpoint original de NVIDIA, de modo que no se pueden evaluar riesgos de sesgo en el movimiento generado.
- Mensajes en conflicto: la model card muestra de forma contradictoria un ejemplo de instalación con la versión 0.2.1 y otro con 0.3.0; conviene fijar la versión antes de desplegar.
- Ausencia de benchmarks: no hay evaluaciones de calidad de movimiento publicadas, solo verificación numérica frente a la referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ch1ppyone/Kimodo-SOMA-RP-v1.2-MLX
- Checkpoint base de NVIDIA: https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.2
- Licencia del modelo base: https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.2/blob/0e3c89024d896064b6851201373f7834784a386b/LICENSE
- Árbol de archivos del checkpoint original: https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.2/tree/0e3c89024d896064b6851201373f7834784a386b
- Repositorio Kimodo MLX: https://github.com/ch1ppyone/kimodo-mlx
- Notas de la versión 0.3.0: https://github.com/ch1ppyone/kimodo-mlx/releases/tag/v0.3.0
- Paquete en PyPI: https://pypi.org/project/kimodo-mlx/
- Guía de uso: https://github.com/ch1ppyone/kimodo-mlx/blob/v0.3.0/docs/USAGE.md
- Guía de Blender: https://github.com/ch1ppyone/kimodo-mlx/blob/v0.3.0/docs/BLENDER.md
- Acciones de juego de ejemplo: https://github.com/ch1ppyone/kimodo-mlx/blob/v0.3.0/examples/game-actions.json
- Informe de personajes: https://github.com/ch1ppyone/kimodo-mlx/blob/v0.3.0/reports/characters/README.md
- Informe Qwen: https://github.com/ch1ppyone/kimodo-mlx/blob/v0.3.0/reports/QWEN.md
- Términos de componentes: https://github.com/ch1ppyone/kimodo-mlx/blob/v0.3.0/ATTRIBUTION.md
- Scripts de Unity 0.3.0: https://github.com/ch1ppyone/kimodo-mlx/releases/download/v0.3.0/Kimodo-MLX-0.3.0-Unity.zip
- Wheel 0.2.1: https://github.com/ch1ppyone/kimodo-mlx/releases/download/v0.2.1/kimodo_mlx-0.2.1-py3-none-any.whl
- Comparación 3D offline: https://github.com/ch1ppyone/kimodo-mlx/releases/download/v0.2.1/Kimodo-MLX-0.2.1-Compare.zip
- Adaptador Qwen de Ubaada: https://huggingface.co/ubaada/kimodo-qwen3-0.6b-adapter
- Proyecto Ubaada: https://github.com/ubaada/kimodo-qwen-adapter
- Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Checkpoint hermano ArdyRep: https://huggingface.co/Ch1ppyone/Kimodo-SOMA-RP-ArdyRep-v1.2-MLX
