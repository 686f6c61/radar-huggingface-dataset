# Me-Daniel/Bienenelfe-Mini-GGUF

## Resumen

Bienenelfe-Mini GGUF es una cuantización en formato GGUF del modelo Aleph-Alpha/Bienenelfe-Mini, un modelo de mezcla de expertos (MoE) de 11.900 millones de parámetros totales con 650 millones activos por token, desarrollado por Aleph-Alpha y optimizado para alemán e inglés. La cuantización la publica el usuario Me-Daniel con el objetivo explícito de que el modelo quepa en Macs con 8 GB de memoria unificada, un nicho tradicionalmente excluido de los modelos de esta escala.

El trabajo destaca por su metodología de cuantización: en lugar de aplicar una receta estándar, el autor asigna bits de forma selectiva (atención y experto compartido en Q8_0, expertos enrutados entre IQ2_S e IQ3_S según la capa) y emplea una matriz de importancia calibrada en inglés y alemán, código, llamadas a herramientas y conversaciones. El resultado son dos ficheros de 4,99 GB y 5,36 GB que, según las mediciones del autor, logran una divergencia KL hasta un 63% menor que la cuantización estándar IQ3_XXS de tamaño similar.

Es relevante ahora porque demuestra que con asignación selectiva de precisión y calibración multilingüe se puede llevar un MoE de casi 12.000 millones de parámetros a hardware de consumo de gama baja sin degradar sustancialmente la distribución de salida. No obstante, el modelo base está declarado por Aleph-Alpha como destinado a investigación y experimentación, no a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer con atención de ventana deslizante en 40 de 50 capas; arquitectura `bienenelfe1` en llama.cpp |
| Parametros totales | 11.924.513.024 (11,9 mil millones) |
| Parametros activos | 650 millones por token |
| Longitud de contexto | Hasta 128K o más en 16 GB de memoria (el autor indica que 11,4 GB dejan espacio para más de 128K); en 8 GB cabe a 8K y 32K |
| Tipos de cuantizacion | IQ3_XS (4,99 GB), IQ3_M (5,36 GB); componentes internos en Q8_0, Q6_K, IQ2_S, IQ3_XXS, IQ3_S y MXFP4 |
| Idiomas soportados | Alemán (de), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 50 capas, de las cuales 40 emplean atención de ventana deslizante. Solo tiene 2 cabezas KV, lo que mantiene el coste de la caché KV muy bajo: aproximadamente 0,33 GB por cada 32K tokens adicionales. De los 11,9 mil millones de parámetros totales, solo 650 millones se activan por token, lo que explica su velocidad de inferencia en hardware modesto.

La cuantización sigue tres estrategias. Primero, concentra precisión donde más importa: atención, experto compartido y embeddings se mantienen en Q8_0 (o Q6_K en el fichero de 5,0 GB), mientras que los expertos enrutados asumen la mayor compresión (IQ2_S en capas 0-24, IQ3_XXS en 25-44 e IQ3_S en 45-49 para el fichero de 5,4 GB). Segundo, las proyecciones down de los expertos usan MXFP4 (4,25 bits) con un codificador propio que elige la escala de cada bloque minimizando el error ponderado por importancia; los bloques siguen siendo MXFP4 estándar y los carga llama.cpp sin modificaciones. Tercero, la matriz de importancia se calibró con texto en inglés y alemán, código, llamadas a herramientas y chats renderizados con la plantilla del propio modelo; routers y normas quedan sin cuantizar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional en alemán e inglés.
- Razonamiento con esfuerzo configurable mediante la plantilla de chat (`reasoning_effort`: `none`, `low`, `medium`, `high`; por defecto `high`), que emplea etiquetas think.
- Llamadas a herramientas (tool calling) a través de la plantilla Jinja, con soporte para `--jinja` en llama-server.
- Conversaciones multi-turno y chats con historial de herramientas, incluidos en el conjunto de calibración.
- Generación de código, evaluada en el conjunto de calibración y en las pruebas de divergencia KL.
- Procesamiento de contexto largo gracias a la atención de ventana deslizante y a la reducida caché KV.
- No se mencionan capacidades de visión, audio ni otros modos multimodales.

## Casos de uso

- Asistente conversacional local en Macs de 8 GB: el fichero de 4,99 GB ocupa 5,3 GB de memoria GPU a 8K de contexto, dejando margen para el sistema; adecuado para prototipos de chat en alemán e inglés sin conexión.
- Procesamiento de documentos largos en equipos de 16 GB: con más de 128K de contexto disponibles y una caché KV que crece solo 0,33 GB por 32K tokens, se pueden resumir o extraer datos de informes extensos en una sola pasada.
- Agentes con llamadas a herramientas en local: la plantilla soporta tool calling y el autor verificó que ninguno de los 24 prompts de prueba generó una llamada malformada; útil para automatizaciones domésticas o de laboratorio.
- Generación de código asistida en entornos con recursos limitados: el conjunto de calibración incluye código y la divergencia KL en ese dominio es de 0,067 (fichero de 5,4 GB), lo que permite autocompletado y explicación de fragmentos sin GPU dedicada.
- Investigación sobre cuantización: los ficheros sirven como caso de estudio reproducible de asignación selectiva de bits y calibración multilingüe, con mediciones de KL publicadas por conjunto de texto.
- Evaluación comparativa de modelos MoE pequeños: permite probar el comportamiento de un MoE de 11,9B con 0,65B activos en hardware de consumo antes de escalar a despliegues mayores.
- Filtrado y clasificación de texto bilingüe alemán-inglés en pipelines ligeros, aprovechando el bajo coste por token del modelo.

