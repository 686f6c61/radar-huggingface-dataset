# flintglass/GPT-OSS-20B-PrismSQL-v2-GGUF

## Resumen

Flintglass GPT-OSS-20B-PrismSQL-v2 (GGUF) es una compilación de cuantizaciones verificadas en formato GGUF para `llama.cpp` del modelo `flintglass/GPT-OSS-20B-PrismSQL-v2`, desarrollado por Flintglass Labs. El modelo base es un ajuste fino especializado en text-to-SQL sobre `openai/gpt-oss-20b`, una arquitectura MoE de 21B parámetros totales con 3,6B activos. El objetivo es resolver la traducción de lenguaje natural a SQL ejecutable sobre SQLite, verificada mediante ejecución real (RLVR, on-policy).

La relevancia de esta ficha radica en que el autor publica métricas de ejecución verificada: 90,24% en el conjunto fuera de distribución `PrismSQL-Hard` (con 99,58% de SQL sintácticamente válido), 64,60% de Macro Complexity en el conjunto original de 1.000 tareas y 86,07% de media en dos benchmarks que suman 1.717 tareas de ejecución real sobre SQLite. La versión GGUF empaqueta el modelo en cuantizaciones Q4_K_M (15 GB) y Q5_K_M (16 GB), lo que permite ejecutarlo en equipos de consumo con 16-32 GB de RAM o VRAM.

El repo tiene 32,7 GB y el modelo base cuenta con 20.914.757.184 parámetros según safetensors. La licencia es Apache-2.0 y el idioma declarado es únicamente inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de `openai/gpt-oss-20b` |
| Parámetros totales | 20.914.757.184 (≈21B) |
| Parámetros activos | 3,6B |
| Longitud de contexto | no disponible (el quickstart sugiere `--ctx-size 16384`) |
| Tipos de cuantización | Q4_K_M (15 GB), Q5_K_M (16 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

El modelo base es un MoE de 21B parámetros totales con 3,6B activos, derivado de `openai/gpt-oss-20b`. El ajuste fino se ha orientado a text-to-SQL sobre SQLite mediante un procedimiento descrito por el autor como "Pure On-Policy Live-SQLite Execution-Verified": las respuestas se validan ejecutándolas contra una base SQLite real (RLVR), lo que premia la corrección ejecutable y no solo la similitud textual. El autor reporta además una mejora de +4,47 puntos frente a la v1 y +2,23 puntos frente al base en `PrismSQL-Hard`, y +3,73 puntos frente al base en Macro Complexity sobre el conjunto original de 1.000 tareas.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La información tampoco especifica innovaciones de decodificación (especulativa, atención lineal, etc.).

## Capacidades

- Generación de SQL a partir de lenguaje natural, orientada a SQLite.
- Razonamiento multi-paso para consultas complejas (CTEs, funciones de ventana), según la recomendación del autor de usar Q5_K_M para estos casos.
- Generación de SQL ejecutable: el autor reporta 99,58% de SQL sintácticamente válido en `PrismSQL-Hard`.
- Conversacional (tag `conversational` en Hugging Face).
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidades especiales (visión, audio, thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Asistente de consultas para bases SQLite: el modelo traduce preguntas en inglés a SQL ejecutable contra un esquema SQLite, adecuado porque fue entrenado con validación de ejecución real sobre ese motor.
- Generación de informes ad-hoc en herramientas de BI: un analista describe la consulta en lenguaje natural y el modelo devuelve SQL con CTEs y agregaciones, aprovechando la mejora reportada en Macro Complexity.
- Automatización de pipelines de datos: integrar el modelo en un servicio `llama-server` para generar transformaciones SQL en procesos ETL, con la ventaja de su reducido número de parámetros activos (3,6B) para baja latencia.
- Soporte a usuarios no técnicos: un chat que convierte preguntas de negocio en consultas SQLite, desplegable en local con Ollama (`ollama run hf.co/flintglass/...`).
- Evaluación y test de esquemas: generar consultas de prueba contra un esquema para validar índices y planes de ejecución, dado el alto porcentaje de SQL válido reportado.
- Despliegue en portátiles y Apple Silicon: la cuantización Q4_K_M (15 GB) permite ejecutar el modelo en equipos con 16-24 GB de RAM, útil para desarrolladores que necesitan text-to-SQL sin infraestructura en la nube.
- Prototipado de agentes de datos: usar el modelo como generador de SQL dentro de un agente mayor, aunque el soporte explícito de tool calling no está documentado en la información disponible.

## Benchmarks y rendimiento

| Benchmark | Resultado | Comparación |
|---|---:|---|
| PrismSQL-Hard (OOD) | 90,24% | +4,47 pts vs v1; +2,23 pts vs Base |
| SQL sintácticamente válido (PrismSQL-Hard) | 99,58% | — |
| Macro Complexity (Orig 1.000) | 64,60% | +3,73 pts vs Base |
| Media de 2 benchmarks (1.717 tareas SQLite) | 86,07% | — |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M ≈15 GB; Q5_K_M ≈16 GB.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en RTX 4090 (24 GB) y A100/H100 con holgura.
- Consumer GPU: sí, en GPUs con 16-24 GB de VRAM; el autor indica 16-24 GB de RAM para Q4_K_M y 24-32 GB para Q5_K_M.
- Apple Silicon: soportado según el autor ("blistering 3.6B-active speed on 16–24 GB RAM / Apple Silicon").
- Despliegue: `llama.cpp` (`llama-server`) y Ollama.
- Latencia y throughput: no disponibles; el autor destaca la velocidad por los 3,6B parámetros activos, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Flintglass GPT-OSS-20B-PrismSQL-v2 | 21B totales / 3,6B activos | no disponible | Text-to-SQL SQLite (RLVR) | Apache-2.0 |
| `openai/gpt-oss-20b` (base) | 21B totales / 3,6B activos | no disponible | Propósito general | Apache-2.0 |
| Flintglass GPT-OSS-20B-PrismSQL (v1) | 21B totales / 3,6B activos | no disponible | Text-to-SQL SQLite | Apache-2.0 |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada; la comparación se limita a las variantes del propio autor y al modelo base.

## Limitaciones y advertencias

- Idioma: el modelo declara únicamente inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Dominio restringido: especializado en text-to-SQL para SQLite; su uso en otros dialectos (PostgreSQL, MySQL) no está validado.
- Riesgo de alucinación: aunque el autor reporta 99,58% de SQL válido, la validez sintáctica no garantiza corrección semántica; conviene ejecutar y validar las consultas.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia: Apache-2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución.
- Producción: el repo tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo reciente (creado el 2026-12-06) sin validación comunitaria amplia.
- Cuantización: Q4_K_M puede degradar consultas complejas; el autor recomienda Q5_K_M para CTEs y funciones de ventana.
- Contexto: la longitud máxima de contexto no está especificada; el quickstart usa 16.384 tokens, pero no se confirma como límite del modelo.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/GPT-OSS-20B-PrismSQL-v2-GGUF
- Modelo base BF16 y benchmarks completos: https://huggingface.co/flintglass/GPT-OSS-20B-PrismSQL-v2
- Colección de cuantizaciones GGUF de Flintglass: https://huggingface.co/collections/flintglass/flintglass-gguf-quantizations-llamacpp-ollama-6b0df222b79effee35bee9a6
- Modelo original: https://huggingface.co/openai/gpt-oss-20b
