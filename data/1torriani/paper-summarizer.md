# 1torriani/paper-summarizer

## Resumen

`1torriani/paper-summarizer` es un adaptador LoRA de tipo PEFT publicado por el usuario 1torriani sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`. Su propósito es generar resúmenes de artículos académicos en inglés dirigidos a lectores no técnicos, sustituyendo la jerga especializada por lenguaje divulgativo y estructurando la salida en cuatro secciones fijas (Goal, Context, Summary y Conclusion). El autor lo plantea como alternativa local a las API comerciales, para evitar costes por token y poder ejecutar el modelo en hardware propio.

El adaptador se entrenó con un conjunto de 542 artículos procedentes de arXiv y PLOS ONE, repartidos en 31 materias (la versión 2 excluyó biología y medicina, ámbitos que se mantuvieron solo como conjunto de evaluación de 20 artículos). El modelo no incorpora un pipeline de generación propio más allá del prompt de entrenamiento documentado: la calidad del resumen depende de reproducir ese prompt casi literalmente.

Es relevante para desarrolladores e investigadores que quieran un resumidor especializado de literatura científica ejecutable en local con un modelo de 4 mil millones de parámetros y un adaptador de pocos megabytes, aunque con limitaciones claras de cobertura temática, tamaño de datos y fiabilidad de las citas textuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-4B-Instruct-2507) con adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | ingles (`en` en los metadatos de la model card; el campo de idiomas del Hub figura como no disponible) |
| Licencia | no disponible |
| Formato de pesos | adaptador PEFT/LoRA (carga mediante `peft.PeftModel` sobre los pesos del modelo base en safetensors) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA de PEFT, no un modelo completo: hereda la arquitectura del transformer decoder-only de Qwen3-4B-Instruct-2507 y aplica las matrices de bajo rango entrenadas sobre ese modelo base. La carga se realiza con `transformers` y `peft`, instanciando primero `AutoModelForCausalLM` sobre Qwen y envolviéndolo después con `PeftModel.from_pretrained`.

El entrenamiento se hizo por ajuste supervisado sobre pares de artículo y resumen generados con el prompt documentado en la model card. La versión 1 usó únicamente artículos de biología; la versión 2 sustituyó ese conjunto por 30 materias adicionales (sin biología ni medicina), con 542 artículos en total extraídos de arXiv y PLOS ONE por sus licencias abiertas. La distribución temática está muy desequilibrada: 30 artículos de machine learning frente a 2-4 por materia en física de partículas, óptica o gravitación. No se documentan técnicas de RLHF, DPO u otras etapas de alineamiento, ni datos sobre número de tokens de entrenamiento, hiperparámetros del LoRA (rango, alfa, módulos objetivo) o duración del entrenamiento. El prompt de entrenamiento instruye al modelo a etiquetar cada párrafo de las secciones Context y Conclusion, y el último párrafo de Summary, con una de tres marcas de trazabilidad: cita textual exacta del artículo, inferencia propia o ausencia de declaración en el artículo.

## Capacidades

- Generacion de resumenes de articulos cientificos en ingles, con una longitud objetivo de 450 a 600 palabras repartidas en cuatro secciones: Goal, Context, Summary y Conclusion.
- Simplificacion de terminologia tecnica a lenguaje divulgativo, explicando cada termino especializado la primera vez que aparece.
- Trazabilidad parcial de afirmaciones mediante etiquetas de estado (cita exacta del articulo, inferencia o no declarado en el articulo).
- Formato de salida controlado: parrafos cortos sin vinetas, numero y orden de secciones fijos.
- Reconocimiento de materias cientificas multiples (30 materias en la version 2).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; solo ingles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Resumen de literatura cientifica para equipos no tecnicos: introduciendo el texto de un articulo en el prompt de entrenamiento, el modelo devuelve 450-600 palabras en cuatro secciones comprensibles para personas sin formacion en la materia, que es el caso de uso principal declarado por el autor.
- Lectura previa de articulos en desarrollo de software: un desarrollador puede obtener una vision conceptual de un metodo antes de decidir si necesita implementarlo, con las etiquetas de trazabilidad como guia para saber que afirmaciones estan respaldadas textualmente.
- Revision rapida de candidatos en arXiv o PLOS ONE: procesar en lote abstracts y articulos completos para triar cuales merecen una lectura detallada, usando el modelo en local sin coste por token.
- Proyectos con requisitos de privacidad o soberania del dato: al ejecutarse sobre Qwen3-4B en infraestructura propia, los articulos no se envian a ninguna API externa, lo que encaja en entornos restringidos.
- Generacion de fichas divulgativas para documentacion interna: convertir hallazgos publicados en resumenes estandarizados de formato fijo que se puedan indexar en una base de conocimiento.
- Evaluacion comparativa de metodologias: al seguir una estructura uniforme, los resumenes de varios articulos del mismo tema son directamente comparables por secciones (por ejemplo, enfrentando los apartados de Conclusion).
- Prototipado de asistentes de lectura cientifica: el adaptador se integra en pipelines de `transformers` y `peft` para construir herramientas propias de consulta sobre corpus de articulos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card si informa de una evaluacion cualitativa sobre 20 articulos de biologia (materia no incluida en el entrenamiento de la version 2) y de una tasa aproximada del 7% de citas textuales que no coinciden con el articulo original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia del modelo base sobre el que se carga el adaptador, Qwen3-4B en precision bf16 requiere del orden de 8-9 GB de VRAM, y con cuantizacion de 4 bits baja previsiblemente a un rango de 2,5-4 GB; estas cifras no constan en la model card y deben verificarse.
- GPUs recomendadas: no disponibles en la informacion proporcionada. El codigo de ejemplo usa `device_map="auto"` con `torch_dtype="auto"`, por lo que delega la asignacion de dispositivo en la libreria.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada; un modelo de 4B parametros es, en principio, adecuado para GPUs de consumo con 8 GB o mas de VRAM o para ejecucion en CPU, pero el autor no lo documenta.
- Opciones de despliegue: `transformers` junto con `peft` y `accelerate` es el unico metodo documentado (`pip install torch transformers peft accelerate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA sobre un modelo base, el despliegue con motores de alta concurrencia exigiria fusionar el adaptador o soportar carga dinamica de LoRA.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- El modelo base y el adaptador estan disponibles en el Hub, por lo que el requisito de almacenamiento incluye los pesos de Qwen3-4B-Instruct-2507 ademas del pequeno vector del adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|---|
| 1torriani/paper-summarizer | 4B (base Qwen3-4B-Instruct-2507) + LoRA | no disponible | Resumen divulgativo de articulos cientificos, con etiquetas de trazabilidad | no disponible | Hugging Face, 0 descargas, 1 like | Sin benchmarks; evaluacion cualitativa sobre 20 articulos de biologia y ~7% de citas inexactas |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en la informacion | Modelo generalista de instrucciones; base de este adaptador | no disponible en la informacion | Hugging Face | no disponible en la informacion |
| Otros adaptadores LoRA de resumen cientifico | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa con alternativas especificas de la misma categoria (resumidores cientificos o modelos generalistas de 4B).

