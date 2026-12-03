# ilsvls/dictate-it-embeddinggemma-coreml-int4

## Resumen

`ilsvls/dictate-it-embeddinggemma-coreml-int4` es un paquete de busqueda semantica local derivado de Google EmbeddingGemma 300M, adaptado para ejecutarse en Apple Silicon mediante Core ML. No es un modelo de generacion de texto, sino un extractor de embeddings de frases orientado a recuperacion (retrieval) en aplicaciones de dictado y busqueda local. Lo publica el proyecto Dictate it, sin afiliacion ni respaldo de Google, y se distribuye bajo los terminos de la licencia Gemma.

La particularidad tecnica del paquete es que separa el grafo transformer del modelo de embeddings de la tabla de tokens: el grafo se mantiene como un modelo Core ML INT8 previamente validado (con funciones `s64` y `s256`), mientras que la tabla de tokens del host se empaqueta en INT4 en grupos de 64 valores con escalas FP16. La tabla ocupa 106.954.752 bytes y los activos portables de inferencia suman aproximadamente 249 MB, lo que lo hace adecuado para integrarse en aplicaciones de escritorio con requisitos de espacio ajustados.

Es relevante porque demuestra un patron de cuantizacion mixta (grafo INT8 + tabla INT4) para modelos de embeddings en el ecosistema Apple, con latencias muy bajas medidas en hardware de consumo. El modelo esta pensado para una implementacion de lookup compatible en el host, no para carga directa con Transformers estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings (derivado de EmbeddingGemma 300M), exportado a Core ML |
| Parametros totales | 300M (modelo base); tabla de tokens empaquetada de 106.954.752 bytes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (funciones Core ML `s64` y `s256` sugieren variantes de 64 y 256 tokens) |
| Tipos de cuantizacion | Grafo transformer INT8; tabla de tokens INT4 en grupos de 64 con escalas FP16 |
| Idiomas soportados | no disponible |
| Licencia | Gemma (terminos de uso y politica de usos prohibidos de Gemma) |
| Formato de pesos | Core ML (`.mlpackage`/`.mlmodelc`), con tabla de tokens empaquetada y tokenizer sin cambios |
| Tamano del repo | 0,2 GB (activos de inferencia portables ~249 MB) |

## Arquitectura y entrenamiento

El modelo base es Google EmbeddingGemma 300M, un transformer encoder disenado para generar embeddings de frases y pasajes para recuperacion semantica. Sobre esa base, Dictate it ha realizado una conversion a Core ML manteniendo el grafo transformer en INT8 (el mismo artefacto Core ML previamente validado) y ha modificado el manejo de la tabla de tokens: en lugar de residir en el grafo, se empaqueta en el host en INT4 por grupos de 64 valores con escalas FP16. El tokenizer se mantiene sin cambios respecto al original.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO), ya que esta ficha se limita a los datos publicados por el autor de la conversion. La innovacion destacable es la cuantizacion mixta y el patron de lookup en host, que reduce el peso del artefacto y permite especializacion de dispositivo Core ML generada localmente. El autor advierte que los embeddings difieren de la variante INT8 anterior y que debe reconstruirse el indice vectorial al migrar, sin mezclar ambas versiones.

## Capacidades

