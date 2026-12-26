# elysey/Muse-Glimmer-1.5-Abliterated-BF16

## Resumen

Muse-Glimmer-1.5-Abliterated-BF16 es una variante "abliterated" del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario elysey el 25 de diciembre de 2026. Se trata de un fine-tune que elimina direcciones de rechazo (refusal directions) extraídas mediante activaciones de pares de prompts dañinos/inofensivos y un SVD multidireccional por capa, aplicando la ablación sobre el residual stream de las capas medias y tardías (22–24 y 37–49).

El modelo tiene 29.776.626.688 parámetros almacenados en BF16 (unos 59,6 GB repartidos en 30 shards de safetensors) y una pipeline de imagen-texto a texto (`image-text-to-text`), lo que implica que conserva el codificador de visión del modelo base. Su relevancia radica en que permite evaluar el comportamiento del modelo base sin los mecanismos de rechazo integrados, manteniendo intactos embeddings, tokenizador, plantilla de chat y configuración del procesador.

La licencia declarada es Apache 2.0, heredada del modelo base. Requiere `transformers >= 5.15` para el soporte nativo de la arquitectura Muse Glimmer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Muse Glimmer), vision encoder + decoder de texto; detalles internos no disponibles |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (30 shards, ~59,6 GB), librería transformers |
| Pipeline | image-text-to-text |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Requisito de librería | transformers >= 5.15 |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del base `Muse-Glimmer-1.5-30B`: un sistema multimodal de tipo image-text-to-text con codificador de visión y decoder de lenguaje, más embeddings, tokenizador, plantilla de chat y configuración del procesador sin cambios. La modificación respecto al base es una ablación de rechazo (refusal ablation): se extrajeron direcciones de rechazo a partir de activaciones emparejadas de prompts dañinos e inofensivos, mediante SVD multidireccional por capa, y se sustrajeron del residual stream en las capas 22–24 y 37–49.

El autor no documenta datos de entrenamiento (número de tokens, composición del dataset) ni si hubo RLHF o DPO; dado que es un fine-tune de ablación sobre pesos existentes, el proceso no implica un reentrenamiento completo. La innovación técnica principal es el método de ablación multi-dirección por capa, que busca reducir la tasa de rechazos preservando el resto del comportamiento.

## Capacidades

- Generación de texto conversacional multimodal (entrada de imagen y texto).
- Comprensión de imágenes mediante el codificador de visión heredado del modelo base.
- Conversación multi-turno con plantilla de chat propia (procesada con `apply_chat_template`).
- Comportamiento con menos rechazos que el modelo base, como consecuencia directa de la ablación.
- Capacidades específicas de razonamiento, código, matemáticas, tool calling o agentes: no disponibles en la documentación.
- Capacidades multilingües: no disponibles (idiomas no declarados).

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar el efecto de eliminar direcciones de rechazo en un modelo multimodal de 30B, comparando respuestas frente al base en condiciones controladas.
- Evaluación de robustez de filtros de contenido: sirve como referencia para medir cómo se comportan pipelines de moderación cuando el modelo subyacente no rechaza por sí mismo.
- Análisis académico de representaciones internas: la descripción de capas ablacionadas (22–24 y 37–49) facilita experimentos reproducibles sobre el residual stream y su relación con los rechazos.
- Generación de descripciones de imagen sin restricciones de filtrado: para entornos de investigación cerrados donde se necesita observar el comportamiento crudo del modelo multimodal.
- Desarrollo de capas externas de seguridad: útil para validar sistemas de moderación (guardrails) que deban funcionar independientemente del comportamiento del modelo.
- Benchmarking comparativo con el modelo base: permite medir diferencias de calidad, coherencia y utilidad antes y después de la ablación en tareas de imagen-texto.
- No se recomienda su uso en aplicaciones de producción orientadas al público general sin un sistema de moderación externo, dada la ausencia de mecanismos de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos en BF16: ~59,6 GB en disco (30 shards). Para inferencia en BF16 se necesita VRAM equivalente o superior a ~60 GB, sin contar el espacio de activaciones y KV cache.
- GPU recomendadas para BF16 completo: A100 80GB, H100 80GB, o configuraciones multi-GPU con `device_map="auto"`.
- GPU de consumo: no cabe en una sola RTX 4090 (24 GB) en BF16; requeriría cuantización del modelo para acercarse, y el autor no ha publicado versiones GGUF ni cuantizadas.
- Despliegue: el autor documenta únicamente el uso con `transformers` (AutoProcessor + AutoModelForImageTextToText) y `device_map="auto"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| elysey/Muse-Glimmer-1.5-Abliterated-BF16 | ~29,8B | no disponible | Si (image-text-to-text) | Apache 2.0 | Variante abliterated del base |
| meta-models/Muse-Glimmer-1.5-30B | ~30B (base) | no disponible | Si | Apache 2.0 | Modelo base, sin ablación de rechazo |
| Otras variantes abliterated de 30B | no disponible | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias

- La ablación de rechazo modifica el comportamiento del modelo: se deben esperar menos negativas y respuestas distintas a las del base, con posible aumento de contenido sensible.
- Riesgo de alucinación: no documentado por el autor, pero aplicable como caveat general a modelos de 30B.
- Sesgos conocidos: no disponibles.
- Idiomas y longitud de contexto: no declarados; no se puede garantizar cobertura multilingüe ni un contexto mínimo.
- Licencia: Apache 2.0 permite uso comercial según los términos del archivo LICENSE, pero la responsabilidad sobre el contenido generado sin rechazos recae en el desplegador.
- Requiere `transformers >= 5.15`; versiones anteriores no soportan la arquitectura Muse Glimmer de forma nativa.
- No hay versiones cuantizadas publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin evidencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/elysey/Muse-Glimmer-1.5-Abliterated-BF16
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia: https://huggingface.co/elysey/Muse-Glimmer-1.5-Abliterated-BF16/blob/main/LICENSE
