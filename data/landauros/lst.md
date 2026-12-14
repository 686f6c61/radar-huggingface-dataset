# landauros/LST

## Resumen

LST es una colección de checkpoints experimentales de políticas robóticas (robot policies) afinadas, junto con sus ficheros de configuración y normalización. La publica el usuario landauros en Hugging Face bajo el pipeline `robotics`, y no se trata de un modelo lingüístico al uso, sino de un archivo agregado de pesos procedentes de varios proyectos de investigación en robótica y aprendizaje por imitación. El repositorio, de 992,6 GB, agrupa derivados afinados de familias como RDT-1B, CogACT, OpenPI, GR00T, DiT4DiT, StarVLA y Diffusion Policy, además de componentes derivados de Cosmos.

El interés de la publicación es fundamentalmente de trazabilidad: los manifests (`manifests/ALL-CHECKPOINTS-VERIFIED.json` y los `ARCHIVE-VERIFIED` por familia) registran SHA-256, tamaños en bytes y relaciones de enlace originales para permitir la restauración de los artefactos. No hay una arquitectura única ni un tamaño de contexto definido, sino múltiples arquitecturas subyacentes (transformers de difusión, vision-language-action, políticas de difusión) que conservan las condiciones de sus modelos originales.

La colección es relevante para investigadores que quieran reproducir o auditar experimentos de políticas robóticas, pero no constituye un modelo desplegable de forma directa: requiere el software de inferencia correspondiente a cada familia y verificaciones de seguridad física antes de su uso en robots reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Múltiple: derivados de RDT-1B, CogACT, OpenPI, GR00T, DiT4DiT, StarVLA y Diffusion Policy; componentes derivados de Cosmos (Reason2 y Predict2.5) |
| Parámetros totales | no disponible (varía por checkpoint; GR00T-N1.7-3B implica 3B en esa familia) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los pesos se conservan en los bytes originales del experimento) |
| Idiomas soportados | no disponible |
| Licencia | no disponible como licencia única; se aplican las condiciones upstream por componente (MIT en RDT-1B, CogACT, DiT4DiT, StarVLA y Diffusion Policy; NVIDIA Open Model License en GR00T y Cosmos; Apache 2.0 y GEMMA en OpenPI) |
| Formato de pesos | safetensors; la model card advierte de tensor pickles que requieren la implementación personalizada correspondiente y carga de confianza |

## Arquitectura y entrenamiento

No existe una arquitectura única. La colección reúne checkpoints de políticas robóticas con enfoques distintos: RDT-1B (robotics diffusion transformer), CogACT (política basada en modelos visión-lenguaje-acción cognitivos), OpenPI (familia de políticas físicas con componentes Gemma), GR00T-N1.7-3B (modelo de NVIDIA para fundamentos de robots), DiT4DiT, StarVLA y Diffusion Policy. Además, incorpora componentes derivados de Cosmos-Reason2 y Cosmos-Predict2.5 bajo la NVIDIA Open Model License.

Los datos de entrenamiento, el número de tokens, la composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada. La model card indica explícitamente que se conservan los directorios de experimento originales y los bytes de los ficheros, incluidas variantes históricas y algunos estados de entrenamiento, y advierte de que los nombres de directorio por sí solos no establecen la configuración efectiva de entrenamiento ni los resultados de evaluación. Los manifests registran SHA-256, recuentos de bytes y relaciones de enlace para restauración, y excluyen fragmentos de descarga temporales, ficheros de bloqueo y logs.

## Capacidades

- Ejecución de políticas robóticas de manipulación y control derivadas de las familias incluidas (RDT-1B, CogACT, GR00T, OpenPI, Diffusion Policy, entre otras).
- Componentes de razonamiento y predicción procedentes de Cosmos-Reason2 y Cosmos-Predict2.5.
- Políticas visión-lenguaje-acción en las familias CogACT, OpenPI y StarVLA.
- Políticas de difusión para generación de trayectorias de acción (Diffusion Policy, DiT4DiT).
- Restauración y auditoría de artefactos mediante manifests con SHA-256 y recuentos de bytes.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, multilingüismo ni modos de razonamiento explícitos.

## Casos de uso

