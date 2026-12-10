# Guilherme34/Myra-594B

## Resumen

Myra-594B es un adaptador LoRA publicado por el usuario Guilherme34 sobre el modelo base thinkingmachines/Inkling-2-Small. Se presenta como un ajuste orientado a codificacion agentica y contexto largo, entrenado mediante aprendizaje por refuerzo (reinforcement learning), segun las etiquetas y el pipeline declarados en el repositorio de Hugging Face. El nombre del modelo sugiere una escala de 594B parametros, pero el repositorio contiene unicamente pesos LoRA en formato safetensors con un tamano de 16,7 GB, por lo que la cifra de parametros del titulo no puede confirmarse con los datos disponibles.

La model card es extremadamente escueta: anuncia que los pesos fusionados (merged) llegaran "manana" y que habra una version sin censura, y presenta una tabla comparativa en la que el modelo aparece alternativamente como "Myra-300b" y se compara con migtissera/Tess-4.5-594B-A17B. Esa tabla mezcla configuraciones de ventana de contexto (256K frente a 1M) y denominaciones de tamano distintas, lo que impide tratar los resultados como una evaluacion homogenea.

El modelo es relevante como ejemplo de publicacion temprana y poco documentada: no hay licencia declarada, no se especifican idiomas, no se detalla el dataset de entrenamiento ni la receta de RL, y el numero de descargas es de 6. Para cualquier evaluacion seria conviene esperar a los pesos fusionados y a una model card completa, o bien reproducir el ajuste a partir del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre thinkingmachines/Inkling-2-Small; arquitectura del base no especificada) |
| Parametros totales | no disponible (el nombre indica 594B; la model card menciona "Myra-300b"; no verificable) |
| Parametros activos | no disponible (la referencia a Tess-4.5-594B-A17B sugiere un esquema MoE con 17B activos en el comparable, no en este modelo) |
| Longitud de contexto | no disponible como especificacion; la model card evalua con ventanas de hasta 256K y menciona prompts truncados por la mitad a partir de 190K tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors del adaptador LoRA) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft); se anuncia una version fusionada sin fecha confirmada |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base thinkingmachines/Inkling-2-Small ni sobre como se combina con el adaptador. El repositorio declara el uso de PEFT (LoRA) y un pipeline de reinforcement learning, con etiquetas que apuntan a codificacion agentica y contexto largo. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO u otro algoritmo de optimizacion por preferencias.

La unica innovacion tecnica mencionada de forma implicita es el manejo de contexto largo: la model card describe que en LongBench v2 el modelo "sirve hasta una ventana de 256K" y que los prompts de mas de 190K tokens se truncan por la mitad. No hay detalles sobre atencion, decodificacion especulativa ni estrategias de eficiencia. El tamano del repositorio (16,7 GB) es coherente con un adaptador LoRA de gran rango o con pesos parciales, no con un modelo completo de cientos de miles de millones de parametros en precision completa.

## Capacidades

- Generacion de texto y razonamiento: la model card menciona un parametro `reasoning_effort="xhigh"`, lo que sugiere modos de razonamiento extendido, aunque no se documenta su funcionamiento.
- Codificacion agentica: etiqueta explicita `agentic-coding`; la evaluacion en SWE-Bench Pro v2 Hard indica orientacion a tareas de ingenieria de software.
- Contexto largo: evaluado en LongBench v2 con ventanas de hasta 256K tokens.
- Tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: inferido de la etiqueta `agentic-coding`, sin documentacion adicional.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.
- Modo "thinking": no confirmado; no se mencionan etiquetas think en la informacion disponible.

## Casos de uso

