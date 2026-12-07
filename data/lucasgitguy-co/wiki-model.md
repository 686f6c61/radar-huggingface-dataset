# Lucasgitguy-co/wiki-model

## Resumen

wiki-model es un ajuste fino completo de SmolLM2-135M, desarrollado por el usuario Lucasgitguy-co, especializado en emitir datos factuales extraidos de Wikipedia. No es un modelo de proposito general: esta entrenado para ejecutar cuatro tareas concretas mediante etiquetas de prompt especificas (etiquetas fact, q y fix), opcionalmente precedidas de un bloque de contexto. Su interes reside en que demuestra como un modelo de 135 millones de parametros, con el formato de tarea adecuado y recuperacion BM25 en tiempo de ejecucion, puede alcanzar un 94,7 de exactitud en preguntas de infobox, muy por encima del 26,7 que logra el modelo base con few-shot y contexto.

El modelo parte de SmolLM2-135M (Apache-2.0) y se entrena sobre 40.000 ejemplos de tarea, con incrementos posteriores para la tarea de correccion y para el modo grounded. La innovacion principal no es arquitectonica sino de uso: el autor separa explicitamente el conocimiento memorizado del conocimiento recuperado, y advierte de que el ajuste fino ensena el formato y el uso del contexto, no hechos nuevos. Por eso el modo grounded, que recupera articulos de un indice BM25 de unos 600 MB, es el recomendado para cualquier uso que importe.

Con 134.515.008 parametros, licencia Apache-2.0 y un repositorio de 0,3 GB, es un modelo pensado para despliegue en hardware muy modesto, incluidos Mac con MLX y entornos con OpenVINO. Su relevancia actual esta en el nicho de la verificacion factual ligera y la respuesta anclada a fuentes, donde el coste computacional es minimo y la trazabilidad de la fuente es un requisito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones dinamicas calibradas), MLX 4-bit, MLX 8-bit, OpenVINO |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF, MLX, OpenVINO |

## Arquitectura y entrenamiento

La arquitectura es la de SmolLM2-135M, un transformer decoder-only denso de 135 millones de parametros. El ajuste es completo (full fine-tune), no LoRA ni adaptadores: AdamW con learning rate 1e-4 y scheduler coseno, descendiendo a 5e-5 en los incrementos posteriores, batch de 16, perdida calculada solo sobre las respuestas, autocast en bf16 y gradient checkpointing. Todo el entrenamiento se ejecuto en una unica Apple M4 (MPS), compartida con otro trabajo, en aproximadamente 8 horas.

Los datos se componen de 40.000 ejemplos de tarea (35 % con contexto recuperado) muestreados de wiki-model-facts y FactfulDataset, seguidos de un incremento de 11.000 ejemplos para la tarea de correccion (FactfulDataset con contexto recuperado y replay) y un tercer incremento de 24.000 ejemplos para el modo grounded, mayoritariamente con contexto. El modelo usa etiquetas de prompt explicitas para cada tarea y, en modo grounded, recupera contexto con un indice BM25 construido sobre Wikipedia (snapshot de 2024) e imprime el articulo utilizado. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de un dato factual sobre un tema concreto mediante la etiqueta fact.
- Generacion de un dato factual aleatorio.
- Respuesta corta a preguntas mediante la etiqueta q.
- Correccion de afirmaciones falsas mediante la etiqueta fix, con modo de no verificacion.
- Modo grounded: respuesta anclada a un articulo recuperado de un indice BM25, con impresion de la fuente utilizada.
- Uso de contexto explicito mediante un bloque ctx antepuesto al prompt.
- Respuesta en ingles unicamente.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Verificacion factual ligera en pipelines de contenido: dado un parrafo, el modelo puede ejecutar la tarea fix para marcar afirmaciones potencialmente falsas y, en modo grounded, contrastarlas contra el articulo de Wikipedia recuperado. Es adecuado porque el coste por inferencia es minimo y la trazabilidad de la fuente esta integrada.
- Respuesta a preguntas de infobox en entornos con recursos limitados: con el modo grounded alcanza 94,7 de exactitud en preguntas de infobox, por lo que sirve para asistentes de consulta sobre entidades concretas (personas, lugares, obras) desplegados en CPU o en un Mac.
- Generacion de fichas y resumenes de entidades: la tarea fact produce una frase factual sobre un tema, util para enriquecer catalogos, bases de datos o glosarios internos con datos extraidos de Wikipedia.
- Deteccion de afirmaciones no verificables: la tarea fix incluye una salida de no verificacion, aunque el propio autor advierte de que se produce raramente; puede usarse como primera capa de triaje en revision de textos.
- Educacion y divulgacion: un modelo de 135M ejecutable en local permite demostrar el flujo recuperacion-generacion con fuentes citadas en talleres y cursos, sin depender de APIs externas.
- Prototipado de sistemas RAG: el modo grounded con indice BM25 sirve como referencia minima para comparar arquitecturas de recuperacion antes de escalar a modelos mayores.
- Despliegue en dispositivos: las variantes MLX 4-bit y 8-bit y OpenVINO permiten ejecutar el modelo en portatiles Apple y en hardware Intel sin GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados por el autor. La columna grounded indica recuperacion BM25 en tiempo de ejecucion; fact supported exige coincidencia con una frase del articulo del tema con F1 de tokens mayor o igual a 0,5.

