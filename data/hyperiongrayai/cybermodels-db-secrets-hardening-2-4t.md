# HyperionGrayAI/cybermodels-db-secrets-hardening-2.4t

## Resumen

HyperionGrayAI/cybermodels-db-secrets-hardening-2.4t (v0.4) es un adaptador LoRA de especialización en seguridad defensiva y gestión de secretos empresariales, desarrollado por HyperionGrayAI sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`. El adaptador se centra en endurecimiento de bases de datos (PostgreSQL, MySQL, Redis), Row-Level Security, autenticación SCRAM-SHA-256 y mTLS, cifrado de sobres con KMS, leases dinámicos de HashiCorp Vault y composición segura de SQL.

El entrenamiento se realizó con una técnica denominada por el autor como GPUless native averaged MeZO combinada con pTPU VNNI, con una adaptación sparse de rango 8 sobre `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y evaluación. El repositorio incluye el adaptador PEFT en safetensors, un índice SQLite FTS5 de referencia offline, resultados de evaluación held-out y metadatos de procedencia.

Su relevancia radica en que propone un flujo de especialización de bajo coste computacional (sin GPU) para dominios técnicos acotados, con evaluación explícita de fuga de datos y un enfoque estrictamente defensivo. El alcance declarado es únicamente conocimiento de seguridad defensiva e ingeniería de sistemas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base `hyperiongray/qwennifer-flash-2.4t`; adaptador sparse de rango 8 en `lm_head` |
| Parametros totales | No disponible (adaptador LoRA; parámetros del modelo base no especificados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`), PEFT; artefactos adicionales: `adapter_config.json`, `references.sqlite`, `eval/scores.json`, `release.json` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (rank 8, sparse) aplicado sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`, orientado a generación de texto. La adaptación se concentra en `lm_head`, lo que sugiere un ajuste de la capa de proyección de salida más que una modificación profunda del backbone. El autor indica que el entrenamiento se realizó con "GPUless native averaged MeZO + pTPU VNNI", es decir, optimización sin memoria de gradiente (MeZO) ejecutada sin GPU y con instrucciones VNNI sobre pTPU.

El conjunto de entrenamiento se centra en un dominio acotado: endurecimiento de PostgreSQL, MySQL y Redis, Row-Level Security, SCRAM-SHA-256 y mTLS, cifrado de sobres con KMS, leases dinámicos de HashiCorp Vault y composición segura de SQL. El autor declara ausencia de fuga de pasajes entre los splits de entrenamiento y evaluación, y publica un índice SQLite FTS5 de referencia offline que se usa en la condición de evaluación con recuperación (RAG).

## Capacidades

- Generación de texto en inglés sobre temas de seguridad defensiva y gestión de secretos.
- Conocimiento técnico específico de endurecimiento de bases de datos (PostgreSQL, MySQL, Redis).
- Row-Level Security y control de acceso a nivel de fila.
- Autenticación SCRAM-SHA-256 y mTLS.
- Cifrado de sobres con KMS.
- Gestión de leases dinámicos con HashiCorp Vault.
- Composición segura de SQL (prevención de inyección).
- Integración con recuperación FTS5 (RAG) mediante el índice `references.sqlite` incluido.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Revisión de configuraciones de PostgreSQL: el adaptador puede sugerir parámetros de endurecimiento (autenticación, permisos, cifrado en reposo) y justificar cada cambio con base en el conocimiento del dominio incluido en el adaptador.
- Auditoría de políticas de Row-Level Security: útil para generar y revisar políticas RLS en PostgreSQL, un área cubierta explícitamente por el entrenamiento.
- Migración de autenticación a SCRAM-SHA-256 y mTLS: el modelo puede asistir en la planificación de la migración desde métodos heredados y en la generación de configuraciones de ejemplo.
- Gestión de secretos con HashiCorp Vault: soporte para diseñar flujos de leases dinámicos y rotación de credenciales en entornos empresariales.
- Composición segura de SQL: generación de consultas parametrizadas y revisión de código para detectar patrones de inyección SQL.
- Cifrado de sobres con KMS: asistencia en el diseño de esquemas de cifrado de datos en reposo con claves gestionadas externamente.
- Asistente de consulta con RAG offline: combinado con `references.sqlite` (FTS5), puede responder preguntas técnicas citando pasajes recuperados, útil en entornos sin conectividad externa.
- Formación interna de equipos de seguridad: material de consulta para desarrolladores que necesitan aplicar prácticas de endurecimiento sin depender de documentación externa.

## Benchmarks y rendimiento

Evaluación held-out publicada por el autor (sin fuga de pasajes entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 2270 | 46,78 % | 47,09 % | 2,628 | 2,580 |
| Con recuperación FTS5 (`test-rag`) | 2962 | 92,37 % | 92,81 % | 0,574 | 0,452 |

La mejora del adaptador sobre el modelo base es marginal en Top-1 (0,31 y 0,44 puntos porcentuales respectivamente), aunque la reducción de NLL es más apreciable en la condición con recuperación (de 0,574 a 0,452). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de un adaptador LoRA sobre un modelo base de 2,4 T (según el nombre del base), el requisito real depende del modelo base, cuyos detalles no se especifican.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el autor destaca que el entrenamiento se realizó sin GPU ("gpuless"), pero no se detalla el requisito de inferencia.
- Opciones de despliegue: PEFT (biblioteca indicada en la model card). No se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El adaptador está vinculado a un modelo base propietario del mismo autor (`hyperiongray/qwennifer-flash-2.4t`) y no se ofrecen referencias a alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cybermodels-db-secrets-hardening-2.4t | No disponible (LoRA sobre base 2,4 T) | No disponible | Top-1 47,09 % / 92,81 % (held-out propio) | Apache 2.0 | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al estar entrenado únicamente en inglés, el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: presente como en cualquier modelo generativo; el autor mitiga parcialmente este riesgo mediante el uso de recuperación FTS5, pero no se reportan tasas de alucinación.
- Limitaciones de contexto o idioma: el modelo está restringido al inglés y a un dominio muy acotado (seguridad defensiva y gestión de secretos). Fuera de ese dominio, la calidad no está evaluada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `hyperiongray/qwennifer-flash-2.4t` tiene su propia licencia que debe verificarse antes de un despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB, lo que sugiere que los artefactos pueden no estar completamente publicados o que el repositorio es muy reciente.
- No se proporcionan detalles sobre el modelo base (arquitectura, contexto, cuantizaciones), lo que limita la evaluación de requisitos de despliegue.
- El adaptador solo modifica `lm_head` con rango 8 sparse; la magnitud de la especialización es limitada y las mejoras observadas en evaluación son pequeñas en Top-1.
- No se especifican mecanismos de seguridad adicionales (filtros, moderación) para el contenido generado.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-db-secrets-hardening-2.4t
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
