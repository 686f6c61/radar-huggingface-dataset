# flintglass/PrismPostgres-4B-GGUF

## Resumen
PrismPostgres-4B-GGUF es la cuantizacion Q4_K_M en formato GGUF de PrismPostgres-4B, un modelo de lenguaje especializado en generacion de SQL para PostgreSQL (esquemas multi-tenant, Row-Level Security, indices y buenas practicas de higiene de PostgreSQL 17). Lo desarrolla el usuario flintglass como un fine-tuning del modelo base Qwen/Qwen3.5-4B, y se distribuye bajo licencia Apache 2.0.

El modelo esta pensado para tareas concretas de ingenieria de datos: escribir DDL correcto y seguro para PostgreSQL, con enfasis en politicas RLS (Row-Level Security) estrictas y compatibilidad con el parser de PostgreSQL 17. Segun la model card, alcanza un 98,00% de All-Pass@1 en el conjunto hard_test (n = 500) del corpus sintetico PrismPostgres-Hard-Corpus, lo que supone +36,60 puntos sobre el modelo base Qwen3.5-4B (61,40%).

Su relevancia practica radica en que ofrece un rendimiento cercano a modelos mucho mayores (Gemma-4-31B-IT, GPT-OSS-120B, Qwen3.8-27B) en esta tarea especifica, con un unico archivo GGUF de 2,55 GB ejecutable en llama.cpp u Ollama en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M, 2,55 GB); checkpoint original BF16 en el repo base PrismPostgres-4B |

## Arquitectura y entrenamiento
La arquitectura subyacente es la del modelo base Qwen/Qwen3.5-4B, un transformer de ~4,2 mil millones de parametros. Sobre el se ha realizado un fine-tuning especifico para generacion de SQL de PostgreSQL, usando el dataset flintglass/PrismPostgres-Hard-Corpus. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El checkpoint publicado en este repositorio es una cuantizacion Q4_K_M del modelo fusionado (merged) en BF16. Las metricas reportadas se midieron sobre el checkpoint BF16 fusionado antes de cuantizar, no sobre el GGUF. El corpus de evaluacion hard_test (n = 500) emplea dominios empresariales sinteticos estrictamente disjuntos del entrenamiento, segun la nota de divulgacion incluida en la model card.

## Capacidades
- Generacion de DDL de PostgreSQL: esquemas, tablas, indices, restricciones y politicas.
- Row-Level Security (RLS): generacion de politicas ENABLE + FORCE RLS para entornos multi-tenant.
- Compatibilidad con el parser de PostgreSQL 17 (metrica PG17 Parse: 99,60% en hard_test).
- Higiene de PostgreSQL: buenas practicas de esquema e indices (PG Hygiene: 99,00%).
- Generacion de texto conversacional en ingles (pipeline_tag: text-generation, tag conversational).
- Ejecucion local mediante llama.cpp y Ollama.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso
- Generacion de esquemas multi-tenant con RLS: el modelo produce DDL completo con politicas ENABLE + FORCE RLS, adecuado para plataformas SaaS donde cada cliente debe ver solo sus datos.
- Revision y generacion de migraciones de base de datos: puede usarse como asistente en pipelines de migracion para escribir cambios de esquema compatibles con PostgreSQL 17.
- Creacion de indices y optimizacion de consultas: genera indices y estructuras de esquema con buenas practicas de higiene, util en herramientas de administracion de bases de datos.
- Asistente integrado en IDEs o editores SQL: al ser un GGUF de 2,55 GB ejecutable en local, puede servir como autocompletado o generador de DDL en entornos de desarrollo sin conexion.
- Prototipado rapido de bases de datos: permite generar esquemas completos a partir de requisitos en lenguaje natural en entornos de pruebas o sandbox.
- Generacion automatizada de fixtures y esquemas de test: util en pipelines de CI/CD que necesitan bases de datos PostgreSQL efimeras con politicas RLS correctas.
- Despliegue en Ollama para equipos de datos: integracion sencilla mediante `llama-cli -hf flintglass/PrismPostgres-4B-GGUF:Q4_K_M` o el flujo equivalente en Ollama.