## Benchmarks y rendimiento

El autor no publica benchmarks de tareas (MMLU, HumanEval, GSM8K). Los datos disponibles son mediciones de divergencia KL respecto a los pesos BF16 originales (menor es mejor), con 16 fragmentos de 2.048 tokens por conjunto de texto, medidas el 12 de diciembre de 2026 con llama.cpp b13186:

| Conjunto de texto | 5,0G (4,99 GB) | 5,4G (5,36 GB) | IQ3_XXS (5,37 GB) | IQ4_XS (6,57 GB) |
|---|---|---|---|---|
| Wikipedia en inglés | 0,077 | 0,059 | 0,171 | 0,070 |
| Wikipedia en alemán | 0,086 | 0,063 | 0,156 | 0,074 |
| Código | 0,083 | 0,067 | 0,153 | 0,072 |
| Prosa (libros) | 0,074 | 0,056 | 0,159 | 0,066 |
| Chats con tool calls | 0,210 | 0,197 | 0,329 | 0,211 |

El ratio de KL por fragmento frente al IQ3_XXS es de 0,37 (intervalo del 95%: 0,35-0,39) para el fichero de 5,4 GB y de 0,50 (0,47-0,52) para el de 5,0 GB; ambos son menores en 79 de 80 fragmentos. Frente al IQ4_XS, que pesa 1,2 GB más, el ratio del fichero de 5,4 GB es de 0,84 (0,81-0,88). En una prueba de no regresión con 24 prompts (inglés, alemán y tool calls, decodificación greedy), el fichero de 5,4 GB coincidió con la respuesta final del original en 21 casos, el de 5,0 GB en 16 y el IQ3_XXS en 15.

En cuanto a velocidad, el fichero de 5,4 GB alcanza 103 tokens/s de generación y 2.700 tokens/s de procesamiento de prompt en un M5 Pro con 48 GB; el IQ3_XXS genera a 114 tokens/s, un 10% más rápido.

## Requisitos de hardware

- VRAM/memoria GPU estimada: 5,3 GB a 8K de contexto y 5,6 GB a 32K para el fichero de 5,0 GB; 5,6 GB y 5,9 GB respectivamente para el de 5,4 GB (sumas de buffers de llama.cpp con flash attention y caché KV en F16).
- Macs de 8 GB: macOS reserva unos 5,7 GB a la GPU; el fichero de 5,0 GB cabe a 8K con unos 0,4 GB de margen y sigue cabiendo a 32K; el de 5,4 GB cabe a 8K con unos 0,1 GB de margen.
- Macs de 16 GB: los 11,4 GB disponibles permiten superar los 128K de contexto con cualquiera de los dos ficheros.
- GPU dedicadas: no se proporcionan datos específicos para A100, H100 o RTX 4090; el fichero de 5 GB debería caber en cualquier GPU con 6 GB o más de VRAM, pero no hay mediciones publicadas.
- Despliegue: llama.cpp versión b13186 o superior (la que reconoce la arquitectura `bienenelfe1`), mediante llama-server con `--jinja`. No se mencionan vLLM, TGI ni Ollama.
- Comando de ejemplo: `llama-server -hf Me-Daniel/Bienenelfe-Mini-GGUF --jinja --temp 1.0 --top-p 0.99 --top-k 128`; añadir `:IQ3_M` al nombre del repositorio para cargar el fichero de 5,4 GB.
- Throughput medido: 103 tokens/s de generación y 2.700 tokens/s de prompt en M5 Pro (48 GB) con el fichero de 5,4 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Bienenelfe-Mini GGUF (5,4 GB) | 11,9B | 0,65B | >128K en 16 GB | Apache 2.0 | GGUF | KL de 0,059-0,197 según conjunto |
| Bienenelfe-Mini IQ3_XXS (Aleph-Alpha) | 11,9B | 0,65B | >128K en 16 GB | Apache 2.0 | GGUF | 5,37 GB; KL de 0,153-0,329 |
| Bienenelfe-Mini IQ4_XS (Aleph-Alpha) | 11,9B | 0,65B | >128K en 16 GB | Apache 2.0 | GGUF | 6,57 GB; KL de 0,066-0,211 |
| Bienenelfe-Mini BF16 (original) | 11,9B | 0,65B | >128K en 16 GB | Apache 2.0 | safetensors | Referencia de calidad |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Aleph-Alpha declara que Bienenelfe-Mini está pensado para investigación y experimentación, no para despliegue ni uso en producción; esta restricción se aplica también a estas cuantizaciones.
- La divergencia KL mide la cercanía al modelo original, no la precisión en tareas; la prueba de 24 prompts es una comprobación de no regresión, no un benchmark.
- En los chats con tool calls, la plantilla puntúa los tokens especiales como texto plano (limitación de llama-perplexity), de modo que los valores absolutos de KL son más altos que en el resto de conjuntos; la comparación entre ficheros sigue siendo válida.
- Solo se cubren alemán e inglés; no hay soporte declarado para otras lenguas.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible, pero son inherentes a un modelo base de esta escala sin garantías de alineación para producción.
- Requiere llama.cpp b13186 o superior; versiones anteriores no reconocen la arquitectura `bienenelfe1`.
- El fichero de 5,4 GB en un Mac de 8 GB deja solo unos 0,1 GB de margen a 8K de contexto, lo que puede provocar problemas si el sistema reclama memoria adicional.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero la recomendación del autor del modelo base de no usarlo en producción debe tenerse en cuenta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Bienenelfe-Mini-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
