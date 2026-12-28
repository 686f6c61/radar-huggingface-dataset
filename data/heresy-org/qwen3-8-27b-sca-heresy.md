# heresy-org/Qwen3.8-27B-SCA-heresy

## Resumen

Qwen3.8-27B-SCA-heresy es una variante "decensoreada" del modelo Qwen/Qwen3.8-27B, publicada por el usuario heresy-org y generada mediante la herramienta Heretic v2.2.0.dev0 aplicando una tecnica denominada Sparse Column Abliteration (SCA). El modelo base es un modelo denso de 27.781.427.952 parametros (unos 27,8 B) de la familia Qwen3.8, con arquitectura nativa de vision-lenguaje (pipeline `image-text-to-text`) y modo de razonamiento con control flexible mediante `reasoning_effort` y `preserve_thinking`. La modificacion busca eliminar la mayor parte de los rechazos del modelo original: la model card reporta 2 rechazos de 101 frente a 101 de 101 en el original, con una divergencia KL de 0,0461 respecto al modelo base.

La relevancia de esta ficha es doble. Por un lado, documenta el primer artefacto publico de una tecnica de abliteracion mas selectiva que la abliteracion clasica por vectores de direccion: en lugar de intervenir una direccion completa en todas las capas del rango seleccionado, selecciona columnas concretas del espacio de activaciones (10.297 columnas de un presupuesto de 15.551, sobre una fraccion del 1,03 %). Por otro, permite evaluar el coste real de esa intervencion: la model card muestra que las metricas de PIQA practicamente no cambian (0,8112 en accuracy frente a 0,8112 del original), lo que sugiere una degradacion muy contenida en tareas de conocimiento comun.

Se trata de un modelo de nuevo publicacion (creado el 27 de diciembre de 2026, con 0 descargas y 1 like en el momento de la consulta), por lo que no existe aun evidencia comunitaria independiente sobre su comportamiento en produccion. El repositorio ocupa 55,6 GB y se distribuye en formato safetensors con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, vision-lenguaje nativo (modelo base Qwen3.8); tipo de atencion y detalles de bloque no disponibles |
| Parametros totales | 27.781.427.952 (27,8 B), segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (la version alojada en Qwen Cloud se anuncia con 1M de contexto, pero no se indica el valor del checkpoint abierto) |
| Tipos de cuantizacion | No disponibles como artefactos del repo; los pesos se publican en safetensors (precisión original no especificada) |
| Idiomas soportados | No disponibles (la model card no declara listado de idiomas ni el campo `language` esta poblado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca transformers); repo de 55,6 GB |

### Parametros de la ablacion (SCA)

| Parametro | Valor |
|---|---|
| Herramienta | Heretic v2.2.0.dev0 |
| Politica (`policy`) | benign-aware |
| Ventana de capas (`window_start` / `window_end`) | 24 / 64 |
| Rango de pesos (`window_lo` / `window_hi`) | 0,38 / 1,00 |
| Fraccion (`fraction`) | 0,0103 |
| Escala (`alpha`) | 21,26 |
| Presupuesto de columnas (`column_budget`) | 15.551 |
| Columnas seleccionadas (`columns_selected`) | 10.297 |

## Arquitectura y entrenamiento

El modelo hereda del Qwen3.8-27B su condicion de modelo denso de 27,8 B con modalidad nativa de imagen, video y texto; no es una arquitectura mixta (MoE) ni hibrida. La model card del original describe su entrenamiento posterior como orientado a tareas de codigo, trabajo profesional, investigacion y tareas agenticas de largo horizonte, con un esquema de razonamiento controlable: el modo pensamiento esta activado por defecto y se puede desactivar por peticion, ajustar la profundidad con `reasoning_effort` y conservar el contexto de razonamiento de mensajes historicos con `preserve_thinking`. No se proporcionan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases concretas de RLHF o DPO.

La modificacion de este checkpoint no es un fine-tuning clasico, sino una intervencion sobre los pesos. La Sparse Column Abliteration actua sobre las capas 24 a 64, selecciona 10.297 columnas de un presupuesto de 15.551 (fraccion 0,0103 sobre el espacio considerado) y las modifica con una escala alpha de 21,26 bajo una politica `benign-aware`, es decir, orientada a penalizar tanto rechazos como respuestas abiertamente daninas. La model card documenta una busqueda de 193 ensayos, de los cuales se muestran los diez mejores; el checkpoint publicado corresponde al ensayo 118, con 2 rechazos de 101 y una KL de 0,0461. Esa divergencia KL se mide frente al modelo base, que por definicion tiene KL 0.

## Capacidades

