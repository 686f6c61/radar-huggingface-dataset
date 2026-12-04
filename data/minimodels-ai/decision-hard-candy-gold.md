# minimodels-ai/decision-hard-candy-gold

## Resumen

decision-hard-candy-gold es un modelo de decisión calibrado publicado por minimodels-ai sobre el backbone google/gemma-4-31B-it. No es un modelo de propósito general: se distribuye como un clasificador de texto orientado a decisiones con tres salidas nativas (`choice`, `score`, `noul`) expuestas mediante el endpoint `/v1/systemone`. Su función es resolver tareas de selección entre opciones con una señal de confianza calibrada, en lugar de generar texto libre.

El artefacto combina el checkpoint de Gemma 4 de 31B cuantizado a 4 bits (MLX) con un adaptador LoRA ortogonalizado denominado Gold v1 (rank 32, 820 tensores LM) que añade una lectura bidireccional `bos_sink`. Se sirve con un runtime propio en C++20/CUDA llamado Skyfall 1.1.0, que incorpora decodificación especulativa sin pérdida (K=4) usando un draft derivado de Gemma 4 E2B, reutilización de caché KV intra-petición y poda de contexto por capas tempranas.

Su relevancia es acotada pero concreta: empaqueta pesos, adaptador, draft especulativo, configuración de calibración y fuentes del motor dentro del propio repositorio (22,5 GB) para que el contenedor funcione completamente offline con `--network none`. Está pensado para evaluadores que necesitan inspeccionar y construir desde fuente, no como dependencia genérica de generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4) con adaptador LoRA ortogonalizado y lectura `bos_sink`; runtime C++20/CUDA Skyfall 1.1.0 |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 81.920 tokens (`MAX_LEN` por defecto) |
| Tipos de cuantizacion | 4-bit (MLX) en pesos del backbone y del draft especulativo |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (backbone en 4 shards `model-00001..00004-of-00004.safetensors`, adaptador en `adapter/adapters.safetensors`, draft en `draft/`) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint google/gemma-4-31B-it (commit `842da379…`), cuantizado a 4 bits vía mlx-community/gemma-4-31b-it-4bit (commit `696d436c…`). Sobre ese backbone se aplica un adaptador LoRA ortogonalizado Gold v1 de rango 32 con 820 tensores LM, que introduce una lectura bidireccional `bos_sink`. El checkpoint de draft especulativo se deriva de mlx-community/gemma-4-e2b-it-4bit (commit `2387675…`), a su vez basado en google/gemma-4-E2B-it.

El entrenamiento del adaptador no está documentado en la información disponible: no se especifican número de tokens, composición del dataset ni si hubo RLHF o DPO. La innovación técnica declarada reside en el runtime de servicio más que en el entrenamiento: decodificación especulativa sin pérdida con lookahead K=4 por paso de verificación, reutilización de caché KV intra-petición (`pass1_kv`) para intercambio de opciones y lectura de razonamiento, poda de contexto en capas tempranas que retiene el 35 % del contexto en prompts largos (activa a partir de 4096 tokens), y un controlador de razonamiento selectivo `CotController` de un solo lado con `scale_max=1.0` y umbral de incertidumbre `TAU_COT=0.35`.

## Capacidades

- Clasificación de decisión con tres salidas nativas: `choice` (selección entre opciones), `score` (puntuación calibrada) y `noul` (abstención o no-respuesta).
- Endpoint HTTP `/v1/systemone` para integración como servicio de decisión.
- Razonamiento selectivo bajo demanda: se activa cuando la incertidumbre supera `TAU_COT`, con presupuesto máximo de 320 tokens de scratchpad y límite de 8,6 s de reloj.
- Intercambio de opciones con reutilización de caché KV, útil para comparar alternativas dentro de la misma petición.
- Prompt lookup decoding y decodificación especulativa con draft propio.
- Manejo de prompts largos hasta 81.920 tokens con poda de atención configurable.
- Capacidades multilingües: no disponibles (no declaradas en la model card).
- No se declaran capacidades de visión, audio, tool calling ni razonamiento multi-paso de agente.

## Casos de uso

