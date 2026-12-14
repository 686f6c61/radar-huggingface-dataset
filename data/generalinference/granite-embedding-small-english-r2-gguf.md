# generalinference/granite-embedding-small-english-r2-GGUF

## Resumen

Esta ficha describe una conversión a formato GGUF del modelo de embeddings `ibm-granite/granite-embedding-small-english-r2`, publicada por el usuario `generalinference`. No se trata de un modelo nuevo entrenado por este autor, sino de un artefacto de distribución: los pesos originales de IBM (formato safetensors) reconvertidos con `llama.cpp` para que puedan cargarse en runtimes que solo admiten GGUF. El modelo base es un encoder de la familia Granite, de arquitectura ModernBERT, especializado en generar representaciones vectoriales de texto para tareas de recuperación y similitud semántica.

El interés de esta publicación es práctico: IBM no distribuye una versión GGUF de este modelo, de modo que quien quiera servir embeddings con `llama.cpp` o runtimes derivados (Ollama, servidores compatibles con la API de llama.cpp) dispone aquí de tres cuantizaciones listas para usar. El modelo es muy pequeño (alrededor de 47,6 millones de parámetros) y genera vectores de 384 dimensiones, lo que lo sitúa en la gama de encoders ligeros aptos para CPU y para despliegues de alto volumen.

La relevancia es acotada pero clara: para pipelines de búsqueda semántica, RAG o deduplicación en inglés que ya operen sobre infraestructura basada en GGUF, esta conversión evita tener que montar un stack paralelo con safetensors. Hay que subrayar que el modelo está diseñado para inglés y que la model card original no se reproduce aquí, por lo que los detalles de entrenamiento y evaluación deben consultarse en el repositorio de IBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 47.662.464 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | f16, Q8_0, Q4_K_M |
| Idiomas soportados | ingles (por el nombre del modelo y su model card base); lista oficial no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tambien safetensors en el modelo base) |
| Dimension del embedding | 384 |
| Metrica de similitud | similitud coseno |
| Prefijos de entrada | `query: {text}` y `passage: {text}` |
| Tamano del repo | 0,2 GB |
| Revision del modelo base | `2ab6fa8ea2d674564defd37171ae19079b864b33` |

## Arquitectura y entrenamiento

El modelo base emplea ModernBERT, una revisión moderna de la arquitectura BERT que incorpora mejoras de eficiencia (atención con soporte para secuencias largas, capas normalizadas y kernels optimizados) manteniendo el paradigma de encoder bidireccional. Al ser un modelo de embeddings, su salida es una representación vectorial de 384 dimensiones por texto, pensada para compararse mediante similitud coseno. La conversión a GGUF se realizó con `convert_hf_to_gguf.py` de `llama.cpp` en el commit `cc08aba60c975b2031df3118d4cc5ecc68ab4833`, partiendo de un `model.safetensors` de 95.332.048 bytes y generando primero una versión f16 y después las cuantizaciones con `llama-quantize`.

Un detalle técnico relevante de esta conversión: en la cuantización Q4_K_M, `llama-quantize` informa de que 36 de las 74 tensores conservan un respaldo de mayor precisión, lo que explica que el fichero resultante (42.851.168 bytes) sea mayor de lo que cabría esperar de una cuantización completa de los mismos pesos. Esos tensores protegidos son precisamente los implicados en el servicio de embeddings, una decisión conservadora que preserva la calidad de los vectores a costa de tamaño. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste posteriores; esos datos corresponden a la model card de IBM, que no se ha reproducido en la información disponible.

## Capacidades

- Generación de embeddings de texto en inglés: convierte fragmentos de texto en vectores densos de 384 dimensiones.
- Recuperación semántica: pensado para emparejar consultas y documentos mediante similitud coseno, con prefijos diferenciados (`query:` y `passage:`).
- Búsqueda densa (dense retrieval) sobre corpus documentales.
- Deduplicación y agrupamiento semántico de textos por proximidad vectorial.
- Filtrado y reordenación de candidatos en pipelines de RAG.
- Extracción de características (`feature-extraction`) como tarea principal del pipeline.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio: es exclusivamente un encoder.
- No se documenta soporte de tool calling ni de agentes; no aplica a este tipo de modelo.
- Capacidad multilingüe: no disponible; el nombre del modelo indica inglés y no se ha encontrado lista oficial de idiomas.

## Casos de uso

