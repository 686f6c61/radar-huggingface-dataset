# flintglass/PrismCompose-4B-GGUF

## Resumen

PrismCompose-4B-GGUF es la cuantización Q4_K_M en formato GGUF de PrismCompose-4B, un modelo de 4,2 mil millones de parámetros desarrollado por flintglass y especializado en la generación y revisión de ficheros docker-compose, infraestructura de contenedores, prácticas de DevOps/SRE y endurecimiento de seguridad. El modelo base se entrenó sobre el corpus propio `flintglass/PrismCompose-Hard-Corpus` y está etiquetado como "execution-verified", lo que sugiere que las salidas se validan contra criterios de ejecución y esquema oficial.

La relevancia de esta publicación radica en que permite ejecutar el modelo de forma local e inmediata en Ollama, llama.cpp o LM Studio sin necesidad de GPU de gama alta, manteniendo un rendimiento declarado por el autor del 100 % de All-Pass@1 en su conjunto de evaluación interno `PrismCompose hard_test` (n=500). Está publicado bajo licencia Apache-2.0 y solo soporta inglés.

Se trata de un modelo conversacional orientado a una tarea muy concreta (composición de stacks Docker endurecidos), no de un modelo generalista, por lo que su utilidad debe evaluarse dentro de ese nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de PrismCompose-4B; no se detalla en la información proporcionada) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el repositorio contiene la cuantización Q4_K_M publicada |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama y LM Studio) |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura interna del modelo base PrismCompose-4B (tipo de transformer, número de capas, cabezas de atención, mecanismo de atención, etc.). Se sabe que el modelo base fue entrenado o ajustado sobre el dataset `flintglass/PrismCompose-Hard-Corpus`, un corpus propio del autor orientado a tareas de composición de Docker Compose, seguridad y resiliencia operativa.

La model card indica que la cuantización Q4_K_M se generó a partir de los pesos fusionados en BF16 del modelo base, y que el autor reporta una mejora de +9,40 puntos en All-Pass@1 (de 90,60 % a 100,00 %) tras el proceso de fusión/verificación previo a la cuantización. No se detallan en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de ficheros `docker-compose.yml` conformes al esquema oficial de Docker Compose v2.
- Aplicación de prácticas de endurecimiento de seguridad en contenedores (según la categoría "Security" del benchmark interno del autor).
- Razonamiento sobre resiliencia operativa de stacks (categoría "Ops Resilience" del benchmark interno).
- Capacidad conversacional (etiqueta `conversational` en el Hub).
- Ejecución local en entornos sin conexión mediante llama.cpp, Ollama o LM Studio.
- No se indica soporte de tool calling / function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Generación de stacks Docker Compose endurecidos: el modelo produce ficheros `docker-compose.yml` con servicios como NGINX, FastAPI, PostgreSQL 16 y Redis aplicando buenas prácticas de seguridad, según el ejemplo de uso de la propia model card.
- Revisión y auditoría de configuraciones existentes: puede analizar un `docker-compose.yml` y señalar riesgos de seguridad (puertos expuestos, privilegios elevados, volúmenes sensibles) gracias a su especialización en la categoría "Security" del benchmark interno.
- Asistencia en pipelines de DevOps/SRE: integrado en un flujo de revisión de infraestructura como código para validar que las composiciones cumplen el esquema oficial antes de desplegar.
- Prototipado local de infraestructura: al ejecutarse en Ollama o llama.cpp, permite a desarrolladores generar borradores de stacks en máquinas sin GPU dedicada ni acceso a APIs externas.
- Formación y documentación técnica: útil para generar ejemplos comentados de despliegues multi-contenedor en documentación interna o material didáctico de DevOps.
- Validación en entornos air-gapped: al ser un GGUF ejecutable localmente, encaja en organizaciones que no pueden enviar configuraciones de infraestructura a servicios en la nube.
- Evaluación comparativa de configuraciones: puede generar variantes de un mismo stack (por ejemplo, con o sin Redis) para comparar opciones de despliegue.

## Benchmarks y rendimiento

El autor publica resultados en su conjunto interno `PrismCompose hard_test` (n=500). No se trata de benchmarks estándar de la literatura (MMLU, HumanEval, GSM8K), sino de una evaluación propia del autor, por lo que los números deben interpretarse con cautela.