- Clasificación de tickets de soporte por categoría de resolución: el modelo recibe el texto del ticket y un conjunto de categorías candidatas, y devuelve `choice` con `score` de confianza; el contexto de 81.920 tokens permite incluir historial completo de la conversación.
- Enrutado de consultas en pipelines RAG: dado un conjunto de rutas o herramientas disponibles, `choice` selecciona la más adecuada y `noul` permite derivar a un humano cuando la confianza es baja.
- Moderación con abstención: uso de `noul` como señal explícita para no clasificar contenido ambiguo, reduciendo falsos positivos en producción frente a un clasificador forzado.
- Evaluación A/B de respuestas: el intercambio de opciones con reutilización de caché KV permite comparar dos respuestas dentro de la misma petición con coste de prefill reducido.
- Filtrado previo en pipelines de anotación: `score` como señal de priorización para dirigir el esfuerzo de revisión humana hacia los casos de mayor incertidumbre.
- Despliegue en entornos aislados: el contenedor autocontenido con `--network none` encaja en infraestructuras sin salida a Internet donde no se pueden descargar pesos en tiempo de ejecución.
- Decisión de escalado en sistemas de agentes: `choice` entre "responder", "escalar" o "abstenerse" antes de invocar un modelo generativo mayor, con el límite de 9,2 s por petición con razonamiento opcional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 22,5 GB con pesos en 4 bits; el runtime reserva hasta 2048 MiB de caché del asignador CUDA (`CACHE_LIMIT_MIB`). Se requiere GPU con suficiente memoria para el backbone de 31B en 4 bits más el draft especulativo y las cachés KV; no se especifica la VRAM mínima exacta.
- GPU recomendadas: no disponibles en la información proporcionada. El runtime es C++20/CUDA y el arranque en frío tarda 30-90 s por calentamiento de PTX en `forward`, `verify_tokens` y `decode_token`.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras consumer; el tamaño del backbone en 4 bits sugiere que una GPU de 24 GB queda al límite y no hay dato que lo confirme.
- Opciones de despliegue: contenedor Docker incluido en el repositorio (`docker build` + `docker run --gpus all --network none`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: techo de 9,2 s por petición con razonamiento opcional (`MAX_OPTIONAL_REQUEST_SEC`), 8,6 s de reloj para generación de razonamiento (`MAX_COT_WALL_SEC`) y presupuesto medio de 1045 tokens facturados por decisión (`TOKEN_BUDGET_PER_DECISION`). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| decision-hard-candy-gold | 31,27B | 81.920 | Clasificación de decisión (`choice`/`score`/`noul`) | apache-2.0 | Hugging Face, runtime propio |
| google/gemma-4-31B-it | 31B | no disponible | Generación de texto general | Gemma (no apache-2.0) | Hugging Face |
| mlx-community/gemma-4-31b-it-4bit | 31B | no disponible | Generación de texto general en 4 bits | derivada de Gemma | Hugging Face |

No se dispone de datos de rendimiento comparado con alternativas de clasificación de decisión; la comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El pipeline declarado es `text-classification`, no generación de texto: no debe esperarse un comportamiento conversacional general pese al backbone de 31B.
- No hay información sobre sesgos, composición del dataset de entrenamiento ni evaluación de alucinación; el adaptador LoRA se distribuye sin documentación de entrenamiento.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingüe aunque el backbone la tuviera.
- La licencia apache-2.0 se declara sobre el artefacto, pero el backbone deriva de google/gemma-4-31B-it, cuyos términos originales pueden imponer condiciones adicionales; conviene verificar la compatibilidad antes de uso comercial.
- El modelo depende de un runtime propietario (Skyfall 1.1.0) en C++20/CUDA; no hay soporte declarado para vLLM, llama.cpp u otros servidores estándar, lo que limita la portabilidad.
- La poda de contexto retiene solo el 35 % de la atención en prompts largos, lo que puede degradar decisiones que dependan de información distribuida en todo el contexto.
- Los límites de tiempo (8,6 s de razonamiento, 9,2 s por petición) pueden truncar la deliberación en casos complejos.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni informes independientes de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/minimodels-ai/decision-hard-candy-gold
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Checkpoint cuantizado 4-bit: https://huggingface.co/mlx-community/gemma-4-31b-it-4bit
- Draft especulativo: https://huggingface.co/mlx-community/gemma-4-e2b-it-4bit
- Modelo base del draft: https://huggingface.co/google/gemma-4-E2B-it