## Benchmarks y rendimiento
Metricas reportadas en la model card sobre el checkpoint BF16 fusionado, evaluadas en hard_test (n = 500) del corpus PrismPostgres-Hard-Corpus:

| Modelo | All-Pass@1 | PG17 Parse | Schema/Idx | Strict RLS | PG Hygiene | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| PrismPostgres-4B (Merged BF16) | 98,00% | 99,60% | 98,60% | 99,60% | 99,00% | 709,6 |
| Qwen/Qwen3.5-4B (Base) | 61,40% | 96,00% | 72,60% | 81,00% | 94,80% | 688,5 |
| Gemma-4-31B-IT | 99,80% | 99,80% | 99,80% | 99,80% | 99,80% | 815,0 |
| GPT-OSS-120B | 99,00% | 99,20% | 99,00% | 99,20% | 99,20% | 849,9 |
| Qwen3.8-27B | 98,80% | 99,00% | 98,80% | 99,00% | 99,00% | 752,0 |
| DeepSeek-V3.2 | 98,60% | 99,60% | 99,40% | 99,60% | 98,80% | 808,8 |
| Qwen3.6-35B-A3B | 98,40% | 99,60% | 98,60% | 99,40% | 99,60% | 711,1 |

Nota: las metricas corresponden al checkpoint BF16 fusionado, no al GGUF Q4_K_M. El corpus de evaluacion es sintetico y de dominios empresariales disjuntos del entrenamiento.

## Requisitos de hardware
- VRAM estimada: ~2,6-3,5 GB para el archivo Q4_K_M de 2,55 GB, mas overhead de contexto KV.
- GPU recomendadas: cualquier GPU con >= 4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM, y tambien en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli -hf flintglass/PrismPostgres-4B-GGUF:Q4_K_M`), Ollama, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismPostgres-4B-GGUF | ~4,2 B | No disponible | 98,00% (BF16) | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.5-4B (base) | ~4,2 B | No disponible | 61,40% | No disponible en la informacion | HF |
| Gemma-4-31B-IT | 31 B | No disponible | 99,80% | No disponible en la informacion | HF |
| Qwen3.8-27B | 27 B | No disponible | 98,80% | No disponible en la informacion | HF |
| GPT-OSS-120B | 120 B | No disponible | 99,00% | No disponible en la informacion | HF |

La comparativa se limita a la tarea especifica de generacion de SQL PostgreSQL evaluada en hard_test; no se dispone de datos de benchmarks generales (MMLU, HumanEval, GSM8K) para este modelo.

## Limitaciones y advertencias
- Sesgos: no documentados; al estar entrenado con un corpus sintetico de dominios empresariales, puede no generalizar bien a esquemas o convenciones no representadas en el corpus.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar sintaxis SQL invalida o politicas RLS incorrectas; se recomienda validar el DDL generado con el parser de PostgreSQL antes de aplicarlo en produccion.
- Limitaciones de contexto o idioma: solo soporta ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen/Qwen3.5-4B y del corpus de entrenamiento.
- Caveat de cuantizacion: las metricas reportadas son del checkpoint BF16; el rendimiento del GGUF Q4_K_M puede degradarse ligeramente respecto a esas cifras.
- Evaluacion sintetica: los resultados provienen de un corpus sintetico con dominios disjuntos; el rendimiento en esquemas reales de produccion no esta verificado.
- Modelo muy especializado: fuera de tareas de SQL PostgreSQL su utilidad es limitada en comparacion con el modelo base.

## Enlaces
- Repositorio GGUF: https://huggingface.co/flintglass/PrismPostgres-4B-GGUF
- Repositorio del modelo base (BF16): https://huggingface.co/flintglass/PrismPostgres-4B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento/evaluacion: https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus
