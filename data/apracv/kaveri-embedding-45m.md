# apracv/kaveri-embedding-45m

## Resumen

Kaveri es un modelo de embeddings de frases de 45,3 millones de parámetros desarrollado por el usuario apracv y publicado en Hugging Face bajo licencia MIT. Está especializado en búsqueda semántica y recuperación de información en 13 idiomas de la India (asamés, bengalí, guyaratí, hindi, canarés, malabar, maratí, nepalí, odia, panyabí, tamil, telugu y urdú) además de inglés, e incorpora una capacidad diferencial: comprende texto en idiomas índicos escrito con letras latinas, como "nadi" por नदी.

El modelo deriva de un ajuste fino del codificador `cidcodes/indic-e5-small` y produce vectores de 384 dimensiones con una ventana máxima de 512 tokens. Su principal innovación es una arquitectura con conmutación por escritura: los pesos incorporan un módulo adicional de rango 16 que solo se activa cuando el texto carece de caracteres índicos, de modo que el rendimiento sobre escrituras nativas permanece inalterado mientras se mejora la comprensión de transliteraciones informales.

Es relevante ahora porque los modelos de embeddings multilingües habituales rinden mal con texto romanizado informal típico de usuarios en la India, y Kaveri ofrece una solución compacta (181 MB en fp32, 47 MB en 8 bits) con licencia permisiva, apta para despliegue en producción con requisitos mínimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 10 capas con mean pooling y conmutador de escritura (módulo adicional de rango 16), implementada en `modeling_kaveri.py` |
| Parametros totales | 45.399.808 (43,1M pesos principales y 2,2M en el añadido de rango 16); 19,1M de parámetros activos excluyendo la tabla de palabras |
| Parametros activos | No aplica (no es MoE). 19,1M activos excluyendo embeddings |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | 8 bits (47 MB) además de fp32 (181 MB); disponibles pesos ONNX |
| Idiomas soportados | as, bn, gu, hi, kn, ml, mr, ne, or, pa, ta, te, ur y en |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX |
| Dimension de embedding | 384 |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento

Kaveri es un encoder tipo transformer con 10 capas, reducido desde las 12 capas del modelo base `cidcodes/indic-e5-small`, y entrenado para copiar las representaciones del original sobre texto en 13 idiomas índicos (coseno medio de 0,99 en texto no visto según la model card). El elemento distintivo es un módulo de rango 16 (`U`, `D`) que se suma a cada peso mediante `y = W x + g · U D x`, donde `g` vale 0 si el texto contiene cualquier token en escritura índica y 1 en caso contrario. Sesgos y normalizaciones conmutan del mismo modo. Como el urdú se escribe en alfabeto árabe, este idioma toma la ruta del añadido.

El entrenamiento combina la destilación desde el modelo base para preservar la calidad en escrituras nativas y un ajuste específico para alinear transcripciones informales en letras latinas con el vector de la misma frase en su escritura original. Todas las evaluaciones publicadas se ejecutaron con MTEB 2.28.18. No se detalla en la información disponible el volumen de tokens de entrenamiento ni el uso de RLHF o DPO (en general no aplicables en modelos de embeddings de este tipo).

## Capacidades

- Generación de embeddings de frases de 384 dimensiones para similitud semántica y recuperación.
- Soporte de 13 idiomas índicos y inglés en una sola ventana de 512 tokens.
- Comprensión de texto romanizado (letras latinas) en idiomas índicos, como "bharat ki rajdhani kya hai".
- Prompts diferenciados (`query` y `document`) mediante `prompt_name` en sentence-transformers.
- Conmutación automática de ruta por escritura: no requiere indicar el idioma.
- Pesos ONNX que permiten inferencia sin código remoto (añadiendo manualmente `query: ` o `passage: ` al texto).
- Tareas cubiertas por los benchmarks del autor: búsqueda (retrieval), emparejamiento de traducciones, clasificación, clustering, reranking, similitud de pares, intención y sentimiento.
- No es un modelo generativo: no soporta tool calling, agentes, visión ni audio.

