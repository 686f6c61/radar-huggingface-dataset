# flintglass/Gemma-4-E4B-PrismJMESPath-GGUF

## Resumen

`Gemma-4-E4B-PrismJMESPath-GGUF` es la versión cuantizada en formato GGUF para `llama.cpp` y Ollama del modelo `flintglass/Gemma-4-E4B-PrismJMESPath`, un ajuste fino de la familia Gemma-4-E4B especializado en la generación de expresiones JMESPath para consultas y transformaciones de datos en entornos AWS CLI y DevOps. Lo publica el usuario de Hugging Face `flintglass` bajo licencia Apache-2.0, con un corpus de entrenamiento propio denominado `PrismJMESPath-Hard-Corpus`.

El modelo está orientado a una tarea muy concreta: producir payloads JMESPath válidos y correctos en escenarios considerados difíciles. Según la model card, alcanza un 81,60 % de All-3-Payload Pass@1 en dicho corpus, lo que supone una mejora de 73,80 puntos frente al modelo base, con un 93,20 % de expresiones JMESPath válidas. Su relevancia radica en ser un ejemplo de ajuste fino altamente especializado sobre un modelo pequeño (E4B) distribuido en cuantizaciones ligeras, lo que permite ejecutarlo en hardware de consumo para tareas de automatización de infraestructura.

La información disponible es escasa en cuanto a arquitectura interna, datos de entrenamiento y benchmarks generales: la model card se limita a describir las cuantizaciones, el resultado en el corpus específico y las instrucciones de uso con Ollama y `llama.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de la familia Gemma-4-E4B; detalles de arquitectura no especificados en la model card) |
| Parametros totales | No disponible (la nomenclatura E4B sugiere un modelo de aproximadamente 4B de parámetros efectivos, pero no se confirma en la información proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (4,94 GB), Q5_K_M (5,33 GB), Q8_0 (7,43 GB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para `llama.cpp` y Ollama) |

## Arquitectura y entrenamiento

No se proporcionan detalles sobre la arquitectura interna del modelo en la información disponible. El modelo base es `flintglass/Gemma-4-E4B-PrismJMESPath`, a su vez un ajuste fino de un modelo de la familia Gemma-4-E4B. La model card no especifica si se trata de un transformer denso, un modelo MoE o una arquitectura híbrida, ni el número exacto de parámetros o la longitud de contexto.

El ajuste fino se realizó sobre el corpus `flintglass/PrismJMESPath-Hard-Corpus`, un dataset propio orientado a tareas difíciles de generación de expresiones JMESPath. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras. La única métrica de entrenamiento reportada es el rendimiento en dicho corpus: 81,60 % de All-3-Payload Pass@1 y 93,20 % de JMESPath válido, con una mejora de 73,80 puntos sobre el modelo base.

## Capacidades

- Generación de texto orientada a la producción de expresiones JMESPath para consultas y transformaciones de datos JSON.
- Especialización en escenarios de AWS CLI y DevOps, según las etiquetas del modelo.
- Generación de payloads JMESPath válidos y correctos en casos difíciles, con una tasa de validez del 93,20 % y un Pass@1 del 81,60 % en el corpus de evaluación.
- Capacidad de ejecución local mediante `llama.cpp` y Ollama gracias al formato GGUF.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento explícito.
- Soporte multilingüe limitado al inglés según la model card.

## Casos de uso

- Automatización de consultas en AWS CLI: el modelo puede generar expresiones JMESPath para filtrar y transformar la salida JSON de comandos como `aws ec2 describe-instances`, integrándose en scripts de operaciones.
- Pipelines de DevOps y CI/CD: generación automática de expresiones JMESPath para extraer campos concretos de respuestas de APIs o ficheros de configuración JSON dentro de flujos de despliegue.
- Asistentes de línea de comandos: integración en herramientas de terminal que ayuden al desarrollador a construir consultas JMESPath complejas a partir de descripciones en lenguaje natural.
- Validación y corrección de expresiones JMESPath: uso del modelo para proponer alternativas válidas cuando una consulta falla o devuelve resultados inesperados.
- Procesamiento de respuestas de APIs cloud: extracción de campos relevantes de respuestas JSON de servicios AWS en tareas de monitorización y auditoría.
- Formación y documentación técnica: generación de ejemplos de expresiones JMESPath para guías internas o materiales de onboarding de equipos de infraestructura.
- Ejecución local en entornos con recursos limitados: gracias a las cuantizaciones Q4_K_M (4,94 GB) y Q5_K_M (5,33 GB), puede desplegarse en estaciones de trabajo sin GPU dedicada de gama alta.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles provienen de la model card y se refieren al corpus `flintglass/PrismJMESPath-Hard-Corpus`:

| Metrica | Valor |
|---|---|
| All-3-Payload Pass@1 | 81,60 % |
| Mejora frente al modelo base | +73,80 puntos |
| JMESPath valido | 93,20 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB para la cuantización Q4_K_M (4,94 GB de pesos), 5,5 GB para Q5_K_M (5,33 GB) y 7,5 GB para Q8_0 (7,43 GB), sin contar el overhead de contexto y KV cache.
- GPU recomendadas: no se especifican en la model card; por tamaño, el modelo es apto para GPUs de consumo con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070) en cuantizaciones Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4_K_M y Q5_K_M en GPUs de 8 GB o superiores; Q8_0 requiere alrededor de 8 GB o más.
- Opciones de despliegue: `llama.cpp` y Ollama, según la model card (`ollama run hf.co/flintglass/Gemma-4-E4B-PrismJMESPath-GGUF:Q4_K_M`). No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card únicamente compara el rendimiento frente al modelo base `flintglass/Gemma-4-E4B-PrismJMESPath` (+73,80 puntos en All-3-Payload Pass@1), sin ofrecer tablas comparativas con otras alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismJMESPath-GGUF | No disponible | No disponible | 81,60 % Pass@1 en PrismJMESPath-Hard-Corpus | Apache-2.0 | Hugging Face (GGUF) |
| Modelo base Gemma-4-E4B-PrismJMESPath | No disponible | No disponible | 7,80 % Pass@1 (inferido de la mejora de +73,80 puntos) | Apache-2.0 | Hugging Face |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se reporta una evaluación de alucinación; el modelo está especializado en una tarea concreta (JMESPath) y su comportamiento fuera de dominio no está caracterizado.
- Limitaciones de contexto o idioma: el modelo solo declara soporte para inglés (`en`); la longitud de contexto no está especificada.
- Restricciones de licencia: Apache-2.0 permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Caveats para producción: la model card no documenta evaluación fuera del corpus PrismJMESPath-Hard-Corpus, ni pruebas de robustez, ni comportamiento en entornos reales de AWS CLI. El número de descargas y likes es cero en el momento de la consulta, lo que indica un modelo muy reciente y sin validación comunitaria. No se especifican requisitos de prompt ni formato de entrada/salida esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismJMESPath-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-E4B-PrismJMESPath
- Dataset de entrenamiento/evaluación: https://huggingface.co/datasets/flintglass/PrismJMESPath-Hard-Corpus