- Búsqueda semántica en documentación técnica interna: se indexan los documentos una vez con el prefijo `passage:` y se cachean sus vectores; en cada consulta solo se codifica la pregunta con el prefijo `query:` y se compara por similitud coseno contra el índice. El tamaño reducido del modelo permite mantener el índice y el encoder en la misma máquina.
- Recuperación aumentada (RAG) sobre base de conocimiento en inglés: el modelo actúa como retriever en la primera etapa, seleccionando los fragmentos más relevantes que después se pasan a un modelo generativo. Su baja latencia y sus 384 dimensiones reducen el coste de almacenamiento del índice vectorial.
- Deduplicación de registros en un almacén de datos: se codifican los textos y se agrupan los vectores con similitud por encima de un umbral, lo que permite detectar tickets, artículos o entradas de catálogo repetidos sin comparar cadenas literalmente.
- Moderación y enrutamiento por similitud: se mantienen vectores de referencia de categorías conocidas y se asigna cada mensaje entrante a la categoría más próxima, como paso previo a un clasificador o a un agente más costoso.
- Servicio de embeddings en infraestructura GGUF: si el stack ya usa `llama.cpp` u Ollama para modelos generativos, esta conversión permite servir también el encoder con el mismo runtime, sin introducir dependencias de PyTorch ni de sentence-transformers en producción.
- Sistemas con recursos limitados o en el borde: con cuantización Q4_K_M el fichero ocupa unos 43 MB, de modo que el modelo cabe holgadamente en CPU y en dispositivos con poca memoria, lo que habilita búsqueda semántica local sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversión no incluye métricas de recuperación (MTEB, BEIR u otras) y remite a la model card del modelo base de IBM para la evaluación de los pesos originales. Tampoco se aportan datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones; el fichero f16 ocupa unos 97 MB y el Q4_K_M unos 43 MB, a los que se suma el overhead del runtime y el búfer de activaciones.
- GPU recomendadas: no requiere GPU. Cualquier GPU con al menos 1-2 GB de memoria libre puede alojarlo; modelos como RTX 3060, RTX 4090, A100 o H100 son sobradamente suficientes y el cuello de botella será el procesamiento por lotes, no la memoria.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en iGPU con memoria unificada.
- Despliegue: `llama.cpp` reciente (la arquitectura `modernbert` debe estar soportada) y runtimes construidos sobre él, como Ollama o servidores compatibles con la API de llama.cpp. No es compatible con vLLM ni con TGI a través de este formato GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera que el coste dominante sea la tokenización y el número de tokens de entrada, no la inferencia.
- Recomendación operativa: cachear los vectores del lado documento, ya que no cambian entre peticiones.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension del embedding | Contexto | Licencia | Formato GGUF oficial |
|---|---|---|---|---|---|
| granite-embedding-small-english-r2 (esta conversion) | 47,6 M | 384 | no disponible | Apache-2.0 | no (conversion de terceros) |
| ibm-granite/granite-embedding-small-english-r2 (original) | 47,6 M | 384 | no disponible | Apache-2.0 | no |
| Otros encoders ligeros de la familia Granite | no disponible | no disponible | no disponible | Apache-2.0 | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo frente a alternativas de la misma categoría, por lo que la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Modelo exclusivamente en inglés: el nombre y la model card base lo indican; no debe esperarse un rendimiento aceptable en castellano sin evaluarlo previamente.
- No es un modelo generativo: no produce texto, código ni respuestas; solo vectores. Cualquier expectativa de chat o razonamiento queda fuera de su alcance.
- Conversión de terceros: los pesos no los publica IBM, sino el usuario `generalinference`. La model card ofrece hashes sha256 y la revisión exacta del modelo base, lo que permite verificar la reproducibilidad, pero la responsabilidad de la conversión no recae en el autor original.
- Dependencia de la arquitectura `modernbert`: runtimes antiguos de `llama.cpp` no podrán cargar el fichero; es necesario actualizar.
- Prefijos obligatorios: el GGUF no aplica los prefijos `query:` y `passage:` por sí mismo; si el llamador los omite, la calidad de la recuperación se degrada sin aviso.
- Cuantización Q4_K_M con tensores protegidos: 36 de 74 tensores mantienen mayor precisión, lo que aumenta el tamaño del fichero; no es un error, pero conviene saberlo al planificar el almacenamiento.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de recuperaciones irrelevantes si el corpus no está bien segmentado o si se mezclan dominios muy distintos en el mismo índice.
- Sesgos: no se documentan en la información disponible; los sesgos del modelo base dependen de sus datos de entrenamiento, que deben consultarse en la model card de IBM.
- Licencia Apache-2.0: permite uso comercial y modificación, con obligación de conservar el aviso de licencia y de atribución; conviene revisar también la licencia del modelo base.
- Sin métricas publicadas: no hay evidencia en esta ficha sobre la pérdida de calidad introducida por la cuantización; se recomienda evaluar con un conjunto propio antes de desplegar en producción.

## Enlaces

- Repositorio de esta conversión: https://huggingface.co/generalinference/granite-embedding-small-english-r2-GGUF
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-embedding-small-english-r2
- Repositorio de llama.cpp (conversor y cuantizador): https://github.com/ggml-org/llama.cpp
- Licencia del modelo: https://huggingface.co/generalinference/granite-embedding-small-english-r2-GGUF/blob/main/LICENSE