## Limitaciones y advertencias

- Fiabilidad de las citas: segun la model card, aproximadamente el 7% de las citas textuales generadas durante las pruebas no coinciden con el articulo original. Cualquier dato critico debe verificarse contra el texto fuente.
- Cobertura tematica desequilibrada: con 30 articulos de machine learning y solo 2-4 en materias como fisica de particulas, optica o gravitacion, los resumenes de las materias minoritarias pueden ser de peor calidad; en materias no cubiertas el comportamiento no esta caracterizado.
- Sin cobertura de biologia ni medicina en la version 2: la version actual reemplazo los articulos de biologia en lugar de ampliarlos, por lo que estos dominios quedan fuera del entrenamiento y solo se evaluaron a titulo de prueba.
- Tamano del conjunto de datos reducido (542 articulos), limitado por los recursos de computo del autor.
- Riesgo de alucinacion y de afirmaciones no respaldadas por el articulo, parcialmente mitigado, no eliminado, por las etiquetas de trazabilidad.
- Dependencia estricta del prompt: el rendimiento esperado se obtiene reproduciendo literalmente el prompt de entrenamiento documentado; otros prompts o formatos pueden degradar el resultado.
- Idioma: solo documentado en ingles (`en`); no hay datos en castellano.
- Licencia: no disponible en la informacion proporcionada, por lo que el uso comercial no puede determinarse sin consultar al autor o al repositorio; ademas, la licencia del adaptador queda condicionada por la del modelo base Qwen3-4B-Instruct-2507, cuyos terminos no figuran en la model card.
- Madurez del artefacto: primer como y con 0 descargas; la fecha de actualizacion coincide con pocos dias despues de su creacion y la propia model card conserva secciones por defecto sin rellenar ("More Information Needed") y texto de ejemplo del entorno de mentira anterior a la publicacion.
- No se documentan capacidades de tool calling, vision, audio ni funcionamiento como agente.

## Enlaces

- Hugging Face: https://huggingface.co/1torriani/paper-summarizer
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio del autor: https://github.com/ivantorriani/summarization-model
- Fuentes de datos citadas: arXiv (https://arxiv.org) y PLOS ONE (https://journals.plos.org/plosone/)
- Paper y demo: no disponibles en la informacion proporcionada.
