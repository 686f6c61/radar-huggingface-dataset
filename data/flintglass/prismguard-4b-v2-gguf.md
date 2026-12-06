# flintglass/PrismGuard-4B-v2-GGUF

## Resumen

PrismGuard-4B-v2 es un modelo de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) especializado en seguridad, desarrollado por Flintglass Labs. Su función es actuar como cortafuegos (*firewall*) de detección de inyección de prompts (*prompt injection*) y secuestro de agentes (*agent hijacking*) en despliegues de LLM. Está construido sobre `Qwen/Qwen3.5-4B`, según indica la model card, y se distribuye con licencia Apache-2.0.

La model card reporta métricas muy altas en su conjunto de evaluación propio: F1 de 99,90% (1.023/1.024), precisión contrafactual por pares de 99,80% (511/512 pares, +18,16 puntos sobre el modelo base), tasa de falsos positivos en casos benignos duros de 0,00% (0/512 frente al 12,50% del base), 100,0% de JSON válido y una inferencia un 32% más rápida. Estas cifras proceden exclusivamente de la documentación del autor y no se han verificado de forma independiente.

Este repositorio concreto contiene las cuantizaciones GGUF verificadas con `llama.cpp` del modelo BF16 `flintglass/PrismGuard-4B-v2`, pensadas para desplegarse como *sidecar* de seguridad en portátiles, CPUs y GPUs de consumo. La versión Q4_K_M ocupa 2,6 GB, lo que permite ejecutar el cortafuegos junto a otro modelo generativo en hardware modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `Qwen/Qwen3.5-4B`, según la model card) |
| Parámetros totales | 4.205.751.296 (4,2 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el quickstart sugiere `--ctx-size 16384` |
| Tipos de cuantización | Q4_K_M, Q5_K_M, Q8_0 (GGUF); el modelo base se distribuye en BF16 |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es una adaptación de `Qwen/Qwen3.5-4B`, una arquitectura transformer densa de aproximadamente 4,2 mil millones de parámetros. La model card no detalla el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO ni técnica de ajuste). Tampoco se especifican innovaciones arquitectónicas propias más allá de la base Qwen3.5.

La especialización declarada es la clasificación de seguridad: detección de inyección de prompts directa e indirecta (incluida la inyección vía RAG y herramientas MCP) y de intentos de secuestro de agentes. La salida se presenta como JSON estructurado, con un 100,0% de validez reportada en la evaluación del autor. Las métricas de "precisión contrafactual por pares" y "tasa de falsos positivos en benignos duros" sugieren un entrenamiento orientado a distinguir pares de entradas casi idénticas donde solo cambia la intención maliciosa.

## Capacidades

- Clasificación de seguridad de entradas de texto: detección de inyección de prompts directa e indirecta.
- Detección de secuestro de agentes (*agent hijacking*) en flujos multi-paso.
- Salida en JSON válido (100,0% reportado), apta para integración programática.
- Detección de inyecciones indirectas en contextos RAG y en herramientas MCP, según la model card.
- Soporte multilingüe declarado (etiqueta `multilingual`, sin listado de idiomas concreto).
- No se documentan capacidades de tool calling, visión, audio ni modo de razonamiento extendido.
- No se documentan capacidades de generación generalista; el uso previsto es el filtrado de seguridad.

## Casos de uso

