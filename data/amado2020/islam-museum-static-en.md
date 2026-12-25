# amado2020/islam-museum-static-en

## Resumen

`islam-museum-static-en` es un modelo de embeddings estáticos en inglés desarrollado por el usuario amado2020 para el proyecto islam.museum, un museo digital abierto dedicado al islam, su historia, personas, lugares, libros e ideas. Su función es la búsqueda semántica de pasajes: convierte texto en vectores de 384 dimensiones que permiten recuperar fragmentos relacionados con una consulta, sin generar respuestas ni razonar entre pasajes.

A diferencia de los modelos de embeddings basados en transformers, este es una tabla de vectores de palabras y fragmentos de letras (44.178 raíces más 60.000 espacios de grupos de letras) que se combinan mediante suma ponderada. No requiere red neuronal: se ejecuta con numpy en Python o con JavaScript plano, lo que permite búsqueda completamente offline en hardware muy modesto.

La versión 1.1.0 se reconstruyó excluyendo texto traducido automáticamente por Microsoft Word o Google Translate o escrito con Gemini (29.664 de 382.532 pasajes), y se entrenó desde cero sobre 352.868 pasajes en inglés procedentes de cuatro sitios públicos del proyecto. Es relevante ahora por su enfoque de recuperación ligera y auditable para corpus islámicos en inglés, con licencia CC-BY-SA-4.0 y un modelo hermano de mayor tamaño (islam-museum-embed-en-0.6b) para casos que requieran mayor precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos (tabla de vectores de palabras y n-gramas de letras; suma ponderada, sin red neuronal) |
| Parametros totales | 40.048.531 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no hay ventana de contexto; el vector de un texto es suma ponderada de sus términos) |
| Tipos de cuantizacion | No disponible (pesos en 16 bits en `model.safetensors`; 80,2 MB) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (16-bit); cargadores en Python (numpy) y JavaScript |

## Arquitectura y entrenamiento

El modelo es una tabla de vectores estáticos: cada palabra (44.178 raíces) y cada grupo de letras dentro de palabras (60.000 espacios) tiene asociado un vector de 384 números. El vector de un texto se obtiene como suma ponderada de los vectores de sus términos. No hay transformer ni red neuronal en inferencia; solo se necesita numpy en Python o JavaScript plano. Los cargadores de Python y JavaScript producen los mismos vectores (diferencia máxima de 1,3e-07 sobre 2.305 textos).

Se entrenó desde cero, sin modelo preentrenado: primero con recuentos de coocurrencia de palabras cercanas y después con entrenamiento para acercar una pregunta a su respuesta y un título a su página. El entrenamiento se realizó en un Apple M4 Max (128 GB), con una ejecución de pocos minutos en la GPU integrada, usando los ajustes elegidos para la versión 1.0.0. El corpus de entrenamiento comprende 352.868 pasajes (41.659 de ellos tarjetas de pregunta y respuesta) procedentes de islam.museum, university.islam.museum, school.islam.museum y theory.islam.museum; se excluyeron deliberadamente 29.664 pasajes por estar traducidos automáticamente o escritos con Gemini. Algunas páginas y cursos se reservaron para pruebas.

## Capacidades

- Búsqueda semántica de pasajes en inglés sobre temas islámicos (Corán en traducción de Pickthall, hadices de las principales colecciones, historia y sira, personas, lugares, edificios, libros, ideas, objetos, inventos, oficios, grupos, citas, cine y deporte).
- Recuperación de información y soporte para pipelines RAG: devuelve pasajes candidatos, no respuestas.
- Similitud entre frases y textos (pipeline `sentence-similarity`).
- Ejecución offline sin red neuronal, con cargadores en Python (numpy) y JavaScript.
- No incluye generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de pensamiento.
- Solo inglés.

## Casos de uso

- Búsqueda semántica local en un corpus islámico en inglés: indexar pasajes del museo, la universidad y la escuela y recuperar los más cercanos a una consulta, ejecutándose en un portátil sin GPU ni conexión.
- Recuperación para RAG en aplicaciones de estudio: usar los pasajes recuperados como contexto para un LLM generador, aprovechando que el modelo es ligero y determinista.
- Herramientas educativas offline: integrar el cargador JavaScript en una web estática para que estudiantes busquen lecciones y tarjetas de pregunta y respuesta sin servidor.
- Exploración de colecciones y catálogos: localizar fichas de personas, lugares, libros o edificios relacionados con un término de búsqueda en el museo digital.
- Búsqueda de hadices y versículos por tema: recuperar pasajes de Sahih al-Bukhari, Sahih Muslim, Sunan Abi Dawud, Jami' al-Tirmidhi, Sunan al-Nasa'i, Sunan Ibn Majah y Muwatta Malik a partir de descripciones temáticas.
- Filtrado y deduplicación de documentos: calcular similitud entre pasajes para agrupar textos relacionados o detectar duplicados en un corpus propio en inglés.
- Prototipado rápido de sistemas de recomendación de contenido: comparar la consulta o el título de una página con el resto del catálogo para sugerir lecturas relacionadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que existen pruebas comparativas frente al modelo mediano `islam-museum-embed-en-0.6b`, que encuentra la página correcta con más frecuencia en la mayoría de las pruebas, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no aplica; no hay red neuronal. El modelo ocupa 80,2 MB en `model.safetensors` (16 bits) y el repositorio completo 0,2 GB.
- GPU recomendadas: no requiere GPU; funciona en CPU con numpy o en JavaScript.
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU y navegadores.
- Opciones de despliegue: cargador Python con numpy, cargador JavaScript; el modelo mediano hermano también se ejecuta en Ollama. No se mencionan vLLM, llama.cpp ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento completo tarda pocos minutos en la GPU de un Apple M4 Max.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensiones | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| islam-museum-static-en (este modelo) | Embeddings estáticos, sin red neuronal | 384 | Inglés | CC-BY-SA-4.0 | Hugging Face, ejecución offline en Python y JavaScript |
| islam-museum-embed-en-0.6b | Embeddings neuronales (modelo mediano del mismo proyecto) | No disponible | Inglés | No disponible en la información proporcionada | Hugging Face y Ollama |
| Otros modelos de embeddings en inglés | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo inglés; no soporta otros idiomas.
- No genera respuestas, no verifica la veracidad de los pasajes y no emite dictámenes religiosos.
- No razona entre varios pasajes; las preguntas largas que combinan muchas personas y lugares son el punto más débil.
- Cobertura limitada de comentarios coránicos: solo 263 páginas de versículos conservan notas en inglés de al-Tabari (la versión 1.0.0 tenía 4.396, excluidas por traducción automática).
- Muchas tarjetas de hadices contienen solo una descripción de una línea, lo que reduce la riqueza semántica de esos pasajes.
- Es el modelo pequeño del proyecto: menos preciso que el modelo mediano en la mayoría de las pruebas.
- Licencia CC-BY-SA-4.0: obliga a atribución y a compartir obras derivadas bajo la misma licencia; revisar compatibilidad antes de uso comercial.
- Riesgo de falsos positivos en similitud por la naturaleza de los vectores estáticos, especialmente con consultas ambiguas.

## Enlaces

- Hugging Face: https://huggingface.co/amado2020/islam-museum-static-en
- Modelo mediano: https://huggingface.co/amado2020/islam-museum-embed-en-0.6b
- Museo: https://islam.museum
- Universidad: https://university.islam.museum
- Escuela: https://school.islam.museum
- The Theory of Islam: https://theory.islam.museum