- Revision de repositorios extensos: el modelo puede procesar ventanas de hasta 256K tokens, lo que permite cargar varios ficheros de un proyecto y responder preguntas sobre dependencias cruzadas sin trocear el contexto.
- Resolucion de issues en produccion: su evaluacion en SWE-Bench Pro v2 Hard sugiere uso en pipelines que reciben un issue, localizan el codigo relevante y proponen un parche, con validacion posterior en CI.
- Analisis de documentacion tecnica larga: informes, RFCs o especificaciones de decenas de miles de tokens pueden resumirse o consultarse de forma extractiva.
- Asistencia a agentes de terminal: combinado con un orquestador, puede encadenar pasos de lectura de ficheros, ejecucion de comandos y verificacion de resultados, aunque la ausencia de documentacion sobre tool calling exige validacion previa.
- Generacion de pruebas a partir de codigo existente: dado un modulo completo en contexto, puede proponer casos de prueba y detectar rutas no cubiertas.
- Exploracion de recuperacion aumentada sobre corpus largos: con prompts de hasta 190K tokens utiles, admite concatenar muchos fragmentos recuperados antes de generar la respuesta.

## Benchmarks y rendimiento

Datos extraidos de la model card. La comparacion mezcla configuraciones de contexto distintas y el propio modelo aparece nombrado como "Myra-300b", por lo que los resultados deben interpretarse con cautela.

| Benchmark | Tareas | Tess-4.5-594B-A17B | Myra (segun model card) |
|---|---|---|---|
| LongBench v2 (ventana <=256K) | 399 (Tess: 395 calificadas) | 69,90% | 71,93% (287/399) |
| LongBench v2 (completo) | 503 | 70,20% (tarjeta de 1M) | 70,78% (356/503) |
| SWE-Bench Pro v2 Hard | 51 | 88,24% (45/51; 4,07M tokens de salida) | 82,35% (42/51; 4,22M tokens de salida) |
| AA-LCR v1.1 | 100 | 85,00% | 82,00% (82/100) |

Ajustes declarados: `reasoning_effort="xhigh"`, `temperature=1.0`, `top_p=0.95`. El modelo supera al comparable en LongBench v2 pero queda por debajo en SWE-Bench Pro v2 Hard y en AA-LCR v1.1. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras evaluaciones estandar en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible. Depende del modelo base, que no esta especificado; el adaptador LoRA por si solo no permite estimar requisitos.
- GPU recomendadas: no disponible. Si el modelo base es de escala grande (cientos de miles de millones de parametros), requeriria multiples A100/H100; si es pequeno, podria ejecutarse en GPUs de consumo.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: al ser un adaptador PEFT, requeriria cargarse junto al modelo base mediante transformers + peft; no hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LongBench v2 | SWE-Bench Pro v2 Hard | Licencia |
|---|---|---|---|---|---|
| Myra-594B | no disponible (nombre sugiere 594B; model card menciona 300b) | hasta 256K en evaluacion | 71,93% (<=256K) | 82,35% | no disponible |
| migtissera/Tess-4.5-594B-A17B | 594B totales, 17B activos (segun nombre) | 1M (segun model card) | 69,90% (<=256K) / 70,20% (completo) | 88,24% | no disponible |
| thinkingmachines/Inkling-2-Small | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con alternativas fuera de las citadas en la propia model card.

## Limitaciones y advertencias

- Documentacion minima: no hay licencia, idiomas, arquitectura ni receta de entrenamiento, lo que impide evaluar su idoneidad para produccion.
- Inconsistencia en el nombre y el tamano: el repositorio se llama Myra-594B, la model card usa "Myra-300b" y no se aclara la relacion con el modelo base.
- Pesos fusionados no publicados: la model card anuncia su llegada "manana" sin confirmacion; solo existe el adaptador LoRA.
- Riesgo de alucinacion: inherente a los modelos generativos; sin evaluaciones de fidelidad no puede cuantificarse.
- Sesgos: no documentados.
- Contexto: aunque se evalua con ventanas de 256K, los prompts de mas de 190K tokens se truncan por la mitad, lo que degrada la recuperacion en documentos muy largos.
- Resultados de benchmark no homogeneos: la comparacion con Tess usa ventanas de contexto distintas (256K frente a 1M).
- Uso comercial: sin licencia declarada, no puede asumirse permiso de uso comercial.
- Madurez: 6 descargas y 2 likes en el momento de la consulta; sin senales de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Guilherme34/Myra-594B
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Modelo comparable citado: https://huggingface.co/migtissera/Tess-4.5-594B-A17B
