# guyue001aaa/ecm327-policy-act

## Resumen

`ecm327-policy-act` es un artefacto de envío para la ronda de simulación del Singapore Embodied AI Challenge for Manufacturing, publicado por el equipo ECM-327 (GUYUE) bajo el identificador `guyue001aaa/ecm327-policy-act`. No es un modelo de lenguaje, sino una política robótica entrenada con el algoritmo ACT (Action Chunking Transformer) de LeRobot, que controla un manipulador a partir de las imágenes de una cámara frontal y dos cámaras de muñeca. El repositorio existe porque el formulario de envío del concurso solo admite ficheros de hasta 20 MB o un enlace a Hugging Face, y la imagen ejecutable de la política ocupa 580 MB.

El contenido principal es una imagen Docker (`linux/amd64`) con el checkpoint ACT de 207 MB y todas sus dependencias, que actúa como cliente gRPC contra un simulador externo. La política tiene una arquitectura ResNet-18 con chunking de 100 pasos y un vector de estado de 77 dimensiones, produce acciones de 19 dimensiones y gestiona lotes de entre 1 y 20 entornos. Se ejecuta exclusivamente en CPU, sin GPU ni acceso a red en tiempo de ejecución, y el autor declara explícitamente que no reclama ninguna puntuación de tarea porque el contenedor nunca se ha ejecutado en el simulador oficial.

