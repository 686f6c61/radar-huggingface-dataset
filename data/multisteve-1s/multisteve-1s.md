# MultiSTEVE-1s/MultiSTEVE-1s

## Resumen

MultiSTEVE-1s es un "model zoo" de 240 agentes de Minecraft construidos sobre la arquitectura STEVE-1/VPT (Video PreTraining) y entrenados con hiperparámetros fijos y aleatoriedad controlada. No es un modelo de lenguaje generalista ni un transformer de propósito general: es una colección de políticas de reinforcement learning que reciben como entrada observaciones visuales del juego y embeddings de objetivo generados por MineCLIP, y producen acciones de bajo nivel dentro de Minecraft. El objetivo del release es la reproducibilidad y el estudio de la no determinación del entrenamiento, no el uso como asistente conversacional.

El interés técnico radica en su diseño experimental. Cada subconjunto del zoo aísla una fuente concreta de variación: la semilla de inicialización de pesos, la semilla de ordenación de datos, ambas simultáneamente, o la manipulación de un único bit menos significativo en una capa de pesos de MineCLIP. Este último caso permite medir cómo una perturbación numérica mínima se propaga hasta el comportamiento final del agente, lo que resulta relevante para la investigación en interpretabilidad y robustez de políticas entrenadas con RL.

