# decisionmodels/REAX-1.5-Pro

## Resumen

REAX 1.5 Pro es un modelo de decisión multi-componente que combina tres modelos base (dos de 31B de la familia Gemma 4 y uno de 27B de la familia Qwen) para responder preguntas de opción múltiple con una distribución de probabilidad sobre cada opción. Lo desarrolla la organización REAX, una estructura descentralizada vinculada a Bittensor Subnet 92, y se distribuye bajo licencia Apache-2.0 con pesos abiertos.

El modelo resuelve un problema concreto: dada una situación o estado y una o más preguntas con opciones fijas, devuelve una probabilidad calibrada para cada opción. A diferencia de un LLM generativo convencional, no produce texto libre, sino una salida estructurada de probabilidades. La versión Pro ejecuta siempre los tres modelos y promedia sus resultados con igual peso, lo que la diferencia de REAX 1.5, que aplica una estrategia de parada temprana cuando el primer modelo muestra confianza suficiente.

Su relevancia radica en la combinación de tres arquitecturas y checkpoints distintos (dos 31B en NVFP4 y un 27B en FP8) en una sola GPU de 96 GB, con una ventana de contexto efectiva de hasta 131.072 tokens para entradas largas, y con un rendimiento medido de 75,55 en el Decision Index público 0.3 (puntuación bruta de 81,27) y una latencia mediana de 111,3 ms.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conjunto de tres transformers (dos 31B familia Gemma 4 + un 27B familia Qwen), ejecutados en paralelo y promediados |
| Parámetros totales | Aproximadamente 89B en total (dos partes de 31B y una de 27B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en las dos partes de 31B; hasta 131.072 tokens en la parte de 27B (solo para entradas que excedan la ventana de las 31B, marcadas como `coverage: partial`) |
| Tipos de cuantización | NVFP4 calibrado (partes de 31B), FP8 (parte de 27B) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 89,6 GB |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

REAX 1.5 Pro agrega tres componentes denominados `part-k78`, `part-soup` y `part-d3u`. Las dos primeras son modelos de 31B basados en la familia Gemma 4, cuantizados a NVFP4 tras un proceso de calibración propio de REAX; la tercera es una copia sin modificar de `vllm-sr/d3-ultra`, un modelo de 27B de la familia Qwen en FP8. Las dos partes de 31B se ejecutan secuencialmente sobre la misma GPU, mientras que la de 27B corre en paralelo.

El entrenamiento de las partes de 31B proviene de fusiones de pesos de modelos ganadores de la Window 3 de la competición de mineros de Bittensor Subnet 92: `part-k78` combina `MachinePulseAI/karpo-decision-31B` con `perfectdev/rustic-tundra` (UID 78); `part-soup` fusiona tres entradas (UID 78, UID 40 y UID 73). Las bases fundacionales son `google/gemma-4-31B-it` y `Qwen/Qwen3.8-27B`. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica principal es el motor de agregación: cada modelo emite probabilidades por opción, el motor las promedia con igual peso y, cuando la entrada supera los 32.768 tokens de las partes de 31B, deriva la petición únicamente a la parte de 27B hasta 131.072 tokens sin truncar la entrada. El autor documenta que también probó agregación por log-odds (puntuación 75,35) antes de decantarse por el promedio simple.

## Capacidades

- Clasificación y decisión sobre opciones fijas: devuelve una probabilidad calibrada por cada opción de respuesta.
- Razonamiento multi-pregunta: acepta una o varias preguntas simultáneas sobre un mismo estado de entrada.
- Manejo de contexto largo: hasta 131.072 tokens cuando la petición recae solo en la parte de 27B.
- Agregación de tres modelos heterogéneos con promediado de probabilidades.
- Compatibilidad con el formato JEV (`jev-compatible`).
- Soporte de cuantización NVFP4 y FP8 para despliegue en GPUs de datacenter.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Enrutamiento y clasificación de tickets: dado el texto de una incidencia y un conjunto cerrado de categorías, el modelo devuelve una probabilidad por categoría que permite umbralizar decisiones automáticas o escalar a revisión humana cuando la confianza es baja.
- Evaluación de riesgo en pipelines financieros: se alimenta el estado de una operación y las opciones de decisión (aprobar, rechazar, revisar); la salida probabilística se integra en reglas de negocio con umbrales calibrados.
- Moderación de contenido con opciones fijas: clasificación de publicaciones en categorías predefinidas con probabilidad por clase, aprovechando la agregación de tres modelos para reducir varianza.
- Sistemas de recomendación con opciones discretas: selección entre un conjunto cerrado de acciones o productos a partir de un contexto de usuario, usando la distribución de probabilidad como señal de ranking.
- Análisis de documentos largos: gracias a la ventana de 131.072 tokens de la parte de 27B, se pueden clasificar contratos o informes extensos sin truncar la entrada, con la marca `coverage: partial` cuando se excede la ventana de las partes de 31B.
- Evaluación comparativa de decisiones en producción: el par REAX 1.5 / REAX 1.5 Pro permite desplegar la variante rápida (56,7 ms de mediana) para tráfico interactivo y la Pro (111,3 ms) para casos donde se requiere el consenso de los tres modelos.
- Investigación en calibración probabilística: el modelo sirve como banco de pruebas para estudiar agregación de probabilidades entre arquitecturas distintas (Gemma 4 y Qwen) y métodos de combinación (promedio simple frente a log-odds).

## Benchmarks y rendimiento

| Métrica | REAX 1.5 Pro | REAX 1.5 |
|---|---|---|
| Public Decision Index 0.3 (bruto) | 75,55 (81,27) | 75,48 (81,19) |
| Latencia mediana | 111,3 ms | 56,7 ms |
| Latencia media | 504,1 ms | 325,0 ms |
| Percentil 95 | 923,3 ms | 688,4 ms |
| Coste GPU por 1.000 campos de decisión | 0,084 USD | 0,055 USD |

Las cifras proceden de mediciones propias del autor sobre las 140.178 filas puntuadas del suite público, con 1.000 filas enviadas de una en una a una NVIDIA RTX PRO 6000 de 96 GB, excluyendo carga y calentamiento, y asumiendo 1,51 USD por hora de GPU. El autor advierte de que la puntuación puede estar ligeramente favorecida porque el método de agregación se eligió comparando sobre filas públicas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo está diseñado para ejecutarse en una única GPU de 96 GB; el repositorio ocupa 89,6 GB en disco.
- GPU recomendadas: NVIDIA RTX PRO 6000 de 96 GB (configuración medida por el autor); no se documentan otras.
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090 de 24 GB, etc.) por el tamaño conjunto de los tres componentes.
- Opciones de despliegue: motor propio de REAX con ficheros de configuración `engine/reax14/reax15-pro-logodds.json`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: mediana de 111,3 ms, media de 504,1 ms y percentil 95 de 923,3 ms sobre 1.000 filas públicas en una RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| REAX 1.5 Pro | ~89B (3 componentes) | 32.768 / 131.072 tokens | 75,55 en Decision Index 0.3 | Apache-2.0 | Hugging Face |
| REAX 1.5 | ~89B (3 componentes) | 32.768 / 131.072 tokens | 75,48 en Decision Index 0.3 | Apache-2.0 | Hugging Face |
| MachinePulseAI/karpo-decision-31B | 31B | No disponible | No disponible | Apache-2.0 | Hugging Face |
| vllm-sr/d3-ultra | 27B | No disponible | No disponible | Apache-2.0 | Hugging Face |

