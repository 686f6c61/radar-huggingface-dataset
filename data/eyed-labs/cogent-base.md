# eyed-labs/cogent-base

## Resumen

Cogent-Base es un modelo encoder de 149,9 millones de parámetros desarrollado por eyed-labs que responde a decisiones tipadas con múltiples preguntas sobre un mismo estado. A diferencia de los modelos generativos, no produce texto libre: recibe un estado (texto plano o JSON) y una lista de preguntas tipadas, y devuelve una distribución de probabilidad sobre las opciones de cada pregunta. El estado se codifica una sola vez y se comparte entre todas las preguntas de la petición.

La arquitectura deriva del encoder Ettin reranker de 150 millones de parámetros (`cross-encoder/ettin-reranker-150m-v1`) y adopta un diseño ModernBERT de 22 capas, tamaño oculto 768 y 12 cabezas de atención, ejecutado bajo una máscara de atención en árbol con una pequeña cabeza lectora. Está pensado para ejecutarse en CPU y su propiedad diferencial es la independencia entre opciones por construcción: una opción nunca lee otra opción ni otra pregunta, de modo que el resultado de una pregunta no cambia según se formule sola o acompañada.

Es relevante ahora porque propone un patrón alternativo a los LLM generativos para tareas de enrutamiento, moderación, evaluación y control de agentes: probabilidades calibradas por opción, determinismo en fp32 y coste de inferencia propio de un encoder, sin necesidad de GPU. La versión Base es la segunda de cuatro tallas de la familia Cogent (Nano, Small, Base y Large).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT con mascara de atencion en arbol y cabeza lectora con dos capas de cross-attention |
| Parametros totales | 149.014.272 segun metadatos del Hub (149,9M: backbone de 149,0M y cabeza lectora inferior a 1M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Estado: 2.048 tokens (incluyendo `[CLS]` y `[SEP]`); pregunta: 512 tokens; opcion: 128 tokens. Sin limite en el numero de preguntas ni de opciones |
| Tipos de cuantizacion | No disponible: solo se distribuye en fp32 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | GPL-3.0 |
| Formato de pesos | `model.safetensors` (backbone) y `head.safetensors` (cabeza lectora), mas `config.json`, `cogent.json`, `MANIFEST.json` y ficheros del tokenizador |

## Arquitectura y entrenamiento

Cogent-Base es un encoder de estilo ModernBERT de 22 capas, dimensión oculta 768 y 12 cabezas de atención, aplicado bajo una máscara de atención en árbol. Una petición completa es una única secuencia de tokens: primero el estado, y después cada pregunta seguida de sus opciones. El estado solo se atiende a sí mismo, por lo que se codifica una vez y se comparte entre todas las preguntas; las peticiones de más de 1.024 tokens se dividen en varias secuencias, cada una conteniendo el estado íntegro. Una pregunta lee el estado y a sí misma. Una opción lee el estado, su propia pregunta y a sí misma, y nunca otra opción ni otra pregunta.

La cabeza lectora agrupa (pooling) los tokens de cada opción en un vector, le permite leer el vector agrupado del estado mediante dos capas de cross-attention y emite un logit por opción. La softmax sobre las opciones de cada pregunta produce las probabilidades. El modelo soporta tres tipos de pregunta: `choice` (elegir entre opciones con identificadores arbitrarios), `score` (valorar en una escala ordenada) y `noul` (afirmación sí/no con opciones `["false", "true"]`).

El backbone desciende del reranker público `cross-encoder/ettin-reranker-150m-v1`, licenciado en Apache-2.0; el método de entrenamiento se detalla en el preprint del equipo. La documentación no indica el número de tokens de entrenamiento ni el dataset utilizado más allá de la mención a datos tipados de decisión. Tampoco se especifica si hubo RLHF o DPO (en un modelo de clasificación de este tipo no sería el procedimiento habitual).

La propiedad clave de la arquitectura, que los autores destacan como exacta en aritmética exacta, es que una pregunta formulada sola obtiene la misma respuesta que formulada junto a otras, en cualquier orden. En fp32 la diferencia entre ambas ejecuciones es solo de redondeo en coma flotante: la máxima distancia de variación total medida en toda la familia es de 2,5e-6. Por eso el modelo se publica únicamente en fp32: una exportación a bf16 de esta talla no superó la comprobación de consistencia y no se ha publicado. En fp32 el comportamiento es determinista: la misma petición, en la misma máquina y con el mismo número de hilos, devuelve los mismos números.

## Capacidades

- Clasificación y decisión tipada sobre texto o JSON: `choice` (selección entre opciones), `score` (escala ordenada) y `noul` (afirmación verdadero/falso).
- Salida probabilística calibrada por opción: las probabilidades de cada pregunta suman 1 y se mantiene el orden de las opciones proporcionadas.
- Estado compartido entre múltiples preguntas: codificación única del estado reutilizada por todas las preguntas de la petición.
- Independencia entre opciones por construcción: añadir, quitar o reordenar preguntas no altera la respuesta de las demás (a excepción del redondeo en fp32).
- Descripciones opcionales de opciones: la cabeza lectora lee tanto el identificador como la descripción de cada opción, por lo que enriquecer las definiciones mejora la especificación de la tarea.
- Ejecución en CPU como objetivo de diseño, con latencia y determinismo propios de un encoder de 150M en lugar de un generador.
- Soporte para inputs JSON serializados automáticamente a texto por la librería de inferencia.
- Sin visión, audio ni generación de texto libre; no consta soporte de tool calling ni de razonamiento agéntico multi-paso.

## Casos de uso

- Enrutamiento de trazas de agentes: con estado en JSON (tarea, última acción ejecutada) y una pregunta `choice` con opciones como `continue`, `human_review` o `stop`, el modelo devuelve una probabilidad por cada decisión de enrutamiento, y el umbral lo fija la aplicación.
- Aprobación o rechazo de acciones críticas: una pregunta `noul` del tipo "esta traza requiere revisión humana" sobre el estado de la operación devuelve dos probabilidades que permiten automatizar el gating sin generar texto.
- Moderación y control de calidad de contenido con escalas: la pregunta de tipo `score` permite obtener una distribución sobre niveles ordenados (por ejemplo, de "seguro" a "bloqueo inmediato") con probabilidades comparables entre documentos.
- Triaje de tickets y quejas: combinando varias preguntas `choice` sobre el mismo estado (categoría, urgencia, departamento destino) en una sola petición, el estado se codifica una vez y se obtiene un perfil completo de clasificación en CPU.
- Evaluación de salidas de modelos: dado un prompt y una respuesta, el modelo evalúa con preguntas tipadas si la respuesta cumple ciertos criterios, manteniendo independencia entre criterios para que añadir uno nuevo no distorsione los anteriores.
- Rellenado de formularios estructurados y extracción con opciones cerradas: elección entre catálogos cerrados de valores (por ejemplo, categorías contables o tipos de incidencia) con distribución de probabilidad utilizable para marcar casos ambiguos.
- Alertas de anomalías en pipelines de datos: registrar el estado de una ejecución en JSON y pedir una pregunta `choice` con opciones de diagnóstico; la arquitectura en árbol permite añadir diagnósticos adicionales sin recalcular la semántica del estado.

## Benchmarks y rendimiento

La información disponible indica que todos los resultados publicados por el autor en el conjunto "typed-decisions" son resultados ajustados (in-distribution), es decir, obtenidos sobre datos de entrenamiento o próximos a ellos, y que el rival ajustado citado es "Laya Typed-Decisions". No se han publicado tablas numéricas de resultados (MMLU, HumanEval, GSM8K u otros) en la información proporcionada.

"El resto de resultados no está disponible en la información proporcionada."

## Requisitos de hardware

- VRAM estimada: no aplica en el caso objetivo de CPU. En GPU, los pesos en fp32 ocupan aproximadamente 0,6 GB (el fichero `model.safetensors` del backbone tiene 596,1 MB; el repositorio completo, 603,2 MB), de modo que un modelo de esta talla cabe en cualquier GPU con 1-2 GB libres.
- GPU recomendadas: cualquier GPU mínimamente capaz; no se requiere A100, H100 ni RTX 4090. El diseño está optimizado para CPU.
- GPU de consumo: cabe sin problema en cualquier tarjeta consumer actual y también en harmanigo o GPU integrada, dado el tamaño de pesos.
- Opciones de despliegue: paquete `cogent` (https://github.com/eyed-labs/cogent-infer), con Python 3.10 o superior, `torch`, `transformers>=5.22`, `safetensors` y `numpy`. El modelo no funciona solo con `transformers`: la cabeza lectora y la máscara de atención en árbol requieren el código de `cogent`. La documentación menciona también interfaz de línea de comandos en el README del paquete. No consta integración con vLLM, llama.cpp, Ollama ni TGI, coherente con un encoder de clasificación sin decodificación generativa.
- Latencia y throughput: no disponible en la información proporcionada. La propiedad de determinismo garantiza la misma salida con la misma máquina y el mismo número de hilos; la documentación no publica cifras de latencia.
- Nota sobre formatos: solo fp32. No se distribuye bf16 ni cuantizaciones GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cogent-Base (eyed-labs) | 149,0M (total 149,9M) | Estado 2.048 / pregunta 512 / opción 128 tokens | Decisiones tipadas multi-pregunta | GPL-3.0 | Hugging Face, fp32, requiere paquete `cogent` |
| cross-encoder/ettin-reranker-150m-v1 | ~150M (según referencia del autor) | No disponible | Reranking cross-encoder | Apache-2.0 | Hugging Face (base de Cogent-Base) |
| Cogent-Nano / Small / Large | No disponible | No disponible | Decisiones tipadas multi-pregunta | No disponible | Hugging Face (`eyed-labs/cogent-nano`, `cogent-small`, `cogent-large`) |
| Laya Typed-Decisions | No disponible | No disponible | Decisiones tipadas | No disponible | Citado como rival ajustado en la model card |

Los datos de parámetros, contexto y licencia de las alternativas no están disponibles en la información proporcionada salvo las cifras indicadas. La comparación de rendimiento con modelos de clasificación o LLM generativos no puede realizarse: no hay cifras de benchmarks publicadas en la información disponible, y la model card advierte explícitamente que las filas de Cogent en el conjunto typed-decisions son resultados ajustados.

## Limitaciones y advertencias

- Solo inglés como idioma soportado; no hay evaluación para castellano ni otros idiomas.
- El modelo solo se distribuye en fp32: no hay bf16 ni cuantizaciones. Una exportación bf16 de esta talla no superó la comprobación de consistencia entre pregunta aislada y pregunta conjunta y no se ha publicado.
- No funciona con `transformers` de forma autónoma: requiere el paquete `cogent` y su código de máscara de atención en árbol y cabeza lectora. Depende de `transformers>=5.22` y Python 3.10 o superior.
- No es un generador de texto: no puede producir explicaciones, razonamientos en lenguaje natural ni texto libre; solo distribuciones de probabilidad sobre opciones predefinidas. No consta tool calling ni comportamiento agéntico.
- Límites de longitud con truncado por la derecha: estado de 2.048 tokens (incluyendo `[CLS]` y `[SEP]`), pregunta de 512 y opción de 128. Los estados largos se truncan silenciosamente.
- Las peticiones de más de 1.024 tokens se dividen en varias secuencias, lo que aumenta el coste por petición aunque el estado se repita en cada una.
- Advertencia de evaluación: los resultados publicados en typed-decisions son resultados ajustados (in-distribution), por lo que no representan rendimiento fuera de distribución. No hay datos de benchmarks independientes en la información disponible.
- Licencia GPL-3.0 para el modelo, mientras que el backbone original (`cross-encoder/ettin-reranker-150m-v1`) es Apache-2.0. Es la licencia declarada por el autor; verificar la compatibilidad con el uso comercial previsto antes de integrarlo en un producto cerrado.
- Riesgo de calibración: las probabilidades solo se han validado en el contexto de los tres tipos de pregunta soportados; la independencia entre preguntas es exacta en aritmética exacta, pero en fp32 hay diferencias de redondeo del orden de 2,5e-6 de distancia de variación total, despreciables en la práctica.
- No hay información sobre sesgos del modelo en la documentación disponible.
- La documentación recomienda aportar `descriptions` para las opciones: sin descripciones, el modelo solo dispone del identificador, lo que reduce la especificación de la tarea.

## Enlaces

- Hugging Face: https://huggingface.co/eyed-labs/cogent-base
- Código de inferencia (paquete `cogent`): https://github.com/eyed-labs/cogent-infer
- Preprint: "Cogent: CPU-First Typed Decision Models with Option Independence by Construction", noviembre de 2026: https://doi.org/10.17613/vq50q-4kz38
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-150m-v1
- Otras tallas de la familia: https://huggingface.co/eyed-labs/cogent-nano, https://huggingface.co/eyed-labs/cogent-small, https://huggingface.co/eyed-labs/cogent-large
- Repositorio del autor en Hugging Face: https://huggingface.co/eyed-labs
