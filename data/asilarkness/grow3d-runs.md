# Asilarkness/grow3d-runs

## Resumen

grow3d es un proyecto de investigación de generación de formas 3D publicado por el usuario Asilarkness en Hugging Face. No se trata de un modelo listo para usar, sino de un repositorio de trabajo que contiene los checkpoints, el estado de las tareas y los resultados de una serie de entrenamientos de un generador de formas 3D basado en flow matching sobre un octree disperso de latentes SC-VAE de TRELLIS.2. El repositorio se describe explícitamente como privado y de investigación.

La propuesta técnica consiste en un "growing flow" sobre un octree disperso, con una única red compartida para todos los niveles jerárquicos y un mecanismo de atención block-sparse octree-multipole. El repositorio aloja checkpoints intermedios (`ckpt_hub.pt`, snapshots EMA), resultados de evaluación (Chamfer, F-score, diversidad y velocidad) y un snapshot del código fuente, pero no una model card convencional con especificaciones de uso.

Es relevante ahora únicamente como referencia de investigación para quienes trabajen en generación 3D con representaciones jerárquicas dispersas y flow matching, no como un modelo desplegable. El repositorio no incluye pipeline declarado, idiomas, ni datos de arquitectura completos más allá de las etiquetas y la descripción del README.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching sobre octree disperso de latentes SC-VAE (TRELLIS.2), una red compartida para todos los niveles, atención block-sparse octree-multipole |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de generación 3D, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | checkpoints PyTorch (`.pt`: `ckpt_hub.pt`, `ema_<step>.pt`) |

## Arquitectura y entrenamiento

La arquitectura descrita en el README es un generador de formas 3D que aplica flow matching ("growing flow") sobre un octree disperso construido a partir de latentes SC-VAE de TRELLIS.2. Una única red neuronal compartida procesa todos los niveles del octree, y la atención es de tipo block-sparse octree-multipole, pensada para operar eficientemente sobre la estructura jerárquica dispersa. El diseño detallado se encuentra en `docs/DESIGN.md` dentro del snapshot de código.

El entrenamiento se ejecuta de forma desatendida en sandboxes tipo molab, con agentes que reclaman tareas desde `configs/plan.json` a través de `state.json`, renuevan leases de 20 minutos, hacen checkpoint cada 15 minutos y suben los pesos al hub. Los datos de entrenamiento procesados están en el repositorio compañero `grow3d-data`, con shards de latentes SC-VAE a 512³ y 1024³, 12 vistas de condicionamiento y mallas GT para validación. No se especifican en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO (no aplicable en el sentido habitual a generación 3D).

## Capacidades

- Generación de formas 3D a partir de condicionamiento multivista (12 vistas), según los datos del repositorio compañero.
- Representación jerárquica mediante octree disperso, con una red compartida entre niveles.
- Flow matching para el muestreo generativo.
- Evaluación integrada de métricas geométricas: Chamfer, F-score, diversidad y velocidad.
- Snapshots EMA para evaluaciones emparejadas por paso de entrenamiento.
- No se documentan capacidades de texto, código, matemáticas, visión 2D, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en generación 3D con representaciones dispersas: el repositorio sirve para reproducir y extender el esquema de flow matching sobre octree, partiendo de `code/grow3d_src.tar.gz` y de los checkpoints intermedios.
- Comparación de métodos de atención eficiente en 3D: el mecanismo block-sparse octree-multipole puede evaluarse frente a alternativas densas usando las métricas de `results/SUMMARY.md`.
- Reanudación de entrenamientos distribuidos: el sistema de agentes, leases y checkpoints cada 15 minutos es un caso práctico de orquestación tolerante a fallos en sandboxes efímeros de unas 6 horas.
- Reconstrucción o generación condicionada por múltiples vistas: útil en pipelines de investigación que necesiten generar mallas a partir de 12 vistas de entrada.
- Evaluación emparejada por paso: los snapshots EMA permiten estudiar la evolución de Chamfer y F-score a lo largo del entrenamiento sin reentrenar.
- Estudio de latentes SC-VAE a 512³ y 1024³: los shards de `grow3d-data` permiten analizar el impacto de la resolución del espacio latente en la calidad geométrica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona un `results/SUMMARY.md` con filas por modelo evaluado (Chamfer, F-score, diversidad y velocidad), pero los valores concretos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el repositorio se limita a checkpoints PyTorch y scripts de orquestación (`scripts/up_all.sh`, `scripts/nodes.env`).
- Latencia y throughput: no disponibles, aunque el README indica que la evaluación incluye una métrica de velocidad cuyos valores no se detallan.
- Almacenamiento: el repositorio ocupa 38,3 GB, por lo que se requiere espacio considerable en disco además de la VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grow3d-runs (este) | no disponible | no disponible | Flow matching sobre octree disperso de latentes SC-VAE | other | Repositorio de investigación privado, 0 descargas |
| TRELLIS.2 | no disponible en la información proporcionada | no disponible | Generación 3D con latentes SC-VAE | no disponible | Referenciado como base de los latentes |
| Otros generadores 3D | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio está marcado como `private` y no declara pipeline; no es un modelo publicado para uso general.
- La licencia es `other`, sin texto de licencia visible en la información disponible; debe consultarse antes de cualquier uso, especialmente comercial.
- No hay model card con instrucciones de inferencia, formatos de entrada/salida ni ejemplos de uso.
- No se documentan sesgos, pero al ser un generador de formas 3D entrenado con un dataset no descrito, la diversidad y cobertura geométrica son inciertas.
- Riesgo de sobreajuste o resultados incompletos: los checkpoints son intermedios y las evaluaciones están en curso.
- El repositorio contiene estado compartido escrito por agentes (`state.json`), lo que implica que su contenido cambia con el tiempo y no es estable como artefacto.
- No apto para producción: no hay garantías de soporte, versionado semántico ni API estable.
- El tamaño de 38,3 GB y la dependencia de sandboxes efímeros complican la reproducción fuera del entorno original.

## Enlaces

- Hugging Face: https://huggingface.co/Asilarkness/grow3d-runs
- Repositorio de datos compañero: `grow3d-data` (referenciado en el README, sin URL directa en la información disponible)
- Diseño técnico: `docs/DESIGN.md` dentro del snapshot `code/grow3d_src.tar.gz`
- Estado de tareas: `STATUS.md` y `state.json` en el repositorio
- Resultados: `results/SUMMARY.md` en el repositorio
