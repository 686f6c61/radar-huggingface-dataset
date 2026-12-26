# jasonjimnz/BOE-SHEL-minicpm5-16-merged-v1

## Resumen

BOE-SHEL-minicpm5-16-merged-v1 es un modelo de generación de texto en castellano especializado en dominio legal, publicado por el usuario jasonjimnz en Hugging Face. Se trata de un fine-tune por LoRA fusionado (`merge_and_unload` con PEFT) sobre el modelo base MiniCPM5-2B del mismo autor, con pesos completos en formato safetensors. El modelo tiene 2.516.756.480 parámetros (aproximadamente 2,5 mil millones) y está etiquetado para conversación, instrucciones y uso en el ámbito del Boletín Oficial del Estado (BOE) y del Sistema de Historia de España / legislación (SHEL), según las etiquetas de la ficha.

La relevancia de este modelo es limitada y experimental: se publica automáticamente mediante un bucle de entrenamiento denominado BOE-SHEL (`train/chain.py`) el 26 de diciembre de 2026, con cero descargas y cero likes en el momento de la consulta, y sin evaluación registrada. El interés técnico reside en que forma parte de una cadena iterativa de fine-tunes donde cada iteración parte del checkpoint fusionado de la anterior, una técnica de acumulación de pesos que busca consolidar conocimiento legal específico sin perder las capacidades conversacionales del modelo base.

El modelo se distribuye bajo licencia MIT, con compatibilidad con transformers y text-generation-inference, lo que facilita su despliegue en entornos de inferencia estándar. No obstante, al no haber benchmarks publicados ni documentación sobre el dataset de entrenamiento (que se indica como privado), su idoneidad para producción debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo LLaMA (según tag `llama`, derivada de MiniCPM5-2B) |
| Parametros totales | 2.516.756.480 (≈2,5 mil millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors; compatible con cuantización estándar vía transformers/vLLM) |
| Idiomas soportados | No disponible en metadatos; etiquetado como `es` en la model card |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base MiniCPM5-2B, un transformer de tipo LLaMA con aproximadamente 2,5 mil millones de parámetros. El entrenamiento consistió en un fine-tune por LoRA ejecutado en GPUs dedicadas (denominadas "Nan dedicated GPUs") sobre datos en formato JSONL con campo `messages`, que posteriormente se fusionaron con el modelo base mediante `merge_and_unload` de PEFT ejecutado en CPU. Esta fusión genera los safetensors completos publicados en el repositorio.

La cadena de entrenamiento es iterativa: cada iteración entrena sobre el modelo fusionado de la anterior, acumulando conocimiento. El dataset de entrenamiento es privado, generado a partir de un sub-dataset temático almacenado en RustFS, y no se publica ni se detalla su composición, número de tokens ni si hubo técnicas de alineamiento como RLHF o DPO. No se documentan innovaciones técnicas adicionales ni evaluación alguna del modelo.

## Capacidades

- Generación de texto en castellano con fine-tune orientado a dominio legal (BOE, legislación).
- Conversación multi-turno con formato `messages` (etiqueta `conversational`).
- Instrucciones y generación condicionada por prompt (etiqueta `instruct`).
- Capacidades heredadas de MiniCPM5-2B: no documentadas en la ficha del modelo, por lo que no se pueden confirmar.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles; solo se etiqueta `es`.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Consultas sobre legislación y normativa española: el modelo se ha fine-tuneado sobre datos del BOE y puede responder preguntas redactadas en castellano sobre artículos, disposiciones y terminología legal, sirviendo como asistente de primera línea en despachos o administraciones.
- Generación de borradores de documentos legales: puede redactar resúmenes, notificaciones o esquemas a partir de prompts en castellano, aprovechando el vocabulario jurídico adquirido durante el fine-tune.
- Chatbots de atención ciudadana en administraciones públicas: al soportar conversaciones multi-turno, puede gestionar consultas sobre trámites o normativa en castellano de España, aunque requiere validación humana por el riesgo de alucinación.
- Clasificación y extracción de información de textos legales: puede procesar fragmentos de normativa y devolver resúmenes o entidades, integrándose en pipelines de análisis documental en castellano.
- Asistencia a investigadores del ámbito jurídico: útil para búsqueda exploratoria y generación de hipótesis sobre corpus legales, con menor coste de inferencia que modelos de mayor tamaño al tener solo 2,5 mil millones de parámetros.
- Prototipado rápido de aplicaciones NLP en castellano: su licencia MIT y formato safetensors estándar permiten desplegarlo en entornos de desarrollo con transformers o TGI, sirviendo como base para experimentos con LoRA adicionales.
- Evaluación de técnicas de fusión iterativa de LoRA: el modelo es un caso real de una cadena de fine-tunes acumulativos, útil para estudiar el impacto de esta metodología en modelos de 2,5B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en fp16 (≈5 GB de pesos), se requieren aproximadamente 6-8 GB de VRAM para inferencia sin cuantizar; con cuantización int8, unos 3-4 GB; con int4, aproximadamente 2-3 GB.
- GPU recomendadas: para fp16, una RTX 3080/3090/4090 (12-24 GB) o GPUs de datacenter como A100, H100 o L40S; para cuantización int4, GPUs consumer de 8 GB como RTX 3060/4060.
- Cabe en GPU consumer: sí, en RTX 3060 8 GB (con cuantización) y RTX 4070/4090 sin cuantizar.
- Opciones de despliegue: transformers, text-generation-inference (TGI, según tag `text-generation-inference`), vLLM (compatible con safetensors y arquitectura tipo LLaMA), llama.cpp y Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles (sin evaluaciones publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOE-SHEL-minicpm5-16-merged-v1 | 2,5B | No disponible | Sin evals publicadas | MIT | Hugging Face (0 descargas) |
| MiniCPM5-2B (base) | ≈2,5B | No disponible | No disponible | No disponible | Hugging Face (base del modelo) |
| Modelos legales en castellano de 2-3B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de benchmarks ni de contexto para establecer una comparación cuantitativa con alternativas. El único comparable directo identificable es su modelo base MiniCPM5-2B.

## Limitaciones y advertencias

- Riesgo de alucinación elevado en dominio legal: el modelo puede inventar artículos, citas o disposiciones; requiere validación humana y no debe usarse como fuente jurídica sin verificación.
- Sesgos conocidos: no documentados, pero al entrenarse sobre un sub-dataset temático privado de origen no especificado, puede heredar sesgos de composición del dataset.
- Limitaciones de idioma: solo se etiqueta castellano (`es`); no hay datos sobre rendimiento en otros idiomas (gallego, catalán, euskera, inglés).
- Contexto: no se documenta la longitud máxima de contexto; no se debe asumir más allá del contexto nominal del modelo base.
- Dataset de entrenamiento privado y no reproducible: imposibilita auditar la procedencia de los datos y reproducir el entrenamiento.
- Sin evaluación ni benchmarks: no hay evidencia empírica de calidad; las 0 descargas y 0 likes indican que el modelo no ha sido validado por la comunidad.
- Licencia MIT: permite uso comercial sin restricciones de atribución más allá de la propia licencia, pero al ser un fine-tune de un modelo base con licencia no detallada, conviene verificar la licencia del base MiniCPM5-2B antes de producción.
- Publicado automáticamente por un bucle de entrenamiento, sin revisión manual documentada; la calidad de las iteraciones previas (`it1`) no está verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-16-merged-v1
- Modelo base: https://huggingface.co/jasonjimnz/MiniCPM5-2B
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
