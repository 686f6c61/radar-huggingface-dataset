# macrocosm-os/Qwen4-35B-A3B-tokenizer

## Resumen

`macrocosm-os/Qwen4-35B-A3B-tokenizer` es un repositorio que contiene únicamente los ficheros del tokenizer de `Qwen/Qwen4-35B-A3B`, copiados sin modificar por Macrocosmos (macrocosm-os) en el commit `c93e56b88723044caa5fb44d752795e41f7a0cc8`. No incluye pesos del modelo: es un repositorio auxiliar de tokenización pensado para usarse como `tokenizer_id` en pipelines de post-entrenamiento de Macrocosmos y para cargarse con `AutoTokenizer` sin código remoto.

El repositorio expone dos variantes: en la raíz, el tokenizer convencional de Hugging Face (`tokenizer.json`, `tokenizer_config.json`, `vocab.json`, `merges.txt`, `chat_template.jinja`), y en el subdirectorio `qwen4-native/` el tokenizer nativo de Qwen4 (`tokenization_qwen4.py`, `encoding_qwen4.py`, `tiktoken.model`), que requiere `trust_remote_code=True` y la librería `tiktoken`. Según la model card, ambas variantes pueden producir identificadores de token distintos para el mismo chat, por lo que la elección de una u otra afecta a la reproducibilidad.

Es relevante ahora porque el modelo base `Qwen/Qwen4-35B-A3B` es un MoE de 35.000 millones de parámetros totales y 3.000 millones activos (según la nomenclatura del identificador), y disponer de un tokenizer aislado y versionado permite reconstruir exactamente el preprocesado en tareas de evaluación, destilación o ajuste fino sin descargar los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de tokenizer; el modelo base `Qwen/Qwen4-35B-A3B` es, por su nomenclatura, un MoE de 35B totales y 3B activos) |
| Parametros totales | No disponible (sin pesos en el repositorio) |
| Parametros activos | No disponible (sin pesos en el repositorio) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (el repositorio no contiene pesos) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica; ficheros de tokenizer en JSON, TXT y Jinja (`tokenizer.json`, `tokenizer_config.json`, `vocab.json`, `merges.txt`, `chat_template.jinja`) y, en `qwen4-native/`, `tiktoken.model` y código Python |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino los artefactos de tokenización de `Qwen/Qwen4-35B-A3B`, copiados sin modificar desde el repositorio upstream. La variante de la raíz es el formato estándar de Hugging Face y se carga sin código remoto mediante `AutoTokenizer.from_pretrained("macrocosm-os/Qwen4-35B-A3B-tokenizer")`. El chat template Jinja incluido, que upstream describe como "for backward compatibility only", añade una línea de sistema por defecto con el texto "Reasoning effort is set to high.".

La variante `qwen4-native/` reproduce el tokenizer propio de Qwen4 (código Python más un fichero `tiktoken.model`) y necesita `trust_remote_code=True` y `tiktoken`. La documentación de upstream (`qwen4-native/README-tokenizer.md`) recomienda esta variante para la codificación de chats y advierte de que ambas pueden generar identificadores de token diferentes para la misma conversación. No se dispone de información sobre el vocabulario, el número de tokens de entrenamiento del tokenizer ni la composición de los datos del modelo base.

## Capacidades

- Tokenización y detokenización de texto para el modelo `Qwen/Qwen4-35B-A3B`, en formato Hugging Face estándar o en formato nativo Qwen4 (con `tiktoken`).
- Aplicación de un chat template Jinja con rol de sistema, usuario y asistente, con una línea de sistema por defecto que fija "Reasoning effort is set to high.".
- Carga sin código remoto en la variante de la raíz (`endpoints_compatible` según las etiquetas del repositorio).
- Compatibilidad con la librería `transformers`.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües: todas esas funciones residen en los pesos del modelo base, que no están en este repositorio.

## Casos de uso

