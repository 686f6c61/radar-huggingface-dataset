# microtensor-io/MT-Parse-1

## Resumen

MT-Parse-1 es un modelo multimodal de 4,66 B de parámetros desarrollado por Microtensor que convierte una imagen de página (documento escaneado, PDF renderizado, formulario o gráfico) en Markdown limpio, con las tablas representadas en HTML. Está afinado sobre Qwen3.5-4B y se distribuye en safetensors con 9,3 GB en el repositorio, pensado para servir con vLLM y consumirse mediante una API compatible con OpenAI.

El modelo ganó la arena `doc_parse-4b-general`, la primera competición de la serie Microtensor Document Intelligence en Bittensor Subnet 129, con 20 participantes inscritos y 10 puntuados, y superó un examen de 100 páginas no publicadas. Su propuesta es especializar un backbone pequeño de 4B en una única tarea (parseo de documentos) en lugar de competir en capacidades generales, lo que reduce los requisitos de hardware: el propio autor lo ejecutó en una sola RTX 4090 de 24 GB.

Es relevante ahora porque buena parte de los pipelines de extracción documental dependen de modelos grandes o de servicios cerrados; un modelo de 4B con mejoras medibles en tablas (65,5 frente a 39,4 en ParseBench-2) y una tasa de texto inventado del 4,9 % frente al 10,1 % del modelo base ofrece una alternativa autoalojable y de bajo coste, aunque con restricciones de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-4B; familia `qwen3_5` en transformers |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la ficha; se recomienda `--max-model-len 16384` al servir con vLLM |
| Tipos de cuantizacion | No disponible; el autor publica y recomienda bf16 (9,32 GB) |
| Idiomas soportados | No disponible en los metadatos del Hub; la documentación y los ejemplos del repositorio están en inglés |
| Licencia | `other`, nombre de licencia `microtensor`: todos los derechos reservados (el modelo base Qwen3.5-4B es Apache 2.0) |
| Formato de pesos | safetensors (librería transformers; compatible con vLLM) |

## Arquitectura y entrenamiento

MT-Parse-1 es un ajuste fino del modelo Qwen3.5-4B, que procesa imagen y texto y produce texto. La tarea está acotada a la conversión de una página a Markdown: el orden de lectura se preserva, los encabezados se marcan por nivel, las tablas salen en HTML (incluidas celdas combinadas), las casillas de formulario como `[x]` y `[ ]`, y los gráficos devuelven título y texto junto con una tabla de valores en algunos casos. Cabeceras, pies de página y números de página se emiten como comentarios HTML, separados del cuerpo principal. El modelo expone un modo de razonamiento interno controlable mediante la etiqueta `enable_thinking` del chat template, que el autor desactiva en el ejemplo de inferencia.

El entrenamiento lo realizó el minero ganador (UID 239) de la arena `doc_parse-4b-general` usando el conjunto público de Microtensor `microtensor-io/doc-parse-4b-general`, ampliado con páginas que contienen gráficos. No se han publicado el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO. El protocolo de evaluación es igual de austero: 100 páginas no publicadas como examen de la arena, además de ParseBench-2 y olmOCR-bench, ambas medidas con vLLM 0.32.0, bf16, páginas de 1.280 px en el lado largo, temperatura 0, hasta 8.192 tokens de salida y sin postprocesado.

## Capacidades

- Conversión de página completa a Markdown con orden de lectura preservado y jerarquía de encabezados.
- Extracción de tablas como HTML, con soporte de celdas combinadas.
- Reconocimiento de formularios y casillas de verificación en notación `[x]` / `[ ]`.
- Descripción de gráficos: título, texto visible y, en determinados gráficos, una tabla de valores.
- Separación de cabeceras, pies y numeración de página como comentarios HTML.
- Capacidad multilingüe: no documentada; no hay datos sobre idiomas soportados.
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles (el modelo está especializado en una única tarea por página).
- Modo de razonamiento interno (thinking) controlable mediante la etiqueta `enable_thinking`.
- Integración servida con vLLM mediante API compatible con OpenAI (`endpoints_compatible`).

## Casos de uso

- Digitalización de archivos administrativos: el modelo convierte páginas escaneadas de expedientes, informes y registros en Markdown con la estructura original, lo que facilita indexar el contenido en sistemas de búsqueda o RAG sin perder tablas ni encabezados.
- Extracción de tablas de informes financieros y estadísticos: con comportamiento específico para tablas HTML (65,5 en ParseBench-2 y 85,6 en la categoría de tablas de olmOCR-bench), el modelo es adecuado para pipelines que necesitan trasladar datos tabulares a estructuras procesables.
- Procesamiento de formularios en papel: las casillas de formulario salen como `[x]` y `[ ]`, lo que permite automatizar la captura de formularios impresos y su posterior validación contra bases de datos.
- Ingesta de informes con gráficos para análisis: aunque el modelo no debe usarse para leer cifras que no aparecen impresas en el gráfico, sí devuelve el título, el texto que lo rodea y, en algunos casos, la tabla de valores cuando está presente.
- Autoalojamiento en infraestructura propia: un repositorio de 9,3 GB que cabe en una RTX 4090 de 24 GB permite montar un servicio de extracción documental dentro de la red corporativa, sin enviar documentos a terceros.
- Evaluación y filtrado de calidad documental a escala: al emitir Markdown consistente y separar cabeceras y pies, sirve para generar corpus de texto a partir de carpetas de PDF ya renderizados y clasificar posteriormente por estructura.
- Participación en el ecosistema Bittensor: el modelo está publicado por el minero que ganó la arena `doc_parse-4b-general` en la subred 129, por lo que puede usarse como referencia o punto de partida para participantes del certamen.

