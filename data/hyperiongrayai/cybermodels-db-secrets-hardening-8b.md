# HyperionGrayAI/cybermodels-db-secrets-hardening-8b

## Resumen

HyperionGrayAI/cybermodels-db-secrets-hardening-8b (v0.4) es un adaptador LoRA de rango 8 sobre Qwen3-8B, desarrollado por Hyperion Gray, especializado en seguridad defensiva aplicada a bases de datos y gestión de secretos en entornos empresariales. Cubre endurecimiento de PostgreSQL, MySQL y Redis, Row-Level Security, autenticación SCRAM-SHA-256 y mTLS, cifrado de sobre con KMS, leases dinámicos de HashiCorp Vault y composición segura de SQL.

El adaptador se entrenó con una técnica denominada GPUless native averaged MeZO + pTPU VNNI, orientada a reducir requisitos de cómputo durante el ajuste, y se publica junto con un índice de referencia SQLite FTS5 (references.sqlite) para recuperación offline, además de un GGUF v3 LoRA nativo para llama.cpp. La relevancia actual reside en que propone un flujo de trabajo de especialización vertical con verificación de fugas entre particiones de entrenamiento y evaluación, y con artefactos de procedencia (release.json) que permiten auditar el origen del ajuste.

El modelo está pensado para asistencia técnica en inglés, con foco estricto en conocimiento defensivo y de ingeniería de sistemas, no en explotación ofensiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-8B (transformer decoder-only) |
| Parametros totales | No disponible para el adaptador; el modelo base es Qwen3-8B (8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (se publica adaptador safetensors y GGUF v3 LoRA) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), GGUF v3 LoRA (adapter.gguf), adapter_config.json |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 8 con adaptación dispersa en `lm_head`, montado sobre Qwen/Qwen3-8B. El autor indica que el ajuste se realizó con una técnica propia denominada GPUless native averaged MeZO + pTPU VNNI, que según la model card evita el uso intensivo de GPU durante el entrenamiento. No se detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Se incluye un índice de referencia SQLite FTS5 (references.sqlite) que actúa como base de conocimiento recuperable en modo offline, y el autor afirma que no existe fuga de pasajes entre las particiones de entrenamiento y de evaluación (zero passage leakage). También se publica eval/scores.json con la evaluación exacta sobre el conjunto reservado y release.json con la procedencia del release.

## Capacidades

- Generación de texto técnico en inglés sobre seguridad defensiva y administración de sistemas.
- Conocimiento especializado en endurecimiento de PostgreSQL, MySQL y Redis.
- Configuración y razonamiento sobre Row-Level Security, SCRAM-SHA-256 y mTLS.
- Cifrado de sobre con KMS y gestión de leases dinámicos en HashiCorp Vault.
- Composición segura de consultas SQL (prevención de inyección y buenas prácticas).
- Recuperación aumentada mediante el índice FTS5 incluido (references.sqlite).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Revisión de configuraciones de PostgreSQL: el modelo puede analizar `postgresql.conf` y `pg_hba.conf` y proponer cambios de endurecimiento (métodos de autenticación, TLS obligatorio, permisos de roles), usando el índice FTS5 para citar referencias offline.
- Auditoría de Row-Level Security: generar y revisar políticas RLS por tabla y rol, comprobando que las condiciones cubren los casos de acceso esperados en un esquema multi-tenant.
- Endurecimiento de Redis en producción: evaluar `requirepass`, ACLs, TLS y deshabilitación de comandos peligrosos, y proponer una configuración mínima viable.
- Gestión de secretos con HashiCorp Vault: diseñar políticas de leases dinámicos para credenciales de base de datos y explicar el flujo de renovación y revocación.
- Cifrado de sobre con KMS: describir la arquitectura de claves (DEK/KEK), rotación y separación de dominios de cifrado para datos en reposo en bases de datos gestionadas.
- Revisión de código de acceso a datos: detectar concatenación de cadenas en consultas SQL y proponer consultas parametrizadas, aprovechando el foco del adaptador en composición segura de SQL.
- Formación interna de equipos: servir como asistente de consulta para desarrolladores que necesitan respuestas acotadas a seguridad defensiva sin salir del entorno offline gracias al índice FTS5.

## Benchmarks y rendimiento

Datos de evaluación sobre conjunto reservado publicados por el autor (sin fuga de pasajes entre entrenamiento y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 2228 | 45.11% | 44.34% | 3.441 | 3.398 |
| Con recuperación FTS5 (`test-rag`) | 2921 | 89.01% | 90.11% | 0.875 | 0.790 |

Observaciones: en modo cerrado (sin recuperación), el adaptador no mejora la precisión Top-1 del modelo base (44.34% frente a 45.11%), aunque reduce ligeramente la NLL (3.398 frente a 3.441). Con recuperación FTS5, el adaptador supera al base en Top-1 (90.11% frente a 89.01%) y reduce la NLL de 0.875 a 0.790. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al ser un adaptador LoRA sobre Qwen3-8B, los requisitos vendrán determinados por el modelo base y la cuantización elegida, no por el adaptador.
- GPU recomendadas: no disponible. El autor menciona entrenamiento sin GPU (GPUless), pero no especifica requisitos de inferencia.
- Cabe en GPU de consumo: no disponible; depende del formato del modelo base (safetensors en fp16/bf16 o GGUF cuantizado).
- Opciones de despliegue: llama.cpp (se incluye adapter.gguf v3 LoRA nativo) y cualquier stack compatible con PEFT sobre Qwen3-8B (por ejemplo, transformers con peft). No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (adaptadores LoRA de seguridad defensiva sobre modelos de 8B). Los datos disponibles solo permiten comparar el adaptador con su propio modelo base Qwen/Qwen3-8B en la tabla de benchmarks anterior.

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cybermodels-db-secrets-hardening-8b | LoRA rango 8 sobre Qwen3-8B | No disponible | Top-1 90.11% con RAG FTS5 (test-rag) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8B | No disponible en esta ficha | Top-1 89.01% con RAG FTS5 (test-rag) | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador no mejora al modelo base en modo cerrado (sin recuperación); su ventaja aparece solo con el índice FTS5, por lo que el despliegue debe incluir el pipeline de recuperación para obtener el rendimiento reportado.
- Idiomas: solo inglés. No hay evidencia de rendimiento en castellano ni en otros idiomas.
- Sesgos conocidos: no documentados por el autor; al ser un ajuste sobre Qwen3-8B, hereda los sesgos del modelo base.
- Riesgo de alucinación: presente como en cualquier modelo generativo; el autor mitiga parcialmente con el índice de referencias offline, pero no se reportan tasas de alucinación.
- Alcance restringido: el autor declara que el modelo cubre estrictamente seguridad defensiva e ingeniería de sistemas; no está entrenado para tareas ofensivas ni para dominios ajenos a bases de datos y gestión de secretos.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-8B y de los artefactos auxiliares (references.sqlite, release.json).
- El tamaño del repositorio se reporta como 0.0 GB y el recuento de parámetros no está verificado; no se deben inferir tamaños de pesos ni requisitos de VRAM a partir de esos metadatos.
- No se documentan evaluaciones de seguridad, robustez frente a prompt injection ni pruebas de red teaming.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-db-secrets-hardening-8b
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
