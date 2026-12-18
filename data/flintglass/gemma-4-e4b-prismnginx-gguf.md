# flintglass/Gemma-4-E4B-PrismNginx-GGUF

## Resumen

Gemma-4-E4B-PrismNginx-GGUF es la cuantización `Q4_K_M` en formato GGUF del modelo `flintglass/Gemma-4-E4B-PrismNginx`, un ajuste fino de tipo E4B (4.500 millones de parámetros efectivos) derivado de la familia Gemma 4. Lo publica el usuario flintglass y está orientado específicamente a tareas de DevOps, SRE y seguridad, con especial énfasis en la generación de configuraciones de NGINX endurecidas y verificables mediante ejecución.

El modelo se entrenó sobre el corpus `flintglass/PrismNginx-Hard-Corpus` y se distribuye como un archivo GGUF autónomo listo para Ollama, llama.cpp y LM Studio, lo que permite inferencia local en hardware de consumo sin necesidad de GPU de datacenter. Su relevancia radica en la combinación de un tamaño pequeño (4,5B efectivos) con un rendimiento declarado del 99,40% de All-Pass@1 en el test `PrismNginx hard_test` (n=500), muy por encima de modelos frontera de mayor tamaño en esa tarea concreta.

La ficha se basa únicamente en los metadatos del Hub y la model card proporcionada; no hay información sobre arquitectura interna, datos de entrenamiento detallados ni benchmarks generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma 4, variante E4B) |
| Parametros totales | 7.463.013.674 (pesos completos según metadatos del Hub); 4,5B efectivos según la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna más allá de que el modelo base pertenece a la familia Gemma 4 en su variante E4B, con 4,5B de parámetros efectivos y 7.463.013.674 parámetros totales según los metadatos del Hub. La model card no documenta si emplea transformer denso, MoE u otra variante, ni la longitud de contexto nativa.

El ajuste fino se realizó sobre el dataset `flintglass/PrismNginx-Hard-Corpus`, orientado a configuraciones NGINX verificadas por ejecución ("execution-verified"). La cuantización Q4_K_M se generó a partir del modelo fusionado en BF16, según indica la propia model card. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés orientada a tareas de infraestructura y operaciones.
- Generación de configuraciones NGINX endurecidas (reverse proxy, WebSocket, rate limiting, cabeceras de seguridad).
- Razonamiento técnico en dominios DevOps, SRE y seguridad.
- Producción de configuraciones verificables mediante ejecución ("execution-verified"), con validación de AST según las métricas declaradas.
- Soporte de conversación multi-turno (tag `conversational`).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Generación de reverse proxies NGINX endurecidos: el modelo puede producir configuraciones completas con TLS, cabeceras de seguridad y WebSocket a partir de una descripción textual, un escenario para el que fue ajustado explícitamente y donde la model card reporta un 99,40% de All-Pass@1 en el test de referencia.
- Revisión de seguridad de configuraciones existentes: dado su enfoque en "Security" (99,40% en la métrica declarada), puede utilizarse para auditar configuraciones NGINX y proponer correcciones antes de desplegarlas en producción.
- Asistente local para equipos SRE: al ejecutarse en Ollama o llama.cpp sobre hardware de consumo, permite consultas sobre configuraciones de proxy sin enviar datos sensibles a servicios externos.
- Integración en pipelines de CI/CD: el GGUF Q4_K_M puede invocarse desde scripts con `llama-cli` para validar o generar plantillas de configuración antes de aplicar cambios, aprovechando que el modelo fue entrenado con verificación por ejecución.
- Prototipado rápido de infraestructura: para desarrolladores que necesitan una configuración base de NGINX con rate limiting y WebSocket en cuestión de segundos, sin depender de un modelo frontera de mayor coste.
- Formación y documentación interna: generación de ejemplos comentados de configuración NGINX para guías de onboarding de equipos de plataforma.
- Evaluación comparativa de modelos: como referencia pequeña y local para comparar con modelos frontera en tareas de configuración de infraestructura, tal como hace la propia model card.

## Benchmarks y rendimiento

La model card reporta resultados en el test `PrismNginx hard_test` (n=500), con el modelo fusionado en BF16 antes de la cuantización Q4_K_M:

| Modelo | All-Pass@1 | Valid AST | Security | Proxy Hygiene | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismNginx (E4B, 4.5B eff.) | 99,40% | 100,00% | 99,40% | 100,00% | 1168,2 |
| Qwen3.8-27B (Frontier) | 89,20% | 98,60% | 98,00% | 98,60% | 654,4 |
| Qwen3.6-35B-A3B (Frontier) | 73,60% | 100,00% | 78,80% | 100,00% | 723,1 |
| DeepSeek-V3.2 (Frontier) | 71,60% | 100,00% | 81,80% | 100,00% | 548,1 |
| Gemma-4-31B-IT (Frontier) | 67,40% | 98,20% | 98,00% | 79,40% | 1030,7 |
| google/gemma-4-e4b-it (Base) | 66,60% | 97,60% | 82,40% | 95,80% | 932,6 |
| GPT-OSS-120B (Frontier) | 39,20% | 53,60% | 51,60% | 51,20% | 1406,3 |

La model card destaca una mejora de +32,80 puntos porcentuales en All-Pass@1 respecto al modelo base (`google/gemma-4-e4b-it`), pasando de 66,60% a 99,40%. No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 5,3 GB; con cuantización Q4_K_M de un modelo de 7,46B parámetros totales, la inferencia requiere aproximadamente 5-6 GB de VRAM o RAM.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070, RTX 4090); también funciona en CPU con llama.cpp.
- Cabe en GPU de consumo: sí, en GPUs de 8 GB o superiores; en GPUs de 6 GB puede requerir offloading parcial a CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/Gemma-4-E4B-PrismNginx-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ...`), LM Studio. Compatible con endpoints de inferencia según los tags.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (PrismNginx) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismNginx-GGUF | 7,46B totales / 4,5B efectivos | no disponible | 99,40% | Apache-2.0 | Hugging Face (GGUF, Q4_K_M) |
| google/gemma-4-e4b-it | E4B | no disponible | 66,60% | no disponible | Hugging Face |
| Qwen3.6-35B-A3B | 35B (MoE) | no disponible | 73,60% | no disponible | no disponible |
| Gemma-4-31B-IT | 31B | no disponible | 67,40% | no disponible | no disponible |

La comparativa se limita a los datos del test `PrismNginx hard_test` reportados en la model card; no hay información sobre contexto, licencias ni benchmarks generalistas de los modelos alternativos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada; como todo modelo de lenguaje, puede generar configuraciones plausibles pero incorrectas, por lo que se recomienda validar con ejecución real antes de desplegar.
- Limitaciones de idioma: el modelo está entrenado y etiquetado únicamente en inglés; el rendimiento en castellano no está documentado.
- Limitaciones de contexto: la longitud de contexto no está especificada en los metadatos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución, siempre que se conserve el aviso de licencia y la atribución.
- Caveat para producción: el modelo está altamente especializado en NGINX y DevOps; su rendimiento en tareas generalistas de conversación o código fuera de ese dominio no está evaluado y probablemente sea inferior al del modelo base sin ajustar.
- Los benchmarks reportados provienen únicamente de la model card del autor y no han sido verificados de forma independiente en la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/Gemma-4-E4B-PrismNginx-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-E4B-PrismNginx
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismNginx-Hard-Corpus
- Modelo original de la familia Gemma 4 (referenciado en benchmarks): https://huggingface.co/google/gemma-4-e4b-it
