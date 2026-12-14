# Me-Daniel/ZAYA1.5-8B-Diffusion-GGUF

## Resumen

ZAYA1.5-8B-Diffusion es un modelo de lenguaje de arquitectura mixture-of-experts (MoE) desarrollado por Zyphra, con 8.840.069.624 parámetros totales de los cuales aproximadamente 1.300 millones están activos por token. Está entrenado específicamente para tareas de programación, uso de agentes y razonamiento, y se distribuye bajo licencia Apache 2.0. La versión aquí documentada es una cuantización GGUF creada por el usuario Me-Daniel, orientada a ejecución local con llama.cpp y optimizada para Apple Silicon y GPU de consumo.

El modelo destaca por su diseño MoE poco convencional: cada una de sus 40 capas combina un bloque de atención convolucional comprimida con 16 expertos, y enrutamiento de un solo experto por token (más una opción rara de omitir expertos). La cuantización GGUF de Me-Daniel introduce mejoras técnicas notables frente a cuantizaciones estándar: mantiene la atención en 8 bits (q y k a 6 bits en los archivos más pequeños) y compensa con menor precisión en las proyecciones descendentes de los expertos, logrando una divergencia KL hasta 3,3 veces menor que cuantizaciones estándar del mismo tamaño.

La relevancia actual reside en que resuelve un problema conocido de las cuantizaciones publicadas de ZAYA: la división incorrecta de las etiquetas de tool-call y tool-result por parte del convertidor de llama.cpp, que provocaba que el modelo leyera su propio historial de forma distinta a como fue entrenado en conversaciones multi-turno con herramientas. Esta versión corrige ese fallo y ofrece archivos de 3,7 a 6,5 GB aptos para Macs de 8 a 16 GB y GPU de 8 a 12 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con atención convolucional comprimida; 40 capas, 16 expertos por capa, enrutamiento top-1 por token |
| Parámetros totales | 8.840.069.624 |
| Parámetros activos | Aproximadamente 1.300 millones por token |
| Longitud de contexto | Hasta 64K tokens (32K y 64K documentados en memoria de carga); 8K en el archivo de 3,7 GB para Macs de 8 GB |
| Tipos de cuantización | Q5_K_M, Q4_K_M, IQ3_M, IQ3_XXS (con atención Q8_0; q/k a Q6_K en los archivos de 4,2 y 3,7 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con imatrix y compatibilidad con endpoints |

## Arquitectura y entrenamiento

ZAYA1.5-8B-Diffusion emplea una arquitectura MoE de 40 capas en la que cada capa consta de un bloque de atención convolucional comprimida seguido de 16 expertos. A diferencia de la mayoría de modelos MoE, ZAYA enruta cada token a un único experto por capa, con una rara 17.ª opción para omitir los expertos en ese token. El modelo está entrenado para programación, trabajo con agentes y razonamiento, e incluye un modo de pensamiento (etiquetas think) activado en la generación de referencia.

Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada. La cuantización GGUF de Me-Daniel se construyó con un enfoque de asignación de bits por componente: atención en Q8_0 en todas las capas, proyecciones descendentes de expertos en Q5_K o Q4_K según el archivo, gate/up en Q6_K o Q5_K, embeddings y cabeza de salida compartida en Q6_K, y routers en F32. Cada cambio de precisión se valoró en términos de KL por byte sobre las propias respuestas del modelo. Además, la versión corrige el bug de llama.cpp que fragmentaba las etiquetas de tool-call y tool-result (issue #34689, PR #34690).

## Capacidades

- Generación de texto en inglés con modo de pensamiento (etiquetas think) activado por defecto en el chat template.
- Razonamiento matemático: el modelo obtiene resultados competitivos en GSM8K según la evaluación incluida en la model card.
- Programación y trabajo con código, uno de los dominios de entrenamiento declarados.
- Tool calling y function calling, con soporte corregido para conversaciones multi-turno con herramientas.
- Uso en agentes y razonamiento multi-paso.
- Capacidades conversacionales multi-turno.
- No se documentan capacidades de visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Asistente de programación local en Mac: el archivo Q4_K_M de 5,6 GB cabe en Macs de 16 GB y GPU de 8 GB, permitiendo autocompletado, explicación de código y generación de funciones sin conexión a la nube.
- Agentes con tool calling en producción: la corrección de las etiquetas de tool-call y tool-result permite integrar el modelo en pipelines de agentes multi-turno donde el modelo debe interpretar correctamente su propio historial de llamadas a herramientas.
- Atención al cliente automatizada: con ventana de hasta 64K tokens (32K con 8,4 GB en el archivo de 6,5 GB), el modelo puede gestionar conversaciones largas con contexto extenso y seguimiento de estado.
- Razonamiento matemático asistido: el modo de pensamiento y el rendimiento en GSM8K lo hacen adecuado para resolución de problemas paso a paso en entornos educativos o de análisis.
- Despliegue en portátiles Apple Silicon: los archivos de 3,7 y 4,2 GB están diseñados para Macs de 8 y 12 GB respectivamente, con contexto de hasta 8K en el caso más pequeño, habilitando inferencia local en hardware muy limitado.
- Evaluación y experimentación con cuantizaciones: el repositorio documenta metodología de medición de KL sobre respuestas propias del modelo, útil para investigadores que comparan técnicas de cuantización.
- Servidor local con llama.cpp: los comandos `llama-server -hf` permiten levantar un endpoint compatible con la API de chat directamente desde Hugging Face.

## Benchmarks y rendimiento

La model card incluye una evaluación de GSM8K con 100 preguntas reservadas, con respuestas permitidas hasta 6.144 tokens y modo de pensamiento activado:

| Modelo / archivo | GSM8K (100 preguntas) |
|---|---|
| BF16 (original) | 86 |
| 6,5G Q5_K_M | 87 |
| 5,6G Q4_K_M | 86 |
| 4,2G IQ3_M | 87 |
| 3,7G IQ3_XXS | 88 |
| Q4_K_M (Zyphra) | 84 |
| IQ3_M (mradermacher i1) | 83 |

La model card advierte que 100 preguntas no permiten separar estadísticamente estos resultados. También se reporta la divergencia KL respecto a BF16 sobre 128 chats reservados generados por el propio modelo:

| Archivo | Tamaño | KL a BF16 | Comparación | KL comparación | Diferencia |
|---|---|---|---|---|---|
| 6,5G Q5_K_M | 6,5 GB | 0,042 | Q5_K_M (Zyphra), 6,5 GB | 0,097 | 63% menor KL |
| 5,6G Q4_K_M | 5,6 GB | 0,071 | Q4_K_M (Zyphra), 5,6 GB | 0,237 | 72% menor KL |
| 5,6G Q4_K_M | 5,6 GB | 0,071 | Q4_K_M (mradermacher i1), 5,6 GB | 0,340 | 71% menor KL |
| 4,2G IQ3_M | 4,2 GB | 0,362 | IQ3_M (mradermacher i1), 4,2 GB | 0,584 | 43% menor KL |
| 3,7G IQ3_XXS | 3,7 GB | 0,498 | IQ3_XXS (mradermacher i1), 4,2 GB | 1,049 | 60% menor KL |

Como referencia de escala, un Q8_0 de los mismos pesos (9,5 GB) se sitúa en KL 0,017. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada en carga: 8,4 GB (32K) / 9,8 GB (64K) para el archivo de 6,5 GB; 7,5 / 8,9 GB para el de 5,6 GB; 6,1 / 7,5 GB para el de 4,2 GB; 5,6 / 7,0 GB para el de 3,7 GB (4,6 GB con contexto de 8K).
- GPU recomendadas: el archivo de 6,5 GB apunta a GPU de 12 GB; el de 5,6 GB a GPU de 8 GB; los de 4,2 y 3,7 GB también a GPU de 8 GB.
- Apple Silicon: 16 GB para los archivos de 6,5 y 5,6 GB; 12 GB para el de 4,2 GB; 8 GB para el de 3,7 GB (hasta 8K de contexto).
- Opciones de despliegue: llama.cpp (llama-server con `-hf`), compatible con Metal en Apple Silicon y con endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion GGUF (este) | 8,84B totales / ~1,3B activos | Hasta 64K | Apache 2.0 | GGUF en Hugging Face |
| ZAYA1.5-8B-Diffusion (original, Zyphra) | 8,84B totales / ~1,3B activos | Hasta 64K | Apache 2.0 | Pesos originales en Hugging Face |
| Cuantizaciones Q4_K_M / IQ3_M de mradermacher i1 | 8,84B totales / ~1,3B activos | Hasta 64K | Apache 2.0 | GGUF en Hugging Face |

La comparativa de rendimiento se limita a las métricas de KL y GSM8K reportadas en la model card; no se dispone de comparaciones con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan capacidades multilingües.
- En texto web genérico el modelo se comporta cerca de adivinar (perplejidad en miles según la model card), por lo que su uso está pensado para conversación y tareas estructuradas, no para modelado de lenguaje general.
- Riesgo de alucinación inherente a modelos de este tamaño; no se documentan mitigaciones específicas.
- La evaluación GSM8K con 100 preguntas no es estadísticamente concluyente para diferenciar cuantizaciones.
- El archivo de 3,7 GB limita el contexto a 8K en Macs de 8 GB.
- La cuantización corrige un bug de llama.cpp (issue #34689) que afecta a otras cuantizaciones publicadas; usar versiones antiguas del convertidor puede reintroducir el problema de tool calling.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni sesgos conocidos específicos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria amplia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Me-Daniel/ZAYA1.5-8B-Diffusion-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Issue de llama.cpp sobre tool calling: https://github.com/ggml-org/llama.cpp/issues/34689
- Pull request con la corrección: https://github.com/ggml-org/llama.cpp/pull/34690
