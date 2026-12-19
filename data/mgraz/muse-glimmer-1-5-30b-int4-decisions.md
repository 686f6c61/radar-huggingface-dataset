# mgraz/Muse-Glimmer-1.5-30B-INT4-Decisions

## Resumen

Muse-Glimmer-1.5-30B-INT4-Decisions es una prueba de concepto independiente publicada por el usuario mgraz sobre el backbone cuantizado en INT4 Q4_K de Meta Muse Glimmer 1.5 30B (GGUF). En lugar de generar texto, el modelo incorpora una cabeza lineal entrenada que puntúa y ordena opciones de respuesta ya proporcionadas por el usuario, asignándolas porcentajes relativos que suman 100. El pipeline declarado en Hugging Face es `multiple-choice` y el caso de uso principal son preguntas en inglés de causa y efecto.

La pieza entrenada es pequeña: `head.safetensors` contiene 19.968 pesos en FP32 que operan sobre los estados del último token de los bloques 26 y 51 y de la capa de normalización final, concatenados y normalizados individualmente en L2. El backbone queda congelado y se ejecuta en Metal (llama.cpp), mientras que la cabeza se ejecuta en PyTorch MPS. La cabeza se entrenó con 200 ejemplos de entrenamiento de SuperGLUE COPA y acertó 47 de 50 ejemplos adicionales de la misma partición.

Su relevancia es metodológica más que de rendimiento: demuestra cómo convertir un LLM cuantizado de 30B en un clasificador de opciones múltiples sin reentrenar el backbone, con un coste de entrenamiento mínimo y un flujo de ejecución reproducible en Apple Silicon. No obstante, el propio autor advierte de que la evaluación es una comprobación interna pequeña que no mide mejora frente al modelo base ni calidad general de decisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer (Muse-Glimmer 1.5 30B, GGUF INT4 Q4_K) congelado + cabeza lineal de ranking (19.968 pesos FP32) |
| Parametros totales | 30B en el backbone (según nombre del modelo) + 19.968 en la cabeza |
| Parametros activos | no disponible |
| Longitud de contexto | 256 tokens por prompt combinado (límite del runner) |
| Tipos de cuantizacion | INT4 Q4_K (backbone GGUF); cabeza en FP32 |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible en la ficha del modelo; el backbone base se cita como Apache 2.0 |
| Formato de pesos | GGUF (backbone, 15,7 GB) y safetensors (cabeza) |

## Arquitectura y entrenamiento

El sistema combina dos componentes. El primero es el backbone Meta Muse Glimmer 1.5 30B en cuantización INT4 Q4_K, descargado por separado como GGUF de 15,7 GB y ejecutado con llama.cpp sobre Metal en Apple Silicon. El segundo es una cabeza lineal de 19.968 pesos FP32 almacenada en `head.safetensors`, que recibe la concatenación de los estados del último token extraídos de los bloques 26 y 51 y de la capa de normalización final; cada estado se normaliza individualmente en L2 antes de la concatenación. La cabeza se ejecuta en PyTorch MPS.

Cada opción candidata se evalúa con una pasada forward independiente a través del backbone congelado, y la cabeza produce una puntuación por opción. El entrenamiento de la cabeza se realizó con 200 ejemplos en inglés de la partición de entrenamiento de SuperGLUE COPA (`aps/super_glue`, subconjunto COPA). No se reporta número de tokens de entrenamiento del backbone, composición del dataset más allá de COPA, ni uso de RLHF o DPO. Tampoco se documenta ninguna innovación de decodificación: el modelo no genera texto en absoluto.

## Capacidades

- Ranking de opciones múltiples en inglés: asigna a cada opción un porcentaje relativo, con total 100, a partir de un contexto y una petición.
- Razonamiento causal de dos opciones (causa y efecto), el caso para el que se entrenó la cabeza con COPA.
- Puntuación de respuestas candidatas sin generación de texto, lo que reduce el coste frente a decodificación autoregresiva.
- Uso experimental como selector de decisión para agentes, con opciones como reintentar, esperar con backoff exponencial o eliminar credenciales (el autor indica que las decisiones de agente no han sido evaluadas).
- Procesamiento local en Apple Silicon con Metal, sin dependencia de GPU dedicada.
- No soporta tool calling, function calling, visión, audio, modo thinking ni razonamiento multi-paso más allá del ranking de opciones proporcionadas.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Preguntas de causa y efecto en inglés: dado un contexto (por ejemplo, "el camino del jardín estaba cubierto de charcos") y una petición ("¿cuál fue la causa más probable?"), el modelo ordena opciones como "llovió durante la noche" frente a "los aspersores estaban apagados". Es el escenario para el que se entrenó la cabeza con COPA.
- Selección de siguiente acción en agentes: ante un error HTTP 429, el modelo puntúa opciones como reintentar de inmediato, esperar con backoff exponencial o borrar credenciales. El autor lo propone como experimento, sin evaluación de calidad de decisión.
- Enrutado de respuestas en pipelines de clasificación: usar los porcentajes relativos como señal para elegir entre respuestas pregeneradas por otro modelo, evitando una generación adicional.
- Evaluación comparativa de candidatos en tareas de opción múltiple: puntuar respuestas de varios modelos o variantes de prompt sobre el mismo contexto y petición.
- Filtrado de respuestas en sistemas de preguntas y respuestas: descartar opciones con puntuación baja antes de mostrar una respuesta al usuario, siempre que el prompt combinado no supere 256 tokens.
- Prototipado en portátiles Apple Silicon: validar ideas de ranking con un backbone de 30B cuantizado a INT4 en un equipo con 24 GB de memoria unificada, como el hardware de desarrollo citado.
- Investigación reproducible sobre cabezas de clasificación: reentrenar o sustituir la cabeza lineal sobre los estados de los bloques 26 y 51 sin tocar el backbone, usando COPA como banco de pruebas.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| SuperGLUE COPA (50 ejemplos adicionales de la partición de entrenamiento) | 47/50 aciertos | Comprobación interna pequeña; solo razonamiento causal de dos opciones; no mide mejora sobre el modelo base ni calidad general de decisión |