| Modelo | All-Pass@1 | Official Schema | Security | Ops Resilience | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismCompose-4B (4B) | 100,00 % | 100,00 % | 100,00 % | 100,00 % | 927,9 |
| DeepSeek-V3.2 (Frontier) | 100,00 % | 100,00 % | 100,00 % | 100,00 % | 874,9 |
| Gemma-4-31B-IT (Frontier) | 99,60 % | 99,60 % | 99,60 % | 99,60 % | 914,9 |
| Qwen3.8-27B (Frontier) | 98,20 % | 98,20 % | 100,00 % | 99,80 % | 971,4 |
| Qwen3.6-35B-A3B (Frontier) | 97,80 % | 99,00 % | 99,00 % | 99,80 % | 952,6 |
| Qwen/Qwen3.5-4B (Base) | 90,60 % | 93,60 % | 99,20 % | 99,00 % | 1039,2 |
| GPT-OSS-120B (Frontier) | 77,40 % | 85,60 % | 92,40 % | 82,00 % | 1676,6 |

La model card también reporta que la cuantización Q4_K_M parte de un resultado de 90,60 % en All-Pass@1 antes del proceso de fusión/verificación, que asciende a 100,00 %. No se han publicado resultados en benchmarks estándar independientes (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 2,7 GB, correspondiente a la cuantización Q4_K_M; la VRAM necesaria para inferencia será del orden de 3 a 4 GB considerando pesos y overhead de contexto (estimación basada en el tamaño del fichero, no confirmada por el autor).
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 6-8 GB de VRAM o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090), aunque el autor no publica requisitos oficiales.
- GPU de datacenter (A100, H100): compatibles, aunque sobredimensionadas para un modelo de 4,2 B en Q4_K_M.
- Despliegue: Ollama (`ollama run hf.co/flintglass/PrismCompose-4B-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ...`) y LM Studio, según la model card.
- Latencia y throughput: no disponibles en la información proporcionada.
- También puede ejecutarse en CPU mediante llama.cpp, aunque no se detallan cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Formato |
|---|---|---|---|---|---|
| PrismCompose-4B-GGUF | 4,2 B | no disponible | 100,00 % | Apache-2.0 | GGUF Q4_K_M |
| Qwen/Qwen3.5-4B | 4 B (aprox.) | no disponible | 90,60 % | no disponible en la información | no disponible |
| Qwen3.6-35B-A3B | 35 B (MoE, 3 B activos aprox.) | no disponible | 97,80 % | no disponible en la información | no disponible |
| Gemma-4-31B-IT | 31 B (aprox.) | no disponible | 99,60 % | no disponible en la información | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 100,00 % | no disponible en la información | no disponible |

La comparación se limita al benchmark interno del autor (`PrismCompose hard_test`, n=500), en el que PrismCompose-4B iguala a DeepSeek-V3.2 y supera a modelos frontier de mayor tamaño. Al tratarse de una evaluación propia y específica de la tarea de composición Docker, estos resultados no son directamente extrapolables a capacidades generales de razonamiento o generación de código.

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera de tareas de Docker Compose, DevOps/SRE y seguridad de contenedores no está evaluado y probablemente sea limitado.
- Solo inglés: no se declara soporte de otros idiomas, incluido el castellano.
- Evaluación interna del autor: los benchmarks publicados no son estándar ni independientes; el 100 % de All-Pass@1 debe tomarse con cautela.
- Longitud de contexto no disponible: no se puede garantizar el manejo de conversaciones o ficheros de configuración muy largos.
- Riesgo de alucinación en configuraciones: como todo modelo generativo, puede producir directivas, imágenes o versiones de servicios inexistentes; se recomienda validar las salidas con `docker compose config` antes de desplegar.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; revisar las obligaciones de la licencia en productos derivados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario mínimos, lo que dificulta contrastar experiencias de uso en producción.
- No se indica soporte de tool calling ni de agentes, por lo que no es adecuado para flujos que requieran invocación de herramientas.
- Los requisitos de hardware y las cifras de latencia no están publicados oficialmente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismCompose-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCompose-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCompose-Hard-Corpus
- Perfil del autor: https://huggingface.co/flintglass
