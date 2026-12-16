# flintglass/PrismOpenAPI-4B-GGUF

## Resumen

PrismOpenAPI-4B-GGUF es la versión cuantizada en formato GGUF del modelo PrismOpenAPI-4B, desarrollado por el usuario flintglass. Se trata de un modelo de generación de texto de aproximadamente 4.200 millones de parámetros, especializado en la generación y validación de especificaciones OpenAPI 3.1 y esquemas JSON para APIs REST. Su propósito principal es resolver tareas de ingeniería de contratos de API, un ámbito donde los modelos generalistas suelen fallar por falta de adherencia estricta a la especificación.

El modelo está pensado para su uso con llama.cpp y Ollama, lo que facilita el despliegue local en hardware de consumo. Su relevancia radica en que combina una licencia permisiva (Apache-2.0) con un rendimiento declarado alto en su corpus de evaluación propio: un 92,60 % de All-Pass@1 en PrismOpenAPI-Hard-Corpus, con un 99,20 % de validez según la especificación OpenAPI 3.1. El modelo base fue afinado a partir de un corpus específico denominado PrismOpenAPI-Hard-Corpus.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 4.205.751.296 (~4,2 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (2,55 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (tipo de transformer, número de capas, mecanismo de atención ni si emplea alguna innovación como atención lineal o decodificación especulativa). Los metadatos del Hub indican un total de 4.205.751.296 parámetros en los pesos completos del modelo base, lo que sitúa al modelo en la categoría de 4B.

El entrenamiento se realizó sobre el dataset flintglass/PrismOpenAPI-Hard-Corpus, orientado a tareas exigentes de generación de especificaciones OpenAPI 3.1 y esquemas JSON. La model card reporta una mejora de +57,60 puntos porcentuales en All-Pass@1 respecto al modelo base, lo que sugiere un proceso de ajuste fino supervisado específico para el dominio. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto especializada en especificaciones OpenAPI 3.1 y esquemas JSON.
- Generación y validación de contratos de API REST.
- Cumplimiento estricto de la especificación OpenAPI 3.1 (99,20 % de validez reportada).
- Generación de esquemas JSON conformes.
- Conversación multi-turno (etiqueta conversational en los metadatos).
- Capacidad de razonamiento y generación de código genérica: no documentada explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Generación automática de especificaciones OpenAPI 3.1 a partir de descripciones de endpoints: el modelo produce documentos conformes a la especificación, lo que reduce el trabajo manual de redacción de contratos de API.
- Validación y corrección de especificaciones existentes: puede emplearse para detectar y corregir errores de conformidad en ficheros OpenAPI antes de publicarlos.
- Generación de esquemas JSON para payloads de peticiones y respuestas: útil en pipelines de diseño de APIs donde los esquemas deben ser estrictos y validables.
- Integración en flujos de CI/CD para verificar contratos de API: al ejecutarse localmente con llama.cpp u Ollama, puede incorporarse a validaciones automáticas sin depender de servicios externos.
- Asistencia a desarrolladores en la definición de APIs REST: como modelo conversacional en inglés, puede ayudar a redactar y refinar endpoints, parámetros y códigos de respuesta.
- Prototipado rápido de clientes y servidores a partir de una especificación: el modelo puede generar borradores de contratos que luego se revisan manualmente.
- Documentación técnica de APIs: generación de descripciones y ejemplos dentro de las especificaciones OpenAPI.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles provienen de la model card y se refieren al corpus de evaluación propio del autor:

| Benchmark | Resultado |
|---|---|
| All-Pass@1 (PrismOpenAPI-Hard-Corpus) | 92,60 % (+57,60 pts vs base) |
| Valid 3.1.0 | 99,20 % |
| 3.1 Clean | 99,20 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con la cuantización Q4_K_M (2,55 GB de pesos), más el overhead de contexto y el runtime de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes. No requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run hf.co/flintglass/PrismOpenAPI-4B-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría. El modelo se posiciona como un afinado de dominio (OpenAPI/JSON Schema) sobre una base de ~4B parámetros, y no se han encontrado en la información proporcionada modelos comparables con los que contrastar parámetros, contexto, rendimiento y licencia.

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| PrismOpenAPI-4B-GGUF | ~4,2 B | no disponible | Apache-2.0 | Especializado en OpenAPI 3.1 |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: como todo modelo generativo, puede producir especificaciones OpenAPI sintácticamente válidas pero semánticamente incorrectas; se recomienda validación con herramientas estándar.
- Limitaciones de contexto o idioma: el modelo está entrenado únicamente en inglés; el contexto máximo no está documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica una validación comunitaria muy limitada. Los benchmarks reportados son sobre un corpus propio del autor, no sobre conjuntos estándar independientes. La cuantización Q4_K_M puede degradar ligeramente la precisión respecto al modelo base en FP16/BF16.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismOpenAPI-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismOpenAPI-4B
- Dataset de entrenamiento/evaluación: https://huggingface.co/datasets/flintglass/PrismOpenAPI-Hard-Corpus
