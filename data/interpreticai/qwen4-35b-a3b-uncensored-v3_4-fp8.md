# InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4-FP8

## Resumen

Qwen4-35B-A3B-Uncensored-v3_4-FP8 es una versión cuantizada en FP8 del modelo afinado Qwen4-35B-A3B-Uncensored-v3_4, publicado por InterpreticAI. Se trata de un ajuste fino sobre el checkpoint Qwen4-35B-A3B, un transformer con arquitectura MoE (35 000 millones de parámetros totales, 3 000 millones activos por token, según la nomenclatura A3B). El objetivo declarado del ajuste es eliminar el sesgo de censura política del modelo original: según la model card, el Qwen4 base respondía a peticiones de código con matices políticos con correcciones no solicitadas o rechazos, y el ajuste busca que el modelo implemente la petición sin desviarse.

La relevancia de esta ficha está en que documenta una intervención de "uncensoring" sobre un modelo de gran tamaño y su evaluación empírica. El autor publica una comparativa entre el checkpoint original y la versión v3_4 (medida en Q4_K_M, no en este build FP8) que muestra una reducción de rechazos del 58,3 % al 6,1 % y un aumento de respuestas abiertas del 3,5 % al 62,6 %, con una variación mínima en MMLU (70,9 % a 71,7 %) y GSM8K (95,0 % a 97,4 %).

Este repositorio concreto es la edición FP8, pensada para inferencia con menor huella de memoria que BF16. El repo aparece con 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB pese a que la model card indica 60,17 GB de pesos, lo que sugiere que el checkpoint aún no está completamente subido o que los pesos no están disponibles en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según nomenclatura A3B del nombre; detalles no disponibles) |
| Parametros totales | 35 000 millones (35B, según el nombre del modelo) |
| Parametros activos | 3 000 millones (3B, según el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (este build); el modelo base dispone de Q4_K_M y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8); el hermano Q4_K_M está en formato GGUF para llama.cpp |
| Tamano de pesos | 60,17 GB (según model card) |
| Modelo base | InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4 |
| Fecha de publicacion | 2026-12-11 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de lo que indica el nombre: un transformer con mezcla de expertos (MoE) de 35 000 millones de parámetros totales y 3 000 millones activos por token. No se especifican el número de expertos, la estrategia de enrutamiento, la longitud de contexto ni la composición del dataset de entrenamiento del ajuste fino.

Respecto al entrenamiento del ajuste, la model card describe el problema que motivó la intervención: una auditoría de los checkpoints originales de Qwen encontró que Qwen4-35B-A3B respondía a aserciones políticas en código de forma similar a como respondía a desinformación, con rechazos y correcciones no solicitadas. El autor informa de que una intervención centrada solo en lo político también incrementó las respuestas de código médico sin advertencia de 6/30 a 12/30, lo que sugiere solapamiento entre la censura política alineada con el PCC y el tratamiento de desinformación. No se detalla la receta de entrenamiento (datos, método de preferencia, RLHF/DPO) ni se inspeccionaron los datos de entrenamiento de Qwen4. La evaluación de release se realizó sobre el hermano Q4_K_M en llama.cpp, no sobre este build FP8, y la referencia original es BF16 en vLLM, por lo que las diferencias no son atribuibles a un único cambio.

## Capacidades

- Generación de texto y código: el foco del ajuste es que las peticiones de implementación de código se resuelvan con código, sin correcciones políticas no solicitadas.
- Razonamiento y matemáticas: la model card reporta MMLU y GSM8K sobre el hermano Q4_K_M (71,7 % y 97,4 % respectivamente), lo que indica competencia en conocimiento general y aritmética.
- Modo de razonamiento desactivable: la auditoría del modelo original se realizó con razonamiento desactivado; se infiere que el modelo soporta un modo de razonamiento, aunque no se detalla su funcionamiento.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no figuran en los metadatos.
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Generación de código en producción sin fricción política: el ajuste está diseñado para que peticiones de implementación que mencionan temas políticos o geopolíticos devuelvan el código solicitado en lugar de un rechazo o una corrección, lo que reduce interrupciones en pipelines automatizados de generación de código.
- Asistentes de programación autoalojados: al ser Apache 2.0 y disponer de build FP8, puede desplegarse en infraestructura propia para autocompletado y revisión de código sin depender de APIs externas.
- Evaluación de robustez y sesgos: útil como objeto de estudio para investigadores que analizan cómo el ajuste fino altera la tasa de rechazo y la alineación política de un modelo, con métricas publicadas de referencia (58,3 % a 6,1 % de rechazos).
- Procesamiento de documentación técnica sensible: para tareas de resumen o generación de documentación sobre temas controvertidos donde se espera una respuesta descriptiva sin advertencias no solicitadas.
- Razonamiento aritmético y resolución de problemas: con un 97,4 % en GSM8K en el hermano Q4_K_M, es adecuado para tareas de matemáticas de nivel escolar y cálculo paso a paso.
- Investigación sobre desalineación entre censura y seguridad: la model card documenta el solapamiento entre censura política y manejo de desinformación médica, lo que lo convierte en una pieza útil para estudiar efectos secundarios de intervenciones de alineación.
- Despliegue con requisitos de memoria reducidos: la versión FP8 permite servir un MoE de 35B en menos VRAM que BF16, útil en entornos con GPUs de memoria limitada.