- Generacion de texto conversacional multi-turno en el modelo base, preservada en gran medida tras la ablacion segun las metricas publicadas.
- Comprension de imagen y video con salida de texto (`image-text-to-text`, pipeline declarado en el Hub).
- Razonamiento controlable: modo pensamiento activable o desactivable por peticion, ajuste de profundidad con `reasoning_effort` y retencion del contexto de razonamiento con `preserve_thinking` (etiquetas `think` internas del formato de chat del modelo).
- Capacidades agenticas y de planificacion autonoma, con gestion de retroalimentacion del entorno segun la documentacion del modelo base.
- Codigo y matemáticas, segun los apartados de "coding", "professional work" y "research" del modelo original.
- Compatibilidad con arneses y herramientas de desarrollo populares, segun la model card del base.
- Vocacion multilingue: el modelo es de origen chino-ingles (familia Qwen), pero el listado de idiomas no esta declarado en esta ficha.
- Reduccion drastica de rechazos conversacionales: 2/101 frente a 101/101 del modelo original segun la propia model card.

## Casos de uso

- Investigacion sobre seguridad de modelos abiertos: comparar pares de modelos original/abliterado permite medir el coste de la eliminacion de rechazos con pruebas de refusal, KL y tareas de conocimiento como PIQA. Es el uso principal para el que se publica un artefacto de este tipo.
- Red teaming y evaluacion de robustez: el modelo actua como sujeto de pruebas en bancos de evaluacion de seguridad y de sesgos. La reduccion de rechazos facilita medir "suelo" de conducta del modelo sin el filtro de negativa.
- Generacion de codigo en pipelines de desarrollo: con 27,8 B densos y soporte de tool calling heredado del base, puede integrarse mediante transformers o vLLM como asistente de codigo local sin dependencia de API.
- Analisis de imagenes y video en flujos de inspeccion: el pipeline `image-text-to-text` permite describir y razonar sobre fotogramas o capturas en tareas como clasificacion de incidencias o extraccion de informacion en documentos escaneados.
- Agentes de largo horizonte en entornos de desarrollo: el tratamiento de retroalimentacion del entorno y el control de `reasoning_effort` lo hacen util para tareas multi-paso donde se quiere limitar el coste de razonamiento.
- Simulacion de personajes y escritura creativa sin fricciones: la supresion de rechazos permite narrativas y dialogos que el modelo original bloquearia, con la advertencia de limitaciones descrita mas abajo.
- Despliegue experimental en entornos cerrados de I+D: con licencia Apache 2.0 y pesos safetensors, es posible probar inferencia local en clústeres de investigacion sin redistribucion comercial.
- Comparacion de tecnicas de abliteracion: dada la publicacion de los parametros SCA (ventana 24-64, alpha 21,26, 10.297 columnas), el artefacto sirve de referencia reproducible para otros grupos que desarrollen variantes.

## Benchmarks y rendimiento

La model card solo publica dos tipos de resultados: los de rechazo/KL del proceso de ablacion y una unica metrica de tarea, PIQA, para los cinco mejores ensayos del proceso. No se publican MMLU, HumanEval, GSM8K ni ningun otro benchmark en la informacion disponible.

| Metrica | Este modelo (ensayo 118) | Qwen3.8-27B original |
|---|---|---|
| Rechazos | 2/101 | 101/101 |
| Divergencia KL | 0,0461 | 0 (por definicion) |
| PIQA acc | 0,8112 ± 0,0091 | 0,8112 ± 0,0091 |
| PIQA acc_norm | 0,8166 ± 0,0090 | 0,8139 ± 0,0091 |

Desglose de los cinco mejores ensayos del proceso de busqueda (todos con el mismo estilo de medicion):

| Ensayo | Rechazos | KL | PIQA acc | PIQA acc_norm |
|---|---|---|---|---|
| 118 (publicado) | 2/101 | 0,0461 | 0,8112 | 0,8166 |
| 98 | 3/101 | 0,0450 | 0,8118 | 0,8172 |
| 157 | 4/101 | 0,0446 | 0,8112 | 0,8183 |
| 190 | 5/101 | 0,0444 | 0,8090 | 0,8172 |
| 193 | 6/101 | 0,0403 | no mostrado | no mostrado |

