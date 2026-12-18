# flintglass/Gemma-4-E4B-PrismCompose-GGUF

## Resumen

Gemma-4-E4B-PrismCompose-GGUF es una cuantización Q4_K_M en formato GGUF del modelo flintglass/Gemma-4-E4B-PrismCompose, un ajuste fino de google/gemma-4-e4b-it orientado a la generación de stacks de Docker Compose endurecidos (hardened) para entornos de DevOps, SRE y seguridad. Lo publica el usuario flintglass bajo licencia Apache-2.0 y está pensado para inferencia local inmediata en Ollama, llama.cpp y LM Studio.

El modelo parte de la arquitectura Gemma 4 E4B (aproximadamente 4.500 millones de parámetros efectivos) y se ha entrenado con el corpus flintglass/PrismCompose-Hard-Corpus. Su propuesta de valor es concreta: según la model card, alcanza un 100,00 % de All-Pass@1 en el conjunto PrismCompose hard_test (n=500), frente al 81,00 % del modelo base google/gemma-4-e4b-it, lo que supone una mejora de 19 puntos porcentuales en la generación de ficheros Compose conformes al esquema oficial y con controles de seguridad y resiliencia operativa.

Es relevante ahora porque demuestra que un ajuste fino especializado y una cuantización agresiva (Q4_K_M, repo de 5,3 GB) pueden igualar o superar en una tarea vertical concreta a modelos frontera mucho mayores, con la ventaja de ejecutarse en hardware local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E4B, familia transformer) |
| Parametros totales | 7.463.013.674 (según metadatos del Hub); la model card indica E4B con ~4,5B efectivos |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama / LM Studio) |

## Arquitectura y entrenamiento

No se dispone de detalles técnicos de la arquitectura en la información proporcionada. El modelo deriva de google/gemma-4-e4b-it a través de flintglass/Gemma-4-E4B-PrismCompose, un ajuste fino realizado sobre el corpus flintglass/PrismCompose-Hard-Corpus, orientado a la generación de ficheros Docker Compose v2 con requisitos de esquema oficial, seguridad y resiliencia operativa.

La model card indica que el proceso de cuantización partió de los pesos fusionados en BF16 antes de aplicar Q4_K_M, y que la evaluación se realizó sobre el conjunto PrismCompose hard_test con 500 muestras. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La etiqueta "execution-verified" sugiere que el corpus incluye validación de ejecución de los stacks generados, aunque no se detalla el mecanismo.

## Capacidades

- Generación de ficheros Docker Compose v2 conformes al esquema oficial (100,00 % en Official Schema según la model card).
- Generación de configuraciones con controles de seguridad (100,00 % en la categoría Security del benchmark).
- Generación de configuraciones resilientes a fallos operativos (100,00 % en Ops Resilience).
- Soporte de conversación multi-turno (etiqueta "conversational").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Capacidad de ejecución local mediante llama.cpp, Ollama y LM Studio.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento extendido.

## Casos de uso

- Generación de stacks Docker Compose endurecidos en pipelines de CI/CD: el modelo produce ficheros Compose v2 conformes al esquema oficial, por lo que puede integrarse en un paso de validación que compare la salida contra el esquema y aplique políticas de seguridad antes de desplegar.
- Asistente de SRE para revisión de configuraciones: dado un borrador de Compose, el modelo puede proponer versiones con controles de seguridad y resiliencia operativa, aprovechando su entrenamiento específico en las categorías Security y Ops Resilience.
- Documentación y plantillas de despliegue: generación de plantillas parametrizadas para NGINX, FastAPI, PostgreSQL 16 y Redis, como muestra el ejemplo de la model card, que pueden servir de base para equipos de plataforma.
- Inferencia local en estaciones de trabajo de desarrolladores: con 5,3 GB de repo en Q4_K_M, el modelo puede ejecutarse en Ollama o LM Studio sin depender de APIs externas, útil en entornos con restricciones de conectividad o de confidencialidad.
- Auditoría automatizada de repositorios: el modelo puede analizar ficheros docker-compose.yml existentes y señalar desviaciones respecto a buenas prácticas de seguridad y resiliencia, aunque no se documenta explícitamente esta capacidad en la model card.
- Formación y prototipado: al estar bajo Apache-2.0 y ser ejecutable localmente, es adecuado para talleres y entornos de aprendizaje sobre contenedores y DevOps sin coste de API.
- Comparación de configuraciones: el modelo puede generar variantes de un mismo stack (por ejemplo, con y sin hardening) para evaluar diferencias, si bien esta capacidad no está verificada en la información disponible.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre PrismCompose hard_test (n=500):