Su relevancia es acotada: se trata de un artefacto de competición reproducible y verificable (incluye `SHA256SUMS.txt` y digest de imagen), útil como referencia de empaquetado de políticas robóticas para evaluación, no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) de LeRobot, con backbone ResNet-18 |
| Parametros totales | No disponible (checkpoint de 207 MB; recuento exacto no publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; chunk de 100 pasos de acción, estado de 77 dimensiones) |
| Tipos de cuantizacion | No disponible (checkpoint en precisión de entrenamiento, sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | Checkpoint LeRobot empaquetado dentro de una imagen Docker (`ecm27-policy-act-amd64.tar`, OCI-layout); paquete fuente en ZIP |

## Arquitectura y entrenamiento

La política sigue el esquema ACT de LeRobot: un transformer de chunking de acciones que, a partir de las observaciones visuales de la cámara frontal y las dos cámaras de muñeca (codificadas con ResNet-18) y de un vector de estado de 77 dimensiones, predice un bloque de 100 pasos de acción. Cada acción tiene 19 dimensiones y el modelo devuelve una acción por entorno y por llamada, con gestión de lotes de 1 a 20 entornos. El autor indica que no hay lógica de tarea programada ni waypoints codificados a mano, y que las únicas salvaguardas son de nivel de interfaz: velocidad de la base fijada a cero, sustitución de acciones no finitas por el comando anterior, normalización de cuaterniones y reinicio del estado por entorno al terminar el episodio.

No se publican en la model card el número de tokens, la composición del dataset, el número de demostraciones ni si hubo etapas de refinamiento por preferencias (RLHF/DPO), que en cualquier caso no aplican a una política de imitación como ACT. Tampoco se detalla la innovación técnica más allá de la propia arquitectura ACT y de los mecanismos de protección mencionados. El dato operativo más relevante es que la base se mantiene estática porque los canales de velocidad de la base del checkpoint están fuera de distribución: el autor señala que, sin ese anclaje, la política desplazaría el chasis varios metros.

## Capacidades

- Generación de comandos de acción robótica de 19 dimensiones a partir de observaciones visuales y de estado.
- Control de manipulación con predicción en bloques de 100 pasos (action chunking), lo que reduce la frecuencia de replanificación.
- Procesamiento de tres flujos de cámara (frontal y dos de muñeca) con codificador ResNet-18.
- Gestión de lotes de 1 a 20 entornos en una misma llamada, con una acción por entorno.
- Ejecución de episodios de hasta 45.000 pasos de control.
- Cliente gRPC contra un evaluador externo mediante la variable de entorno `ECM27_EVAL_ENDPOINT`.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- Sin modo de pensamiento, visión generalista, audio ni generación de texto.

## Casos de uso

- Evaluación reproducible en simulación: cargar la imagen con `docker load` y ejecutarla contra el simulador del concurso mediante `ECM27_EVAL_ENDPOINT`, sin descargar nada en tiempo de ejecución. Es adecuado porque la imagen incluye el checkpoint y todas las dependencias, y el paquete fuente permite reconstruirla.
- Referencia de empaquetado de políticas robóticas: usar el ZIP de 144 KB (Dockerfiles, código de política, documentación y `SHA256SUMS.txt`) como plantilla para publicar políticas LeRobot en un formato verificable con sumas de comprobación y digest de imagen.
- Auditoría de artefactos de competición: verificar la integridad de la imagen frente al digest publicado (`sha256:8c80b11d...`) y comprobar que el contenedor es un cliente puro que no escucha puertos ni descarga datos.
- Banco de pruebas de ACT en CPU: el autor mide 2,35 h de reloj para 45.000 pasos con 20 entornos en una CPU de 4 hilos, lo que sirve como línea base de rendimiento para comparar implementaciones de ACT sin GPU.
- Integración en pipelines de CI para políticas de imitación: ejecutar el contenedor en un runner `linux/amd64` con 2 GB de RAM y sin red para validar que la política arranca, se conecta al endpoint y produce acciones finitas.
- Estudio de salvaguardas de interfaz: reutilizar los mecanismos de anclaje de base, sustitución de acciones no finitas, normalización de cuaterniones y reinicio de estado por entorno en otras políticas ACT antes de desplegarlas en un simulador o en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica de forma explícita que no reclama ninguna puntuación de tarea porque el contenedor nunca se ha ejecutado en el simulador oficial. El único dato de rendimiento medido es de tipo operativo: 2,35 h de reloj para 45.000 pasos de control con 20 entornos en una CPU de 4 hilos.

## Requisitos de hardware

- VRAM: no aplica; la imagen es solo CPU y no requiere GPU.
- GPU recomendadas: ninguna. El contenedor no usa GPU ni memoria de GPU.
- CPU: 4 vCPU recomendadas; con 1 vCPU funciona, ya que la política amplía automáticamente su intervalo de replanificación para mantenerse dentro del tiempo límite.
- Memoria: 2 GB de RAM (pico de RSS de aproximadamente 1,5 GB).
- Disco: 2,4 GB tras cargar la imagen; el archivo tar de la imagen ocupa 580 MB.
- Arquitectura: `linux/amd64` exclusivamente.
- Red: ninguna en tiempo de ejecución; solo necesita alcanzar el endpoint del evaluador indicado en `ECM27_EVAL_ENDPOINT`.
- Opciones de despliegue: `docker load` (Docker >= 25, formato OCI-layout) o `podman load`; alternativa de registro anónimo en `ghcr.io/guyuezheng33-ai/ecm327-policy-act`.
- Latencia y throughput: no se publican cifras por paso; la única medida disponible es la duración total de 2,35 h para 45.000 pasos con 20 entornos en 4 hilos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones publicadas de políticas ACT comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. La tabla recoge únicamente los atributos verificables de este artefacto frente a la categoría genérica de políticas ACT de LeRobot.

| Atributo | ecm327-policy-act | Política ACT de LeRobot (referencia genérica) | Política robótica basada en VLA |
|---|---|---|---|
| Arquitectura | ACT con ResNet-18 | ACT con ResNet-18 | Transformer visión-lenguaje-acción |
| Entrada | 3 cámaras + estado de 77 dimensiones | Cámaras + estado | Cámaras + instrucción en lenguaje |
| Salida | 19 dimensiones, chunk de 100 pasos | Variable según tarea | Variable según tarea |
| Licencia | MIT | MIT (LeRobot) | Variable |
| Formato | Imagen Docker + ZIP fuente | Checkpoint LeRobot | Pesos safetensors |
| Hardware | CPU only | CPU o GPU | GPU |
| Puntuación publicada | Ninguna | No disponible | No disponible |

## Limitaciones y advertencias

- El autor declara que el contenedor nunca se ha ejecutado en el simulador oficial y no reclama ninguna puntuación de tarea; el rendimiento real en la competición es desconocido.
- Los canales de velocidad de la base del checkpoint están fuera de distribución; la política solo es válida con la base estática y, sin el anclaje, desplazaría el chasis varios metros.
- La política está especializada en la tarea y el entorno de entrenamiento; no hay evidencia de generalización a otras tareas, objetos o configuraciones de cámara.
- No hay lógica de tarea programada ni waypoints: todo el comportamiento depende del checkpoint, lo que limita la interpretabilidad y el diagnóstico de fallos.
- El repositorio no incluye información sobre sesgos, composición del dataset de demostraciones ni número de episodios, por lo que no se puede evaluar la cobertura de la distribución de entrenamiento.
- La licencia MIT permite uso comercial, pero el artefacto está pensado como envío de competición y no como componente de producción.
- Depende de un protocolo gRPC y de la variable `ECM27_EVAL_ENDPOINT`; no es un servidor y no expone puertos de entrada.
- Solo funciona en `linux/amd64`; no hay builds para arm64 ni para otros sistemas operativos.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/guyue001aaa/ecm327-policy-act
- Imagen en registro (referencia anónima): `ghcr.io/guyuezheng33-ai/ecm327-policy-act@sha256:8c80b11d70f2824730a29fe3204340db02c07a8b2255c94a6a4b18b35142026d`
- Digest hijo amd64: `sha256:b51bdcd0516d4b403fe5934ba81d48fb60337863a960b73a2bf213898c3dee24`
- LeRobot (librería utilizada): https://github.com/huggingface/lerobot
