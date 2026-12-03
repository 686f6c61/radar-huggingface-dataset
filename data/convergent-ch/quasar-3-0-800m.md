# Convergent-ch/Quasar-3.0-800M

## Resumen

Quasar 3.0-800M es un modelo de lenguaje conversacional en inglés desarrollado por Convergent, un laboratorio que entrena modelos pequeños desde cero. Se trata del mayor modelo de la familia Quasar y el primero de sus versiones entrenado íntegramente por Convergent: a diferencia de Quasar 1.0 y 1.3, que partían de modelos base de terceros, Quasar 3.0 arranca de inicialización aleatoria con un script de entrenamiento propio y un tokenizador BPE de 32.768 tokens heredado de Zynthos-1.

El modelo sigue la arquitectura decoder de estilo Llama (30 capas, dimensión oculta 1536, 24 cabezas de atención con 8 cabezas KV, SwiGLU de 4096 y RoPE), con 805,4 millones de parámetros reales y embeddings de entrada y salida atados (las herramientas que cuentan la matriz de salida por separado reportan unos 856M). Su ventana de contexto es de 2.048 tokens, una cifra muy limitada para los estándares actuales, y está pensado para despliegue en hardware modesto.

La relevancia de este modelo reside en su planteamiento: un modelo de menos de mil millones de parámetros entrenado con solo 3.440 millones de tokens sobre FineWeb-Edu y afinado para chat, matemáticas paso a paso, razonamiento, código y uso de la herramienta de búsqueda web. Su licencia Apache 2.0 y su huella de memoria (unos 1 GB en cuantización Q8_0) lo hacen accesible para entornos con recursos muy limitados, aunque sus resultados en tareas complejas son modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder de estilo Llama: 30 capas, hidden size 1536, 24 cabezas / 8 cabezas KV, SwiGLU 4096, RoPE |
| Parametros totales | 805.400.064 (embeddings atados; ~856M si se cuenta la matriz de salida por separado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | GGUF Q8_0 (911 MB); pesos originales en bf16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder de estilo Llama con 30 capas, dimensión oculta de 1536, 24 cabezas de atención con 8 cabezas KV (GQA), FFN SwiGLU de 4096 y embeddings rotatorios (RoPE). El tokenizador es un BPE propio de Convergent, entrenado originalmente para Zynthos-1, con un vocabulario de 32.768 tokens. La ventana de contexto es de 2.048 tokens.

El preentrenamiento se realizó desde inicialización aleatoria sobre una muestra de 10.000 millones de tokens de FineWeb-Edu (sample-10BT), de la que se consumieron 3.440 millones de tokens en 6.555 pasos de 524.288 tokens cada uno. Se usó una tasa de aprendizaje de 4e-4 con warmup de 500 pasos, fase constante y decaimiento lineal hasta el 10 % en el último 20 % de los pasos, en bf16 con pesos maestros en fp32 y AdamW, sobre una NVIDIA B200 en Modal durante unas 6,7 horas a unos 146.000 tokens por segundo. La pérdida de validación sobre texto retenido de FineWeb-Edu bajó de 4,353 (paso 500) a 2,780 al final. El ajuste fino conversacional entrenó todos los pesos (sin LoRA) durante 2 épocas en 30 minutos sobre una B200: 214.070 ejemplos y 95,6 millones de tokens por época (57,7 millones efectivos), con tasa 5e-5 y decaimiento coseno, calculando la pérdida solo sobre las respuestas del propio modelo. La pérdida de validación en la mezcla pasó de 2,381 a 1,219.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat propia.
- Razonamiento aritmético paso a paso (sumas, restas, productos, secuencias, ordenaciones, días de la semana, conteo de letras, unidades, edades y decimales).
- Generación de código en Python, JavaScript, C++, C y HTML, con tareas sintéticas de instrucción.
- Uso de herramientas (tool calling): el modelo está registrado como modelo de herramientas en Ollama y emite llamadas a `web_search` cuando se le ofrece esa herramienta.
- Respuesta directa a preguntas factuales cortas (entrenado con datos de NQ-Open).
- Razonamiento multi-paso en problemas de lógica y secuencias.
- Identidad y persona propias (6.120 ejemplos de entrenamiento).
- Capacidades multilingües: solo inglés.
- No dispone de modo de razonamiento explícito con etiquetas think, visión ni audio.

## Casos de uso

- Asistente conversacional ligero en local: con 2.048 tokens de contexto y unos 1 GB en Q8_0, puede gestionar diálogos multi-turno breves en dispositivos con poca memoria (Raspberry Pi, portátiles antiguos, contenedores pequeños).
- Tutor de aritmética paso a paso: el ajuste sintético con 40.000 ejemplos de aritmética le permite mostrar el desarrollo de operaciones sencillas; útil en aplicaciones educativas de refuerzo donde el proceso importa más que la exactitud final.
- Generación de fragmentos HTML: entrenado con tareas de HTML, produce 30 de 30 snippets con estructura válida en las pruebas del autor; adecuado para prototipado rápido de plantillas o maquetación básica.
- Agente de búsqueda web en Ollama: al ofrecerle la herramienta `web_search`, responde preguntas factuales emitiendo primero una llamada con la consulta y luego contestando a partir de los resultados (20 de 20 en las pruebas del autor).
- Clasificación y respuesta a preguntas factuales cortas: útil como componente de pipelines de extracción de respuestas sobre documentos breves, dado su entrenamiento con NQ-Open.
- Generación de código de apoyo en entornos con restricciones de hardware: puede integrarse en editores o scripts de automatización para completar funciones sencillas en Python, JavaScript o C, aunque su tasa de acierto en pruebas es baja (12 de 50 tareas Python).
- Despliegue en CI/CD como modelo de pruebas: su pequeño tamaño permite usarlo en tests automatizados de pipelines de inferencia (vLLM, TGI, llama.cpp) sin consumir recursos de GPU dedicada.

## Benchmarks y rendimiento

ConvergentBench 3.0 (benchmark propio del autor, mejor de 10 ejecuciones):

| Categoría | Quasar 3.0 | Andromeda-1 (246M) | Zynthos-1 (246M) |
|---|---:|---:|---:|
| QA | 46,2 % | 34,0 % | 32,0 % |
| QA (bonus) | 48,2 % | 30,0 % | 34,0 % |
| Knowledge Work | 23,1 % | 21,8 % | 25,4 % |
| Knowledge Work (bonus) | 26,3 % | 16,8 % | 21,9 % |
| Agentic Coding | 9,7 % | 7,1 % | 0,0 % (1 ejecución) |
| Agentic Coding (bonus) | 24,5 % | 21,6 % | 0,0 % (1 ejecución) |
| Math | 11,6 % | 11,1 % | 6,3 % |
| Math (bonus) | 10,6 % | 9,0 % | 5,9 % |
| Humanity's Current Exam | 2,8 % | 1,9 % | 1,8 % |
| HTML Coding | 3,3 % | 1,7 % | 1,2 % |

Pruebas de Convergent sobre problemas nuevos (no presentes en el entrenamiento):

| Prueba | Quasar 3.0 | Andromeda-1 | Zynthos-1 |
|---|---:|---:|---:|
| Aritmética, 420 problemas (línea de respuesta exacta) | 51,9 % | 86,9 % | 0 % |
| Aritmética fuera del rango de entrenamiento (sumas de 5 dígitos, productos de 3x3 dígitos), 40 problemas | 0 / 40 | 25 / 40 | - |
| Razonamiento, 100 problemas | 92 | 78 | 0 |
| Snippets HTML con estructura válida | 30 / 30 | 30 / 30 | 0 / 30 |
| Tareas Python que pasan sus tests | 12 / 50 | 17 / 50 | 0 / 50 |
| Tareas Python con nombres de función nunca vistos en entrenamiento | 2 / 20 | 0 / 20 | 0 / 20 |
| Llamada a búsqueda web con consulta, 20 preguntas factuales | 20 / 20 | 20 / 20 | 0 / 20 |
| Aritmética respondida directamente aunque se ofreciera búsqueda | 10 / 10 | 10 / 10 | - |

El autor advierte de una alta varianza entre ejecuciones: por ejemplo, Knowledge Work osciló entre 1,8 % y 23,1 %. Una ejecución única con temperatura 0 dio QA 44,0 %, QA (bonus) 40,0 %, Knowledge Work 21,4 %, Knowledge Work (bonus) 18,8 %, Agentic Coding 6,7 %, Agentic Coding (bonus) 8,0 %, Math 7,0 %, Math (bonus) 4,0 %, Humanity's Current Exam 0,66 % y HTML Coding 1,2 %.

## Requisitos de hardware

- RAM mínima: 4 GB (el modelo Q8_0 necesita aproximadamente 1 GB); recomendado 8 GB o más.
- Disco: unos 1 GB solo con el GGUF; 3 GB con el repositorio completo.
- GPU: no requiere GPU; cualquier GPU con 2 GB o más de VRAM es suficiente.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 2 GB o más (RTX 3060 Ti, RTX 4060, GTX 1650, entre otras).
- Velocidad medida: unos 280 tokens por segundo en una RTX 3060 Ti con GGUF Q8_0 en Ollama.
- Opciones de despliegue: Ollama (con Modelfile incluido que carga el GGUF, la plantilla de chat, el formato de tool calling y los ajustes de muestreo, con `repeat_penalty 1.0`), transformers con safetensors, llama.cpp y TGI (compatible con text-generation-inference y endpoints).
- Latencia y throughput en CPU: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---:|---:|---|---|---|
| Quasar 3.0-800M | 805M (856M contando salida) | 2.048 | Apache 2.0 | Inglés | Hugging Face, GGUF, Ollama |
| Andromeda-1 | 246M | No disponible | No disponible | No disponible | Referenciado en la model card |
| Zynthos-1 | 246M | No disponible | No disponible | No disponible | Referenciado en la model card |

Los dos modelos de referencia son creaciones del mismo autor y aparecen únicamente como comparadores en sus benchmarks; no se dispone de sus fichas técnicas completas. Frente a ellos, Quasar 3.0 tiene más parámetros y mejores resultados en QA, Knowledge Work (bonus), Agentic Coding, Math y HTML Coding, pero pierde claramente en aritmética exacta (51,9 % frente a 86,9 % de Andromeda-1) y en tareas Python (12/50 frente a 17/50). No se dispone de comparaciones con modelos externos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (2.048 tokens): limita conversaciones largas, análisis de documentos extensos y razonamiento con mucho historial.
- Solo inglés: no soporta otros idiomas de forma fiable.
- Alta varianza en los resultados entre ejecuciones: el propio autor documenta oscilaciones de más de 20 puntos porcentuales en algunas categorías, lo que desaconseja su uso en producción sin validación repetida.
- Razonamiento aritmético frágil fuera del rango de entrenamiento: 0 de 40 en sumas de 5 dígitos y productos de 3x3 dígitos; no generaliza a operaciones mayores que las vistas.
- Bajo rendimiento en código: 12 de 50 tareas Python superadas y 2 de 20 con nombres de función no vistos; no apto para generación de código en producción sin revisión humana.
- Riesgo de alucinación: al ser un modelo pequeño entrenado con 3.440 millones de tokens, su conocimiento factual es limitado; el uso de la herramienta de búsqueda web mitiga parcialmente este problema, pero no lo elimina.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; al entrenarse sobre FineWeb-Edu y datos sintéticos, puede heredar sesgos del corpus web.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar la model card para conocer los términos exactos.
- Advertencia de producción: el modelo está pensado como experimento de modelo pequeño; para tareas críticas se recomienda combinarlo con verificación externa y no confiar en sus respuestas sin supervisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Quasar-3.0-800M
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de ajuste conversacional: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Repositorio de Ollama (referencia de despliegue): https://ollama.com
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