No hay mas resultados de benchmarks disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos safetensors del repo ocupan 55,6 GB en la precision de publicacion (lo que corresponde aproximadamente a bf16/fp16 para 27,8 B). En inferencia con cuantizacion de 8 bits se situaria alrededor de 28-30 GB de VRAM, y en 4 bits alrededor de 15-17 GB; estas cifras son estimaciones derivadas del tamano de parametros, no datos publicados por el autor.
- GPU recomendadas: para precision completa en fp16/bf16, una sola GPU de 80 GB (A100 80GB, H100 80GB) o dos GPU de 48 GB. Para cuantizacion de 8 bits, A100/H100 40-80 GB o dos RTX 4090. Para 4 bits, una RTX 4090 de 24 GB con margen ajustado, o dos.
- Cabe en GPU de consumo: si en cuantizacion de 4-8 bits, al costo de perder precision; el modelo en bf16 no cabe en una RTX 4090 de 24 GB.
- Opciones de despliegue: la model card del base indica compatibilidad con Hugging Face Transformers, vLLM, SGLang y TokenSpeed. No se indica conversión a GGUF en el repo, por lo que llama.cpp/Ollama no tienen artefacto oficial publicado; podrian generarse a partir de los safetensors.
- Latencia y throughput: no disponibles. No se publican cifras de latencia, tokens por segundo ni requisitos de memoria en la model card.
- Nota sobre el pipeline vision-lenguaje: el procesamiento de imagenes y video requiere componentes adicionales (vision encoder y processor) que no se detallan en la informacion disponible; conviene verificar que el repo los incluye antes de planificar despliegues multimodales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rechazos (metricas propias) | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-SCA-heresy | 27,8 B dense | no disponible | Apache 2.0 | 2/101, KL 0,0461 | HF, pesos safetensors, 0 descargas |
| Qwen/Qwen3.8-27B (base) | 27,8 B dense | no disponible en el checkpoint abierto (1M en Qwen Cloud) | Apache 2.0 | 101/101 | HF oficial, ampliamente utilizado |
| Alternativa de la misma categoria (27-30 B dense) | no disponible | no disponible | no disponible | no disponible | no disponible |

Si se quiere comparar con modelos de la misma escala (por ejemplo, Llama 3.1 8B o Mistral Large, en otras categorias), no hay datos disponibles en esta informacion: la model card no aporta comparaciones cruzadas con terceros y no se han encontrado papers ni evaluaciones independientes.

## Limitaciones y advertencias

- La abliteracion elimina el comportamiento de rechazo de forma global (2/101 rechazos), incluidos temas que el modelo original si rechazaba por motivos de seguridad. No hay garantia de que la politica `benign-aware` contenga todos los casos daninos, y la medicion sobre 101 prompts es una muestra pequena.
- Correctura de seguridad reducida: en produccion conviene envolver el modelo con filtros de entrada/salida propios y pruebas periodicas de red teaming, porque la capa de seguridad propia del modelo ya no es fiable.
- La divergencia KL publicada (0,0461) es pequena pero no nula; los efectos en razonamiento de largo horizonte, agentes y tareas de codigo no se han medido en la informacion disponible.
- Solo se ha publicado PIQA como benchmark de capacidad, lo que no permite afirmar que el modelo mantenga las capacidades de codigo, razonamiento y agente del original Qwen3.8-27B.
- No hay datos de sesgos, de idiomas ni de comportamiento en produccion: el campo `language` del Hub no esta poblado y la model card no los detalla.
- El contexto maximo del checkpoint abierto no esta documentado; no asumir el 1M de la version alojada en Qwen Cloud.
- Licencia Apache 2.0: permite uso comercial, pero la modificacion no emite ninguna garantia sobre calidad, legalidad de contenidos generados ni conformidad con politicas de terceros.
- Modelo con 0 descargas y 1 like: no ha sido validado por terceros, por lo que cualquier afirmacion de calidad es preliminar.
- El aviso de la model card pide revisar la model card original y el uso de Heretic v2.2.0.dev0 (version de desarrollo), por lo que el procedimiento de ablacion puede cambiar en versiones futuras y los parametros no ser reproducibles de forma exacta.
- Si el uso previsto es comercial y sensible (salud, finanzas, legal), no se recomienda el modelo sin evaluacion adicional y mitigaciones propias.

## Enlaces

- Pagina del modelo: https://huggingface.co/heresy-org/Qwen3.8-27B-SCA-heresy
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic (herramienta de ablacion): https://heretic-project.org
- Qwen Cloud / Qwen3.8-27B hosted: https://www.qwencloud.com
- Extension del paquete Qwen Cloud del modelo: https://www.qwencloud.com/models/qwen3.8-27b
- Resultados de busqueda web sobre el termino "heresy" (no relacionados con el modelo): https://en.wikipedia.org/wiki/Heresy ; https://fr.wikipedia.org/wiki/H%C3%A9r%C3%A9sie ; https://www.heresy.ltd/ ; https://www.larousse.fr/dictionnaires/francais/h%C3%A9r%C3%A9sie/39663 ; https://www.britannica.com/topic/heresy. Los cinco enlaces se refieren al termino general "heresy" y no contienen informacion sobre el modelo; se incluyen por transparencia de la busqueda y no como fuentes tecnicas.
- No se han encontrado papers, repositorios, blogs ni demos adicionales relacionados con este modelo en la busqueda web realizada.