El repositorio es muy voluminoso (aproximadamente 1,4 TB) porque contiene múltiples checkpoints por ejecución, incluido el snapshot inicial `000000000` y el final `160005120`. Está dirigido a investigadores que quieran reproducir resultados, hacer comparaciones controladas entre ejecuciones o buscar outliers de comportamiento. No está pensado para despliegue en producción ni para tareas fuera de Minecraft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de agente basada en STEVE-1/VPT (red neuronal para control de Minecraft a partir de observaciones visuales y embeddings MineCLIP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: agente de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | multisteve-1-research-artefact-terms (license: other); el código nuevo del repositorio GitHub se publica bajo MIT |
| Formato de pesos | `.weights` (checkpoints propios del pipeline STEVE-1, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Cada agente del zoo sigue el diseño de STEVE-1, que a su vez se apoya en VPT: una política entrenada para imitar demostraciones de jugadores (incluidas demostraciones de contratistas de OpenAI) y condicionada por objetivos expresados como embeddings de MineCLIP. El entrenamiento se realiza con hiperparámetros fijos y variaciones controladas de semillas, de modo que las diferencias entre ejecuciones sean atribuibles solo al factor experimental aislado.

El zoo se organiza en seis grupos: `01_init_seed_only` (solo varía la semilla de inicialización), `02_data_seed_only` (solo varía la semilla de datos), `03_init_and_data` (varían ambas), `04_single_lsb_flip` (semillas fijas y flip de un único bit menos significativo en un peso aleatorio de la capa de embeddings de MineCLIP), `05_final_init_and_data_100` y `06_final_single_lsb_flip_100` (100 modelos adicionales cada uno para búsqueda de outliers). Cada ejecución incluye checkpoints intermedios, logs de orden de datos y logs de entrenamiento. Los autores indican que están entrenando 200 modelos más con semillas de bitflip distintas, con 72 ya subidos a un repositorio aparte.

## Capacidades

- Control de agente en Minecraft a partir de observaciones visuales y un objetivo codificado como embedding de MineCLIP.
- Ejecución de políticas de bajo nivel entrenadas por imitación sobre demostraciones de VPT.
- Reproducibilidad experimental: checkpoints iniciales y finales identificables y logs de orden de datos.
- Análisis de sensibilidad a semillas de inicialización y de datos.
- Análisis de propagación de perturbaciones mínimas (flip de un bit menos significativo) en pesos de MineCLIP.
- Detección de outliers de comportamiento mediante los grupos ampliados de 100 modelos.
- No soporta tool calling, function calling, agentes multi-paso genéricos ni conversación multilingüe.

## Casos de uso

- Investigación en reproducibilidad de RL: ejecutar el mismo agente con distintas semillas y comparar checkpoints intermedios para cuantificar la varianza del entrenamiento.
- Estudios de interpretabilidad: usar el grupo `04_single_lsb_flip` para medir cómo un cambio de un solo bit en un peso de MineCLIP altera la política final y las representaciones internas.
- Búsqueda de outliers: emplear los grupos `05_final_init_and_data_100` y `06_final_single_lsb_flip_100` para localizar ejecuciones con comportamientos anómalos y analizar sus causas.
- Auditoría de pipelines de entrenamiento: los logs de orden de datos y de entrenamiento permiten reconstruir exactamente qué datos vio cada modelo y en qué secuencia.
- Docencia y formación: servir como ejemplo práctico de diseño experimental con variables controladas en aprendizaje por refuerzo profundo.
- Comparación de metodologías de inicialización: contrastar el impacto de la semilla de pesos frente a la semilla de datos en el rendimiento final dentro de Minecraft.
- Reproducción de resultados de STEVE-1/VPT en entornos controlados, usando los checkpoints `000000000` y `160005120` como referencias de inicio y fin.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño efectivo de la política STEVE-1/VPT, que la model card no especifica.
- GPU recomendadas: no disponible. Para entrenamiento e inferencia de políticas VPT se suelen emplear GPUs con suficiente memoria para procesar observaciones visuales, pero no hay datos concretos en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan en la model card; el uso previsto es mediante el repositorio GitHub de los autores, no mediante servidores de inferencia estándar como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio ocupa aproximadamente 1,4 TB, por lo que la descarga completa requiere espacio en disco considerable.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MultiSTEVE-1s | Zoo de 240 agentes RL para Minecraft (STEVE-1/VPT) | no disponible | no aplica | research artefact terms | Hugging Face |
| STEVE-1 (original) | Agente RL para Minecraft | no disponible | no aplica | según su propio release | Repositorio original de STEVE-1 |
| VPT (Video PreTraining) | Política base para Minecraft | no disponible | no aplica | según su propio release | Repositorio de OpenAI |
| MineCLIP / MineDojo | Modelo de recompensa/embedding para Minecraft | no disponible | no aplica | según MineDojo | Repositorio de MineDojo |

La comparación se limita a la familia de agentes de Minecraft; no hay modelos de lenguaje comparables porque MultiSTEVE-1s no es un LLM.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no admite conversación.
- Dominio restringido a Minecraft; no es transferible a otras tareas sin reentrenamiento.
- Solo soporta inglés en la documentación y en los objetivos de MineCLIP.
- Licencia `other` con términos de artefacto de investigación: no se conceden derechos sobre STEVE-1, VPT, MineCLIP/MineDojo, MineRL, demostraciones de contratistas de OpenAI ni activos de Minecraft más allá de sus propias licencias.
- No es un producto oficial de Minecraft ni está aprobado por Mojang o Microsoft.
- El uso comercial no está permitido por los términos del artefacto de investigación; el código nuevo del repositorio GitHub sí es MIT, pero los pesos no.
- Riesgo de comportamiento no determinista entre ejecuciones, precisamente el fenómeno que el zoo estudia; no debe asumirse reproducibilidad exacta sin fijar semillas.
- El tamaño del repositorio (1,4 TB) dificulta su descarga y almacenamiento.
- No se documentan sesgos específicos ni tasas de alucinación porque no aplica al tipo de modelo, aunque las políticas pueden exhibir comportamientos indeseados derivados de los datos de demostración.

## Enlaces

- Hugging Face: https://huggingface.co/MultiSTEVE-1s/MultiSTEVE-1s
- Repositorio GitHub: https://github.com/KarolisRam/MultiSTEVE-1s
- Repositorio de los 200 bitflips (72 modelos subidos): https://huggingface.co/MultiSTEVE-1s/200bitflips
- Dataset de entrenamiento: https://huggingface.co/datasets/MultiSTEVE-1s/steve1-training-data