## Casos de uso

- Motor de búsqueda en aplicaciones índicas: indexar documentos en hindi, tamil, bengalí u otros idiomas y recuperar los pasajes relevantes con embeddings normalizados y nDCG@10 medio de 85,1 en Belebele.
- Búsqueda con entrada romanizada: usuarios que escriben "indiya ki rajdhani" en vez de "भारत की राजधानी" obtienen resultados correctos gracias al añadido de rango 16 entrenado sobre Dakshina (F1 medio de 89,0).
- Deduplicación y clustering de contenidos multilingües: agrupar noticias o reseñas equivalentes entre hindi, maratí y tamil con 384 dimensiones y tamaño reducido (47 MB en 8 bits).
- Clasificación de intención en asistentes conversacionales: puntuaciones de intención de 56-62 en MASSIVE sobre los idiomas cubiertos, útil para enrutado de consultas antes de un LLM.
- Análisis de sentimiento de reseñas: precisión media de 81,3 en IndicSentiment para monitorización de opiniones en comercio electrónico.
- Reranking en pipelines RAG: el autor reporta 84,0 en la tarea MTEB de reranking, apropiado como segunda etapa tras un recuperador léxico.
- Búsqueda transfronteriza inglés-hindi/tamil: similitud de significados entre inglés y lengua índica (IndicCrosslingualSTS medio de 50,9), útil para catálogos bilingües.
- Despliegue en dispositivos con recursos limitados: el tamaño de 47 MB en 8 bits permite ejecutar en CPU con ONNX Runtime en un servicio backend de bajo coste.

## Benchmarks y rendimiento

El autor publica las siguientes puntuaciones (escala 0-100) en MTEB 2.28.18. La estimación de Elo del autor es de aproximadamente 1235, lo que situaría a Kaveri en la posición 21 de 138 en el ranking MTEB Indic a 26 de diciembre de 2026; se trata de una estimación propia del autor con margen típico de 56 puntos y no una clasificación oficial.

| Tipo de tarea | Tareas | Media |
|---|---:|---:|
| Emparejamiento de traducciones | 2 | 70,5 |
| Clasificación | 12 | 65,3 |
| Clustering | 1 | 34,6 |
| Similitud de pares de frases | 1 | 73,3 |
| Reranking | 1 | 84,0 |
| Retrieval | 2 | 85,2 |
| Similitud de significado | 1 | 50,9 |

Rendimiento por idioma (extracto representativo):

| Idioma | Búsqueda (Belebele) | Escritura romanizada (Dakshina) | Similitud EN-índico | Intención (MASSIVE) | Sentimiento |
|---|---:|---:|---:|---:|---:|
| Hindi | 86,2 | 95,1 | 69,6 | 60,9 | 83,2 |
| Bengali | 88,0 | 88,9 | 57,5 | 57,8 | 80,7 |
| Malayalam | 88,9 | 87,3 | 62,1 | 61,7 | 82,4 |
| Marathi | 88,9 | 91,8 | 55,8 | no disponible | 81,8 |
| Tamil | 87,2 | 77,4 | 51,4 | 56,2 | 81,0 |
| Telugu | 84,5 | 85,4 | 48,4 | 57,2 | 81,1 |
| Urdu | 87,1 | 83,6 | 21,2 | 58,1 | 82,4 |
| Gujarati | 80,7 | 95,3 | 61,0 | no disponible | 82,5 |
| Odia | 85,7 | no disponible | 15,5 | no disponible | 79,5 |
| Asamés | 77,3 | no disponible | 48,7 | no disponible | 78,9 |
| **Media** | **85,1** | **89,0** | **50,9** | **58,4** | **81,3** |

Prueba de 900 preguntas Belebele en tres modalidades (puntuación de acierto al primer pasaje correcto):

