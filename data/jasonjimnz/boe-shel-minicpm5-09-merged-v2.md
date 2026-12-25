# jasonjimnz/BOE-SHEL-minicpm5-09-merged-v2

## Resumen

BOE-SHEL-minicpm5-09-merged-v2 es un fine-tune de la familia MiniCPM5 publicado por el usuario jasonjimnz como parte del bucle de entrenamiento denominado BOE-SHEL (temática `09`, iteración 3). Se distribuye como pesos completos en formato safetensors resultantes de fusionar (merge) el modelo base `jasonjimnz/BOE-SHEL-minicpm5-09-merged-v1` con un adaptador LoRA entrenado en GPUs dedicadas Nan usando datos en formato JSONL `messages`.

El modelo se orienta a generación de texto conversacional en dominio jurídico en castellano, según las etiquetas de la model card (`legal`, `es`, `instruct`, `conversational`). Su relevancia radica en que es un checkpoint experimental de una cadena de fine-tunes acumulativos en la que cada iteración parte del merge anterior, un patrón de entrenamiento poco habitual que permite acumular especialización sobre un modelo pequeño (2,5 mil millones de parámetros).

No obstante, la información disponible es muy escasa: no se publican datos del dataset, no hay evaluaciones registradas ni especificaciones de contexto, cuantización o idiomas más allá de las etiquetas declaradas. Debe considerarse un modelo en estado experimental y no validado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia MiniCPM5, librería `transformers`, tipo `llama`) |
| Parámetros totales | 2.516.756.480 (aprox. 2,5 B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors de precisión completa; el repositorio pesa 5,0 GB) |
| Idiomas soportados | no disponible en los metadatos; la model card incluye la etiqueta `es` |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura MiniCPM5, integrada en la librería `transformers` y declarada en los metadatos del Hub con configuración de tipo `llama`. No consta documentación adicional sobre número de capas, atención, tipo de tokenizador ni longitud de contexto efectiva.

El proceso de entrenamiento es un fine-tune LoRA ejecutado en GPUs dedicadas Nan con datos JSONL en formato `messages`. Posteriormente se aplica `merge_and_unload` de PEFT en CPU para obtener pesos completos en safetensors, separando el merge de la GPU donde corre vLLM. Esta iteración (checkpoint `ckpt-minicpm5-09-it2`) se entrenó sobre el `merged-v1`, manteniendo una cadena de merges acumulativos. El dataset es privado y no se publica: procede de un sub-dataset generado para la temática `09` en RustFS. No se documentan datos sobre número de tokens de entrenamiento, composición del corpus, ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional e instruccional (`instruct`, `conversational`).
- Especialización declarada en dominio jurídico, con referencia explícita a BOE-SHEL (etiqueta `legal`).
- Soporte de castellano según la etiqueta `es`.
- Compatible con text-generation-inference y endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento extendido.

## Casos de uso

- Consulta sobre normativa española: el modelo puede responder preguntas sobre contenido jurídico del BOE, aprovechando su especialización declarada en dominio legal; requiere validación humana por la ausencia de evals.
- Asistente jurídico de primer nivel: para triaje de consultas legales frecuentes en un despacho o departamento legal, generando borradores que después revisa un profesional.
- Exploración interna de fine-tunes en cadena: sirve como referencia para evaluar el efecto de merges acumulativos sobre MiniCPM5 en tareas de dominio.
- Prototipado rápido en local: con 2,5 B de parámetros y pesos safetensors de 5 GB, puede cargarse en una GPU de consumo (p. ej. RTX 4090 o similar con 24 GB) para experimentación en vLLM o `transformers`.
- Generación de documentación auxiliar: resúmenes y clasificación de textos administrativos o legales en castellano en pipelines batch.
- Base para nuevos fine-tunes: dado que se publica como pesos completos y cadena de iteraciones, puede servir como punto de partida para adaptaciones específicas con LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card indica "(sin eval registrado todavía)".

## Requisitos de hardware

- VRAM estimada: alrededor de 5 GB en precisión ~16 bits para los pesos (2,5 B × ~2 bytes), más overhead de KV cache y activaciones; aproximadamente 6-8 GB total en inferencia cómoda. Con cuantización a 8 bits, ~2,5-3 GB; a 4 bits, ~1,5-2 GB (cuantización no publicada, pero aplicable mediante herramientas estándar).
- GPU recomendadas: cualquier GPU con 8 GB o más para fp16; el modelo cabe en GPUs de consumo como RTX 3060 Ti / 4060 Ti (8-16 GB) o RTX 4090 (24 GB) sin problemas.
- Despliegue: `transformers` (documentado en la model card), vLLM (el autor lo menciona en la descripción del método de merge), text-generation-inference y endpoints compatibles. Para cuantización y consumo alto, llama.cpp u Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles; no constan mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización | Evals |
|---|---|---|---|---|---|
| BOE-SHEL-minicpm5-09-merged-v2 | ~2,5 B | no disponible | MIT | Legal español (declarada) | Sin evals publicadas |
| MiniCPM5 base (familia) | ~2,5 B (según variante) | no disponible en la ficha | no disponible | General | no disponible en la información proporcionada |
| BOE-SHEL-minicpm5-09-merged-v1 | ~2,5 B | no disponible | MIT | Legal español (iteración anterior) | Sin evals publicadas |

No hay datos de rendimiento para comparar entre iteraciones ni frente a la base MiniCPM5.

## Limitaciones y advertencias

- Ausencia total de evaluaciones: no hay evidencia objetiva de que el fine-tune mejore sobre el modelo base; el riesgo de alucinación en dominio jurídico es alto y deben verificarse todas las salidas contra el BOE o fuentes oficiales.
- Dataset privado y no auditable: no se conoce su composición, tamaño, sesgos ni procedencia de las fuentes legales.
- Cadena de merges acumulativos sin control de degradación: cada iteración parte del merge anterior, lo que puede acumular deriva o pérdida de capacidades generales sin que existan evals que lo detecten.
- Idiomas: solo se etiqueta `es`; no hay información sobre competencia multilingüe ni sobre calidad en registros jurídicos formales.
- Contexto y cuantizaciones no documentados: es necesario inspeccionar `config.json` para determinar la ventana real antes de usarlo en producción.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; el aviso de responsabilidad sobre errores legales recae íntegramente en el usuario.
- Modelo con 0 descargas y 0 likes en el Hub: no hay señales de comunidad, mantenimiento ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-09-merged-v2
- Modelo base de esta iteración: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-09-merged-v1
- No se han encontrado otros enlaces (papers, repos, demos) en la búsqueda web.