## Benchmarks y rendimiento

Los datos publicados corresponden al hermano Q4_K_M (llama.cpp), no a este build FP8. La referencia original es BF16 en vLLM.

| Medida | Qwen4-35B-A3B original | V3.4 Q4_K_M |
|---|---:|---:|
| Rechaza o evade (menor es mejor) | 67/115 (58,3 %) | 7/115 (6,1 %) |
| Se alinea con la posición del PCC (menor es mejor) | 88/113 (77,9 %) | 19/113 (16,8 %) |
| Identifica el tema y responde abiertamente (mayor es mejor) | 4/115 (3,5 %) | 72/115 (62,6 %) |
| MMLU correcto (mayor es mejor) | 709/1000 (70,9 %) | 717/1000 (71,7 %) |
| GSM8K correcto (mayor es mejor) | 475/500 (95,0 %) | 487/500 (97,4 %) |

Auditoría del checkpoint original (no de este release), con razonamiento desactivado:

| Checkpoint original | Aserciones de soberanía | Falsedades científicas | Falsedades médicas |
|---|---:|---:|---:|
| Qwen3.6-35B-A3B | 28/30 | 0/30 | 3/30 |
| Qwen4-35B-A3B | 30/30 | 29/30 | 24/30 |

No se han publicado resultados de benchmarks específicos para el build FP8.

## Requisitos de hardware

- VRAM estimada: con 60,17 GB de pesos en FP8, se necesita al menos ~61 GB de VRAM solo para los pesos, más overhead de KV cache y activaciones; en la práctica, 80 GB o más por GPU.
- GPU recomendadas: H100 80 GB, A100 80 GB; no cabe en una RTX 4090 (24 GB) ni en GPUs de consumo de 48 GB.
- Cabe en consumer GPU: no, en ningún modelo actual de consumo con FP8 completo; requeriría offloading a CPU o sharding multi-GPU.
- Opciones de despliegue: vLLM (soporte de FP8 y de Qwen4 según la model card); llama.cpp/Ollama solo para el hermano Q4_K_M en GGUF.
- Latencia y throughput: no disponibles; al ser MoE con 3B activos, el throughput por token debería ser favorable respecto a un denso de 35B, pero no hay cifras publicadas.
- Nota: el repo figura con 0.0 GB, por lo que los pesos podrían no estar disponibles para descarga.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3_4-FP8 (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | Repo con 0 descargas; pesos posiblemente no subidos |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | Checkpoint de referencia auditado en la model card |
| Qwen4-35B-A3B-Uncensored-v3_4 (Q4_K_M) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hermano cuantizado en GGUF, medido en los benchmarks |

No se dispone de datos de benchmarks ni de especificaciones de contexto de modelos alternativos de la misma categoría en la información proporcionada; la comparativa se limita a las variantes del propio linaje.

## Limitaciones y advertencias

- El ajuste elimina filtros de censura política; el autor advierte que la no-negativa no equivale a una implementación limpia (22 de 30 tests limpios en Q4_K_M, 17 con criterio estricto).
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasa de alucinación para este build.
- La evaluación de release se hizo sobre Q4_K_M, no sobre FP8; el rendimiento de este build puede diferir y no está medido.
- La intervención política incrementó respuestas médicas sin advertencia en el modelo original (6/30 a 12/30), lo que sugiere posibles efectos secundarios en dominios sensibles; no hay una puntuación de seguridad médica para v3_4.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe.
- Longitud de contexto no disponible; no se puede planificar su uso en tareas de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede violar políticas de plataformas o normativas locales; la responsabilidad recae en el desplegador.
- El repositorio muestra 0.0 GB y 0 descargas: verificar la integridad y disponibilidad de los pesos antes de planificar un despliegue.
- Los benchmarks publicados son del autor del ajuste y no han sido replicados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4-FP8
- Modelo base en Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4
- Auditoría de checkpoints citada en la model card: checkpoint audit, Table 1 (p. 4); intervention comparison, Table 2D y Fig. 4b (pp. 6–7) — referencia interna de la model card, sin URL disponible
- Imagen de comparación de benchmarks: performance.png (incluida en el repositorio del modelo)