- Reproducción de experimentos de políticas robóticas: los manifests con SHA-256 y tamaños en bytes permiten verificar la integridad de cada checkpoint antes de reutilizarlo en una réplica del experimento original.
- Auditoría de linaje de modelos: la conservación de directorios originales y variantes históricas facilita rastrear qué derivado procede de qué modelo upstream y bajo qué condiciones.
- Investigación en aprendizaje por imitación: los checkpoints de Diffusion Policy y DiT4DiT sirven como punto de partida para estudiar políticas de difusión en tareas de manipulación.
- Evaluación comparativa de familias VLA: disponer de derivados de CogACT, OpenPI y StarVLA en una sola colección permite comparar enfoques sobre una misma tarea, siempre con el software de inferencia adecuado.
- Desarrollo de pipelines de robótica con componentes Cosmos: los derivados de Cosmos-Reason2 y Cosmos-Predict2.5 pueden integrarse en flujos de razonamiento y predicción bajo la NVIDIA Open Model License.
- Formación y docencia: el archivo sirve como material de estudio de distintas arquitecturas de políticas robóticas, con la cautela de que requiere implementaciones personalizadas para cargar los tensor pickles.
- Restauración de artefactos tras pérdida de datos: los manifests de restauración permiten reconstruir el conjunto a partir de los enlaces originales registrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card advierte además de que los nombres de directorio no establecen los resultados de evaluación efectivos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende de la familia y del checkpoint concreto (el repositorio completo ocupa 992,6 GB en disco).
- GPU recomendadas: no disponible en la información proporcionada.
- Viabilidad en GPU de consumo: no disponible; para la familia GR00T-N1.7-3B sería necesario evaluar el checkpoint concreto y su cuantización, dato no documentado.
- Opciones de despliegue: no se documentan; la model card indica que los checkpoints requieren software de inferencia separado y las implementaciones personalizadas correspondientes para los tensor pickles.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LST (esta colección) | Varía por checkpoint (GR00T-N1.7-3B: 3B) | no disponible | no disponible | Condiciones upstream por componente | Hugging Face, 992,6 GB, 0 descargas |
| RDT-1B (upstream) | 1B (según nombre) | no disponible | no disponible | MIT (licenses/RDT-MIT.txt) | Hugging Face: robotics-diffusion-transformer/rdt-1b |
| CogACT-Base (upstream) | no disponible | no disponible | no disponible | MIT (licenses/CogACT-MIT.txt) | Hugging Face: CogACT/CogACT-Base |
| GR00T-N1.7-3B (upstream) | 3B (según nombre) | no disponible | no disponible | NVIDIA Open Model License y Apache 2.0 para código | Hugging Face: nvidia/GR00T-N1.7-3B |

## Limitaciones y advertencias

- No existe una licencia única para la colección: cada componente conserva las condiciones upstream, incluidas MIT, NVIDIA Open Model License, Apache 2.0 y GEMMA, lo que complica el uso comercial sin revisión legal caso por caso.
- Los tensor pickles requieren la implementación personalizada correspondiente y carga de confianza; cargarlos sin esas precauciones es un riesgo de seguridad.
- Los checkpoints requieren software de inferencia separado y verificaciones de seguridad del robot antes de cualquier despliegue físico.
- Los nombres de directorio no establecen la configuración efectiva de entrenamiento ni los resultados de evaluación; hay variantes históricas y estados de entrenamiento mezclados.
- La colección está en proceso de subida: la presencia en el manifest de cola no garantiza que un fichero se haya subido correctamente; debe consultarse `manifests/ALL-CHECKPOINTS-VERIFIED.json`.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas por tratarse de políticas robóticas y no de modelos de lenguaje.
- El tamaño del repositorio (992,6 GB) impone requisitos de almacenamiento y ancho de banda considerables.
- Los datasets de origen y los vídeos de rollouts quedan fuera de la colección de checkpoints.

## Enlaces

- Hugging Face: https://huggingface.co/landauros/LST
- RDT-1B: https://huggingface.co/robotics-diffusion-transformer/rdt-1b
- CogACT: https://huggingface.co/CogACT/CogACT-Base
- GR00T: https://huggingface.co/nvidia/GR00T-N1.7-3B
- OpenPI: https://github.com/Physical-Intelligence/openpi
- DiT4DiT: https://dit4dit.github.io/
- StarVLA: https://github.com/starVLA/starVLA
- Diffusion Policy: https://github.com/real-stanford/diffusion_policy
- NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license
