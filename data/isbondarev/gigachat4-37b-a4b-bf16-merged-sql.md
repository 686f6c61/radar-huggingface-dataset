# isbondarev/gigachat4-37b-a4b-bf16-merged-sql

## Resumen

El modelo `isbondarev/gigachat4-37b-a4b-bf16-merged-sql` es un checkpoint de 37.471.461.376 parámetros publicado en Hugging Face por el usuario isbondarev. El nombre sugiere que se trata de una variante de la familia GigaChat 4 con arquitectura de mezcla de expertos (el sufijo "a4b" apunta a unos 4.000 millones de parámetros activos, aunque este dato no está confirmado en la información disponible), fusionada en precisión bf16 y aparentemente ajustada o especializada para tareas SQL. El pipeline declarado en el Hub es `feature-extraction`, lo que es llamativo para un modelo de este tamaño y sugiere que la configuración de `pipeline_tag` puede no reflejar el uso real previsto.

La model card es la plantilla automática de Hugging Face sin rellenar: no incluye información sobre desarrollador, licencia, idiomas, datos de entrenamiento ni procedimiento de ajuste. El repositorio ocupa 75 GB, coherente con pesos en bf16 de un modelo de 37.000 millones de parámetros. El tag `llama-factory` indica que el ajuste se realizó con LLaMA-Factory, y `custom_code` implica que la carga requiere `trust_remote_code=True` con código propio del repositorio.

La relevancia de esta ficha es limitada y debe leerse con cautela: se trata de un checkpoint de autor individual, sin documentación, sin benchmarks y sin licencia declarada. Es útil como referencia técnica de un merge de un modelo grande orientado a SQL, pero no es un artefacto listo para producción sin una evaluación propia y una verificación legal de la licencia del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE con ~4B activos; sin confirmar) |
| Parámetros totales | 37.471.461.376 |
| Parámetros activos | no disponible (el sufijo "a4b" sugiere ~4B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo contiene pesos bf16; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline declarado | feature-extraction |
| Tamaño del repositorio | 75,0 GB |
| Librería | transformers (requiere `custom_code`) |
| Herramienta de ajuste | LLaMA-Factory |

## Arquitectura y entrenamiento

No hay información publicada sobre la arquitectura interna más allá de lo que se deduce del identificador. El nombre "gigachat4-37b-a4b" apunta a un transformer con mezcla de expertos de 37.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token, pero esto no está confirmado ni en la model card ni en metadatos adicionales. El tag `custom_code` indica que la implementación de la arquitectura no es estándar en `transformers` y que el repositorio incluye código propio para instanciarla.

Respecto al entrenamiento, solo se sabe que se usó LLaMA-Factory para el ajuste (probablemente fine-tuning supervisado o LoRA fusionado, dado el sufijo "merged"), y que el resultado se especializa en SQL según el nombre. No se documentan el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO, ni las hiperparámetros del ajuste. El sufijo "bf16" indica que los pesos se guardaron en bfloat16, y "merged" sugiere que los adaptadores de ajuste se fusionaron en los pesos base.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base GigaChat 4 (no verificadas en este checkpoint).
- Especialización aparente en SQL: generación de consultas, posiblemente explicación y depuración, según el nombre del checkpoint.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el modelo base GigaChat es de origen ruso, pero no se confirma en este checkpoint).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Extracción de características: es el pipeline declarado en el Hub, aunque no se documenta cómo se obtienen los embeddings.

## Casos de uso