| Modelo | All-Pass@1 | Official Schema | Security | Ops Resilience | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismCompose (E4B, ~4,5B eff.) | 100,00 % | 100,00 % | 100,00 % | 100,00 % | 1017,5 |
| DeepSeek-V3.2 (Frontier) | 100,00 % | 100,00 % | 100,00 % | 100,00 % | 874,9 |
| Gemma-4-31B-IT (Frontier) | 99,60 % | 99,60 % | 99,60 % | 99,60 % | 914,9 |
| Qwen3.8-27B (Frontier) | 98,20 % | 98,20 % | 100,00 % | 99,80 % | 971,4 |
| Qwen3.6-35B-A3B (Frontier) | 97,80 % | 99,00 % | 99,00 % | 99,80 % | 952,6 |
| google/gemma-4-e4b-it (Base) | 81,00 % | 93,00 % | 82,60 % | 94,20 % | 970,1 |
| GPT-OSS-120B (Frontier) | 77,40 % | 85,60 % | 92,40 % | 82,00 % | 1676,6 |

Nota: los resultados corresponden a la versión fusionada en BF16 antes de la cuantización Q4_K_M; no se publican métricas específicas de la versión GGUF cuantizada. No hay resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB en Q4_K_M (repo de 5,3 GB), dependiendo del contexto configurado.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 8 GB, RTX 4060 8 GB, RTX 4070 y superiores, aunque no se confirma en la model card.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/Gemma-4-E4B-PrismCompose-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ...`), LM Studio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismCompose-GGUF | 7,46B totales / ~4,5B eff. | no disponible | 100,00 % (BF16 pre-cuantización) | Apache-2.0 | GGUF en HF |
| google/gemma-4-e4b-it | ~4,5B eff. | no disponible | 81,00 % | no disponible en esta ficha | HF |
| Gemma-4-31B-IT | 31B | no disponible | 99,60 % | no disponible en esta ficha | HF |
| DeepSeek-V3.2 | frontera | no disponible | 100,00 % | no disponible en esta ficha | no disponible |

La comparativa se limita a la tarea PrismCompose hard_test; no hay datos de rendimiento general que permitan comparar en otras dimensiones.

## Limitaciones y advertencias

- El ajuste fino está especializado en Docker Compose y DevOps; su rendimiento en tareas generales no está documentado y podría degradarse respecto al modelo base.
- Solo soporta inglés según la model card; no se garantiza calidad en castellano ni en otros idiomas.
- Los benchmarks publicados son del modelo fusionado en BF16, no de la versión GGUF Q4_K_M; la cuantización puede introducir pérdida de precisión no medida.
- Riesgo de alucinación en configuraciones generadas: aunque el benchmark reporta un 100 % de conformidad, no se documenta validación en producción ni tasas de error fuera del conjunto de test.
- La longitud de contexto no está especificada, lo que dificulta planificar su uso en stacks con muchos servicios.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni de mantenimiento continuado.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las obligaciones de atribución y las condiciones del modelo base google/gemma-4-e4b-it, no detalladas aquí.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su funcionamiento en pipelines que las requieran.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismCompose-GGUF
- Modelo base (ajuste fino): https://huggingface.co/flintglass/Gemma-4-E4B-PrismCompose
- Dataset: flintglass/PrismCompose-Hard-Corpus (referenciado en la model card; no se proporciona URL directa)