## Benchmarks y rendimiento

| Test | Qwen3.5-4B | MT-Parse-1 |
|---|---|---|
| ParseBench-2, global | 40,0 | **52,1** |
| ParseBench-2, visual grounding | 0 | 0 |
| ParseBench-2, texto | 64,7 | **69,8** |
| ParseBench-2, formato | 65,4 | **78,2** |
| ParseBench-2, formularios | 69,0 | **78,8** |
| ParseBench-2, tablas | 39,4 | **65,5** |
| ParseBench-2, gráficos | 1,7 | **20,1** |
| olmOCR-bench, global | **62,5** | 57,2 |
| olmOCR-bench, tablas | 44,5 | **85,6** |
| olmOCR-bench, arXiv math | **67,3** | 11,9 |
| Texto inventado en ParseBench-2 (menor es mejor) | 10,1 % | **4,9 %** |

Ajustes declarados por el autor: vLLM 0.32.0, bf16, páginas de 1.280 px, temperatura 0, como máximo 8.192 tokens de salida y sin postprocesado; ambos modelos usaron el prompt de la arena. La puntuación global de ParseBench-2 incluye cajas delimitadoras, que ninguno de los dos modelos dibuja. No se han publicado resultados en MMLU, HumanEval, GSM8K ni en otras pruebas generalistas.

## Requisitos de hardware

- Inferencia en bf16: el autor indica 9,32 GB de pesos y confirma ejecución en una sola RTX 4090 de 24 GB, con imágenes de 1.280 px y hasta 8.192 tokens de salida.
- VRAM estimada fuera del dato del autor: no disponible; no se publican cifras para cuantizaciones GGUF o AWQ.
- GPU recomendadas: la única configuración documentada es una RTX 4090 de 24 GB; no se mencionan A100, H100 ni precios ni rendimientos por gama.
- GPU de consumo: el modelo cabe en una tarjeta de 24 GB según el propio autor; no hay datos sobre tarjetas de 8, 12 o 16 GB.
- Opciones de despliegue: vLLM es la vía recomendada y documentada (`vllm serve microtensor-io/MT-Parse-1 --dtype bfloat16 --max-model-len 16384`), con API compatible con OpenAI; no se documentan instrucciones para llama.cpp, Ollama, TGI ni otras.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documental | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MT-Parse-1 | 4,66 B | No disponible (16k recomendado al servir) | ParseBench-2 global 52,1; tablas 65,5; olmOCR-bench global 57,2 | Todos los derechos reservados (Microtensor) | Hugging Face, safetensors |
| Qwen3.5-4B (base) | ≈4 B | No disponible | ParseBench-2 global 40,0; tablas 39,4; olmOCR-bench global 62,5 | Apache 2.0 | Hugging Face |
| MT-Parse-2 | No disponible | No disponible | No disponible | No disponible | Hugging Face (recomendado por el autor para matemáticas) |

No hay datos publicados para comparar MT-Parse-1 con otros modelos especializados en parseo documental (por ejemplo, VLMs de propósito general de tamaño similar), más allá del modelo base y de la referencia del propio autor a MT-Parse-2.

## Limitaciones y advertencias

- Riesgo de alucinación: el modelo inventa texto en el 4,9 % de los casos en ParseBench-2 (el base Qwen3.5-4B, 10,1 %). El autor recomienda verificar los valores importantes contra la página antes de confiar en ellos.
- Gráficos sin cifras impresas: no deben usarse los números que el modelo escriba en esa situación.
- Matemáticas: la mayoría de las ecuaciones salen como texto plano, no como LaTeX; el propio autor remite a MT-Parse-2 para uso matemático. En la categoría arXiv math de olmOCR-bench cae a 11,9 frente a 67,3 del base, lo que indica un deterioro fuerte en esa competencia.
- Puntuación global en olmOCR-bench inferior a la del base (57,2 frente a 62,5): el ajuste mejora tablas y formato pero empeora en math y en la puntuación general de esa suite.
- Tablas muy largas: pueden alcanzar el límite de 8.192 tokens de salida; si la salida se corta, hay que dividir la página.
- Una sola página por petición, con 1.280 px en el lado largo; no hay documentación sobre documentos multipágina.
- Idiomas: sin datos en la ficha; la documentación y los ejemplos están en inglés.
- Visual grounding: 0 puntos tanto en el base como en MT-Parse-1; el modelo no dibuja cajas delimitadoras.
- Licencia: todos los derechos reservados; debe revisarse antes de cualquier uso comercial, a diferencia del modelo base Apache 2.0.
- Modelo recién publicado (28 de diciembre de 2026) con 0 descargas y 0 «likes» en el Hub: no existe evidencia de terceros independiente.
- No hay datos sobre cuantizaciones alternativas, tool calling ni contexto real distinto del configurado al servir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/microtensor-io/MT-Parse-1
- Blog de presentación: https://www.microtensor.cloud/blog/introducing-mt-parse-1
- Conjunto de evaluación: https://huggingface.co/datasets/microtensor-io/mt-parse-1-eval
- Conjunto de entrenamiento: https://huggingface.co/datasets/microtensor-io/doc-parse-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- MT-Parse-2 (recomendado para matemáticas): https://huggingface.co/microtensor-io/MT-Parse-2
