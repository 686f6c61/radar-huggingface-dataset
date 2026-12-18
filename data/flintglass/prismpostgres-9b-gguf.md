# flintglass/PrismPostgres-9B-GGUF

## Resumen

PrismPostgres-9B-GGUF es una cuantización Q4_K_M independiente en formato GGUF del modelo flintglass/PrismPostgres-9B, un ajuste fino de Qwen/Qwen3.5-9B especializado en generación de SQL para PostgreSQL con énfasis en Row-Level Security (RLS) multi-tenant. Lo desarrolla el usuario flintglass y está pensado para ejecutarse localmente con llama.cpp u Ollama sin necesidad de infraestructura GPU de gran escala.

El modelo resuelve un problema muy concreto: la generación fiable de esquemas y consultas PostgreSQL 16/17 que cumplan requisitos estrictos de RLS (ENABLE + FORCE), higiene de esquema e índices. Según la model card, alcanza un 98,60% de All-Pass@1 en el conjunto hard_test de 500 muestras, lo que supone +30,20 puntos sobre el modelo base Qwen/Qwen3.5-9B.

Es relevante porque demuestra que un ajuste fino pequeño y especializado (~8,95 mil millones de parámetros) puede igualar o acercarse a modelos mucho mayores (Gemma-4-31B-IT, GPT-OSS-120B, Qwen3.8-27B) en una tarea de dominio estrecho, y además se distribuye en un único archivo GGUF de 5,29 GB ejecutable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el repo solo incluye esta cuantización |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3.5-9B, por lo que hereda su arquitectura transformer de ~8,95B parámetros. La model card no detalla la arquitectura interna del base ni si emplea técnicas como atención lineal o decodificación especulativa; estos datos figuran como no disponibles.

El entrenamiento se realizó sobre el dataset flintglass/PrismPostgres-Hard-Corpus, un corpus sintético de dominios empresariales estrictamente disjuntos del conjunto de test (hard_test, n=500). La model card indica que las métricas se midieron sobre el checkpoint BF16 fusionado antes de la cuantización, y no especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización Q4_K_M se generó posteriormente como artefacto GGUF independiente.

## Capacidades

- Generación de texto especializada en SQL para PostgreSQL (versiones 16 y 17).
- Generación de esquemas multi-tenant con Row-Level Security, incluyendo ENABLE y FORCE RLS.
- Creación de índices y cumplimiento de buenas prácticas de higiene de esquema PostgreSQL.
- Generación de consultas y DDL que superan validación sintáctica con el parser de PG17.
- Capacidad conversacional (tag `conversational` en los metadatos del Hub).
- Compatibilidad con endpoints de inferencia estándar (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación de esquemas multi-tenant seguros: el modelo produce DDL con ENABLE + FORCE RLS y políticas por tenant, adecuado para equipos que necesitan plantillas de base de datos repetibles y auditables.
- Revisión y generación de políticas RLS en pipelines de migración: puede integrarse en un flujo CI/CD que valide nuevas tablas antes de aplicarlas en producción, aprovechando su 100% de Strict RLS en hard_test.
- Asistencia a desarrolladores en consultas PostgreSQL 17: autocompletado y generación de SQL complejo con índices adecuados, ejecutable localmente con Ollama sin enviar datos a la nube.
- Generación de índices y optimización de esquema: el modelo obtiene 99,20% en Schema/Idx, útil para sugerir índices en tablas existentes a partir de descripciones.
- Entornos con requisitos de privacidad: al ser un GGUF de 5,29 GB ejecutable en local, permite generar SQL sobre esquemas sensibles sin salida de datos.
- Prototipado rápido de bases de datos: para startups o proyectos internos que necesitan esquemas PostgreSQL funcionales con seguridad multi-tenant desde el primer día.
- Evaluación comparativa de modelos SQL: como referencia ligera frente a modelos mayores en tareas de generación de DDL/RLS.

## Benchmarks y rendimiento

Métricas publicadas en la model card sobre hard_test (n=500), medidas sobre el checkpoint BF16 fusionado antes de la cuantización:

| Modelo | All-Pass@1 | PG17 Parse | Schema/Idx | Strict RLS | PG Hygiene | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| flintglass/PrismPostgres-9B (BF16) | 98,60% | 100,00% | 99,20% | 100,00% | 99,40% | 716,2 |
| Qwen/Qwen3.5-9B (base) | 68,40% | 96,40% | 70,20% | 94,40% | 95,40% | 703,5 |
| Gemma-4-31B-IT | 99,80% | 99,80% | 99,80% | 99,80% | 99,80% | 815,0 |
| GPT-OSS-120B | 99,00% | 99,20% | 99,00% | 99,20% | 99,20% | 849,9 |
| Qwen3.8-27B | 98,80% | 99,00% | 98,80% | 99,00% | 99,00% | 752,0 |
| DeepSeek-V3.2 | 98,60% | 99,60% | 99,40% | 99,60% | 98,80% | 808,8 |
| Qwen3.6-35B-A3B | 98,40% | 99,60% | 98,60% | 99,40% | 99,60% | 711,1 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores corresponden al checkpoint BF16; no se reportan métricas específicas para la versión Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,3-6 GB con Q4_K_M (archivo de 5,29 GB más overhead de contexto).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 3060 8GB, RTX 4060 Ti 16GB, RTX 4090); también funciona en CPU con llama.cpp.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores con cuantización Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) y Ollama; compatible con endpoints estándar según los metadatos del Hub.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismPostgres-9B-GGUF | ~8,95B | No disponible | 98,60% (BF16) | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.5-9B (base) | ~8,95B | No disponible | 68,40% | No disponible | HF |
| Gemma-4-31B-IT | ~31B | No disponible | 99,80% | No disponible | HF |
| GPT-OSS-120B | ~120B | No disponible | 99,00% | No disponible | HF |
| Qwen3.8-27B | ~27B | No disponible | 98,80% | No disponible | HF |

El modelo logra rendimiento comparable a alternativas de 27B-120B en la tarea específica de PostgreSQL/RLS con una fracción del tamaño, a costa de estar especializado exclusivamente en ese dominio y no cubrir tareas generales.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para SQL PostgreSQL con RLS; su rendimiento en tareas generales de texto o código no está documentado y probablemente sea inferior al del base.
- Solo inglés: el tag de idioma es `en`; no se garantiza calidad en castellano ni en otros idiomas.
- Métricas sobre datos sintéticos: los benchmarks se midieron en un corpus sintético con dominios empresariales disjuntos; el rendimiento en esquemas reales de producción puede diferir.
- Métricas del BF16, no del GGUF: no se reportan resultados específicos para la cuantización Q4_K_M, que puede introducir degradación.
- Riesgo de alucinación en DDL: como todo modelo generativo, puede producir SQL sintácticamente válido pero semánticamente incorrecto; se recomienda validación con el parser de PostgreSQL antes de aplicar en producción.
- Longitud de contexto no documentada: no se especifica la ventana máxima, lo que limita planificar casos de uso con esquemas muy extensos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución del modelo base Qwen/Qwen3.5-9B.
- Sin datos de tool calling ni agentes: no se documenta soporte para function calling, lo que limita su integración en pipelines agénticos.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismPostgres-9B-GGUF
- Modelo BF16 base del ajuste: https://huggingface.co/flintglass/PrismPostgres-9B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento/evaluación: https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus
- Referencia Gemma-4-31B-IT: https://huggingface.co/google/gemma-4-31b-it