| Modelo | Modo | Q&A infobox EM | What is X F1 | Fix (FEVEROUS) EM | Fix can't-verify acc | Fix (year swap) EM | Fact supported (temas nuevos) | Fact supported (temas conocidos) |
|---|---|---|---|---|---|---|---|---|
| wiki-model | solo modelo | 14,7 | 30,0 | 37,0 | 88,5 | 65,0 | 12,0 | 10,0 |
| wiki-model | grounded | 94,7 | 65,3 | 37,0 | 88,0 | 83,0 | 98,0 | 98,0 |
| wiki-model-tiny | solo modelo | 14,7 | 28,2 | 32,5 | 89,0 | 54,0 | 5,0 | 8,0 |
| wiki-model-tiny | grounded | 90,7 | 58,0 | 33,5 | 89,0 | 55,0 | 92,0 | 94,0 |
| SmolLM2-135M few-shot | solo modelo | 10,0 | 18,9 | 11,0 | 11,0 | 66,0 | 16,0 | 16,0 |
| SmolLM2-135M few-shot | grounded | 26,7 | 25,2 | 6,5 | 36,5 | 47,0 | 65,0 | 71,0 |
| copiar la afirmacion | solo modelo | — | — | 47,5 | 89,0 | 71,0 | — | — |

El propio autor senala que, respondiendo de memoria, el modelo base acierta algo mas que el ajustado: el ajuste fino ensena el formato y el uso del contexto, no conocimiento nuevo. En la tarea fix, copiar la afirmacion supera al modelo en EM (47,5 frente a 37,0), lo que situa la correccion de afirmaciones como la tarea mas debil.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en bf16 ocupa aproximadamente 0,27 GB de pesos; en 8 bits unos 0,14 GB y en 4 bits unos 0,07 GB, mas el coste de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100 y RTX 4090 estan sobradamente dimensionadas para este modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU.
- Opciones de despliegue: transformers, llama.cpp (via wiki-model-GGUF), MLX (variantes 4-bit y 8-bit), OpenVINO y text-generation-inference (el modelo esta etiquetado como compatible con endpoints).
- Latencia y throughput: no disponibles. El modo grounded anade la descarga inicial del indice de aproximadamente 600 MB y el coste de la busqueda BM25 por consulta.
- Entrenamiento: reproducible en una sola Apple M4 (MPS) en unas 8 horas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wiki-model | 134,5 M | no disponible | Datos factuales de Wikipedia con modo grounded | Apache-2.0 | Hugging Face, GGUF, MLX, OpenVINO |
| wiki-model-tiny | 12,5 M (desde cero) | no disponible | Misma tarea, hermano pequeno | Apache-2.0 | Hugging Face |
| SmolLM2-135M | 135 M | no disponible | Modelo base de proposito general | Apache-2.0 | Hugging Face |

Frente a SmolLM2-135M, wiki-model mejora de forma clara en las tareas para las que fue ajustado (por ejemplo, 94,7 frente a 26,7 en Q&A infobox con grounded), pero no anade conocimiento y empeora ligeramente la precision factual de memoria. Frente a wiki-model-tiny, el modelo de 135M rinde mejor en casi todas las metricas, especialmente en fact supported con grounded (98,0 frente a 92,0 en temas nuevos). No se dispone de comparacion con modelos de mayor tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Las respuestas de memoria son frecuentemente erroneas en temas poco conocidos; el autor recomienda el modo grounded para cualquier uso que importe.
- La calidad del modo grounded depende por completo de la recuperacion: si el indice BM25 no devuelve el articulo correcto, la respuesta sera incorrecta aunque suene plausible.
- Solo ingles, con un snapshot de Wikipedia de 2024; no cubre hechos posteriores ni otros idiomas.
- La correccion de afirmaciones es la tarea mas debil: copiar la afirmacion supera al modelo en EM (47,5 frente a 37,0), y la salida de no verificacion se produce raramente.
- El ajuste fino no incorpora conocimiento nuevo; no debe tratarse como una enciclopedia.
- Riesgo de alucinacion en todas las tareas cuando no se usa contexto recuperado.
- Licencia Apache-2.0 para pesos y codigo, pero el texto de entrenamiento proviene de Wikipedia (CC BY-SA) y FactfulDataset no tiene licencia declarada en su ficha y no se redistribuye; conviene revisar la procedencia antes de un uso comercial.
- El indice grounded requiere una descarga inicial de aproximadamente 600 MB, lo que anade complejidad operativa frente a una inferencia pura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/wiki-model
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/wiki-model-GGUF
- Variante MLX 4-bit: https://huggingface.co/Lucasgitguy-co/wiki-model-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/Lucasgitguy-co/wiki-model-MLX-8bit
- Variante OpenVINO: https://huggingface.co/Lucasgitguy-co/wiki-model-OpenVINO
- Modelo hermano desde cero: https://huggingface.co/Lucasgitguy-co/wiki-model-tiny
- Dataset de datos e indice: https://huggingface.co/datasets/Lucasgitguy-co/wiki-model-facts
- Dataset FactfulDataset: https://huggingface.co/datasets/Bulutthecat/FactfulDataset
- Dataset Wikipedia estructurada: https://huggingface.co/datasets/wikimedia/structured-wikipedia
- Modelo base SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
