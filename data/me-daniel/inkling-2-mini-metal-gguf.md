# Me-Daniel/Inkling-2-Mini-Metal-GGUF

## Resumen

Inkling-2-Mini-Metal-GGUF es un repositorio de cuantizaciones GGUF del modelo Inkling 2 Mini, desarrollado originalmente por Thinking Machines. El modelo base es un mixture-of-experts con una arquitectura de bucle ("inkling2_loop"): las capas 6 a 17 se ejecutan tres veces sobre los mismos pesos de expertos. Con 26.070.387.712 parámetros de pesos completos, el modelo está orientado a tareas conversacionales y de imagen-texto (pipeline `image-text-to-text`).

El autor, Me-Daniel, publica tres ficheros GGUF cuantizados de 11,66 GB, 8,88 GB y 7,76 GB, destinados a llama.cpp en Apple Silicon (Metal) y NVIDIA (CUDA), usando solo tipos GGUF estándar. El objetivo es permitir la ejecución en equipos de 10-24 GB de memoria unificada o VRAM, con un método de cuantización que mide el coste por capa, refina el redondeo de 22 de las 24 matrices gate/up de expertos y mantiene las down projections de los expertos de las capas 0-19 en NVFP4 copiadas bit a bit del modelo original.

Es relevante ahora porque incluye una extensión multimodal (visión) añadida el 26 de diciembre y una cuantización IQ1_S de 7,8 GB para GPUs de 10 GB presentada el 29 de diciembre, con pruebas de drift (KL) frente a cuantizaciones de Unsloth sobre texto de código, Wikipedia y papers de arXiv.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts con bucle (layers 6 a 17 ejecutadas 3 veces sobre los mismos pesos de expertos) |
| Parametros totales | 26.070.387.712 |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (configuracion recomendada `-c 16384`) |
| Tipos de cuantizacion | IQ3_XXS (11,66 GB), IQ2_XXS (8,88 GB), IQ1_S (7,76 GB); expert down projections de capas 0-19 en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors en el modelo base |
| Modalidades | Texto e imagen (con mmproj Q8_0 de 0,35 GB) |
| Extras | `imatrix`, `endpoints_compatible`, `conversational` |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts con una innovación estructural: un bucle que ejecuta las capas 6 a 17 tres veces reutilizando los mismos pesos de expertos, lo que incrementa la profundidad efectiva sin aumentar el número de parámetros. Los pesos completos suman 26.070.387.712 parámetros. Las expert down projections de las capas 0 a 19 se mantienen en NVFP4, el formato original, copiadas bit a bit del modelo base. Detalles sobre datos de entrenamiento, tokens, composición del dataset y uso de RLHF/DPO no están disponibles en la información proporcionada.

La cuantización se realizó en dos pasos documentados por el autor: (1) una asignación de bits basada en el coste medido de reducir cada parte del modelo, incluido el núcleo en bucle, y (2) un refinador que, para 22 de las 24 matrices gate/up de expertos, elige los códigos que minimizan la diferencia de salida de la capa sobre texto real (Wikipedia, chats, prosa, Python y Rust). El autor atribuye estas dos ideas al trabajo de DASLab del IST Austria, citando el teorema de linealidad (arXiv:2411.17525) y el redondeo con realimentación de error de GPTQ (arXiv:2210.17323).

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento aritmético de nivel escolar: 30/30 problemas de matemáticas de primaria correctos en la sanity check del fichero de 11,6 GB en el README; el fichero de 7,8 GB resuelve "cerca de 96,5% de 200 problemas" y el de 8,9 GB el 96,0% según el README.
- Comprensión de imágenes: lectura de capturas de pantalla, gráficos de barras y fotos, con el componente `mmproj-Inkling-2-Mini-Q8_0.gguf`.
- Tool calling / function calling: 5/5 llamadas válidas en la sanity check del 11,6 GB, aunque el autor señala explícitamente que es su punto débil.
- Recuperación de hechos en contexto largo: dato localizado con 16.000 tokens de relleno por detrás.
- Estabilidad: sin bucles de repetición en 10 respuestas largas.
- Capacidad multilingüe: no se específica en la información disponible (la evaluación KL incluye Wikipedia en alemán e inglés).

