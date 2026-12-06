# mahmudnosirov/context-extractor

## Resumen

Context Extractor es un modelo de extracción de frases guiado por consulta (query-focused sentence extraction) desarrollado por el usuario mahmudnosirov. Se trata de un cross-encoder de clasificación de tokens construido sobre mMiniLMv2-L6-H384, destilado de XLM-R Large, y ajustado específicamente para identificar, dentro de un texto largo, qué frases resultan relevantes para responder a una búsqueda dada. El modelo está especializado en uzbeko y ruso, dos idiomas con escasa cobertura en herramientas de este tipo.

El problema que resuelve es muy concreto: reducir textos extensos a las frases que realmente importan antes de pasárselos a un LLM. En lugar de enviar documentos completos al modelo generativo (con el coste en tokens y el riesgo de dilución de contexto que ello implica), Context Extractor actúa como un filtro previo que conserva únicamente las oraciones relevantes para la consulta. En el ejemplo de la model card, reduce un texto de 1.709 caracteres a 176 (un 10%), manteniendo solo las dos frases sobre el precio del iPhone 17.

Con 106,8 millones de parámetros totales (de los cuales 96 millones corresponden al vocabulario de 250.000 tokens), 6 capas y un tamaño oculto de 384, el modelo es ligero y rápido: según el autor, es 10 veces más rápido que XLM-R Large. Su ventana de entrada es de 512 tokens, con la consulta limitada a 64 tokens, y los textos más largos se procesan en ventanas sucesivas con la consulta antepuesta en cada una.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder (mMiniLMv2-L6-H384, 6 capas, hidden size 384), clasificación de tokens |
| Parametros totales | 106.846.465 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada (consulta limitada a 64 tokens; textos largos procesados en ventanas) |
| Tipos de cuantizacion | float16 (GPU) y float32 (CPU) documentados; no se indican otras |
| Idiomas soportados | Uzbeko (latino y cirílico) y ruso |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en mMiniLMv2-L6-H384, un transformer de 6 capas y 384 dimensiones ocultas destilado de XLM-R Large por Nils Reimers. Sobre esa base se aplicó una pasada de entrenamiento de palabras enmascaradas (masked-word training) con 479 millones de tokens de textos públicos de Telegram y YouTube de Uzbekistán (dataset uzbekistan-media-2025-2026: publicaciones, mensajes de grupo, comentarios, títulos de vídeos y transcripciones). La composición de ese corpus es 51% uzbeko en alfabeto latino, 21,5% uzbeko en cirílico y 27% ruso.

La fase de ajuste para puntuación de frases utilizó 16,2 millones de pares (consulta, texto). Las 97.423 consultas fueron generadas por Gemini a partir de textos semilla, cubriendo temas, nombres, cambios de alfabeto, cambios de idioma y errores ortográficos. Los textos candidatos se recuperaron por similitud semántica con multilingual-e5-large-instruct, y Gemini seleccionó los fragmentos que un humano usaría para responder. El etiquetado es a nivel de token (1 para tokens de fragmentos seleccionados, 0 para el resto) con entropía cruzada binaria, una época sobre 2,79B tokens, AdamW con learning rate 5e-5, warm-up del 6%, weight decay 0,01 y lotes de 16.384 tokens. El entrenamiento completo requirió unos 50 minutos en una RTX 5090.

La innovación principal es el enfoque de ventanas deslizantes con la consulta repetida al inicio de cada ventana, junto con la agregación de puntuaciones por token promediadas por frase. Los textos se dividen en fragmentos de hasta unos 150 caracteres (el modelo se entrenó con esa longitud), uniendo piezas muy cortas a sus vecinas.

## Capacidades

- Extracción de frases relevantes para una consulta dada dentro de un texto largo, con una puntuación por frase (media de los logits de sus tokens; por encima de 0 indica relevancia).
- Procesamiento de textos que exceden la ventana de 512 tokens mediante ventanas sucesivas con la consulta antepuesta.
- Manejo de consultas en uzbeko (latino y cirílico) y ruso, incluyendo variaciones de alfabeto, idioma cruzado y errores ortográficos.
- Segmentación automática de textos en frases mediante el script predict.py incluido en el repositorio.
- Soporte de particiones personalizadas mediante el parámetro parts en la función score.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es exclusivamente un modelo de clasificación de tokens.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Filtrado previo para RAG: antes de enviar documentos recuperados a un LLM generativo, Context Extractor selecciona solo las frases que responden a la consulta del usuario, reduciendo drásticamente el número de tokens de entrada y el coste por consulta.
- Atención al cliente en uzbeko y ruso: dado un historial largo de conversación o una base de conocimiento, el modelo identifica las frases relevantes para la pregunta del cliente y las pasa al modelo generativo, mejorando la precisión y reduciendo la latencia.
- Búsqueda semántica en medios de Uzbekistán: sobre el corpus de Telegram y YouTube con el que fue entrenado, permite localizar fragmentos concretos (precios, nombres, eventos) dentro de publicaciones y transcripciones extensas.
- Resumen extractivo de noticias: en un feed de noticias en uzbeko, el modelo conserva únicamente las frases que responden a un tema de interés (por ejemplo, "metro de Taskent nuevas estaciones") y descarta el resto.
- Moderación y triaje de comentarios: identificación de comentarios o fragmentos que abordan un tema concreto dentro de grandes volúmenes de mensajes de grupo, útil para equipos de soporte o investigación.
- Extracción de datos de transcripciones: a partir de transcripciones de mensajes de voz o subtítulos, localizar las frases que contienen la información buscada (precios, fechas, ubicaciones) para su posterior procesamiento estructurado.
- Preprocesado en pipelines de CI/CD documental: integrado como paso previo en un pipeline que alimenta a un LLM, reduce el tamaño de los documentos de entrada y los costes de inferencia.

