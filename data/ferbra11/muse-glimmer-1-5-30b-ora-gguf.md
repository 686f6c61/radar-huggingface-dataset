# FerBra11/Muse-Glimmer-1.5-30B-Ora-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Ora-GGUF es una cuantización en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B, publicada por FerBra11 con pesos preparados para su uso en llama.cpp. La model card atribuye la cuantización a Ora Computing y describe dos variantes: una de 3,1 bits por peso (10,74 GB) y otra de 2,5 bits por peso v2 (8,88 GB), ambas derivadas de los 55,71 GB de pesos BF16 del modelo original.

El modelo base cubre las tareas de razonamiento, uso de herramientas y generación de código, con capacidad de entrada de imágenes y texto (pipeline image-text-to-text). El repositorio pesa 21,5 GB y agrupa los artefactos de las dos cuantizaciones; el codificador de visión es un archivo separado que no se incluye en este repositorio.

Su relevancia inmediata para desarrolladores es la reducción de requisitos de memoria: la variante de 3,1 bpw mantiene, según la model card, una retención media del 100,1 % sobre ocho benchmarks del original, y la de 2,5 bpw retiene un 98,9 %, lo que permite ejecutar un modelo de aproximadamente 27,9 mil millones de parámetros en hardware de consumo o en GPU de gama media con llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base es multimodal image-text-to-text; la arquitectura interna no se detalla) |
| Parámetros totales | 27.854.794.240 (pesos metadatos del Hub; la model card indica 27,9 B para el modelo de lenguaje) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF 3,1 bpw (3,08 bpw reales) y 2,5 bpw v2 (2,55 bpw reales) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el original está en BF16 |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo base en la información disponible. La pipeline declarada es image-text-to-text, lo que implica que el sistema completo combina un modelo de lenguaje de 27,9 B parámetros con un codificador de visión externo que se distribuye como archivo aparte. Los parámetros del codificador de visión no están indicados.

Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La cuantización de Ora Computing utiliza un esquema de precisión mixta que, según la model card, alcanza 3,08 bits por peso en la variante de 3,1 bpw y 2,55 en la de 2,5 bpw, con una reducción de tamaño de hasta 6 veces respecto al BF16. La variante 2,5 bpw corresponde a una revisión v2 que, según el autor, iguala al modelo original en codificación agéntica de horizonte largo.

## Capacidades

- Generación de texto y razonamiento multi-paso, incluyendo un modo de razonamiento explícito (etiquetas think) según las etiquetas del repositorio.
- Generación y reparación de código, con resultados destacados en MBPP+ y LiveCodeBench v6.
- Resolución de problemas matemáticos y de ciencias (AIME26 y GPQA Diamond).
- Uso de herramientas y llamadas a funciones (tool calling), evaluado en BFCL en escenarios de un turno y multi-turno.
- Comportamiento agéntico en entornos de terminal y de desarrollo (Terminal-Bench 2.1, DeepSWE v1.1).
- Capacidad de entrada de imágenes junto a texto (pipeline image-text-to-text), siempre que se cargue por separado el codificador de visión.
- Conversación multi-turno y seguimiento de instrucciones (etiqueta conversational, IFEval).

## Casos de uso

- Agentes de codificación en local: la variante 2,5 bpw permite ejecutar un agente que edita repositorios y ejecuta comandos en un portátil con 16 GB de VRAM o con CPU, manteniendo el 98,9 % de la precisión media del BF16 según la model card.
- Asistentes de herramientas integrados en servicios: con un 78,7-78,9 en BFCL single-turn y 63,8 en multi-turn, es apto para orquestar APIs mediante function calling en entornos con memoria restringida.
- Resolución de problemas STEM en notebooks: AIME26 por encima de 95 y GPQA Diamond cerca de 87 permiten usar el modelo para tutoría matemática y verificación de razonamientos científicos sin conexión.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede extraerse información de capturas de pantalla o diagramas cargando el codificador de visión y el GGUF cuantizado en el mismo proceso de llama.cpp.
- Generación de código en pipelines de CI: el modelo puede revisar parches y proponer correcciones ejecutando llama.cpp en runners sin GPU dedicada, gracias a la reducción a 8,88-10,74 GB.
- Atención al cliente con flujos de herramienta: el rendimiento en tau2-bench retail (83,6-85,3) lo hace adecuado para agentes conversacionales que consultan pedidos o catálogo mediante llamadas a funciones.
- Evaluación comparativa de cuantizaciones: el repositorio sirve para probar en llama.cpp el equilibrio entre tamaño y precisión frente a las cuantizaciones de Unsloth e ISTA-DASLab.

## Benchmarks y rendimiento

Puntuaciones en porcentaje; mayor es mejor. Datos tomados de la model card.