- Generacion de embeddings de frases y pasajes para busqueda semantica y recuperacion (feature-extraction).
- Recuperacion hibrida nativa (hybrid retrieval) segun la evaluacion del autor.
- Dos funciones Core ML (`s64` y `s256`), presumiblemente para longitudes de secuencia de 64 y 256 tokens.
- Tokenizer compatible con el modelo base EmbeddingGemma.
- Inferencia local en Apple Silicon con especializacion de dispositivo generada localmente.
- No soporta generacion de texto, tool calling, agentes ni vision: es exclusivamente un extractor de embeddings.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Busqueda semantica local en aplicaciones de dictado: el paquete permite indexar y recuperar notas o transcripciones por similitud semantica sin salir del dispositivo, con latencias de milisegundos en Apple Silicon.
- Asistentes de escritorio con privacidad estricta: al ejecutarse en Core ML sobre el host, los textos no abandonan la maquina, lo que encaja en herramientas de productividad con requisitos de confidencialidad.
- Recuperacion aumentada (RAG) en local: generar embeddings de fragmentos de documentos y consultas para alimentar un LLM local o remoto, usando el indice vectorial reconstruido con esta version.
- Deduplicacion y agrupamiento de textos: calcular embeddings de entradas de un corpus (correos, notas, tickets) y agrupar por similitud coseno para clasificacion o limpieza de datos.
- Busqueda en historiales de transcripciones: indexar conversaciones dictadas y permitir consultas en lenguaje natural sobre ellas, aprovechando la funcion `s256` para fragmentos mas largos.
- Filtrado previo en pipelines de moderacion o enrutamiento: usar la similitud de embeddings para dirigir consultas a la cola o al modelo adecuado antes de invocar un LLM.
- Aplicaciones macOS/iOS con presupuesto de espacio ajustado: los ~249 MB de activos portables permiten empaquetar el modelo en una app sin inflar la distribucion.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Top-1 en recuperacion hibrida nativa | 74/76 | Fixture etiquetado de 76 consultas |
| Top-5 en recuperacion hibrida nativa | 76/76 | Mismo fixture |
| Top-1 variante anterior (INT8) | 73/76 | Referencia comparativa del autor |
| Latencia mediana de embedding emparejado | 3,72 ms | M3 Pro |

No se han publicado resultados de benchmarks estandar (MMLU, MTEB, etc.) en la informacion disponible. El autor advierte que estos resultados no constituyen una garantia universal de calidad.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en Apple Silicon mediante Core ML (memoria unificada).
- Hardware probado: Apple M3 Pro, con latencia mediana de embedding de 3,72 ms.
- GPU recomendadas: chips Apple Silicon (serie M). No hay datos para GPU NVIDIA/AMD.
- Cabe en hardware de consumo: si, en equipos Apple Silicon; el paquete portable ocupa ~249 MB.
- Despliegue: Core ML con especializacion de dispositivo generada localmente y una implementacion de lookup compatible en el host. No esta pensado para carga directa con Transformers, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: latencia mediana de 3,72 ms por embedding emparejado en M3 Pro; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ilsvls/dictate-it-embeddinggemma-coreml-int4 | 300M | no disponible (funciones `s64`/`s256`) | Core ML, INT8 + tabla INT4 | Gemma | Paquete para lookup en host, Apple Silicon |
| google/embeddinggemma-300m | 300M | no disponible | safetensors (Transformers) | Gemma | Modelo base original de Google |
| visible-cx/embeddinggemma-300m-CoreML | 300M | no disponible | Core ML | Gemma | Artefacto Core ML previo citado por el autor |
| visible-cx/embeddinggemma-300m-CoreAI | 300M | no disponible | Core ML | Gemma | Origen del tokenizer segun el autor |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de la evaluacion interna del autor (74/76 frente a 73/76 en top-1).

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings; no admite generacion de texto, tool calling ni razonamiento multi-paso.
- Requiere una implementacion de lookup compatible en el host; no puede cargarse directamente con Transformers estandar.
- Los embeddings difieren de la variante INT8 anterior: es obligatorio reconstruir el indice vectorial al migrar y no mezclar ambas versiones.
- La evaluacion se basa en un fixture propio de 76 consultas; el autor explicita que no es una garantia universal de calidad.
- Idiomas soportados no disponibles en la informacion proporcionada; conviene validar el rendimiento en castellano antes de usarlo en produccion.
- Sesgos y riesgo de alucinacion: no disponibles en la informacion proporcionada; al ser un extractor de embeddings, el riesgo se traslada a recuperaciones erroneas.
- Licencia Gemma: el uso y la distribucion se rigen por los terminos de Gemma, la politica de usos prohibidos, el Notice y el documento de modificaciones; revisar restricciones para uso comercial.
- No afiliado ni respaldado por Google.
- La especializacion de dispositivo Core ML se genera localmente, por lo que el rendimiento puede variar segun el chip.

## Enlaces

- Hugging Face: https://huggingface.co/ilsvls/dictate-it-embeddinggemma-coreml-int4
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Artefacto Core ML previo: https://huggingface.co/visible-cx/embeddinggemma-300m-CoreML
- Tokenizer de origen: https://huggingface.co/visible-cx/embeddinggemma-300m-CoreAI
