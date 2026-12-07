# gavinlaw/judge-audit-rl-snapshots-20261121-02

## Resumen

`gavinlaw/judge-audit-rl-snapshots-20261121-02` es un repositorio de snapshots de recuperación publicado por el usuario gavinlaw, no un modelo entrenado para uso general. Contiene artefactos intermedios de un pipeline de entrenamiento por refuerzo (RL) con auditoría automática de jueces: pesos afinados a partir de Qwen3-VL-2B-Instruct y Qwen3-VL-4B-Instruct, junto con datos de rondas de recolección, etiquetas liberadas y fixtures de validación empaquetados en ficheros tar.

El interés del repositorio es de trazabilidad y reproducibilidad: cada prefijo corresponde a una asignación inicial y a una revisión de código, y el productor verifica el identificador de objeto Git o LFS subido antes de restaurar el árbol fijado. Las trayectorias proceden de tareas MiniWoB++, un entorno de automatización web.

No es un modelo listo para producción ni para evaluación comparativa: es material de auditoría de un experimento de RL sobre modelos Qwen3-VL pequeños (2B y 4B), con licencia Apache-2.0 en los pesos base. Su relevancia es acotada a quienes replican o auditan ese pipeline concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (heredada de Qwen3-VL); detalles no disponibles |
| Parametros totales | 2B y 4B (dos linajes de fine-tuning) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repositorio contiene ficheros tar con pesos y artefactos de entrenamiento) |

## Arquitectura y entrenamiento

Los pesos de los snapshots derivan por fine-tuning de Qwen3-VL-2B-Instruct y Qwen3-VL-4B-Instruct, modelos multimodales de la familia Qwen3-VL. La model card no detalla hiperparámetros, número de tokens de entrenamiento ni composición del dataset más allá de indicar que las trayectorias provienen de tareas MiniWoB++ (licencia MIT).

El pipeline descrito es de tipo RL con auditoría de jueces: cada ejecución tiene un prefijo por asignación inicial y revisión de código, y cada fichero tar contiene una ronda de recolección completa (entrada, pasos registrados y etiquetas liberadas) o una etapa numérica completada. El productor verifica el identificador de objeto Git o LFS subido, y cada nuevo intento restaura el árbol fijado antes de arrancar el servicio de rollout. El prefijo de validación incluye una ronda artificial única y un fixture de puntuación. No se documentan innovaciones de decodificación ni cambios arquitectónicos.

## Capacidades

- Generación de texto y razonamiento multimodal, heredados de la base Qwen3-VL (visión y lenguaje).
- Automatización de tareas web: las trayectorias de entrenamiento provienen de MiniWoB++, lo que orienta el ajuste hacia interacción con entornos web simulados.
- Registro de pasos intermedios y etiquetas para auditoría de jueces en el pipeline de RL.
- Capacidades de tool calling y agentes: no confirmadas en la información disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Auditoría de pipelines de RL: restaurar un snapshot concreto para verificar que las etiquetas liberadas y los pasos registrados coinciden con la revisión de código fijada.
- Reproducción de experimentos: usar los ficheros tar de rondas completadas para reejecutar una etapa numérica y comparar resultados con el fixture de validación.
- Investigación en automatización web: partir de los pesos afinados sobre MiniWoB++ para estudiar el comportamiento de agentes en entornos simulados.
- Desarrollo de sistemas de jueces automáticos: inspeccionar las etiquetas y puntuaciones registradas para calibrar o depurar un juez de evaluación.
- Trazabilidad de artefactos: emplear los prefijos por asignación y revisión como base para un registro reproducible de experimentos.
- Fine-tuning posterior sobre Qwen3-VL-2B/4B: reutilizar los snapshots como punto de partida en experimentos de menor escala que quepan en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; por el tamaño de las bases (2B y 4B), la inferencia en precisión reducida sería viable en GPU de consumo, pero no se confirman cuantizaciones ni requisitos concretos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable por el tamaño de los modelos base, sin datos confirmados.
- Opciones de despliegue: no disponible (la librería declarada es `custom`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| judge-audit-rl-snapshots-20261121-02 | 2B y 4B (fine-tunes) | no disponible | apache-2.0 | Repositorio de snapshots, no modelo publicado |
| Qwen/Qwen3-VL-2B-Instruct | 2B | no disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-4B-Instruct | 4B | no disponible | apache-2.0 | Hugging Face |

Los modelos comparables directos son las bases Qwen3-VL-2B-Instruct y Qwen3-VL-4B-Instruct; no se dispone de datos de rendimiento del snapshot para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo listo para uso: el repositorio contiene snapshots de recuperación y artefactos de entrenamiento, no una model card de uso general.
- Ausencia de documentación sobre sesgos, alucinación y comportamiento en producción.
- Idiomas, contexto y cuantizaciones no especificados; no se puede garantizar su comportamiento fuera del pipeline original.
- El ajuste está orientado a tareas MiniWoB++, por lo que la generalización fuera de ese dominio es incierta.
- El tamaño del repositorio (101,1 GB) incluye pesos y artefactos; conviene revisar qué ficheros se descargan.
- Licencia Apache-2.0 en los pesos base, pero la model card no aclara la licencia de los artefactos de entrenamiento y etiquetas.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gavinlaw/judge-audit-rl-snapshots-20261121-02
- Modelo base Qwen3-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Modelo base Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- MiniWoB++ (entorno de tareas web, MIT): no disponible en la información proporcionada.
