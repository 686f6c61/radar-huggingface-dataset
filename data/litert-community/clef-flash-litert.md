# litert-community/clef-flash-LiteRT

## Resumen

Clef-Flash para LiteRT es una conversión comunitaria del modelo de decisión `Cloudflare/clef-flash` al formato LiteRT/TFLite, orientada a ejecutarse en entornos de escritorio a través de la API CompiledModel de ai-edge-litert. El modelo original, desarrollado por Cloudflare, es un modelo de decisión post-entrenado a partir de `Qwen/Qwen3.5-9B`: no genera texto, sino que lee un estado (texto, JSON, imágenes o vídeo) y responde preguntas tipadas sobre él, devolviendo la probabilidad de cada opción mediante una cabeza conjunta (joint head).

La conversión la mantiene el usuario `litert-community` con litert-torch 0.9.4 y ai-edge-litert 2.2.0. El repositorio contiene cinco grafos de fila (row graphs) para peticiones de hasta 256, 512, 1.024, 2.048 y 4.096 tokens, dos torres de visión (tiles de 256 px y 448 px), el tokenizador, las tablas de embeddings y la cabeza conjunta. Cada grafo de fila ronda los 13,8 GB de pesos en float16, lo que sitúa al modelo fuera del alcance de teléfonos y lo restringe a escritorio.

Es relevante porque muestra un patrón poco habitual: un modelo grande (~9B) convertido a un runtime ligero, ejecutado en hardware de consumo (Apple M4 Max con Metal) y verificado contra la implementación de referencia en float32 con coincidencia total de la opción más probable (545 de 545 preguntas no cercanas a empate). El modelo no decodifica: cada petición es un único prefill, lo que simplifica el despliegue y acota la latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (derivado de Qwen3.5-9B) con cabeza conjunta de clasificación; conversión a LiteRT/TFLite |
| Parametros totales | ~9B (modelo base Qwen3.5-9B); pesos por grafo de fila ~13,8 GB en float16 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | hasta 4.096 tokens (grafos de 256, 512, 1.024, 2.048 y 4.096) |
| Tipos de cuantizacion | float16 en pesos de grafos y torres de visión; float32 en ejecución (Metal); embeddings en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (grafos LiteRT) y safetensors (tablas de embeddings y cabeza conjunta) |

## Arquitectura y entrenamiento

El modelo original es un modelo de decisión post-entrenado desde `Qwen/Qwen3.5-9B`. En lugar de generar tokens, recibe un estado (texto, un valor JSON, imágenes o vídeo) y un conjunto de preguntas tipadas: `noul` (sí/no), `choice` (elección entre opciones nombradas) y `score` (puntuación ordenada). Una cabeza conjunta lee los estados ocultos finales de toda la petición y puntúa simultáneamente todas las opciones de todas las preguntas, devolviendo probabilidades por opción. La interfaz sigue el formato `systemone()` del proveedor: estado y preguntas de entrada, respuestas tipadas y recuento de tokens de salida.

La conversión a LiteRT separa el cómputo en piezas: los grafos de fila reciben los embeddings de los tokens y las tablas rotatorias, y devuelven los estados ocultos tras la normalización final en cada posición; dos torres de visión convierten una imagen leída en un tile cuadrado de 256 px o 448 px en 64 o 196 filas de embeddings de imagen. Un host en Python construye los tokens, escribe los embeddings, calcula las posiciones, selecciona el grafo y ejecuta la cabeza conjunta. No hay decodificación autoregresiva: cada petición es un único prefill. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo original.

## Capacidades

- Clasificación y decisión tipada: responde preguntas `noul` (sí/no), `choice` (selección entre opciones) y `score` (puntuación ordenada) con probabilidades por opción.
- Procesamiento de estado multimodal: acepta texto, valores JSON, imágenes (tiles de 256 px o 448 px) y vídeo como estado de entrada.
- Cabeza conjunta: puntúa todas las opciones de todas las preguntas en una sola pasada sobre los estados ocultos finales.
- No genera texto: la salida son respuestas tipadas y un recuento de tokens, sin decodificación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo está diseñado como clasificador de decisión, no como agente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidad especial: ejecución en escritorio vía LiteRT CompiledModel con Metal; verificación de paridad con la referencia en float32.

## Casos de uso

