# flintglass/PrismNginx-4B-GGUF

## Resumen

PrismNginx-4B-GGUF es la cuantización Q4_K_M en formato GGUF del modelo PrismNginx-4B, desarrollado por el usuario flintglass. Se trata de un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) especializado en la generación de configuraciones de NGINX orientadas a DevOps, SRE y seguridad, y entrenado sobre el corpus flintglass/PrismNginx-Hard-Corpus. Su propósito es resolver la generación fiable de configuraciones de servidor web y proxy inverso, un dominio donde los modelos generalistas suelen producir directivas sintácticamente válidas pero inseguras o funcionalmente incorrectas.

El modelo destaca por un enfoque de "execution-verified": las configuraciones generadas se validan mediante ejecución real, lo que se refleja en las métricas de la model card (All-Pass@1 del 100% en la suite PrismNginx hard_test, n=500). Esta cuantización concreta está pensada para inferencia local inmediata en Ollama, llama.cpp y LM Studio, con un tamaño de repositorio de 2,7 GB. La licencia es Apache-2.0 y el idioma soportado es inglés.

Su relevancia actual radica en que demuestra que un modelo de 4B especializado y verificado por ejecución puede superar en tareas concretas de configuración NGINX a modelos frontera de decenas o cientos de miles de millones de parámetros, con un coste de despliegue muy inferior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 4.205.751.296 (~4,2B) |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base PrismNginx-4B (no se especifica si es un transformer denso, MoE u otra variante). Se conoce que el modelo deriva de flintglass/PrismNginx-4B, que a su vez parece estar construido sobre una base de la familia Qwen3.5-4B, según la comparativa de la model card donde aparece "Qwen/Qwen3.5-4B (Base)" como referencia. La cuantización Q4_K_M se realizó a partir del modelo fusionado en BF16 antes de cuantificar.

El entrenamiento se realizó sobre el dataset flintglass/PrismNginx-Hard-Corpus, orientado a configuraciones NGINX difíciles y verificadas por ejecución. La model card reporta una mejora de All-Pass@1 de 48,00% a 100,00% (+52,00 puntos) respecto a la base Qwen3.5-4B en la suite PrismNginx hard_test (n=500). No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de configuraciones de NGINX: proxy inverso, balanceo de carga, rate limiting, WebSocket, cabeceras de seguridad y endurecimiento (hardening).
- Razonamiento técnico orientado a DevOps y SRE.
- Generación de código y directivas con verificación por ejecución (execution-verified).
- Cumplimiento de métricas de calidad específicas: AST válido, seguridad y proxy hygiene.
- Capacidad conversacional (tag "conversational").
- Soporte multilingüe limitado al inglés.
- No se documentan capacidades de visión, audio, tool calling explícito ni modo de razonamiento extendido.

## Casos de uso

- Generación de proxy inverso endurecido: el modelo produce configuraciones NGINX con TLS, cabeceras de seguridad y rate limiting, validadas por ejecución, adecuadas para plantillas de infraestructura como código.
- Automatización de pipelines de CI/CD: integración en flujos que generan o revisan configuraciones NGINX antes del despliegue, aprovechando la métrica de AST válido del 100%.
- Asistencia a equipos SRE en incidentes: generación rápida de bloques de configuración para WebSocket, balanceo o mitigación de abuso, con menor riesgo de directivas inseguras.
- Migración y refactorización de configuraciones: reescritura de configuraciones heredadas hacia versiones más seguras y mantenibles.
- Formación y documentación técnica: producción de ejemplos de configuración comentados para guías internas de DevOps.
- Inferencia local en estaciones de trabajo: despliegue con Ollama o llama.cpp en portátiles o equipos sin GPU dedicada gracias al formato Q4_K_M de 2,7 GB.
- Validación previa de configuraciones: uso como generador de candidatos que luego se someten a pruebas de ejecución en entornos de staging.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre PrismNginx hard_test (n=500, BF16 fusionado antes de Q4_K_M):

| Modelo | All-Pass@1 | Valid AST | Security | Proxy Hygiene | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismNginx-4B (4B) | 100,00% | 100,00% | 100,00% | 100,00% | 1093,8 |
| Qwen3.8-27B (Frontier) | 89,20% | 98,60% | 98,00% | 98,60% | 654,4 |
| Qwen3.6-35B-A3B (Frontier) | 73,60% | 100,00% | 78,80% | 100,00% | 723,1 |
| DeepSeek-V3.2 (Frontier) | 71,60% | 100,00% | 81,80% | 100,00% | 548,1 |
| Gemma-4-31B-IT (Frontier) | 67,40% | 98,20% | 98,00% | 79,40% | 1030,7 |
| Qwen/Qwen3.5-4B (Base) | 48,00% | 100,00% | 78,20% | 100,00% | 724,6 |
| GPT-OSS-120B (Frontier) | 39,20% | 53,60% | 51,60% | 51,20% | 1406,3 |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7-3,5 GB con cuantización Q4_K_M, según el tamaño del repositorio (2,7 GB) y el overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090); también funciona en CPU.
- Cabe en GPU consumer: sí, en modelos con 4 GB o más de VRAM; también en Apple Silicon y en CPU con suficiente RAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/PrismNginx-4B-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf flintglass/PrismNginx-4B-GGUF -hff PrismNginx-4B-Q4_K_M.gguf`), LM Studio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---:|---|---|
| PrismNginx-4B-GGUF | ~4,2B | 100,00% | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | 48,00% | no disponible | Hugging Face |
| Qwen3.8-27B | 27B | 89,20% | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | 71,60% | no disponible | no disponible |
| Gemma-4-31B-IT | 31B | 67,40% | no disponible | no disponible |

La comparativa se limita a la suite específica de NGINX de la model card; no hay datos de benchmarks generalistas que permitan comparar en otras tareas.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está optimizado para configuraciones NGINX; su rendimiento en tareas generales de lenguaje o código fuera de ese dominio no está documentado.
- Idioma: solo inglés; no se garantiza calidad en castellano u otros idiomas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: aunque las métricas de ejecución son altas en la suite del autor, no hay evaluación independiente; en producción conviene validar las configuraciones generadas antes de aplicarlas.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin restricciones copyleft; revisar obligaciones de aviso de licencia.
- Caveats de producción: la cuantización Q4_K_M introduce pérdida de precisión respecto al BF16; los resultados reportados se obtuvieron fusionando BF16 antes de cuantificar, pero no se detalla la degradación específica de la versión Q4_K_M.
- Longitud de contexto no documentada: limita el uso en configuraciones muy extensas o conversaciones multi-turno largas.
- Métricas del autor: los benchmarks proceden de la model card del propio autor y no de una evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/PrismNginx-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismNginx-4B
- Dataset: flintglass/PrismNginx-Hard-Corpus (referenciado en la model card)
