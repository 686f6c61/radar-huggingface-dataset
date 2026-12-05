# MultiSTEVE-1s/MultiSTEVE-1s-2

## Resumen

MultiSTEVE-1s-2 es un artefacto de investigación publicado por el colectivo MultiSTEVE-1s dentro de su "model zoo" de agentes Minecraft. No se trata de un modelo de lenguaje generativo al uso, sino de un conjunto de 240 agentes STEVE-1/VPT entrenados con hiperparámetros fijos y aleatoriedad controlada, con el objetivo explícito de estudiar la reproducibilidad, la interpretabilidad y el efecto del ruido de entrenamiento (semillas de inicialización, semillas de datos y perturbaciones de un solo bit) sobre el comportamiento final del agente.

El modelo se construye sobre la pila STEVE-1/VPT de OpenAI para Minecraft, que combina un codificador de objetivos MineCLIP con una política entrenada por imitación y ajuste por refuerzo. La contribución del autor no es una nueva arquitectura, sino la producción sistemática de variantes controladas: grupos donde solo cambia la semilla de inicialización, solo la de datos, ambas, o un único bit menos significativo en una capa de pesos de MineCLIP. Esta estructura permite comparar directamente cómo pequeñas perturbaciones producen divergencias medibles en el comportamiento del agente.

El repositorio es relevante ahora porque la comunidad de IA open source carece de zoos de modelos con aleatoriedad controlada para estudiar no determinismo y "outliers" de entrenamiento. Con un tamaño de repositorio de 1.449,3 GB y 132 descargas, está claramente orientado a investigadores con infraestructura de almacenamiento y cómputo, no a despliegues de producción. La licencia es un conjunto de términos de artefacto de investigación, lo que restringe su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente STEVE-1/VPT (política neuronal sobre Minecraft; no es un transformer de lenguaje) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (agente por frames; checkpoints por número de frames) |
| Tipos de cuantizacion | no disponible (pesos en formato nativo `.weights`) |
| Idiomas soportados | en (inglés; el agente opera en Minecraft) |
| Licencia | multisteve-1-research-artefact-terms (license: other) |
| Formato de pesos | `.weights` (checkpoints STEVE-1_snapshot_<frames>.weights) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de STEVE-1, que a su vez extiende VPT (Video PreTraining) de OpenAI. El agente combina un codificador de objetivos basado en MineCLIP, que traduce instrucciones en lenguaje natural a un embedding de objetivo, con una política entrenada primero por imitación de demostraciones de contratistas y después por ajuste por refuerzo. Los checkpoints se nombran por número de frames de entrenamiento; el checkpoint final principal es `160005120` y el `000000000` corresponde al estado inicial antes de entrenar.

El zoo se organiza en seis grupos: `01_init_seed_only` (solo varía la semilla de inicialización de pesos), `02_data_seed_only` (solo varía la semilla de datos), `03_init_and_data` (varían ambas), `04_single_lsb_flip` (semillas fijas y se invierte un único bit menos significativo en una capa de pesos de MineCLIP elegida al azar), `05_final_init_and_data_100` y `06_final_single_lsb_flip_100` (100 modelos adicionales cada uno para búsqueda de outliers). Cada ejecución incluye logs de orden de datos y de entrenamiento, lo que permite reproducir la secuencia exacta. El autor planea entrenar 200 modelos más con semillas de bitflip distintas, de los cuales 72 ya están subidos en el repositorio `200bitflips`.

## Capacidades

- Ejecución de tareas dirigidas por objetivos en Minecraft mediante instrucciones en lenguaje natural (por ejemplo, "obtén madera", "craftea un pico").
- Política de control de agente entrenada por imitación y refuerzo sobre el entorno MineRL.
- Reproducibilidad controlada: cada checkpoint va acompañado de logs de orden de datos y de entrenamiento.
- Comparación de no determinismo: permite medir la divergencia de comportamiento entre semillas y entre perturbaciones de un bit.
- Detección de outliers: los grupos `05` y `06` están diseñados específicamente para localizar ejecuciones atípicas.
- No soporta tool calling, function calling, agentes multi-paso genéricos ni capacidades multilingües más allá del inglés.
- No es un modelo de texto, visión general ni matemáticas; su dominio es exclusivamente el entorno Minecraft.

