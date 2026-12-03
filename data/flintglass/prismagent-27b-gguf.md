# flintglass/PrismAgent-27B-GGUF

## Resumen

PrismAgent-27B es un modelo de lenguaje de 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) desarrollado por Flintglass Labs, especializado en ejecución de agentes: function calling, tool use, generación de JSON conforme a esquema y text-to-SQL. Está construido sobre el modelo base Qwen3.8-27B de Qwen mediante un proceso de RLVR (Reinforcement Learning with Verifiable Rewards) con GRPO y cuatro verificadores, y se distribuye bajo licencia Apache 2.0.

La ficha que nos ocupa corresponde a la versión cuantizada en formato GGUF para llama.cpp, publicada el 29 de noviembre de 2026, que ofrece tres variantes (Q4_K_M, Q5_K_M y Q6_K) pensadas para despliegue local en GPU de consumo y equipos Apple Silicon. El modelo declara soporte para siete idiomas (inglés, chino, coreano, español, francés, alemán y japonés), además de comportamiento multilingüe genérico.

Su relevancia actual radica en que combina un tamaño de 27B con un entrenamiento centrado específicamente en tareas de ejecución verificable (BFCL v3, JSONSchemaBench, SQLite, HumanEval+), un nicho donde muchos modelos generalistas flaquean. La disponibilidad de cuantizaciones oficiales y de un endpoint compatible con OpenAI a través de `llama-server` facilita su integración en pipelines de agentes sin necesidad de infraestructura dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B); detalles específicos de atención y capas no disponibles |
| Parametros totales | 27.320.697.856 (aproximadamente 27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada (los ejemplos de despliegue usan `--ctx-size 16384`) |
| Tipos de cuantizacion | Q4_K_M (16,0 GB), Q5_K_M (19,0 GB), Q6_K (21,0 GB); referencia BF16 en el modelo base |
| Idiomas soportados | en, zh, ko, es, fr, de, ja, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye presumiblemente en safetensors, aunque no se detalla en la información disponible |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer de 27,3 mil millones de parámetros, y se entrena con Pure On-Policy 4-Verifier GRPO, una variante de aprendizaje por refuerzo con recompensas verificables (RLVR) en la que se emplean cuatro verificadores independientes sobre tareas de ejecución. Este enfoque, en lugar de RLHF clásico con preferencias humanas, optimiza directamente métricas comprobables como la validez del JSON, la corrección de la llamada a función, la exactitud de la consulta SQL o el paso de tests de código.

El conjunto de evaluación de referencia comprende 4.775 tareas de ejecución retenidas, repartidas entre BFCL v3 Live (2.233), JSONSchemaBench (1.000), SQLite (1.000), HumanEval+ (164) y MBPP+ (378). No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases adicionales de DPO o SFT. Tampoco se detallan innovaciones arquitectónicas propias (atención lineal, decodificación especulativa, etc.); el valor diferencial está en el procedimiento de RL y en el modo rápido `/no_think`, que el autor reporta como configuración de referencia para los benchmarks.

## Capacidades

- Generación de texto conversacional multi-turno en siete idiomas declarados.
- Function calling y tool use con esquemas JSON, con soporte de `--jinja` en `llama-server` para plantillas de chat y llamadas a herramientas.
- Generación de JSON estrictamente conforme a esquema (JSONSchemaBench: 96,40% en modo `/no_think`).
- Text-to-SQL: traducción de lenguaje natural a consultas SQLite (80,20% en el benchmark SQLite del autor).
- Generación y completado de código (HumanEval+ 89,02%, MBPP+ 77,78%).
- Razonamiento multi-paso orientado a agentes y ejecución de tareas verificables.
- Modo rápido `/no_think`, que reduce el coste de razonamiento explícito y es la configuración usada en los benchmarks reportados.
- Compatibilidad con endpoints OpenAI a través de `llama-server`.
- Capacidades de visión, audio o thinking extendido no disponibles en la información proporcionada.

## Casos de uso

- Agentes de automatización de back-office: el modelo puede encadenar llamadas a herramientas con argumentos validados por JSON Schema, lo que reduce errores en la ejecución de flujos como creación de tickets, consultas a CRM o actualizaciones de inventario.
- Asistentes de bases de datos: con un 80,20% en SQLite y soporte de text-to-SQL, es adecuado para interfaces en lenguaje natural sobre bases de datos relacionales, generando consultas que pueden validarse antes de ejecutarse.
- Integración en pipelines de CI/CD para generación de código: el 89,02% en HumanEval+ y el 77,78% en MBPP+ permiten usarlo como paso de síntesis de parches o tests en entornos con verificación automática.
- Enrutamiento y orquestación de herramientas en sistemas multiagente: su BFCL v3 Live del 78,46% lo hace apto para decidir qué función invocar y con qué parámetros en arquitecturas de agentes.
- Despliegue local en estación de trabajo: la cuantización Q4_K_M (16,0 GB) cabe en una RTX 3090/4090 de 24 GB o en un Mac con 32 GB de memoria unificada, lo que permite prototipar agentes sin coste de API.
- Extracción estructurada de información: dado un esquema JSON, el modelo puede transformar texto libre (correos, informes) en registros validados, gracias a su 96,40% en JSONSchemaBench.
- Asistencia multilingüe en atención al cliente: con soporte declarado de español, francés, alemán, japonés, coreano y chino, puede gestionar conversaciones y llamadas a herramientas en varios idiomas dentro del mismo sistema.

## Benchmarks y rendimiento

Datos reportados por el autor sobre 4.775 tareas de ejecución retenidas, en modo rápido `/no_think` y referencia BF16:

| Modelo | Avg 5-Bench | BFCL v3 Live (2.233) | BFCL Macro | JSONSchema (1.000) | SQLite (1.000) | HumanEval+ (164) | MBPP+ (378) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.8-27B (base) | 81,24% | 73,44% | 74,72% | 86,00% | 79,50% | 88,41% | 78,84% |
| flintglass/PrismAgent-27B | 84,37% | 78,46% | 81,30% | 96,40% | 80,20% | 89,02% | 77,78% |

No se han publicado resultados de benchmarks de las cuantizaciones GGUF en la información disponible; los datos anteriores corresponden al modelo en BF16. Tampoco se ofrecen comparaciones con modelos de otros fabricantes.

## Requisitos de hardware

- VRAM estimada: Q4_K_M 16,0 GB, Q5_K_M 19,0 GB, Q6_K 21,0 GB (tamaños de archivo; la VRAM efectiva debe sumar el coste del contexto KV).
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para Q4_K_M como configuración por defecto; GPUs de 32–48 GB para Q5_K_M y Q6_K; A100 o H100 para despliegues de mayor concurrencia.
- Apple Silicon: Mac con 32 GB de memoria unificada para Q4_K_M; Mac Studio con 36–48 GB para Q5_K_M y Q6_K.
- Cabe en GPU de consumo: sí, Q4_K_M en RTX 3090/4090 y en Mac de 32 GB.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/PrismAgent-27B-GGUF:Q4_K_M`) y `llama-server` con `--jinja` y endpoint compatible con OpenAI. Otros motores como vLLM o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BFCL v3 Live | JSONSchema | HumanEval+ | Licencia |
|---|---:|---|---:|---:|---:|---|
| flintglass/PrismAgent-27B | 27,3B | no disponible | 78,46% | 96,40% | 89,02% | Apache 2.0 |
| Qwen/Qwen3.8-27B (base) | 27,3B (mismo tamaño) | no disponible | 73,44% | 86,00% | 88,41% | no disponible en la información |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación disponible en la información proporcionada es frente al modelo base Qwen3.8-27B, sobre el que PrismAgent-27B mejora en BFCL v3 Live (+5,02 puntos), BFCL Macro (+6,58), JSONSchema (+10,40) y HumanEval+ (+0,61), con una ligera caída en MBPP+ (−1,06). No se dispone de datos frente a otros modelos de agentes de tamaño similar.

## Limitaciones y advertencias

- Los benchmarks reportados corresponden al modelo en BF16 y en modo `/no_think`; el rendimiento de las cuantizaciones GGUF puede diferir y no se ha publicado.
- La longitud de contexto no se especifica; los ejemplos de despliegue usan 16.384 tokens, por lo que contextos mayores deben validarse empíricamente.
- No se detallan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- El soporte multilingüe se declara por etiquetas, pero los benchmarks publicados son de ejecución (function calling, SQL, código) y no miden calidad lingüística en español u otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B, cuya licencia no se detalla en la información proporcionada.
- Al ser un modelo especializado en ejecución de agentes, su comportamiento fuera de ese dominio (redacción creativa, razonamiento abierto) no está evaluado en la documentación disponible.
- El autor no reporta evaluaciones de robustez frente a prompts maliciosos o inyección de herramientas, aspecto crítico en despliegues de agentes en producción.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/PrismAgent-27B-GGUF
- Modelo base (BF16): https://huggingface.co/flintglass/PrismAgent-27B
- Modelo fundacional Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