- Verificación visual de estado: leer una imagen (por ejemplo, un reloj de pared) y responder preguntas tipadas sobre ella con probabilidades, como en el ejemplo del repositorio (hora mostrada, posición de la aguja, claridad de lectura). Es adecuado porque combina torre de visión y cabeza conjunta en una sola pasada.
- Clasificación de documentos JSON: dado un valor JSON como estado, responder preguntas `noul` o `choice` sobre campos y valores, útil para validación de esquemas o enrutamiento de datos.
- Moderación y triaje de contenido: plantear preguntas de sí/no sobre texto o imágenes para decidir si un contenido requiere revisión, aprovechando las probabilidades por opción como medida de confianza.
- Etiquetado asistido con puntuación ordenada: usar preguntas `score` para asignar grados (por ejemplo, claridad, severidad o calidad) sobre texto o imágenes, con leyenda de niveles devuelta por el modelo.
- Decisión sobre vídeo: analizar fotogramas o secuencias como estado y responder preguntas tipadas para tareas de inspección o seguimiento, gracias al soporte de vídeo del modelo original.
- Evaluación de calidad en pipelines de datos: puntuar muestras de texto o pares imagen-texto con preguntas `score` para filtrar o priorizar datos antes de entrenamiento.
- Prototipado en escritorio con Apple Silicon: ejecutar el modelo localmente en un Mac con Metal para experimentar con decisiones tipadas sin depender de servicios en la nube, dado el soporte de LiteRT y el host de ejemplo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los datos de rendimiento medidos son de latencia y paridad, no de calidad:

| Medicion | Valor |
|---|---|
| Petición de 236 tokens (Apple M4 Max, Metal, float32) | 360,7 ms de mediana |
| Petición de 1.007 tokens (Apple M4 Max, Metal, float32) | 1.346,9 ms de mediana |
| Prefill del grafo de 1.024 tokens (Apple M4 Max, Metal, float32) | 1.308,5 ms de mediana |
| Paridad con referencia float32 en CPU (preguntas no cercanas a empate) | 545 de 545 |
| Paridad con referencia en empates cercanos | 5 de 5 en 243 ejecuciones |
| Diferencia máxima de probabilidad (texto) | 1,08e-5 |
| Diferencia máxima de probabilidad (con imagen) | 1,65e-3 |

## Requisitos de hardware

- VRAM/memoria estimada: cada grafo de fila ocupa ~13,8 GB en float16; las torres de visión ~908 MB cada una; las tablas de embeddings ~2 GB cada una. En total, el repositorio pesa 75,5 GB.
- GPU recomendadas: no se han medido GPUs en Linux o Windows. La única medición disponible es en Apple M4 Max con Metal.
- Cabe en GPU de consumo: no se ha verificado; un grafo de fila de ~13,8 GB supera la memoria de un teléfono de 12 GB y no se espera que quepa en móvil. En escritorio con suficiente memoria unificada o VRAM podría ejecutarse, pero no hay mediciones.
- Opciones de despliegue: LiteRT (ai-edge-litert 2.2.0, API CompiledModel) con litert-torch 0.9.4 para la conversión; host en Python incluido en el repositorio.
- Latencia y throughput: mediana de 360,7 ms para 236 tokens y 1.346,9 ms para 1.007 tokens en Apple M4 Max con Metal a float32; sin datos de throughput en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-flash-LiteRT (esta ficha) | ~9B (base Qwen3.5-9B) | hasta 4.096 tokens | Decisión tipada multimodal | Apache 2.0 | LiteRT/TFLite en HF |
| Cloudflare/clef-flash | ~9B (base Qwen3.5-9B) | no disponible | Decisión tipada multimodal | Apache 2.0 | Modelo original en HF |
| Qwen/Qwen3.5-9B | ~9B | no disponible | Generación de texto | no disponible en la información | HF |

La comparación con alternativas de la misma categoría (modelos de decisión tipada) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No genera texto: no sirve para tareas de generación, resumen o diálogo; solo devuelve respuestas tipadas con probabilidades.
- Solo medido en un escritorio (Apple M4 Max con Metal); no hay mediciones en GPUs Linux o Windows ni en móvil.
- No se espera que quepa en teléfonos: un grafo de fila de ~13,8 GB supera la memoria de un dispositivo de 12 GB.
- La torre de visión usa pesos float16, lo que introduce diferencias de hasta 1,65e-3 en las probabilidades frente a la referencia float32.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un clasificador, el riesgo se traslada a probabilidades mal calibradas en estados ambiguos o cercanos a empate.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.5-9B y del modelo original de Cloudflare.
- El repositorio es una conversión comunitaria, no oficial de Cloudflare; la paridad se verificó contra el código del proveedor en float32 en CPU, pero solo en el hardware y conjunto de pruebas indicados.
- El tamaño del repositorio (75,5 GB) implica requisitos de almacenamiento y descarga considerables.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/clef-flash-LiteRT
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Modelo Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Blog de Cloudflare sobre modelos de decisión: https://blog.cloudflare.com/clef-decision-models
- Aplicación de ejemplo para Mac: https://github.com/john-rocky/LiteRT-Models/tree/main/clef-flash
