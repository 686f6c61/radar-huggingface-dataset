# Meridian21Lab/concept-tree-490m-126.9bt

## Resumen
concept-tree-490m-126.9bt es un modelo de lenguaje base de 0,49B parámetros (489.783.296 parámetros totales) desarrollado por Meridian21 Lab, entrenado desde cero sobre 127B tokens de datos públicos con un presupuesto declarado de aproximadamente 4.370 dólares. Su rasgo diferencial es la arquitectura `perceiver_ar` con un diseño propio de "árbol de conceptos" (concept tree): el texto se segmenta en bloques de 512 tokens, sobre los que se construyen resúmenes jerárquicos cada 4k tokens y un resumen global, de modo que para predecir cada token el modelo recorre únicamente la rama relevante y abre como máximo 512 tokens literales por paso.

El objetivo es resolver el cuello de botella de memoria y coste cuadrático de los transformers estándar en contextos muy largos: el autor reporta que 4M tokens caben en una RTX 3090 de 24 GB y 10M tokens en una GPU de 48 GB, frente a los 144 GB que requeriría SmolLM3-3B para 2M tokens o los aproximadamente 224 GB de Qwen3-0.6B-Base. Es relevante ahora porque demuestra recuperación de información plantada (needle) en textos de hasta 10M de tokens con un modelo entrenado solo con secuencias de hasta 256k, algo fuera del alcance de los modelos pequeños abiertos comparados.