- Reconstrucción exacta del preprocesado en evaluación: cargar el tokenizer fijado al commit `c93e56b88723044caa5fb44d752795e41f7a0cc8` permite reproducir las métricas de `Qwen/Qwen4-35B-A3B` sin descargar los pesos y sin variaciones del fichero de tokenización upstream.
- Post-entrenamiento y ajuste fino coordinados: Macrocosmos lo usa como `tokenizer_id` del modelo base, de modo que los pipelines de SFT o DPO pueden fijar una dependencia ligera y versionada del tokenizer.
- Validación de plantillas de chat: el fichero `chat_template.jinja` permite comprobar el formato exacto con el que se serializan las conversaciones, incluida la línea de sistema por defecto sobre el esfuerzo de razonamiento.
- Estimación de costes y longitud de contexto: con el vocabulario y las fusiones (`vocab.json`, `merges.txt`) se pueden contar tokens de prompts y corpus reales antes de provisionar GPU o calcular precios de API.
- Comprobación de diferencias entre tokenizers: comparar la salida de la variante estándar y la de `qwen4-native/` con el mismo chat para detectar discrepancias de identificadores de token antes de construir un conjunto de datos de entrenamiento.
- Integración en herramientas de terceros: al cargarse con `AutoTokenizer` sin código remoto, sirve en entornos con ejecución remota deshabilitada (por ejemplo, sandboxes o pipelines de CI) donde el repositorio upstream resultaría más difícil de auditar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el repositorio solo contiene ficheros de tokenizer (tamaño del repo: 0,0 GB) y pueden cargarse en CPU.
- GPU recomendadas: no aplica para este repositorio. Para el modelo base `Qwen/Qwen4-35B-A3B`, con 35.000 millones de parámetros totales y 3.000 millones activos por nomenclatura, la VRAM dependería de la cuantización y no está documentada en la información disponible.
- GPU de consumo: el tokenizer se ejecuta en cualquier CPU; no requiere GPU.
- Opciones de despliegue: `transformers` (`AutoTokenizer`) en la variante de la raíz; `transformers` con `trust_remote_code=True` más `tiktoken` en la variante `qwen4-native/`. La etiqueta `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints, aunque el repositorio no contiene pesos.
- Latencia y throughput: no disponibles; no se han publicado mediciones de inferencia asociadas a este repositorio.

## Comparativa con modelos similares

No se han identificado repositorios de tokenizer comparables en la información proporcionada. La única referencia disponible es el repositorio upstream del que se copian los ficheros:

| Repositorio | Contenido | Licencia | Carga | Peso del repo |
|---|---|---|---|---|
| `macrocosm-os/Qwen4-35B-A3B-tokenizer` | Solo tokenizer (variante estándar y variante nativa en `qwen4-native/`) | Apache-2.0 | `AutoTokenizer` sin código remoto en la raíz | 0,0 GB |
| `Qwen/Qwen4-35B-A3B` | Modelo completo más tokenizers | Apache-2.0 (según la model card de este repositorio) | Pesos y tokenizer; `trust_remote_code=True` para el tokenizer nativo | No disponible |

## Limitaciones y advertencias

- Este repositorio no contiene pesos: no puede usarse para generar texto ni para inferencia por sí solo.
- Las dos variantes de tokenizer incluidas (raíz y `qwen4-native/`) pueden producir identificadores de token distintos para el mismo chat, lo que afecta a la reproducibilidad si no se fija una de ellas.
- La variante `qwen4-native/` exige `trust_remote_code=True` y la librería `tiktoken`, con la implicación de seguridad que conlleva la ejecución de código remoto.
- El chat template de la raíz está descrito por upstream como "for backward compatibility only" y añade una línea de sistema no solicitada ("Reasoning effort is set to high."), lo que puede alterar el comportamiento esperado del modelo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni de validación independiente.
- La licencia Apache-2.0 permite uso comercial, pero la información disponible no detalla condiciones adicionales de los pesos del modelo base.
- No hay información sobre idiomas, sesgos o riesgo de alucinación en este repositorio; esos riesgos corresponden al modelo base `Qwen/Qwen4-35B-A3B` y no están documentados en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/macrocosm-os/Qwen4-35B-A3B-tokenizer
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit upstream referenciado: `c93e56b88723044caa5fb44d752795e41f7a0cc8`
