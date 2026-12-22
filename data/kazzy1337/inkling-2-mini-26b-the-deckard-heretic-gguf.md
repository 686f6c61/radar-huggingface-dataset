# kazzy1337/Inkling-2-Mini-26B-The-DECKARD-Heretic-GGUF

## Resumen

Inkling-2-Mini-26B-The-DECKARD-Heretic-GGUF es una cuantizacion en formato GGUF del modelo base Inkling-2-Mini, desarrollado por Thinking Machines y redistribuido por el usuario kazzy1337. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto como salida, con un total de 26.070.385.152 parametros en los pesos originales. La variante publicada ocupa 15,3 GB en el repositorio de Hugging Face.

La ficha del modelo en el Hub lo etiqueta como compatible con endpoints, conversacional y cuantizado mediante imatrix, lo que indica que la cuantizacion se ha calibrado con una matriz de importancia para preservar mejor la calidad en precisiones reducidas. El nombre "Heretic" y "DECKARD" sugiere una modificacion o ajuste por parte del autor de la cuantizacion, aunque la model card no documenta el procedimiento exacto.

Su relevancia practica radica en que permite ejecutar un modelo multimodal de 26.000 millones de parametros en hardware de consumo o en servidores con VRAM limitada gracias al formato GGUF, algo inviable con los pesos originales en precision completa. No obstante, la ausencia de licencia explicita, de idiomas declarados y de datos de benchmarks limita su evaluacion rigurosa antes de un despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; arquitectura interna no documentada) |
| Parametros totales | 26.070.385.152 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (niveles concretos no especificados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Tamano del repositorio | 15,3 GB |
| Pipeline | image-text-to-text |
| Descargas | 12.681 |
| Fecha de creacion | 2026-12-19 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Inkling-2-Mini en la informacion proporcionada. El pipeline declarado es image-text-to-text, lo que implica un componente de codificacion visual acoplado a un modelo de lenguaje, pero no se documenta si el backbone es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, dimensiones de atencion o mecanismo de fusion multimodal.

Tampoco hay datos sobre el entrenamiento: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion. La unica innovacion tecnica documentada es el uso de imatrix en el proceso de cuantizacion GGUF, una tecnica que estima la importancia de cada peso a partir de activaciones de calibracion para asignar mayor precision a los parametros mas sensibles. El sufijo "Heretic" y el nombre "DECKARD" indican una intervencion del autor de la cuantizacion, pero su naturaleza (abliteracion, ajuste fino, merge o simple reempaquetado) no esta descrita en la model card.

## Capacidades

- Generacion de texto a partir de entradas multimodales (imagen y texto), segun el pipeline image-text-to-text.
- Conversacion multi-turno: la etiqueta "conversational" indica que el modelo esta preparado para dialogos, aunque no se detalla el formato de plantilla.
- Procesamiento de imagenes: al ser un modelo image-text-to-text, puede recibir imagenes como parte de la entrada, si bien no se especifican tareas concretas (descripcion, VQA, OCR, etc.).
- Compatibilidad con endpoints de inferencia: la etiqueta "endpoints_compatible" sugiere que puede servirse mediante infraestructura estandar de Hugging Face o compatible.
- Razonamiento, codigo, matematicas, tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas soportados.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo puede gestionar dialogos en los que el usuario adjunta imagenes (capturas, fotos de documentos) y espera respuestas textuales, aprovechando el formato GGUF para ejecutarse en una estacion de trabajo con GPU de consumo.
- Descripcion y analisis de imagenes en entornos con requisitos de privacidad: al poder ejecutarse en hardware propio mediante llama.cpp u Ollama, permite procesar imagenes sensibles sin enviarlas a APIs externas, siempre que se valide la calidad de la cuantizacion.
- Prototipado rapido de aplicaciones image-text-to-text: la compatibilidad con endpoints y el formato GGUF facilitan integrar el modelo en demos y pruebas de concepto antes de decidir si se migra a los pesos originales de Inkling-2-Mini.
- Evaluacion comparativa de cuantizaciones: el uso de imatrix y la nomenclatura "Heretic" lo convierten en un candidato para medir la degradacion de calidad frente al modelo base en tareas de vision-lenguaje.
- Generacion de texto asistida por imagen en pipelines de documentacion: por ejemplo, redactar descripciones o resumenes a partir de diagramas y capturas en flujos internos de ingenieria, con la cautela de que no hay benchmarks publicados que respalden la precision.
- Servicio de chat multimodal en infraestructura limitada: con 15,3 GB de pesos, puede desplegarse en una unica GPU de 24 GB en cuantizaciones bajas, lo que permite ofrecer un endpoint conversacional con vision sin cluster dedicado.
- Investigacion sobre tecnicas de cuantizacion: util como objeto de estudio para analizar el efecto de imatrix y de modificaciones tipo "Heretic" en modelos multimodales de 26B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 15,3 GB, por lo que la cuantizacion incluida requiere al menos ese espacio en memoria mas el overhead de contexto y del codificador visual. Como referencia orientativa, un modelo de 26B en GGUF suele necesitar entre 16 y 20 GB de VRAM para contexto moderado, pero no hay datos confirmados para esta variante concreta.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, encaja en GPUs de 24 GB o superiores (RTX 3090, RTX 4090, A6000) y en aceleradores de datacenter (A100, H100) con holgura.
- Cabe en GPU de consumo: previsiblemente si en RTX 3090/4090 de 24 GB con la cuantizacion publicada, aunque no se confirma en la model card.
- Opciones de despliegue: llama.cpp y Ollama son los runners habituales para GGUF; tambien es posible servir el modelo con endpoints compatibles segun la etiqueta del Hub. vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas (contexto, licencia, idiomas) que permitan una comparativa rigurosa con alternativas de la misma categoria. La informacion proporcionada no incluye modelos comparables ni resultados de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-26B-The-DECKARD-Heretic-GGUF | 26,07B | no disponible | no disponible | GGUF | Cuantizacion imatrix de Inkling-2-Mini |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Modelo base referenciado |
| Alternativas de 26B multimodales | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Licencia no disponible: no se declara licencia en el Hub, lo que impide confirmar si el uso comercial esta permitido. Es un bloqueo potencial para produccion.
- Idiomas no declarados: no se especifica que idiomas soporta el modelo, por lo que la calidad en castellano u otros idiomas distintos del ingles no esta garantizada.
- Ausencia de benchmarks: no hay resultados publicados de MMLU, HumanEval, GSM8K ni evaluaciones multimodales que permitan estimar la calidad real, especialmente tras la cuantizacion.
- Modificacion "Heretic" no documentada: el autor no describe que cambios introduce respecto al modelo base, lo que anade incertidumbre sobre sesgos, alineacion y comportamiento.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin datos de evaluacion no puede acotarse su magnitud.
- Degradacion por cuantizacion: aunque el uso de imatrix mitiga la perdida, no se documenta la precision efectiva ni comparativas frente a los pesos originales.
- Contexto desconocido: no se indica la longitud de contexto, lo que dificulta planificar casos de uso con entradas largas.
- Sesgos conocidos: no disponible.
- Restricciones de uso: al no haber licencia explicita, conviene contactar con el autor o consultar la licencia del modelo base antes de cualquier despliegue comercial.

## Enlaces

- Hugging Face: https://huggingface.co/kazzy1337/Inkling-2-Mini-26B-The-DECKARD-Heretic-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