No se han publicado resultados de benchmarks adicionales en la información disponible. El autor advierte explícitamente de que la cifra de 47/50 no debe interpretarse como una medida de mejora frente al backbone ni de calidad general.

## Requisitos de hardware

- VRAM o memoria unificada: el backbone GGUF INT4 Q4_K ocupa 15,7 GB en disco; el hardware de desarrollo citado tiene 24 GB de memoria unificada en Apple Silicon.
- Espacio en disco: aproximadamente 20 GB libres, incluyendo el GGUF y la compilación de llama.cpp.
- GPU recomendadas: Apple Silicon con Metal (probado en un equipo de 24 GB de memoria unificada). No se documentan requisitos para GPU NVIDIA o AMD.
- Cabeza lineal: 19.968 pesos FP32, ejecutada en PyTorch MPS; su huella de memoria es despreciable frente al backbone.
- Despliegue: llama.cpp compilado desde fuente en la primera ejecución (versión fijada y cacheada en `~/Library/Caches/Muse-Glimmer-1.5-30B-INT4-Decisions`), más Python 3.11 o 3.12 con `torch` y `safetensors`. No se documenta soporte para vLLM, TGI, Ollama ni otros servidores.
- Latencia y throughput: no disponibles. Cada opción requiere una pasada forward independiente por el backbone, por lo que el coste escala con el número de opciones.
- Requisitos de entorno: macOS con Xcode Command Line Tools, CMake y Python 3.11 o 3.12.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el propio backbone base Meta Muse Glimmer 1.5 30B GGUF (Apache 2.0 según los créditos del autor) es la alternativa directa para generación de texto, frente a este derivado que solo puntúa opciones. No se han encontrado otros modelos de ranking de opciones múltiples sobre el mismo backbone en la información disponible.

## Limitaciones y advertencias

- Evaluación muy limitada: la única cifra reportada (47/50) proviene de 50 ejemplos de la misma partición de entrenamiento de COPA, no de un conjunto de test independiente, y cubre solo razonamiento causal de dos opciones.
- Las puntuaciones no están calibradas y el runner siempre ordena las opciones, incluso si todas son malas; los porcentajes no deben interpretarse como probabilidades calibradas.
- Límite estricto de 256 tokens por prompt combinado (contexto más petición más opciones), muy por debajo de la ventana típica del backbone.
- Solo inglés: el modelo está etiquetado con `en` y se entrenó con COPA en inglés.
- Licencia del derivado no disponible en la ficha; el backbone base se cita como Apache 2.0, pero la licencia de la cabeza y del conjunto publicado no se especifica. Verificar antes de uso comercial.
- Las decisiones de agente no han sido evaluadas; el ejemplo de HTTP 429 es solo una demostración experimental.
- Requiere compilar llama.cpp desde fuente en la primera ejecución y descargar un GGUF de 15,7 GB, lo que añade fricción de despliegue y dependencia de red.
- Sin soporte documentado de tool calling, agentes multi-paso, visión, audio ni modo thinking.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, y tamaño de repo reportado de 0,0 GB (el backbone se descarga aparte), lo que dificulta verificar el estado del artefacto.
- Riesgo de alucinación no aplica en el sentido habitual porque no genera texto, pero el ranking puede ser incorrecto en dominios fuera de COPA y no hay métrica de fiabilidad fuera de ese dominio.

## Enlaces

- Hugging Face: https://huggingface.co/mgraz/Muse-Glimmer-1.5-30B-INT4-Decisions
- Backbone base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset SuperGLUE COPA: https://huggingface.co/datasets/aps/super_glue/viewer/copa
- COPA (Roemmele, Bejan y Gordon, 2011): https://asgordon.github.io/copa.html