## Casos de uso

- Estudio de reproducibilidad en RL: usar los grupos `01` a `03` para cuantificar cuánta varianza introduce la semilla de inicialización frente a la de datos en el rendimiento final del agente.
- Investigación de sensibilidad numérica: el grupo `04` permite medir el impacto de invertir un solo bit menos significativo en una capa de MineCLIP sobre el comportamiento del agente, un experimento útil para estudiar robustez de pesos.
- Búsqueda de outliers de entrenamiento: los grupos `05` y `06` con 100 modelos adicionales permiten identificar ejecuciones atípicas y analizar qué las causa.
- Auditoría de pipelines de entrenamiento: los logs de orden de datos y de entrenamiento incluidos en cada ejecución sirven para validar que un pipeline reproduce resultados.
- Docencia e investigación en interpretabilidad: el zoo ofrece un banco de agentes con diferencias controladas para estudiar qué representaciones internas cambian con cada perturbación.
- Reproducción de STEVE-1/VPT: como artefacto derivado, permite reentrenar y comparar contra la pila original de OpenAI con hiperparámetros fijos.
- Análisis de robustez frente a ruido: comparar agentes con y sin bitflip para estudiar la tolerancia de la política a perturbaciones mínimas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Repositorio de 1.449,3 GB: requiere almacenamiento de al menos 1,5 TB solo para descargar el zoo completo.
- VRAM estimada para inferencia: no disponible; depende del tamaño de la política STEVE-1/VPT, no especificado en la información.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el agente opera sobre MineRL, que requiere entorno de simulación además de la inferencia.
- Opciones de despliegue: el autor remite a su repositorio de GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de artefacto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MultiSTEVE-1s-2 | Zoo de agentes STEVE-1/VPT | no disponible | no disponible | research artefact terms | Hugging Face (132 descargas) |
| STEVE-1 (OpenAI) | Agente Minecraft | no disponible | no disponible | no disponible | Repositorio original de OpenAI |
| VPT (OpenAI) | Agente Minecraft | no disponible | no disponible | no disponible | Repositorio original de OpenAI |
| MineCLIP/MineDojo | Codificador de objetivos | no disponible | no disponible | no disponible | Repositorio de MineDojo |

La comparativa se limita a la pila de la que deriva el modelo; no se dispone de datos de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.
- Dominio restringido a Minecraft; no generaliza a otras tareas.
- Idioma limitado al inglés en las instrucciones de objetivo.
- Licencia `other` con términos de artefacto de investigación: no se conceden derechos sobre STEVE-1, VPT, MineCLIP/MineDojo, MineRL, demostraciones de contratistas de OpenAI ni activos de Minecraft más allá de sus propias licencias.
- No es un producto oficial de Minecraft ni está aprobado por Mojang o Microsoft.
- Riesgo de sobreajuste a los hiperparámetros fijos del zoo: los resultados no deben extrapolarse sin validación.
- El tamaño del repositorio (1,5 TB) y la ausencia de cuantizaciones documentadas dificultan su uso fuera de entornos de investigación.
- Posible presencia de sesgos heredados de las demostraciones de contratistas y de los datos de MineRL.
- Riesgo de alucinación no aplicable en el sentido de lenguaje, pero sí de comportamientos erráticos del agente fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/MultiSTEVE-1s/MultiSTEVE-1s-2
- Repositorio GitHub: https://github.com/KarolisRam/MultiSTEVE-1s
- Repositorio de bitflips adicionales: https://huggingface.co/MultiSTEVE-1s/200bitflips
- Dataset de entrenamiento: https://huggingface.co/datasets/MultiSTEVE-1s/steve1-training-data