## Benchmarks y rendimiento

La model card reporta una evaluación sobre 300 consultas reservadas, con 66.178 pares (consulta, texto) y 389.681 fragmentos, de los cuales 60.352 fueron seleccionados por Gemini.

| Metrica | Valor |
|---|---|
| Part AUC (seleccionado vs no seleccionado) | 0,919 |
| Velocidad relativa | 10 veces más rápido que XLM-R Large |
| Tiempo de entrenamiento | ~50 minutos en una RTX 5090 |
| Reducción en el ejemplo de la model card | 24 frases a 2 frases (10% de los caracteres conservados) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 214 MB en float16 (según la model card) y alrededor de 428 MB en float32.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4060, RTX 4090 o superiores. El autor entrenó en una RTX 5090, pero la inferencia es viable en hardware muy inferior.
- Cabe en cualquier GPU consumer y también en CPU (con float32).
- Opciones de despliegue: transformers (documentado en la model card), el script predict.py incluido en el repositorio, y potencialmente vLLM o TGI al ser un modelo de clasificación de tokens compatible con endpoints. No se documentan integraciones con llama.cpp u Ollama.
- Latencia y throughput: no se proporcionan cifras absolutas; la model card solo indica que es 10 veces más rápido que XLM-R Large. El tamaño del repositorio es de 0,7 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Tarea | Licencia |
|---|---|---|---|---|---|
| Context Extractor (mahmudnosirov) | 106,8 M | 512 tokens | Uzbeko, ruso | Extracción de frases por consulta | no disponible |
| XLM-R Large (referencia de velocidad) | ~560 M | 512 tokens | Multilingüe (100 idiomas) | Codificador general | MIT |
| mMiniLMv2-L6-H384 (base) | ~107 M | 512 tokens | Multilingüe | Codificador general destilado | MIT |
| multilingual-e5-large-instruct (usado en el pipeline de datos) | ~560 M | 512 tokens | Multilingüe | Embeddings de recuperación | MIT |

La comparativa directa con alternativas de extracción de frases guiadas por consulta en uzbeko y ruso no está disponible en la información proporcionada. Frente a XLM-R Large, la ventaja declarada es de 10 veces más velocidad con un tamaño cinco veces menor. Frente a la base mMiniLMv2, añade el ajuste específico para puntuación de relevancia a nivel de frase en los dos idiomas objetivo.

## Limitaciones y advertencias

- La licencia no está disponible, lo que impide confirmar si el uso comercial está permitido; es un riesgo importante para producción.
- El modelo solo cubre uzbeko (latino y cirílico) y ruso; no se ha validado en otros idiomas, aunque la base sea multilingüe.
- La ventana de entrada es de 512 tokens y la consulta se trunca a 64 tokens; consultas muy largas o textos que excedan varias ventanas pueden perder contexto.
- El modelo se entrenó con fragmentos de hasta unos 150 caracteres; frases mucho más largas pueden puntuarse de forma menos fiable.
- Las puntuaciones son logits por token promediados por frase; el umbral de 0 es una guía, no una probabilidad calibrada, por lo que en producción conviene ajustar el umbral según el caso de uso.
- Riesgo de sesgo derivado del corpus de entrenamiento (Telegram y YouTube de Uzbekistán), que puede infrarepresentar registros formales o variedades dialectales.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la selección de frases; el AUC de 0,919 deja margen de error.
- El modelo fue creado en diciembre de 2026 según los metadatos, con 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción ni validación independiente.
- No se documentan sesgos específicos ni evaluaciones de robustez más allá de la métrica de AUC.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahmudnosirov/context-extractor
- Modelo base: https://huggingface.co/nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large
- Dataset de entrenamiento: https://huggingface.co/datasets/mahmudnosirov/uzbekistan-media-2025-2026
- Script predict.py: incluido en el repositorio del modelo en Hugging Face
