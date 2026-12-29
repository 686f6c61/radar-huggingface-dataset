# apracv/kaveri-embedding-45m

## Resumen

Kaveri 45M es un modelo de embeddings de frases orientado a recuperación de información (*search* y *retrieval*) en lenguas de la India. Lo desarrolla el usuario de Hugging Face `apracv` y se publica con el identificador `apracv/kaveri-embedding-45m`. Es un *fine-tune* de `cidcodes/indic-e5-small` y resuelve un problema concreto: encontrar documentos relevantes cuando usuario y corpus no comparten sistema de escritura, por ejemplo consultas en hindi escritas con letras latinas (`bharat ki rajdhani kya hai`) frente a pasajes en devanagari.

El modelo cubre 13 lenguas indias (assamés, bengalí, guyaratí, hindi, canarés, malayalam, maratí, nepalí, odia, panyabí, tamil, telugú y urdu) más inglés, y además gestiona hablantes que transcriben sus lenguas en alfabeto latino. Con 45,3 millones de parámetros, vectores de 384 dimensiones y 512 tokens de entrada como máximo, es lo bastante pequeño como para ejecutarse en CPU o en un contenedor modesto (181 MB en precisión completa, 47 MB en 8 bits).

Su relevancia ahora radica en la combinación de tamaño reducido, licencia MIT y una arquitectura de conmutación por alfabeto que añade un adaptador de bajo rango (rank 16) solo cuando el texto no está en escritura india, sin degradar el comportamiento sobre texto nativo. Está publicado con `sentence-transformers` y ONNX, y ocupa el primer puesto entre modelos de hasta 300M parámetros en Belebele sobre 13 lenguas indias según la propia evaluación del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 10 capas con *mean pooling*, salida de 384 dimensiones y adaptador de rango 16 activado por alfabeto (código en `modeling_kaveri.py`) |
| Parametros totales | 45.399.808 (45,3M): 43,1M de pesos base más 2,2M del adaptador de rango 16 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens como entrada máxima |
| Tipos de cuantizacion | 8 bits (47 MB); el repositorio incluye exportación a ONNX |
| Idiomas soportados | Assamés, bengalí, guyaratí, hindi, canarés, malayalam, maratí, nepalí, odia, panyabí, tamil, telugú, urdu e inglés (14 idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Kaveri parte de `cidcodes/indic-e5-small` y aplica dos decisiones técnicas descritas por el autor. La primera es una poda de profundidad: reduce el encoder de 12 a 10 capas y lo entrena para imitar al modelo original sobre texto en 13 lenguas indias. Según la model card, la coincidencia media de coseno sobre texto no visto es de 0,99.

La segunda es el mecanismo de conmutación por alfabeto. Cada peso del encoder se calcula como `y = W x + g · U D x`, donde `W` concentra los pesos principales (43,1M) y `U` y `D` forman un adaptador de rango 16 (2,2M). El conmutador fija `g = 0` si el texto contiene algún token en escritura india y `g = 1` en caso contrario: de este modo el adaptador, entrenado para emparejar grafías informales en alfabeto latino con la frase equivalente en su escritura nativa, nunca modifica los resultados sobre texto nativo. Los sesgos y las normalizaciones conmutan del mismo modo. El urdu, escrito en alfabeto árabe, toma la ruta del adaptador. El autor no detalla el número de tokens de entrenamiento ni la composición exacta del dataset de ajuste; sí indica que los textos en alfabeto latino se acercan vectorialmente a la misma frase en su script original. No se menciona uso de RLHF ni DPO, lo habitual en este tipo de modelos de embedding.

## Capacidades

- Generación de embeddings de frases (*feature extraction*, pipeline `sentence-similarity`) con vectores normalizados de 384 dimensiones.
- Recuperación y búsqueda semántica en 13 lenguas indias e inglés, con puntuaciones nDCG@10 de Belebele entre 77,3 (assamés) y 88,9 (malayalam y maratí).
- Manejo nativo de transliteraciones y grafías informales en alfabeto latino: la consulta `bharat ki rajdhani kya hai` recupera el pasaje en devanagari con la puntuación más alta.
- Prompts diferenciados para consulta y documento (`prompt_name="query"` y `prompt_name="document"`) orientados a *retrieval* asimétrico.
- Conmutación automática de ruta según la escritura detectada: no requiere etiquetado de idioma por parte del usuario.
- Tareas evaluadas: búsqueda, clasificación (12 tareas MTEB Indic, media 65,3), agrupamiento (34,6), reordenación (84,0), similitud de pares de frases (73,3), coincidencia de significado español/inglés frente a cada lengua (50,9) e intención en MASSIVE (58,4).
- No es un modelo generativo: no tiene capacidad de tool calling, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Búsqueda en el corpus nativo con consultas tecleadas en latín: un usuario escribe `kaveri` o `bharat ki rajdhani kya hai` en el buscador de una aplicación y el índice contiene documentos en devanagari o en tamil; el modelo recupera el pasaje correcto sin exigir teclado en escritura india.
- Atención al cliente con base de conocimiento multilingüe: el modelo vectoriza FAQ en hindi, bengalí, tamil, telugú o urdu con 512 tokens de entrada y permite una búsqueda semántica común en una sola colección para usuarios de distintos estados.
- Clasificación de tickets y comentarios por intención o sentimiento: los embeddings se pueden usar como entrada de un clasificador lineal ligero (regresión logística o MLP) para etiquetar soporte, quejas o consultas; los resultados de MASSIVE (58,4 de media en 7 lenguas) y de IndicSentiment (81,3 de media) orientan el rendimiento esperado.
- Deduplicación y agrupación de documentos multilingües: los embeddings de 384 dimensiones permiten agrupar noticias o productos escritos en scripts distintos mediante similitud de coseno, con un coste de almacenamiento de 1,5 KB por vector en float32.
- Reordenación de resultados de un buscador híbrido (BM25 + vectorial): la puntuación de reordenación del autor (84,0 en MTEB Indic) indica que el modelo funciona bien en la segunda etapa de un pipeline de retrieval.
- Indexación de contenidos en aplicaciones con presupuesto de memoria reducido: con 47 MB en 8 bits y exportación ONNX, el modelo puede empaquetarse dentro de un contenedor o incluso ejecutarse en CPU para un índice de miles de documentos sin depender de un servicio de embeddings externo.
- Normalización de texto generado por usuarios (titles, formularios, chats) hacia un misma representación semántica, para enlazar menciones en alfabeto latino con registros oficiales en escritura india.

## Benchmarks y rendimiento

Resultados publicados en la model card (escala sobre 100, mayor es mejor; MTEB 2.28.18). Kaveri fue ejecutado por el autor y no figura en la clasificación oficial de MTEB; las puntuaciones de los modelos comparados provienen del repositorio de resultados de MTEB a fecha de 26 de diciembre de 2026.

| Prueba | Kaveri | Entre todos los modelos | Entre modelos de hasta 300M |
|---|---:|---:|---:|
| Belebele (búsqueda, 13 lenguas indias) | 85,1 | 41 de 210 | 1 de 95 |
| MASSIVE (intención, 7 lenguas indias) | 58,4 | 51 de 223 | 7 de 100 |
| IndicCrosslingualSTS (12 lenguas indias) | 50,9 | 18 de 51 | 4 de 20 |
| NanoBEIR (búsqueda en inglés) | 52,6 | 31 de 35 | 12 de 15 |

MTEB Indic (20 tareas ejecutadas por el autor):

| Tipo de tarea | Tareas | Media |
|---|---:|---:|
| Emparejamiento de traducciones | 2 | 70,5 |
| Clasificación | 12 | 65,3 |
| Agrupamiento | 1 | 34,6 |
| Similitud semántica de pares | 1 | 73,3 |
| Reordenación | 1 | 84,0 |
| Retrieval | 2 | 85,2 |
| Coincidencia de significado | 1 | 50,9 |

Desglose por lengua (puntuación de búsqueda Belebele en primera columna):

| Lengua | Búsqueda | Grafías en latín | Significado | Intención | Sentimiento |
|---|---:|---:|---:|---:|---:|
| Assamés | 77,3 | - | 48,7 | - | 78,9 |
| Bengalí | 88,0 | 88,9 | 57,5 | 57,8 | 80,7 |
| Guyratí | 80,7 | 95,3 | 61,0 | - | 82,5 |
| Hindi | 86,2 | 95,1 | 69,6 | 60,9 | 83,2 |
| Canarés | 84,9 | 93,3 | 62,1 | 56,8 | 80,9 |
| Malayalam | 88,9 | 87,3 | 62,1 | 61,7 | 82,4 |
| Maratí | 88,9 | 91,8 | 55,8 | - | 81,8 |
| Nepalí | 85,7 | - | - | - | - |
| Odia | 85,7 | - | 15,5 | - | 79,5 |
| Panyabí | 81,5 | 91,7 | 57,1 | - | 81,5 |
| Tamil | 87,2 | 77,4 | 51,4 | 56,2 | 81,0 |
| Telugú | 84,5 | 85,4 | 48,4 | 57,2 | 81,1 |
| Urdu | 87,1 | 83,6 | 21,2 | 58,1 | 82,4 |
| Media | 85,1 | 89,0 | 50,9 | 58,4 | 81,3 |

Notas de medición declaradas por el autor: la prueba de grafías en latín es Dakshina (F1); la de significado es IndicCrosslingualSTS (Spearman); las de intención y sentimiento se miden con precisión (*accuracy*). El autor advierte que la tarea XQuAD (93,6) se solapa con datos de entrenamiento y eleva la media de retrieval. No hay comparativas de modelos concretos con nombre en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 181 MB de pesos en float32 (aproximadamente 0,2 GB); unos 47 MB en 8 bits. Con un lote de 32 textos de 512 tokens los activaciones rondan algunos cientos de MB, por lo que el modelo cabe en cualquier GPU con más de 1 GB.
- GPU recomendadas: dado su tamaño, no requiere A100 ni H100; funciona en RTX 3060, RTX 4090 o cualquier GPU de consumo, y también en CPU. El emparejamiento con ONNX permite inferencia en CPU sin CUDA.
- Cabe en GPU de consumo: sí, en todas las actuales y en hardware con menos de 1 GB de memoria dedicada.
- Opciones de despliegue: `sentence-transformers` (requiere `trust_remote_code=True` por el módulo `modeling_kaveri.py`), exportación ONNX incluida en `onnx/` (el usuario debe prefijar `query: ` o `passage: ` manualmente), y cualquier servidor de embeddings compatible con modelos Hugging Face. No se documenta integración con vLLM, TGI ni Ollama, ya que no es un modelo de texto generativo.
- Latencia y throughput: no disponibles en la información proporcionada. A 45M parámetros y 512 tokens de contexto máximo, ejecuciones en CPU sin GPU son viables para lotes pequeños.

## Comparativa con modelos similares

No se han publicado comparativas nominales frente a modelos concretos en la información disponible; la model card solo ofrece posiciones relativas agregadas: primer puesto de 95 en Belebele entre modelos de hasta 300M parámetros y séptimo de 100 en MASSIVE. Como referencias de la misma categoría por tamaño y función se pueden considerar los siguientes, con datos no disponibles respecto a Kaveri:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kaveri 45M | 45,3M | 512 tokens | 13 indias + inglés | MIT | Hugging Face, ONNX incluido |
| Modelo base `cidcodes/indic-e5-small` | no disponible | no disponible | no disponible | no disponible | no disponible en la información recibida |
| Otros modelos de embeddings indic de hasta 300M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de cifras de aptitud de los competidores ni de tablas comparativas publicadas por el autor más allá de los rangos citados.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings; no responde preguntas ni genera texto.
- La ventana de contexto está limitada a 512 tokens por entrada, insuficiente para documentos largos sin trocear.
- El autor advierte de una posible fuga de datos: XQuAD, una de las dos tareas de retrieval del MTEB Indic, se solapa con datos de entrenamiento y contribuye a inflar la media de recuperación.
- En la prueba de coincidencia de significado (IndicCrosslingualSTS), el urdu obtiene 21,2 y el odia 15,5, ambos muy lejos de la media de 50,9; la utilidad de la búsqueda cross-lingual inglés/urdu o inglés/odia es baja.
- En NanoBEIR, búsqueda en inglés, la posición relativa es débil (31 de 35 en general), por lo que no se recomienda usar Kaveri como embedding principal para corpus puramente ingleses.
- El urdu utiliza alfabeto árabe y, según el autor, toma la ruta del adaptador en lugar de la ruta de escritura india; las consultas romanas y nativas en urdu no son comparables en tratamiento.
- Para cargar el modelo con `sentence-transformers` es obligatorio `trust_remote_code=True` porque la arquitectura está en `modeling_kaveri.py`; implica ejecutar código del repositorio del autor. La ruta ONNX no requiere ese módulo, pero obliga a prefijar manualmente los prompts.
- El autor no documenta el corpus de entrenamiento, ni sesgos, ni el proceso de canalización de datos; hay faltas de partículas ("Afrika" en el README no aplicable) y los resultados son autoevaluados y no verificados en la tabla oficial de MTEB.
- Los tests de Dakshina no cubren assamés, nepalí, odia ni urdu (marcados con guion), de modo que no hay evidencia publicada sobre su capacidad de manejar grafías en latín en esas lenguas.
- El modelo base no tiene pruebas documentadas de uso en producción; el repositorio tiene 79 descargas y 0 me gusta, indicando un ecosistema pequeño para resolver dudas.

## Enlaces

- Hugging Face: https://huggingface.co/apracv/kaveri-embedding-45m
- Repositorio de resultados de MTEB citado por el autor: https://github.com/embeddings-benchmark/results
- Modelo base: https://huggingface.co/cidcodes/indic-e5-small
- Archivo de créditos mencionado en la model card (`CREDITS.md`): https://huggingface.co/apracv/kaveri-embedding-45m/blob/main/CREDITS.md