| Benchmark | Original BF16 | Unsloth UD-IQ2_XXS | ISTA GSQ-RCO IQ2_XS | Ora 3,1bpw | Ora 2,5bpw v2 |
|---|---|---|---|---|---|
| Tamaño | 55,71 GB | 10,74 GB | 10,99 GB | 10,74 GB | 8,88 GB |
| IFEval (prompt-level strict) | 89,5 | 90,4 | 88,5 | 91,1 | 91,1 |
| MBPP+ (pass@1) | 94,2 | 92,6 | 90,7 | 94,2 | 92,1 |
| AIME26 (avg@8) | 97,9 | 97,1 | 94,2 | 97,5 | 95,4 |
| GPQA Diamond (avg@8) | 90,1 | 89,7 | 87,3 | 88,5 | 86,9 |
| LiveCodeBench v6 (avg@4) | 89,6 | 90,4 | 88,7 | 90,1 | 90,0 |
| tau2-bench retail (avg@4) | 86,8 | 84,4 | 84,0 | 85,3 | 83,6 |
| BFCL single-turn | 79,1 | 79,7 | 77,4 | 78,7 | 78,9 |
| BFCL multi-turn | 62,1 | 60,1 | 62,4 | 63,8 | No disponible (el dato queda cortado en la información proporcionada) |

Según la model card, la retención media es del 100,1 % para la variante 3,1 bpw y del 98,9 % para la 2,5 bpw v2. Además, la variante 2,5 bpw v2 obtiene un 74,2 % en Terminal-Bench 2.1 y un 68,1 % en DeepSWE v1.1, igualando al original BF16 en codificación agéntica de horizonte largo según el autor. No se publican resultados propios del codificador de visión ni latencias.

## Requisitos de hardware

- VRAM estimada: 10,74 GB de pesos para la variante 3,1 bpw y 8,88 GB para la 2,5 bpw v2, más el codificador de visión (archivo externo), la caché KV y el contexto. Con contexto largo, el consumo real puede superar esos valores.
- GPU recomendadas: GPU con 16 GB o más de VRAM para la variante 3,1 bpw con contexto amplio (RTX 4080, RTX 4090, L40S, A100, H100). La variante 2,5 bpw puede ejecutarse en GPU de 12 GB con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con holgura, y en RTX 4070 Ti o 4080 con contexto contenido; la variante 2,5 bpw es la opción para equipos de 12-16 GB. También es viable en CPU con memoria RAM suficiente, dado el formato GGUF.
- Opciones de despliegue: llama.cpp (formato nativo), y servidores compatibles con GGUF como Ollama o LM Studio. Los servidores de alto rendimiento como vLLM o TGI no son el destino de este repositorio GGUF; para ellos habría que usar los pesos originales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Retención media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (original) | BF16 | 55,71 GB | 100 % | apache-2.0 (según el repositorio) | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B-Ora 3,1bpw | GGUF | 10,74 GB | 100,1 % | apache-2.0 | Este repositorio |
| Muse-Glimmer-1.5-30B-Ora 2,5bpw v2 | GGUF | 8,88 GB | 98,9 % | apache-2.0 | Este repositorio |
| Unsloth UD-IQ2_XXS | GGUF | 10,74 GB | No disponible (puntuaciones por benchmark en la tabla anterior) | No disponible | unsloth/Muse-Glimmer-1.5-30B-GGUF |
| ISTA-DASLab GSQ-RCO IQ2_XS | GGUF | 10,99 GB | No disponible (puntuaciones por benchmark en la tabla anterior) | No disponible | ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF |

La comparativa se limita a variantes del mismo modelo base, porque la información disponible no incluye modelos de otros desarrolladores con los que contrastarlo.

## Limitaciones y advertencias

- El codificador de visión no está incluido en el repositorio; sin ese archivo separado no hay capacidad de entrada de imágenes.
- La model card advierte de que una retención superior al 100 % en la variante 3,1 bpw es ruido de medición, no una mejora real sobre el original.
- Los idiomas soportados no están documentados, por lo que el comportamiento multilingüe es incierto.
- No se especifica la longitud de contexto; el uso con ventanas largas puede degradar la precisión y aumentar la memoria de la caché KV.
- Como todo modelo de lenguaje, existe riesgo de alucinación, especialmente en tareas abiertas y en contextos poco representados; los benchmarks no eliminan ese riesgo en producción.
- Las cuantizaciones de 2,5 bpw introducen pérdidas medibles en GPQA Diamond (86,9 frente a 90,1) y AIME26 (95,4 frente a 97,9); para tareas sensibles a la precisión conviene usar la variante 3,1 bpw o los pesos BF16.
- La licencia declarada en el repositorio es apache-2.0, pero no se detallan condiciones adicionales del modelo base ni del codificador de visión; conviene verificar la licencia de cada artefacto antes de uso comercial.
- El repositorio tiene 0 descargas y 0 me gusta en la información proporcionada, y fue creado el mismo día de la consulta: no hay validación comunitaria ni informes independientes de calidad.
- No hay datos de latencia ni de throughput publicados; el rendimiento en producción debe medirse localmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FerBra11/Muse-Glimmer-1.5-30B-Ora-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantización de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Cuantización de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Web de Ora Computing: https://www.oracomputing.com/en
- Blog de Ora Computing: https://www.oracomputing.com/en/blog
- Contacto de Ora Computing: https://www.oracomputing.com/en/contact