Es un modelo base en inglés, sin ajuste conversacional, orientado a investigación y a tareas de continuación de texto y razonamiento sobre documentos muy extensos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceiver autoregresivo (`perceiver_ar`) con árbol de conceptos jerárquico; código de modelado propio (`custom_code`) |
| Parametros totales | 489.783.296 (≈0,49B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 10M tokens evaluados (entrenado con textos de hasta 256k tokens); 4M en 24 GB y 10M en 48 GB según el autor |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`, requiere `trust_remote_code` por `custom_code`) |

Otros datos del repositorio: tamaño del repo 2,0 GB; pipeline `text-generation`; creado el 2026-12-28 y actualizado el 2026-12-29; 73 descargas y 2 likes.

## Arquitectura y entrenamiento
El modelo sigue un esquema de atención con perceiver autoregresivo: el texto se corta en bloques de 512 tokens y se resume de forma jerárquica (un resumen cada 4k tokens y un resumen de todo el documento). Para generar el siguiente token, el modelo parte del nodo superior, desciende solo por la rama que mejor coincide, abre literalmente los tokens del mejor bloque coincidente (como máximo 512) y lee el resto de ramas como resúmenes, además de los dos últimos bloques en completo. El árbol no tiene pesos propios: el modelo aprende a usarlo durante el entrenamiento. La consecuencia práctica es que el coste por token crece lentamente con la longitud del texto, en lugar de linealmente con el tamaño de la caché KV.

El entrenamiento se hizo desde cero sobre 127B tokens de datos públicos, todos ellos datasets públicos de Hugging Face: mezclas de preentrenamiento como nvidia/Nemotron-CC-v2, HuggingFaceFW/fineweb-edu, HuggingFaceTB/dclm-edu, allenai/dolmino-mix-1124, allenai/dolma3.5_pool y varios subconjuntos de common-pile (libros, arXiv, documentación, prensa parlamentaria); datos matemáticos y de razonamiento como nvidia/OpenMathReasoning, nvidia/OpenMathInstruct-2, nvidia/Nemotron-CC-Math-v1 y open-thoughts/OpenThoughts3-1.2M; datos de código como common-pile/stackv2_edu_filtered, nvidia/OpenCodeInstruct y hkust-nlp/CodeIO-PyEdu-Reasoning; y datasets de tipo agéntico y de ingeniería de software como nvidia/Nemotron-SFT-Agentic-v4, nvidia/Nemotron-Agentic-v1, nvidia/When2Call, nvidia/Open-SWE-Traces y trayectorias SWE de Nebius. No se especifica en la información disponible la composición exacta por porcentajes, ni si se aplicaron fases de RLHF o DPO; el modelo se etiqueta explícitamente como base model. Los enlaces a papers incluidos en las etiquetas son arXiv:2504.06214 y arXiv:2407.04841.

## Capacidades
- Generación de texto autoregresiva en inglés como modelo base (continuación de texto, no instrucciones ni chat).
- Recuperación de información en textos muy largos (needle in a haystack): el autor reporta localización de un número de 7 dígitos plantado en 512k–2M tokens con todos los dígitos correctos, 50 de 56 dígitos a 4M y 24 de 28 a 10M.
- Razonamiento matemático de nivel escolar, con 42,2 % de exact match en GSM8K en configuración 8-shot.
- Modelado de lenguaje de propósito general, con perplejidad por byte de 1,789 en WikiText-2.
- Procesamiento eficiente de documentos de millones de tokens sin crecimiento cuadrático de memoria.
- No dispone de modo conversacional, ni de tool calling o function calling documentados, ni de capacidades de visión o audio en la información disponible.
- Multilingüismo limitado al inglés declarado.

## Casos de uso
- Búsqueda y recuperación sobre corpus masivos: dado un conjunto de libros, informes o expedientes que sume millones de tokens, se puede plantear una pregunta numérica o factual y localizar el pasaje relevante sin trocear el documento ni construir un índice externo, gracias al árbol de resúmenes.
- Análisis de documentación legal o parlamentaria extensa: el modelo puede procesar volúmenes completos de registros (el entrenamiento incluye uk_hansard_filtered y usgpo_filtered) y responder sobre detalles concretos dentro de millones de tokens cargados en una sola GPU.
- Investigación académica reproducible: al ser un modelo base con licencia Apache-2.0, código propio y datasets públicos trazables, sirve como banco de pruebas para estudiar atención subcuadrática y memoria jerárquica en modelos pequeños.
- Servicios de resumen y continuación sobre dossiers largos en hardware de consumo: con 4M tokens en una RTX 3090 de 24 GB, es viable desplegar prototipos de lectura de documentos completos en estaciones de trabajo sin clúster.
- Evaluación comparativa de mecanismos de contexto largo: el modelo permite reproducir experimentos de needle-in-a-haystack a longitudes de 512k, 2M, 4M y 10M con coste bajo, frente a alternativas que exigen cientos de GB de VRAM.
- Procesamiento por lotes de archivos de registro o telemetría en texto: la lectura de 2M tokens en 117 segundos en una GPU de 48 GB lo hace adecuado para tareas de extracción de cifras y patrones en volúmenes que un transformer estándar no podría mantener en memoria.
- Fine-tuning y distillation como base de partida: al ser base model y de 0,49B parámetros, puede adaptarse a tareas específicas de dominio en inglés con presupuestos reducidos.

## Benchmarks y rendimiento
Resultados declarados por el autor en el `model-index` de la model card (no verificados de forma independiente):

| Benchmark | Tarea | Metrica | Resultado | Nota del autor |
|---|---|---|---|---|
| GSM8K | Matemáticas escolares, 8-shot | exact match | 42,2 % | Por encima de Qwen2.5-0.5B (36,8 %, entrenado con 18T tokens) y Olmicro-810M (40,8 %, 1,6T); Qwen3-0.6B-Base obtiene 55,3 % con 284 veces más datos |
| RULER | Localización de datos en texto largo (5 tareas needle, 32k tokens) | accuracy | 90,2 % | Porcentaje de respuestas esperadas encontradas |
| WikiText-2 | Modelado de lenguaje | perplejidad por byte | 1,789 | Menor es mejor |

Datos de eficiencia y recuperación reportados en la model card:

| Escenario | Medida reportada |
|---|---|
| Lectura de 2M tokens en una GPU de 48 GB | 117 s (los modelos pequeños comparados: 163–1.108 s) |
| Lectura de 8M tokens | 12 minutos y 18 GB para mantener el texto (43 GB en el pico al responder) |
| Recuperación de número plantado a 512k–2M | Todos los dígitos correctos en cada texto |
| Recuperación a 4M | 50 de 56 dígitos |
| Recuperación a 10M | 24 de 28 dígitos (modelos comparados: ≈6 de 56, equivalente a azar) |
| Memoria para 2M tokens (comparación) | SmolLM3-3B: 144 GB; Qwen3-0.6B-Base: ≈224 GB |
| Coste de entrenamiento declarado | ≈4.370 dólares para 127B tokens |

## Requisitos de hardware
- VRAM para inferencia: según el autor, 4M tokens de contexto caben en una GPU de 24 GB (RTX 3090) y 10M tokens en una GPU de 48 GB; leer 8M tokens consume 18 GB para custodiar el texto y alcanza 43 GB en el pico durante la respuesta.
- GPU recomendadas: RTX 3090 (24 GB) para contextos de hasta 4M; GPUs de 48 GB (por ejemplo, A6000 o L40S de 48 GB) para 10M; A100 y H100 son compatibles pero no son necesarias según los datos publicados.
- Cabe en GPU de consumo: sí, en RTX 3090 para 4M tokens; los pesos son de ≈0,49B parámetros y el repositorio ocupa 2,0 GB, por lo que el peso del modelo no es el limitante, sino la estructura del árbol de contexto.
- Opciones de despliegue: el modelo usa `custom_code` con la librería `transformers`, por lo que requiere `trust_remote_code=True`. No hay información disponible sobre soporte en vLLM, llama.cpp, Ollama o TGI; la naturaleza de la arquitectura y la ausencia de conversiones a GGUF hacen previsible que no funcionen sin adaptación.
- Latencia y throughput: 2M tokens leídos en 117 segundos y 8M en 12 minutos en una GPU de 48 GB; no se publican métricas de tokens por segundo en generación corta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Notas |
|---|---|---|---|---|---|
| concept-tree-490m-126.9bt | 0,49B | Hasta 10M evaluados (4M en 24 GB) | 42,2 % (8-shot) | Apache-2.0 | 127B tokens de entrenamiento; recuperación exacta hasta 2M tokens |
| Qwen2.5-0.5B | ≈0,5B | 32k | 36,8 % | Apache-2.0 | Entrenado con 18T tokens; ≈224 GB de caché para 2M tokens |
| Qwen3-0.6B-Base | ≈0,6B | 32k | 55,3 % | Apache-2.0 | 284 veces más datos de entrenamiento que concept-tree |
| Olmicro-810M | ≈0,81B | 64k | 40,8 % (1,6T tokens) | no disponible en la información | 2M tokens leídos en 324 s |
| SmolLM3-3B | 3B | 64k nativo, 128k con YaRN | no disponible en la información | no disponible en la información | 144 GB de caché para 2M tokens |

En capacidad de contexto y memoria el modelo supera ampliamente a las alternativas pequeñas; en matemáticas queda por debajo de Qwen3-0.6B-Base, que usa tres órdenes de magnitud más de datos.

## Limitaciones y advertencias
- Es un modelo base: continúa texto y no está ajustado para instrucciones ni conversación; usarlo como asistente requerirá fine-tuning o prompts muy estructurados.
- Solo soporta inglés; no hay datos de rendimiento en otros idiomas.
- La recuperación en contextos extremos degrada: 50 de 56 dígitos a 4M y 24 de 28 a 10M, frente a recuperación perfecta hasta 2M.
- Fue entrenado con secuencias de hasta 256k tokens; el rendimiento a 4M–10M es extrapolación y el propio autor lo señala como resultado más allá de la longitud vista en entrenamiento.
- Riesgo de alucinación propio de un modelo de 0,49B con 127B tokens: el rendimiento en GSM8K (42,2 %) indica razonamiento aritmético limitado y probable sensibilidad al formato de la pregunta.
- Sesgos heredados de los datasets públicos de preentrenamiento (web, libros, código, prensa parlamentaria), no evaluados en la información disponible.
- La arquitectura `custom_code` obliga a confiar en código remoto al cargar el modelo con `trust_remote_code=True`; conviene revisar el código antes de usarlo en producción.
- Los benchmarks del `model-index` están marcados como no verificados y provienen del propio autor, sin reproducción independiente publicada.
- Licencia Apache-2.0: permite uso comercial, pero no se documentan cláusulas adicionales ni el detalle de licencias de cada dataset de entrenamiento.
- No hay soporte documentado de tool calling, agentes o cuantización, lo que limita su integración directa en pipelines de producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Meridian21Lab/concept-tree-490m-126.9bt
- Página del proyecto: https://ai.ksopyla.com/projects/concept-reasoning/
- Código: https://github.com/ksopyla/MrCogito/tree/dcb0d9be
- Evaluación completa: EVALUATION.md en el repositorio del modelo
- Papers referenciados en las etiquetas: arXiv:2504.06214 y arXiv:2407.04841 (https://arxiv.org/abs/2504.06214, https://arxiv.org/abs/2407.04841)
- Perfil del autor: https://huggingface.co/Meridian21Lab