## Casos de uso

- **Asistente local en Mac de 16 GB:** ejecutando el fichero de 8,9 GB con `llama-server -np 1 -ub 256`, el modelo cabe en 10,8 GB de los 11,45 GB que macOS asigna a la GPU por defecto, permitiendo un asistente conversacional privado sin conexión.
- **Análisis de capturas de pantalla y gráficos:** con el componente `mmproj` (0,35 GB), el modelo lee valores de gráficos de barras con error de ±1 sobre escala hasta 80 y extrae datos de capturas de pantalla, útil para extracción automática de datos de informes.
- **Generación de código con contexto medio:** los resultados KL sobre código Python (0,01283) y JavaScript (0,01016) indican que la cuantización conserva bien la adherencia del modelo original en tareas de código; sirve en pipelines de revisión o generación de parches con 16K de contexto.
- **Despliegue en gestor de APIs compatibles con OpenAI:** el tag `endpoints_compatible` y el uso de `llama-server --jinja` permiten sustituir llamadas a API en herramientas existentes en un equipo de escritorio con GPU de 10-12 GB.
- **Procesamiento de documentos técnicos en local:** los datos de drift sobre papers de arXiv y Wikipedia (KL 0,01774 y 0,02068) respaldan su uso para resumir o responder preguntas sobre documentación técnica sin salir del equipo.
- **Aplicaciones con tool calling ligero:** aun siendo su punto débil, las 5/5 llamadas válidas en la sanity check indican que funciona para flujos simples de un solo paso donde las herramientas aceptan argumentos simples; no es recomendable para cadenas complejas de agentes sin validación adicional.
- **Evaluación y experimentación con arquitecturas en bucle:** investigadores que quieran estudiar modelos MoE con reutilización de capas pueden ejecutar el modelo íntegro en hardware de consumo sin necesidad de clúster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor proporciona una evaluación de divergencia KL frente al modelo original en cinco dominios (código Python, código JavaScript, Wikipedia en alemán, Wikipedia en inglés y papers de arXiv), donde menos es mejor:

| Dominio (KL en texto de test) | Este fichero | Unsloth UD-IQ3_XXS | Diferencia |
|---|---|---|---|
| Código Python | 0,01283 | 0,01415 | 12,4% menor |
| Código JavaScript | 0,01016 | 0,01076 | 6,0% menor |
| Wikipedia alemana | 0,02436 | 0,02599 | 6,2% menor |
| Wikipedia inglesa | 0,02068 | 0,02328 | 10,5% menor |
| Papers de matemáticas (arXiv) | 0,01774 | 0,01764 | 1,3% mayor |

- Global: 6,9% menos de drift (IC 95% 4,8% a 9,1%) frente a la cuantización de Unsloth; 7,9% menos frente a los pesos exactos del original (IC 95% 5,5% a 10,2%).
- La diferencia en matemáticas queda dentro del ruido estadístico según el autor.
- Sanity checks del fichero de 11,6 GB: 30/30 problemas aritméticos correctos, 5/5 llamadas de herramienta válidas, recuperación de un hecho a 16K tokens de contexto, sin bucles de repetición en 10 respuestas largas.
- Pruebas de visión con el fichero de 8,9 GB en un Mac de 48 GB: lectura correcta de valores en captura de pantalla, error ±1 en gráfico de barras (escala hasta 80), descripción correcta de una foto pero con errores en los carteles. El fichero de 11,6 GB no se probó con imágenes.

## Requisitos de hardware

