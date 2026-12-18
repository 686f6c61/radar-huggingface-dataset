# davanstrien/hub-tldr-v4-qwen35-0.8b

## Resumen

`hub-tldr-v4-qwen35-0.8b` es un modelo de 0,85 mil millones de parametros desarrollado por davanstrien, especializado en generar un resumen de una sola frase (45 palabras maximo) en ingles para tarjetas (model cards y dataset cards) del Hugging Face Hub, orientado a busqueda semantica y por palabras clave (`hf find`). Recibe el texto de la tarjeta junto con un bloque de metadatos del Hub (repo_id, repo_type, task o pipeline_tag, licencia, idioma y tags) y devuelve una unica frase en texto plano. Si la tarjeta es una plantilla vacia o un stub autogenerado, o la informacion es insuficiente, responde exactamente `NOT ENOUGH INFORMATION` en lugar de inventar un resumen.

El modelo es un finetune por destilacion de `Qwen/Qwen3.5-27B` (profesor) hacia `Qwen/Qwen3.5-0.8B` (alumno) usando `DistillationTrainer` de TRL. Su relevancia practica reside en que permite indexar y resumir a gran escala el contenido del Hub con un coste de inferencia muy bajo: 66,2 tarjetas por segundo a concurrencia 32 en una sola RTX PRO 6000 con vLLM, frente a 6,26 segundos por tarjeta del profesor. La arquitectura base es la familia Qwen3.5, con 852.985.920 parametros en bfloat16 (1,7 GB) y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (clase `Qwen3_5ForConditionalGeneration`); detalles internos no disponibles |
| Parametros totales | 852.985.920 (0,85B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; los prompts de entrenamiento se limitaron a 3.584 tokens |
| Tipos de cuantizacion | no disponible; pesos publicados en bfloat16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 5,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B`, un transformer de la familia Qwen3.5, y se ha ajustado mediante destilacion desde `Qwen/Qwen3.5-27B` con `DistillationTrainer` de TRL. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron etapas de RLHF o DPO; unicamente indica que el constructor de prompts elimina los propietarios y repo_id del conjunto de evaluacion antes del muestreo y falla de forma cerrada si ambos conjuntos se solapan, lo que garantiza que ningun propietario del benchmark aparezca en el pool de entrenamiento.

El modelo esta ajustado a un unico formato de prompt (v4.0) que espera un bloque de metadatos por encima del texto de la tarjeta. El frontmatter se elimina antes de truncar la tarjeta a 3.000 caracteres; las listas de tags se limitan a 1.200 caracteres y las de idiomas a 240. La decodificacion de referencia usa temperatura 0,0, maximo 128 tokens nuevos y `chat_template_kwargs={"enable_thinking": false}`. La innovacion principal no es arquitectonica sino de destilacion: se traslada el comportamiento de resumen y rechazo del profesor de 27B a un alumno de 0,85B con mejor retencion de identificadores (91,2% frente a 86,2% del profesor en la slice canonica + GLAM).

## Capacidades

- Generacion de resumen extractivo en una sola frase (maximo 45-50 palabras) en ingles, en texto plano, sin markdown, sin bullets y sin saltos de linea.
- Condicionamiento por metadatos del Hub: integra repo_id, repo_type, task o pipeline_tag, licencia, idioma y tags en el resumen.
- Retencion de identificadores: conserva nombres distintivos de repos, modelos, datasets, benchmarks y colecciones tal como aparecen, para que la busqueda por palabras clave siga funcionando.
- Rechazo controlado: devuelve `NOT ENOUGH INFORMATION` ante plantillas vacias, stubs autogenerados o informacion insuficiente, con una tasa de falsos rechazos del 0,0% en las slices canonica y GLAM.
- Capacidad multilingue limitada al ingles (idioma declarado: en).
- No dispone de tool calling, modo de razonamiento ni capacidades de vision o audio en este uso; aunque la clase base `Qwen3_5ForConditionalGeneration` resuelve subprocesadores de imagen y video, la model card indica que este uso es exclusivamente de texto.

## Casos de uso

- Indexacion masiva del Hugging Face Hub: generar resúmenes de una frase para millones de model cards y dataset cards a 66,2 tarjetas/s con vLLM a concurrencia 32, lo que permite construir un indice semantico y por palabras clave actualizado periodicamente con coste de GPU contenido.
- Busqueda semantica en `hf find`: alimentar el campo de descripcion de cada repo con la frase generada para mejorar el ranking de busqueda, ya que el modelo conserva los identificadores distintivos que la busqueda por palabras clave necesita.
- Filtrado de repos de baja calidad: usar la respuesta `NOT ENOUGH INFORMATION` como señal para excluir de los indices plantillas vacias, stubs autogenerados y espejos GGUF o cuantizados (rechaza 20 de 50 en la slice de baja calidad, frente a 0 de la version v3 anterior).
- Enriquecimiento de metadatos de repositorios internos: aplicar el mismo formato de prompt a tarjetas de modelos y datasets propios para generar descripciones cortas y consistentes en un catalogo interno, siempre que se respete el formato v4.0.
- Clasificacion y triaje de repos nuevos: ejecutar el modelo sobre cada nuevo repo publicado para decidir si merece indexacion completa o revision manual, aprovechando su velocidad y su comportamiento de rechazo.
- Deteccion de tarjetas incompletas: auditar un conjunto de repos para localizar aquellos cuya tarjeta no describe su contenido real, usando los rechazos como lista de candidatos a revision.
- Generacion de snippets para interfaces de exploracion: producir descripciones de una frase para mostrar en listados y resultados de busqueda de una interfaz web sobre el Hub, con latencia media de 0,37 s por tarjeta.

## Benchmarks y rendimiento

Evaluacion sobre 178 tarjetas del Hub reservadas (datasets y modelos), sin propietarios presentes en el pool de entrenamiento. Decodificacion con temperatura 0,0, maximo 128 tokens nuevos, concurrencia 32, etiquetas think desactivadas y prompt v4.0.

| Metrica | `hub-tldr-v3-lfm25-350m` | `Qwen/Qwen3.5-27B` (profesor) | `hub-tldr-v4-qwen35-0.8b` |
|---|---:|---:|---:|
| Shape OK | 97,2% | 98,0% | 98,1% |
| Retencion de identificadores, canonica + GLAM (n=80) | 77,5% | 86,2% | 91,2% |
| Retencion de identificadores, slice GLAM nicho (n=40) | 87,5% | 85,0% | 95,0% |
| Rechazo de stubs, slice de baja calidad (n=50) | 0,0% | 44,0% | 40,0% |
| Falsos rechazos, canonica + GLAM (n=80) | 0,0% | 0,0% | 0,0% |
| Fidelidad, media p_faithful (juez `LiquidAI/d1-2B`) | 0,613 | 0,755 | 0,778 |
| Resumenes infieles, p_faithful < 0,5 | 30,7% | 13,0% | 12,2% |

Notas de la evaluacion: "Shape OK" exige una sola frase de 50 palabras o menos, puntuacion final, sin markdown, sin saltos de linea, sin trigramas repetidos y sin etiquetas think filtradas. La fidelidad se puntua con `LiquidAI/d1-2B` sobre cada salida no rechazada (176 resumenes para v3, 154 para el profesor, 156 para este modelo). La slice de baja calidad contiene 50 tarjetas: 22 stubs autogenerados, 9 plantillas `[More Information Needed]`, 6 plantillas vacias, 4 espejos GGUF o cuantizados y 15 repos de baja confianza. Rendimiento: 66,2 tarjetas/s a concurrencia 32 (media de 0,37 s por tarjeta, 262 s de arranque en frio) en una RTX PRO 6000 con vLLM 0.35.0; el profesor tarda 6,26 s por tarjeta en la misma configuracion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB en bfloat16 para los pesos; con overhead de KV cache y runtime, cabe holgadamente en GPUs consumer de 8 GB o menos.
- GPU recomendadas: para evaluacion y desarrollo, cualquier GPU consumer reciente (RTX 3060 8 GB, RTX 4060, RTX 4090); para produccion a gran escala, la configuracion medida usa una RTX PRO 6000 con vLLM.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4-8 GB de VRAM en bfloat16, y en configuraciones de CPU con llama.cpp si se dispone de pesos convertidos (no se publican GGUF en el repo).
- Opciones de despliegue: vLLM (configuracion medida con la version 0.35.0), transformers con `AutoProcessor` y `Qwen3_5ForConditionalGeneration` (requiere `torchvision` y `pillow` por los subprocesadores de imagen y video de la familia Qwen3.5, aunque el uso es solo de texto). No se mencionan otros backends en la model card.
- Latencia y throughput: 0,37 s por tarjeta de media a concurrencia 32, 66,2 tarjetas/s, 262 s de arranque en frio en una RTX PRO 6000 con vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Retencion de identificadores (canonica + GLAM) | Rechazo de stubs (baja calidad) | Fidelidad media | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| `hub-tldr-v4-qwen35-0.8b` | 0,85B | no disponible | 91,2% | 40,0% | 0,778 | Apache 2.0 | Hugging Face |
| `hub-tldr-v3-lfm25-350m` | ~0,35B | no disponible | 77,5% | 0,0% | 0,613 | no disponible | Hugging Face |
| `Qwen/Qwen3.5-27B` (profesor) | 27B | no disponible | 86,2% | 44,0% | 0,755 | no disponible | Hugging Face |
| `Qwen/Qwen3.5-0.8B` (base) | 0,85B | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los modelos incluidos en la evaluacion de la model card; no se han publicado resultados de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Idioma: el modelo solo esta entrenado y declarado para ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Formato rigido: esta ajustado a un unico formato de prompt (v4.0) con el bloque de metadatos por encima de la tarjeta; desviarse de ese formato puede degradar la calidad o producir salidas fuera de especificacion.
- Truncamiento: la tarjeta se recorta a 3.000 caracteres y los prompts de entrenamiento se limitaron a 3.584 tokens, por lo que informacion relevante situada al final de tarjetas largas puede perderse.
- Alucinacion: aunque el modelo tiene una tasa de resumenes infieles del 12,2% (p_faithful < 0,5), sigue produciendo ocasionalmente afirmaciones no respaldadas por los metadatos o la tarjeta; no debe usarse como fuente de verdad sobre el contenido de un repo.
- Tasa de rechazo incompleta: en la slice de baja calidad solo rechaza el 40,0% de las tarjetas (frente al 44,0% del profesor), por lo que algunos stubs y plantillas vacias pasaran el filtro con un resumen inventado o generico.
- Dependencia de la clase base: la carga con transformers requiere `torchvision` y `pillow` por los subprocesadores multimodales de Qwen3.5, aunque el uso sea solo de texto.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el modelo base `Qwen/Qwen3.5-0.8B` tiene su propia licencia que conviene verificar antes de desplegar en produccion.
- Sin datos de cuantizacion ni de contexto maximo en la model card; las estimaciones de despliegue en backends distintos de vLLM y transformers no estan validadas.
- El modelo no soporta tool calling, agentes ni razonamiento multi-paso; su proposito es exclusivamente el resumen de una frase.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davanstrien/hub-tldr-v4-qwen35-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3.5-27B
- Juez de fidelidad: https://huggingface.co/LiquidAI/d1-2B
- Version anterior: https://huggingface.co/davanstrien/hub-tldr-v3-lfm25-350m
- TRL (DistillationTrainer): https://github.com/huggingface/trl
- Paper referenciado en los tags (arxiv:2211.12979): https://arxiv.org/abs/2211.12979
