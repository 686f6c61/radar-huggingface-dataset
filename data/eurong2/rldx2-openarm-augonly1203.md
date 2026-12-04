# Eurong2/rldx2-openarm-augonly1203

## Resumen

RLDX-2 OpenArm es una política robótica (policy) obtenida mediante ajuste fino del modelo RLDX-2, cuya arquitectura se apoya en el backbone Cosmos3-Nano. La desarrolla el usuario Eurong2 y está publicada en Hugging Face como `Eurong2/rldx2-openarm-augonly1203`. El modelo resuelve el problema del control bimanual de un brazo robótico OpenArm: recibe imágenes RGB y el estado articular y emite comandos de 28 dimensiones a 20 Hz (32 pasos de acción por inferencia).

El entrenamiento se ha realizado sobre un índice de episodios denominado `oa_augonly1203_v3`, compuesto por episodios simulados de pick-and-place generados exclusivamente mediante aumentación posicional (las demos originales se replican moviendo la posición inicial del objeto por toda la mesa, con el contenedor en la posición central) y por 348 episodios reales de teleoperación (`openarm_teleop_v3`). Se entrenaron 60 000 pasos con batch 32.

El interés de esta ficha radica en que es un ejemplo de política visomotora de gran tamaño (95,2 GB de pesos en formato DCP) orientada a manipulación bimanual, con un servidor de inferencia específico y un esquema de aumentación de datos poco habitual. No obstante, la documentación pública es muy escasa y no se han publicado benchmarks ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RLDX-2 (backbone Cosmos3-Nano), política visomotora para robótica |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: imagen RGB + estado de 28 dimensiones + caption) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | DCP (Distributed Checkpoint): `.metadata` + ficheros `__*_0.distcp` |
| Dimension de acciones | 28 (comandos articulares bimanuales) |
| Horizonte de accion | 32 pasos a 20 Hz |
| Pasos de entrenamiento | 60 000 (batch 32) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de RLDX-2 (release 2026-11), cuyo backbone es Cosmos3-Nano. La política consume únicamente RGB (la variante entrenada es `norender_rel_b32_60k`, es decir, sin render adicional) junto con el estado articular de 28 dimensiones y un caption textual, y produce secuencias de 32 acciones de 28 dimensiones. El servidor de inferencia (`rj/policy_server_openarm.py`) acepta peticiones POST `/act` con items que incluyen `rgb` en base64 PNG, `state` de 28 valores y `caption`, y devuelve las acciones; admite parámetros de `num_steps` (por defecto 4) y `guidance` (por defecto 3.0), lo que sugiere un esquema de muestreo tipo difusión o flow matching con guiado.

El entrenamiento se realizó durante 60 000 iteraciones con batch 32 sobre el índice `oa_augonly1203_v3`. Los datos combinan episodios simulados de pick-and-place generados por aumentación posicional pura (reproducción de demos con el punto de inicio del objeto desplazado por toda la mesa y el contenedor fijo en el centro; máximo 15 episodios por celda de 1 cm x 1 cm) y 348 episodios reales de teleoperación. No se incluyeron episodios de tipo `type3k`. Solo se subieron los pesos del modelo, sin estado del optimizador. No se detalla la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de comandos motores bimanuales de 28 dimensiones a partir de observación visual RGB y estado articular.
- Ejecución de tareas de pick-and-place en un espacio de trabajo de mesa con contenedor central.
- Control a 20 Hz con horizonte de 32 pasos, adecuado para control reactivo en tiempo real.
- Condicionamiento por caption textual (el servidor acepta un campo `caption` por item).
- Inferencia con muestreo configurable (`num_steps`, `guidance`).
- Generalización posicional gracias al entrenamiento con aumentación sobre toda la superficie de la mesa.
- No se documentan capacidades de tool calling, agentes, multilingüismo ni visión general más allá del RGB de la escena.

## Casos de uso

- Pick-and-place automatizado en laboratorio: la política recoge objetos y los deposita en el contenedor central; es su tarea de entrenamiento principal y la más fiable.
- Investigación en manipulación bimanual: sirve como baseline reproducible para comparar políticas sobre el mismo hardware OpenArm y el mismo índice de episodios.
- Evaluación de aumentación de datos: permite estudiar cuánto generaliza una política entrenada solo con aumentación posicional frente a datos reales, dado que el índice separa explícitamente ambas fuentes.
- Prototipado de servidores de política: el script `policy_server_openarm.py` con API HTTP POST `/act` facilita integrar la política en un bucle de control externo o en un simulador.
- Recolección de datos asistida: puede desplegarse en modo teleoperación aumentada para generar nuevos episodios reales que amplíen `openarm_teleop_v3`.
- Benchmark interno de infraestructura: con 95,2 GB de pesos DCP, es útil para medir tiempos de carga, throughput de inferencia y requisitos de almacenamiento en clústeres Slurm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo pesa 95,2 GB en formato DCP, por lo que la carga completa requiere al menos esa cantidad de memoria o sharding multi-GPU.
- GPU recomendadas: no disponible; por el tamaño del checkpoint se espera necesitar GPUs de centro de datos (A100/H100) o varias consumer GPU con paralelismo.
- Compatibilidad con GPU de consumo: no confirmada; improbable en una sola GPU consumer por el tamaño del checkpoint.
- Opciones de despliegue: servidor propio `rj/policy_server_openarm.py` sobre el árbol RLDX-2-VWAM; requiere apuntar `config.yaml` a copias locales del checkpoint base Cosmos3-Nano, el VAE Wan2.2 y el índice `OA_INDEX`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas visomotoras bimanuales sobre OpenArm con backbone Cosmos3-Nano).

## Limitaciones y advertencias

- Documentación muy escasa: sin licencia, sin idiomas, sin benchmarks y sin model card extendida.
- Entrenamiento predominantemente simulado por aumentación posicional; el sesgo hacia el contenedor central y la mesa de entrenamiento puede limitar la generalización a otras disposiciones.
- Solo 348 episodios reales, lo que puede provocar un gap sim-to-real no cuantificado.
- La variante subida es `norender_rel`, por lo que no usa render adicional; no se ha publicado la variante con render.
- Solo se distribuyen pesos, sin estado del optimizador, lo que impide reanudar el entrenamiento tal cual.
- El `config.yaml` contiene rutas de clúster (checkpoint base, VAE, índice) que hay que reescribir manualmente.
- Riesgo de alucinación no aplica en el sentido textual, pero sí de acciones erráticas fuera de la distribución de entrenamiento.
- Sin licencia declarada, el uso comercial queda sin autorización explícita.

## Enlaces

- Hugging Face: https://huggingface.co/Eurong2/rldx2-openarm-augonly1203
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
