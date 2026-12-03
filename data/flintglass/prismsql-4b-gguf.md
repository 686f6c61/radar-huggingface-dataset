# flintglass/PrismSQL-4B-GGUF

## Resumen
PrismSQL-4B es un modelo especializado en text-to-SQL desarrollado por Flintglass Labs, distribuido bajo licencia Apache 2.0. Su proposito es convertir lenguaje natural en consultas SQL ejecutables, con un enfoque particular en SQLite, y esta disenado para despliegue en el borde (edge) gracias a su tamano compacto de aproximadamente 4.300 millones de parametros. La model card reporta una precision de ejecucion en vivo sobre SQLite del 80,60% y del 71,24% en consultas SQL complejas, superando segun el autor al modelo base Qwen/Qwen3.5-9B, de tamano 2,25 veces mayor.

Esta ficha corresponde al repositorio de cuantizaciones GGUF oficiales para llama.cpp del modelo base flintglass/PrismSQL-4B. Los pesos se ofrecen en cuatro niveles de cuantizacion (Q4_K_M, Q5_K_M, Q6_K y Q8_0), lo que permite ejecutar el modelo en portatiles y GPUs de consumo con tan solo 4 GB de VRAM en el formato recomendado.

El modelo hereda la etiqueta qwen3_5, lo que sugiere que el modelo base parte de la familia Qwen3.5, aunque la model card no detalla la arquitectura interna ni el proceso de entrenamiento mas alla de la existencia de pesos BF16 y adaptadores LoRA en el repositorio base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta qwen3_5; probablemente transformer derivado de Qwen3.5) |
| Parametros totales | 4.326.350.848 (~4,3 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (valor usado en el ejemplo de llama-server; no confirmado como maximo) |
| Tipos de cuantizacion | Q4_K_M (~2,7 GB), Q5_K_M (~3,0 GB), Q6_K (~3,4 GB), Q8_0 (~4,3 GB) |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos BF16 y LoRA en el repositorio base |

## Arquitectura y entrenamiento
La model card no proporciona detalles sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La etiqueta qwen3_5 y la referencia al modelo base Qwen/Qwen3.5-9B indican que PrismSQL-4B deriva de la familia Qwen3.5, presumiblemente mediante ajuste fino supervisado o LoRA sobre el modelo base para especializarlo en text-to-SQL. El repositorio base contiene pesos BF16 y adaptadores LoRA, lo que apunta a un proceso de ajuste fino sobre un modelo preentrenado.

La innovacion principal declarada es la especializacion extrema: un modelo de 4B que, segun el autor, supera a un modelo base de 9B en precision de ejecucion SQL sobre SQLite. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento explicitos.

## Capacidades
- Generacion de consultas SQL a partir de lenguaje natural, con enfasis en SQLite.
- Manejo de consultas complejas: joins simples (+7,9 puntos reportados), joins multiples (+5,9 puntos) y subconsultas (+2,1 puntos) frente al modelo base de referencia.
- Evaluacion mediante ejecucion en vivo sobre SQLite (1.000 consultas segun el repositorio base).
- Soporte conversacional (tag conversational en Hugging Face).
- Capacidades multilingues segun la etiqueta de idiomas, aunque el enfoque principal es el ingles.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte explicito de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso
- Asistentes de consulta a bases de datos SQLite: el modelo traduce preguntas en lenguaje natural a SQL ejecutable, adecuado para herramientas de analitica embebida o aplicaciones de escritorio que usan SQLite como motor local.
- Generacion de SQL en pipelines de datos: integrable via llama-server o llama.cpp para convertir especificaciones de negocio en consultas, con la ventaja de un paquete de 2,7 GB que cabe en infraestructura modesta.
- Herramientas de BI para pymes: permite a usuarios no tecnicos formular preguntas sobre sus datos sin conocer SQL, ejecutando el modelo en local con 4 GB de VRAM.
- Educacion y formacion en SQL: genera consultas de ejemplo y explicaciones a partir de descripciones, util en entornos docentes con hardware limitado.
- Automatizacion de tareas de migracion o auditoria: genera consultas de verificacion y comparacion sobre esquemas SQLite en scripts de CI/CD.
- Prototipado rapido de interfaces text-to-SQL: gracias a su licencia Apache 2.0 y su tamano, sirve para validar productos de consulta en lenguaje natural antes de escalar a modelos mayores.
- Despliegue en el borde: ejecucion en portatiles (80+ tok/s segun la model card) para aplicaciones offline de consulta a datos locales.

## Benchmarks y rendimiento
Los unicos datos disponibles provienen de la model card y se refieren a precision de ejecucion en vivo sobre SQLite:

| Metrica | PrismSQL-4B | Qwen/Qwen3.5-9B (base) |
|---|---|---|
| Precision de ejecucion SQLite (global) | 80,60% | 80,00% |
| SQL complejo | 71,24% | 68,85% |
| Joins simples | +7,9 pts frente a referencia | no disponible |
| Joins multiples | +5,9 pts frente a referencia | no disponible |
| Subconsultas | +2,1 pts frente a referencia | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, Spider, BIRD) en la informacion disponible. Los datos de "+X pts" no especifican la referencia exacta contra la que se calculan.

## Requisitos de hardware
- VRAM estimada para inferencia: ~2,7 GB en Q4_K_M, ~3,0 GB en Q5_K_M, ~3,4 GB en Q6_K y ~4,3 GB en Q8_0 (sin contar overhead de contexto).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput y contextos largos.
- Cabe en GPU de consumo: si, en Q4_K_M con 4 GB de VRAM segun la model card; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (llama-server con --jinja), Ollama (tag ollama), y cualquier runtime compatible con GGUF.
- Latencia y throughput: la model card reporta 80+ tok/s en portatiles con Q4_K_M; no se ofrecen cifras de latencia por consulta ni throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision SQLite | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSQL-4B | ~4,3 B | 16.384 (segun ejemplo) | 80,60% global / 71,24% complejo | Apache 2.0 | GGUF, BF16, LoRA |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | 80,00% global / 68,85% complejo | no disponible en la informacion | no disponible |
| Otros especialistas text-to-SQL | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el modelo base Qwen3.5-9B. No se dispone de datos de otros especialistas text-to-SQL para una comparativa mas amplia.

## Limitaciones y advertencias
- El modelo esta especializado en text-to-SQL sobre SQLite; su rendimiento en otros dialectos (PostgreSQL, MySQL, T-SQL) no esta documentado.
- Riesgo de alucinacion: puede generar SQL sintacticamente valido pero semanticamente incorrecto; se recomienda validacion y ejecucion controlada en produccion.
- El enfoque principal es el ingles; el soporte multilingue esta declarado pero no cuantificado.
- No se documentan sesgos conocidos ni evaluaciones de robustez o seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base subyacente (Qwen3.5) puede tener condiciones adicionales no detalladas en esta ficha.
- La longitud de contexto de 16.384 tokens proviene del ejemplo de arranque de llama-server, no de una especificacion oficial del modelo.
- Los benchmarks reportados son autoinformados por el autor y no se han verificado de forma independiente.
- No se documenta soporte de tool calling ni de razonamiento multi-paso explicito.

## Enlaces
- Repositorio GGUF: https://huggingface.co/flintglass/PrismSQL-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismSQL-4B
- Modelo de referencia Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