La comparativa más directa es con REAX 1.5, la otra configuración del mismo conjunto de tres modelos: REAX 1.5 Pro obtiene una puntuación marginalmente superior (75,55 frente a 75,48) a cambio de aproximadamente el doble de latencia mediana y un 53% más de coste por campo de decisión. Frente a los modelos base individuales (`karpo-decision-31B`, `d3-ultra`) no hay datos públicos de rendimiento en la información disponible.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se documenta cobertura multilingüe.
- Las entradas que superan los 32.768 tokens se procesan únicamente con la parte de 27B, lo que reduce la agregación a un solo modelo y marca la salida como `coverage: partial`.
- El autor reconoce que la puntuación publicada puede estar ligeramente favorecida porque el método de agregación (promedio simple frente a log-odds) se eligió comparando sobre filas públicas del propio suite.
- Durante la evaluación pública, una máquina devolvió probabilidades anómalas en las dos partes de 31B; se descartaron 21.970 filas y se reejecutaron en otras máquinas, sin causa identificada. Esto indica un riesgo de reproducibilidad en entornos de despliegue.
- No es un modelo generativo de texto libre: solo produce probabilidades sobre opciones fijas, lo que limita su uso a tareas de clasificación y decisión.
- Requiere una GPU de 96 GB para ejecutar los tres componentes simultáneamente; no cabe en hardware de consumo.
- Aunque la licencia es Apache-2.0, el modelo incorpora pesos derivados de competiciones de mineros de Bittensor Subnet 92; conviene revisar las notas de atribución en `upstream/` y `NOTICE` antes de uso comercial.
- No se documentan salvaguardas específicas frente a sesgos ni mecanismos de mitigación de alucinación (relevante solo si se integra en pipelines donde las probabilidades alimentan decisiones sensibles).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decisionmodels/REAX-1.5-Pro
- REAX 1.5 (variante rápida): https://huggingface.co/decisionmodels/REAX-1.5
- Dataset del Decision Index: https://huggingface.co/datasets/decisionmodels/REAX-1.5-Pro-decision-index
- Base `MachinePulseAI/karpo-decision-31B`: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- `perfectdev/rustic-tundra`: https://huggingface.co/perfectdev/rustic-tundra
- `hogwarts-lab/hogwarts-r2-w3-v1`: https://huggingface.co/hogwarts-lab/hogwarts-r2-w3-v1
- `utopia-lab/utopia-r2-v3`: https://huggingface.co/utopia-lab/utopia-r2-v3
- `vllm-sr/d3-ultra`: https://huggingface.co/vllm-sr/d3-ultra
- Base `google/gemma-4-31B-it`: https://huggingface.co/google/gemma-4-31B-it
- Base `google/gemma-4-31B`: https://huggingface.co/google/gemma-4-31B
- Base `Qwen/Qwen3.8-27B`: https://huggingface.co/Qwen/Qwen3.8-27B