| Pasajes | Escritura nativa | Letras latinas | Inglés | Acierto en las tres |
|---|---:|---:|---:|---:|
| Hindi | 78,0 | 52,6 | 81,7 | 48,9 |
| Kannada | 75,3 | 48,9 | 78,6 | 44,8 |

No se han publicado comparaciones directas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 181 MB en fp32 (pesos) o 47 MB en 8 bits, más el margen de activaciones para lotes de hasta 512 tokens y los 45,3M de pesos. Es viable en tarjetas de 2-4 GB sin compresión.
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM; A100 o H100 solo resultarían ventajosas para lotes masivos de indexación.
- Cabe en GPU de consumo: sí, en cualquier RTX desde la serie 2000, y también en CPU.
- Opciones de despliegue: sentence-transformers, ONNX Runtime (la ruta sin código remoto), vLLM y ollama no se han validado en la información disponible; TGI no se menciona.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Idiomas | Licencia | Notas |
|---|---:|---:|---:|---|---|---|
| apracv/kaveri-embedding-45m | 45,3M (19,1M activos sin embeddings) | 512 tokens | 384 | 13 índicos + en | MIT | Añadido para texto romanizado |
| cidcodes/indic-e5-small (base) | No disponible | No disponible | No disponible | No disponible | No disponible | Modelo base del que deriva Kaveri |
| Alternativas MTEB Indic | No disponible en la información | No disponible | No disponible | No disponible | No disponible | El autor indica posición estimada 21/138 por Elo ~1235 |

No se dispone en la información proporcionada de cifras concretas de modelos comparables adicionales (multilingual-e5-small, LaBSE, parafrasis multilingüe de parámetros similares) para construir una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La posición en MTEB Indic (Elo ~1235, puesto 21 de 138) es una estimación del autor, no un resultado oficial; el margen típico es de 56 puntos.
- La tarea de retrieval XQuAD (93,6) se solapa con los datos de entrenamiento, lo que infla la media de retrieval (85,2).
- Rendimiento bajo en similitud de significado entre inglés y algunos idiomas: urdú (21,2) y odia (15,5) son valores muy inferiores a la media de 50,9.
- En la prueba de tres modalidades, el acierto con letras latinas cae a 52,6 (hindi) y 48,9 (canarés) frente a 78,0 y 75,3 en escritura nativa; el acierto simultáneo en las tres modalidades es 48,9 y 44,8.
- Las preguntas en letras latinas del experimento se generaron con una herramienta y el modelo se entrenó con transcripciones similares, por lo que puede existir sesgo favorable en esa evaluación.
- Clustering con puntuación muy baja (34,6), por debajo de la mayoría de tareas; no es adecuado como único método para agrupar contenidos.
- Requiere `trust_remote_code=True` en la ruta sentence-transformers, lo que implica ejecutar código arbitrario del repositorio; la ruta ONNX evita esta dependencia pero obliga a anteponer manualmente `query: ` o `passage: `.
- El aliasing de idiomas no cubre idiomas no listados; fuera de los 14 idiomas soportados el comportamiento no está garantizado.
- Licencia MIT, sin restricciones para uso comercial, pero el autor no proporciona garantías sobre sesgos culturales o políticos en los datos de entrenamiento.
- Al ser un modelo de embeddings no genera texto: no debe usarse para respuestas generativas ni como filtro de seguridad por sí mismo.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/apracv/kaveri-embedding-45m
- Modelo base: https://huggingface.co/cidcodes/indic-e5-small
- Archivo de créditos referenciado en la model card: https://huggingface.co/apracv/kaveri-embedding-45m/blob/main/CREDITS.md
- Carpeta ONNX: https://huggingface.co/apracv/kaveri-embedding-45m/tree/main/onnx
- Código de arquitectura: https://huggingface.co/apracv/kaveri-embedding-45m/blob/main/modeling_kaveri.py
- Imagen de arquitectura: https://huggingface.co/apracv/kaveri-embedding-45m/resolve/main/assets/architecture.png