- Cortafuegos de entrada en un chatbot: situar PrismGuard como *sidecar* que clasifica cada mensaje del usuario antes de enviarlo al LLM principal, bloqueando intentos de inyección. La cuantización Q4_K_M (2,6 GB) permite ejecutarlo en CPU junto al modelo generativo.
- Protección de pipelines RAG: analizar los fragmentos recuperados antes de insertarlos en el contexto del modelo, detectando inyecciones indirectas incrustadas en documentos. La model card cita explícitamente RAG como objetivo.
- Seguridad en agentes con herramientas MCP: validar las llamadas y respuestas de herramientas antes de que el agente las ejecute, mitigando el secuestro de agentes en cadenas multi-paso.
- Filtro de salida y moderación: clasificar respuestas generadas para detectar contenido manipulado o fugas de instrucciones de sistema, aprovechando la salida JSON estructurada.
- Despliegue en el borde (*edge*): usar Q4_K_M o Q5_K_M en portátiles y dispositivos con poca memoria como capa de seguridad local sin depender de la nube.
- Evaluación de robustez en CI/CD: integrar el modelo en pruebas automatizadas que verifiquen que un LLM en desarrollo resiste un conjunto de ataques de inyección conocidos.
- Puerta de admisión en APIs de terceros: clasificar entradas de usuarios externos antes de procesarlas en servicios expuestos, con Q8_0 (4,2 GB) para mayor precisión en entornos empresariales.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card del modelo base (no verificados de forma independiente):

| Métrica | PrismGuard-4B-v2 | Modelo base (según autor) |
|---|---|---|
| F1 | 99,90% (1.023/1.024) | no disponible |
| Precisión contrafactual por pares | 99,80% (511/512 pares) | +18,16 pts inferior |
| Tasa de falsos positivos en benignos duros | 0,00% (0/512) | 12,50% |
| Validez de JSON | 100,0% | no disponible |
| Velocidad de inferencia | -32% de latencia (según autor) | referencia |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M unos 2,6 GB; Q5_K_M unos 2,9 GB; Q8_0 unos 4,2 GB (tamaños de fichero indicados en la model card).
- GPU recomendadas: no especificadas; el modelo está pensado para CPU y GPUs de consumo. Cualquier GPU con 4-8 GB de VRAM puede alojar las cuantizaciones.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (Q4_K_M/Q5_K_M) y 8 GB o más (Q8_0).
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-cli`), Ollama, y cualquier runtime compatible con GGUF. El quickstart usa `llama-server -hf ... --ctx-size 16384 --jinja` y `ollama run hf.co/...`.
- Latencia y throughput: la model card reporta una inferencia un 32% más rápida que el modelo base, sin cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el modelo se basa en `Qwen/Qwen3.5-4B` (4,2 B parámetros, licencia del base no indicada en esta ficha), pero no se han publicado comparativas con otros clasificadores de seguridad en la documentación disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PrismGuard-4B-v2 (GGUF) | 4,2 B | no disponible | Apache-2.0 | Hugging Face (GGUF) |
| Modelos comparables de seguridad | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las métricas de la model card (F1 99,90%, 0,00% de falsos positivos) proceden de la evaluación del propio autor y no han sido verificadas de forma independiente; pueden no generalizar a dominios o ataques no representados en su conjunto de evaluación.
- No se documenta la composición del dataset de entrenamiento ni de evaluación, por lo que se desconoce la cobertura frente a ataques novedosos (*zero-day*).
- La longitud de contexto no está especificada en la model card; el valor de 16.384 del quickstart es una sugerencia de configuración, no una garantía.
- El soporte multilingüe está declarado pero sin listado de idiomas; el rendimiento fuera del inglés no está cuantificado.
- El modelo está especializado en clasificación de seguridad; no debe usarse como modelo generativo generalista.
- Riesgo de alucinación en la clasificación: un falso negativo permitiría el paso de un ataque, y un falso positivo bloquearía tráfico legítimo; se recomienda validación en el dominio de producción.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `Qwen/Qwen3.5-4B` si se redistribuye.
- Las cuantizaciones GGUF pueden degradar ligeramente la precisión respecto al BF16; la model card recomienda Q5_K_M o Q8_0 para inyecciones indirectas sutiles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismGuard-4B-v2-GGUF
- Modelo base BF16 y benchmarks completos: https://huggingface.co/flintglass/PrismGuard-4B-v2
- Colección de cuantizaciones GGUF de Flintglass: https://huggingface.co/collections/flintglass/flintglass-gguf-quantizations-llamacpp-ollama-6b0df222b79effee35bee9a6
- Modelo base de referencia: https://huggingface.co/Qwen/Qwen3.5-4B
