# guyue001aaa/ecm327-policy-act

## Resumen

ECM-327 (GUYUE) es una política robótica entrenada con el algoritmo ACT (Action Chunking with Transformers) y empaquetada como imagen Docker para su evaluación en la ronda de simulación del Singapore Embodied AI Challenge for Manufacturing. No se trata de un modelo de lenguaje: es un artefacto de control que traduce observaciones visuales (cámara frontal y dos cámaras de muñeca) y un vector de estado de 77 dimensiones en acciones de 19 dimensiones para un entorno de manipulación. El repositorio público existe únicamente como mecanismo de entrega, ya que el formulario del concurso limita las subidas a 20 MB y la imagen completa ocupa 580 MB.

El modelo subyacente es un `ACTPolicy` de la librería LeRobot, con backbone ResNet-18 y un horizonte de predicción de 100 pasos (chunk). El checkpoint ocupa 207 MB y se distribuye dentro de una imagen linux/amd64 que funciona exclusivamente en CPU, sin acceso a red en tiempo de ejecución. La política se ejecuta como cliente gRPC contra el simulador del evaluador, enviando una acción por entorno y por llamada y soportando lotes de entre 1 y 20 entornos.

La relevancia de esta ficha es acotada: no hay resultados de benchmark publicados ni validación contra el simulador oficial, y el autor lo declara explícitamente. Sirve como ejemplo de empaquetado reproducible de políticas robóticas (Docker + GHCR + checksums) y como referencia de las decisiones de ingeniería necesarias para desplegar un ACT en un entorno de evaluación cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), `ACTPolicy` de LeRobot, backbone ResNet-18 |
| Parametros totales | no disponible (checkpoint de 207 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; horizonte de acción de 100 pasos (chunk) |
| Tipos de cuantizacion | no disponible; imagen CPU-only, sin cuantización declarada |
| Idiomas soportados | no aplica (política robótica, sin interfaz de lenguaje) |
| Licencia | MIT |
| Formato de pesos | checkpoint LeRobot incluido en imagen Docker (`docker save`, tar OCI); también paquete fuente ZIP |
| Dimension de estado | 77 |
| Dimension de accion | 19 |
| Entradas | cámara frontal + dos cámaras de muñeca |
| Plataforma | linux/amd64, CPU-only |
| Requisitos | 4 vCPU recomendadas (1 vCPU funcional), 2 GB RAM (~1,5 GB RSS pico), 2,4 GB disco |
| Red en ejecución | ninguna |
| Entornos por lote | 1–20 |
| Pasos de control por episodio | 45.000 |

## Arquitectura y entrenamiento

La política sigue la formulación ACT: un transformer que predice un chunk de 100 acciones futuras a partir de observaciones visuales y del estado proprioceptivo, lo que reduce el error de compounding y permite control a mayor frecuencia efectiva. El backbone visual es ResNet-18, y el vector de estado tiene 77 dimensiones, coherente con un robot manipulador con base móvil, brazo y pinza. Las acciones son de 19 dimensiones.

No se documenta en la información disponible el volumen de datos de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o ajuste fino por preferencias (no aplicables en este dominio). El autor menciona que todas las demostraciones exitosas se realizaron con base estática, lo que implica que los canales de velocidad de base del checkpoint están fuera de distribución; por ello la política fija la velocidad de base a cero como salvaguarda de interfaz. Otras salvaguardas declaradas son la sustitución de acciones no finitas por el comando previo, la normalización de cuaterniones y el reinicio del estado por entorno al terminar cada episodio. No hay lógica de tarea programada ni waypoints codificados a mano.

## Capacidades

- Control robótico de manipulación a partir de observaciones visuales multi-cámara (frontal y dos de muñeca).
- Predicción de chunks de acción de 100 pasos con ejecución a 19 dimensiones por paso.
- Procesamiento por lotes de 1 a 20 entornos en una sola llamada.
- Cliente gRPC contra un endpoint de evaluación externo, con entrada por variable de entorno `ECM27_EVAL_ENDPOINT`.
- Gestión autónoma del intervalo de replanificación cuando el cómputo disponible es limitado (1 vCPU).
- Ejecución sin red y sin GPU, con dependencias empaquetadas en la imagen.
- No soporta tool calling, agentes de lenguaje, razonamiento multi-paso simbólico, visión general ni audio.

## Casos de uso

- Evaluación en competiciones de robótica simulada: la imagen se carga con `docker load` y se ejecuta como cliente contra el simulador del organizador, sin necesidad de configurar dependencias ni red, lo que elimina la variabilidad del entorno de evaluación.
- Reproducción de experimentos de ACT: el paquete fuente (`ECM-327_GUYUE_policy_act_v7.zip`) incluye Dockerfiles, código de política y `SHA256SUMS.txt`, lo que permite reconstruir la imagen de forma verificable y auditar las salvaguardas aplicadas.
- Despliegue en hardware de borde sin GPU: al requerir solo CPU y 2 GB de RAM, la política puede ejecutarse en mini-PC industriales o controladores de célula para tareas de manipulación con base estática.
- Referencia de empaquetado reproducible: sirve como plantilla para publicar políticas LeRobot como imágenes OCI con digest fijo en GHCR, útil para equipos que necesitan artefactos inmutables en pipelines de evaluación.
- Integración en pipelines de CI: el formato de imagen con checksums y digests permite validar que el artefacto evaluado es exactamente el entregado, algo relevante en entornos de certificación.
- Investigación en chunking de acciones: el horizonte de 100 pasos y el estado de 77 dimensiones sirven como configuración de partida para comparar variantes de ACT en tareas de manipulación con cámaras de muñeca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara explícitamente que no reclama ninguna puntuación de tarea y que el contenedor nunca se ha ejecutado en el simulador oficial. El único dato de rendimiento medido es de tipo operativo: 2,35 horas de reloj de pared para 45.000 pasos con 20 entornos sobre una CPU de 4 hilos.

## Requisitos de hardware

- VRAM: no aplica; la imagen es CPU-only y no requiere GPU.
- GPU recomendadas: ninguna. El autor indica explícitamente "none / not applicable".
- CPU: 4 vCPU recomendadas; con 1 vCPU la política funciona elevando automáticamente el intervalo de replanificación para mantenerse dentro del tiempo límite.
- Memoria: 2 GB de RAM, con un pico medido de aproximadamente 1,5 GB RSS.
- Disco: 2,4 GB tras la carga de la imagen.
- Red: ninguna en tiempo de ejecución; el contenedor es cliente y no escucha en ningún puerto.
- Despliegue: Docker >= 25 (tar con layout OCI) o Podman; también disponible como imagen en `ghcr.io/guyuezheng33-ai/ecm327-policy-act` con digest fijo.
- Latencia y throughput: 2,35 h para 45.000 pasos con 20 entornos en 4 hilos de CPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de política robótica con los que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No hay validación contra el simulador oficial: no se reclama ninguna puntuación de tarea y el comportamiento real en la competición es desconocido.
- Los canales de velocidad de base del checkpoint están fuera de distribución, porque todas las demostraciones se grabaron con base estática; la política los anula por completo, lo que impide cualquier tarea que requiera movimiento de chasis.
- Dependencia estricta del endpoint gRPC del evaluador y de su red; el contenedor no funciona de forma autónoma.
- Sin datos publicados sobre sesgos, composición del dataset ni cobertura de escenarios; el riesgo de generalización fuera de las condiciones de entrenamiento no está caracterizado.
- Licencia MIT, que permite uso comercial y modificación, pero el artefacto se publica como entrega de competición y no como producto soportado.
- El repositorio no incluye model card técnica con detalles de entrenamiento, métricas de éxito ni análisis de fallos.
- La imagen está limitada a linux/amd64; no hay build para arm64 ni para otras arquitecturas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guyue001aaa/ecm327-policy-act
- Imagen en GitHub Container Registry: ghcr.io/guyuezheng33-ai/ecm327-policy-act@sha256:8c80b11d70f2824730a29fe3204340db02c07a8b2255c94a6a4b18b35142026d
- Digest hijo amd64: sha256:b51bdcd0516d4b403fe5934ba81d48fb60337863a960b73a2bf213898c3dee24
- Librería LeRobot (referencia del framework): https://github.com/huggingface/lerobot