- Generación de consultas SQL a partir de lenguaje natural: el checkpoint está etiquetado como especializado en SQL, por lo que su uso principal sería traducir preguntas de negocio a `SELECT`, `JOIN` y agregaciones sobre un esquema dado. Requiere evaluar previamente la calidad real con un conjunto propio.
- Asistencia en migraciones de esquema: dado un DDL y una consulta existente, pedirle la reescritura para el nuevo esquema, aprovechando el ajuste específico en SQL.
- Explicación de consultas complejas: usar el modelo para comentar consultas SQL heredadas y documentar su lógica, útil en auditorías de bases de datos.
- Revisión de código SQL en pipelines de datos: integrado en un paso de CI que valide o sugiera mejoras sobre las consultas de un repositorio dbt o similar, siempre con revisión humana.
- Generación de datos sintéticos de prueba: producir consultas y variantes para poblar conjuntos de test de un motor SQL, con validación sintáctica posterior.
- Investigación sobre merges de MoE: como checkpoint de referencia para estudiar el efecto de la fusión de adaptadores en modelos grandes orientados a un dominio, comparándolo con el base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: unos 75 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se necesitan al menos 80 GB y probablemente más para contextos largos.
- Cuantización a 8 bits: alrededor de 38 GB de pesos, viable en una A100 80 GB o en dos RTX 4090 de 24 GB con reparto.
- Cuantización a 4 bits (si se generan pesos GGUF/AWQ, no disponibles en el repo): unos 19-20 GB, podría caber en una RTX 4090 de 24 GB, con margen ajustado.
- GPU recomendadas: A100 80 GB, H100 80 GB, o multi-GPU (2× RTX 4090 / 2× L40S) para bf16.
- Consumer GPU: no cabe en bf16 en ninguna consumer actual; en 4 bits podría intentarse en RTX 4090, con riesgo de OOM por el contexto.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada; vLLM, TGI o llama.cpp no están confirmados para esta arquitectura con `custom_code`, y requerirían verificación previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| isbondarev/gigachat4-37b-a4b-bf16-merged-sql | 37,5B (¿~4B activos?) | no disponible | no disponible | Hugging Face, sin documentación |
| Modelo base GigaChat 4 | no disponible | no disponible | no disponible | no verificado en la información |
| Alternativas SQL open source (p. ej. variantes de CodeLlama o Qwen-Coder ajustadas a SQL) | 7B-34B | 16K-128K típicamente | licencias permisivas habituales | ampliamente disponibles |

No se dispone de datos suficientes para una comparación cuantitativa con alternativas; la comparativa anterior es orientativa y no se basa en benchmarks de este checkpoint.

## Limitaciones y advertencias

- La model card está vacía: no hay información sobre sesgos, datos de entrenamiento ni evaluación, por lo que no se puede caracterizar el riesgo de alucinación ni los sesgos del modelo.
- Licencia no declarada: no se puede asumir uso comercial; hay que verificar la licencia del modelo base GigaChat 4 antes de cualquier despliegue.
- El pipeline declarado (`feature-extraction`) no coincide con el uso aparente (generación SQL); la configuración del Hub puede ser incorrecta.
- Requiere `trust_remote_code=True` por el tag `custom_code`, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de cargarlo.
- Sin benchmarks ni evaluación publicada: cualquier afirmación sobre su calidad en SQL es una hipótesis a validar con un conjunto propio.
- Idiomas no declarados: no se puede garantizar un buen rendimiento en castellano.
- Tamaño de 75 GB y 37,5B de parámetros: coste de inferencia alto y difícil de servir en hardware consumer sin cuantización.
- Riesgo de sobreajuste al dominio SQL y de degradación en tareas generales tras el merge, no evaluado.
- Fecha de creación futura (2026-12-09) en los metadatos del Hub, lo que sugiere posibles inconsistencias en el registro; conviene tratarlo con precaución.

## Enlaces

- Hugging Face: https://huggingface.co/isbondarev/gigachat4-37b-a4b-bf16-merged-sql
- Paper citado en los tags (ML Impact calculator, Lacoste et al.): https://arxiv.org/abs/1910.09700
- LLaMA-Factory (herramienta de ajuste indicada en los tags): https://github.com/hiyouga/LLaMA-Factory
- Calculadora de impacto ML: https://mlco2.github.io/impact