| Equipo | Fichero | Memoria con contexto 16K | Con imágenes |
|---|---|---|---|
| Mac, 24 GB o más | 11,6G | unos 14,9 GB | unos 15,4 GB |
| Mac, 16 GB | 8,9G con `-np 1 -ub 256` | 10,8 GB de los 11,45 GB asignados a la GPU | 11,2 GB |
| NVIDIA, 16 GB o más | 11,6G | unos 15,4 GB (estimación) | unos 15,9 GB (estimación) |
| NVIDIA, 12 GB | 8,9G con `-np 1 -ub 256` | ~11,3 GB (estimación); cerrar otras apps, usar `-c 8192` si no cabe | ~11,7 GB (estimación), justo |
| NVIDIA, 10 GB | 7,8G con `-np 1 -ub 256` | ~10,2 GB de los 10,7 GB de la tarjeta (calculado, no probado); cerrar otras apps | demasiado ajustado |

- El componente de visión consume 0,5 GB de memoria GPU adicional, independientemente del fichero; con el fichero de 11,6 GB se recomienda un equipo con 24 GB o más.
- La ejecución del modelo en Mac requiere llama.cpp b12672 o superior para las down projections NVFP4.
- Despliegue: `llama.cpp` (binarios `llama-server`/`llama-cli`); el tag `endpoints_compatible` indica compatibilidad con endpoints tipo OpenAI.
- Throughput y latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Peso | Formato | Cuantización | Drift KL (media) | Licencia | Referencia |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Metal 11,6G (este repo) | 11,66 GB | GGUF | IQ3_XXS | 6,9% menor que Unsloth | Apache-2.0 | README |
| Unsloth UD-IQ3_XXS de Inkling 2 Mini | ~mismo tamaño (11,6 GB) | GGUF | UD-IQ3_XXS | referencia | Apache-2.0 (heredada) | README |
| Inkling 2 Mini original (8-bit) | no disponible | NVFP4 + pesos | sin cuantizar | referencia exacta | Apache-2.0 | README |
| Inkling-2-Mini-Metal 7,8G | 7,76 GB | GGUF | IQ1_S | 2,7% menos drift que Unsloth UD-IQ1_S según el README | Apache-2.0 | README |

No se dispone de comparativas frente a modelos de otra familia con el mismo tamaño o tarea en la información proporcionada.

## Limitaciones y advertencias

- El tool calling es el punto débil declarado del modelo; las pruebas internas solo validan llamadas simples (5/5 válidas en una sanity check).
- La visión no se probó con el fichero de 11,6 GB; con el de 8,9 GB describió una foto correctamente pero leyó mal los carteles de señalización.
- La cuantización IQ1_S de 7,8 GB solo tiene cálculo de memoria estimado para GPUs de 10 GB, no prueba real.
- Las pruebas de visión requieren descargar el componente `mmproj` aparte; sin él, el modelo solo procesa texto.
- Licencia Apache-2.0, sin restricciones comerciales conocidas; no obstante, el modelo base es de Thinking Machines y las atribuciones deben conservarse.
- Los datos de evaluación KL provienen del propio autor y no de benchmarks de terceros; no se han publicado resultados MMLU, HumanEval o GSM8K.
- No hay información sobre sesgos del modelo, composición del dataset de entrenamiento, idiomas soportados oficialmente ni riesgos de alucinación documentados.
- La lectura de valores en gráficos de barras muestra error de ±1 en una escala de 80, por lo que no es fiable para extracción numérica precisa en contexto de visión.
- El rendimiento (latencia y tokens por segundo) no está documentado.

## Enlaces

- Repository en Hugging Face: https://huggingface.co/Me-Daniel/Inkling-2-Mini-Metal-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Componente de visión: https://huggingface.co/Me-Daniel/Inkling-2-Mini-Metal-GGUF/blob/main/vision/mmproj-Inkling-2-Mini-Q8_0.gguf
- Paper línea de investigación del teorema de linealidad (DASLab): https://arxiv.org/abs/2411.17525
- Paper de GPTQ (DASLab): https://arxiv.org/abs/2210.17323
- Repositorio de DASLab en Hugging Face: https://huggingface.co/ISTA-DASLab
