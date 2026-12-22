# amado2020/islam-museum-static-en

## Resumen

`islam-museum-static-en` es un modelo de embeddings estáticos en inglés desarrollado por el usuario amado2020 para el proyecto islam.museum, un museo digital abierto dedicado al islam, su historia, personas, lugares y libros. No es una red neuronal: se trata de una tabla de vectores de palabras (384 dimensiones) construida desde cero, donde cada vector de texto se obtiene como suma ponderada de los vectores de sus palabras. Con 40.048.531 parámetros en pesos y un repositorio de 0,2 GB, su función es la búsqueda semántica de pasajes en corpus de temática islámica, no la generación de respuestas.

El modelo se entrenó exclusivamente con texto en inglés procedente de cuatro sitios del proyecto (islam.museum, university.islam.museum, school.islam.museum y theory.islam.museum), con 352.868 pasajes utilizados tras excluir 29.664 pasajes que habían sido traducidos automáticamente o generados con IA. Su relevancia actual reside en que permite ejecutar búsqueda semántica offline con solo numpy o JavaScript, sin GPU ni infraestructura de inferencia neuronal, lo que facilita el despliegue en entornos educativos o de bajo recursos. El autor lo describe explícitamente como el modelo "pequeño" de un conjunto planificado, el más ligero y no el más preciso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos de palabras y subpalabras (tabla de vectores, sin red neuronal) |
| Parametros totales | 40.048.531 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings por pasaje, no generativo) |
| Tipos de cuantizacion | Pesos en 16 bits (safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (model.safetensors, 80,2 MB en 16 bits); cargadores en Python y JavaScript |

## Arquitectura y entrenamiento

La arquitectura es una tabla de vectores estáticos: cada palabra y cada grupo corto de letras dentro de palabras tiene asociado un vector de 384 números. El vector de un texto se calcula como la suma ponderada de los vectores de sus palabras. No hay red neuronal que ejecutar; la inferencia requiere únicamente numpy en Python o JavaScript plano. El vocabulario comprende 44.178 raíces de palabras más 60.000 ranuras de grupos de letras. Los cargadores en Python y JavaScript producen los mismos vectores (diferencia máxima de 1,3e-07 sobre 2.305 textos).

El entrenamiento se realizó desde cero, sin modelo preentrenado: se partió de recuentos de coocurrencia de palabras cercanas y después se entrenó para acercar una pregunta a su respuesta y un título a su página. Se usó un único Apple M4 Max con 128 GB de RAM y cada ejecución de entrenamiento dura unos minutos en su chip gráfico. El corpus de entrenamiento consta de 352.868 pasajes (41.659 de ellos tarjetas de pregunta y respuesta), extraídos de 69.681 páginas con texto de los cuatro sitios. Se excluyeron deliberadamente 29.664 de 382.532 pasajes por estar traducidos automáticamente con Microsoft Word o Google Translate o escritos con Gemini. La versión 1.1.0 reconstruye el modelo sin ese texto; la 1.0.0 sí lo incluía.

## Capacidades

- Búsqueda semántica de pasajes: convierte textos en vectores de 384 dimensiones y permite recuperar los pasajes más cercanos a una consulta.
- Recuperación para RAG: pensado para alimentar sistemas de recuperación aumentada por generación con pasajes del corpus islámico.
- Cobertura temática amplia en inglés: Corán (5.467 versos en traducción de Pickthall), hadices de Sahih al-Bukhari, Sahih Muslim, Sunan Abi Dawud, Jami' al-Tirmidhi, Sunan al-Nasa'i, Sunan Ibn Majah y Muwatta Malik, historia y sira, personas, lugares, edificios, libros, ideas, objetos, inventos y oficios.
- Similitud entre frases (pipeline `sentence-similarity`).
- Ejecución offline sin GPU: solo numpy o JavaScript.
- No genera texto, no responde preguntas, no verifica la veracidad de un pasaje y no emite dictámenes religiosos.
- No razona entre varios pasajes; las consultas largas que combinan muchas personas y lugares son su punto más débil esperado.
- Solo inglés.

## Casos de uso

- Búsqueda semántica en una biblioteca digital islámica: indexar los 352.868 pasajes del corpus y recuperar los más relevantes para una consulta en inglés, con ejecución local en numpy o JavaScript y sin necesidad de GPU.
- Motor de recuperación para RAG sobre textos islámicos: usar los vectores como primer paso de un pipeline que recupere pasajes del Corán, hadices o lecciones universitarias antes de pasarlos a un modelo generativo.
- Aplicación educativa offline: integrar el modelo en una aplicación de escuela o universidad que funcione sin conexión, ya que los cargadores en JavaScript permiten búsqueda en el navegador.
- Exploración de biografías y lugares: localizar pasajes sobre personas (47.888 pasajes) o lugares (10.947 pasajes) a partir de descripciones en lenguaje natural.
- Búsqueda de libros y obras: recuperar pasajes sobre obras y libros (22.792 pasajes) para catálogos o fichas bibliográficas.
- Asistente de estudio de hadices: encontrar reportes concretos entre las colecciones indexadas (Sahih al-Bukhari, Sahih Muslim, Sunan Abi Dawud, Jami' al-Tirmidhi, Sunan al-Nasa'i, Sunan Ibn Majah, Muwatta Malik) a partir de una descripción temática.
- Clasificación y agrupación de pasajes: usar los vectores para agrupar documentos similares en tareas de curación de contenidos del museo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que existen resultados de pruebas ("see the test results") y que se reservaron páginas y cursos para evaluación, pero no incluye cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo no requiere GPU. Los pesos ocupan 80,2 MB en 16 bits y el repositorio completo 0,2 GB.
- GPU recomendadas: ninguna; la inferencia es una suma ponderada de vectores ejecutada en CPU.
- Cabe en cualquier equipo: el entrenamiento se realizó en un Apple M4 Max con 128 GB, pero la inferencia solo necesita numpy o JavaScript.
- Opciones de despliegue: cargadores propios en Python (numpy) y JavaScript; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles; al ser una suma de vectores, la latencia depende del tamaño del índice y del hardware de CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensiones | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| islam-museum-static-en | Embeddings estáticos | 384 | No aplica | CC-BY-SA-4.0 | Hugging Face |
| Modelos de sentence-transformers (p. ej. familia MiniLM) | Red neuronal transformer | 384 | 512 tokens típicamente | Variable según modelo | Hugging Face |
| Modelos de embeddings multilingües (p. ej. familia LaBSE) | Red neuronal transformer | 768 | 512 tokens típicamente | Variable según modelo | Hugging Face |

No se dispone de datos de rendimiento del modelo frente a estas alternativas en la información proporcionada. La diferencia principal es que islam-museum-static-en no requiere red neuronal ni GPU y está especializado en el dominio islámico en inglés, mientras que las alternativas citadas son transformers genéricos con mayor coste computacional.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas.
- No genera respuestas ni verifica la veracidad de los pasajes; no emite dictámenes religiosos.
- No razona entre varios pasajes; las consultas largas que combinan muchas personas y lugares son su punto más débil esperado.
- Cobertura del Corán limitada en explicaciones: solo 263 páginas de versos conservan notas en inglés de al-Tabari (la versión 1.0.0 tenía 4.396), porque la mayoría eran traducciones automáticas y se excluyeron.
- Hadices incompletos: muchas tarjetas de hadiz contienen solo una descripción de una línea (unos 9.454 pasajes), no el texto completo del reporte; gran parte de la prosa de la Muwatta se excluyó.
- Los exploradores del museo (mapa de lugares, compañeros, inventos, oficios, cronología y otros) son vistas de los datos y no aportan pasajes adicionales.
- El autor lo describe como el modelo más ligero y no el más preciso de un conjunto planificado.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y compartir igual; las obras derivadas deben distribuirse bajo la misma licencia.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de recuperar pasajes poco relevantes en consultas complejas.

## Enlaces

- Hugging Face: https://huggingface.co/amado2020/islam-museum-static-en
- Museo: https://islam.museum
- Universidad: https://university.islam.museum
- Escuela: https://school.islam.museum
- The Theory of Islam: https://theory.islam.museum
