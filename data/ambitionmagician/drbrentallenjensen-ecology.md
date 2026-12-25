# ambitionmagician/drbrentallenjensen-ecology

## Resumen

Ecology Specialist (Demo) es un modelo de lenguaje de 3.075 millones de parámetros derivado de HuggingFaceTB/SmolLM3-3B, publicado por el autor ambitionmagician (Dr. Brent Allen Jensen, investigador independiente de Radical Blueprinting Research). Se trata de un ajuste especializado en ecología distribuido en formato GGUF cuantizado Q4_K_M (aproximadamente 1,9 GB), pensado para ejecutarse de forma completamente local y sin conexión en hardware convencional.

El modelo resuelve un caso de uso acotado: responder preguntas en inglés sobre poblaciones, comunidades y ecosistemas (crecimiento poblacional, cambios de hábitat, servicios ecosistémicos), así como servir de apoyo de estudio con explicaciones, comparaciones, ejemplos resueltos y cuestionarios. Su relevancia radica en que es un modelo pequeño, de licencia permisiva (Apache-2.0) y con despliegue trivial vía Ollama o cualquier runner compatible con llama.cpp, lo que lo hace apropiado para escenarios de campo o entornos sin acceso a la nube.

El autor lo presenta explícitamente como una demo gratuita: el modelo es pequeño y puede ser fluido pero incorrecto, y no sustituye el juicio profesional ni las fuentes primarias. La model card no detalla arquitectura interna, longitud de contexto ni composición del dataset de entrenamiento, por lo que esos datos figuran como no disponibles en esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SmolLM3-3B; detalles internos no disponibles) |
| Parámetros totales | 3.075.098.624 (~3,075 mil millones) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (única publicada en el repo) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`) |

Datos adicionales del Hub: pipeline `text-generation`, tags `ecology`, `specialist`, `endpoints_compatible`, `conversational`; tamaño del repositorio 1,9 GB; 139 descargas y 0 likes en el momento de la consulta; creado el 2026-12-19 y actualizado el 2026-12-25.

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B de Hugging Face (HuggingFaceTB) como modelo base. Según la model card, se le aplicó un adaptador especializado en ecología que fue fusionado (merged) con el modelo base y posteriormente cuantizado a GGUF Q4_K_M. No se especifican detalles de la arquitectura interna de SmolLM3-3B en la información disponible (número de capas, tipo de atención, uso de atención lineal o decodificación especulativa, etc.), por lo que no es posible confirmarlos aquí.

Respecto al entrenamiento, la única evidencia cuantitativa publicada por el autor es una "sealed exam receipt" que reporta un delta de +0,7224 en F1 medio por conjunto de tokens (mean token-set F1) sobre el modelo base en un examen de ecología held-out compuesto por drills con plantilla in-distribution. El propio autor advierte que la puntuación de un drill no garantiza rendimiento en campo. No se informa del número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés orientada a contenido de ecología: poblaciones, comunidades y ecosistemas.
- Modelado y explicación de crecimiento poblacional.
- Evaluación y descripción de cambios de hábitat.
- Explicación de conceptos de servicios ecosistémicos.
- Apoyo al estudio: explicar ideas de forma sencilla, comparar dos opciones, desarrollar ejemplos resueltos paso a paso.
- Generación de cuestionarios de repaso para exámenes.
- Redacción de preguntas para consultar a un experto real.
- Conversación multi-turno básica (tag `conversational`; longitud de contexto no disponible).
- Ejecución completamente offline, sin nube ni cuenta de usuario.
- No se mencionan capacidades de tool calling, function calling, razonamiento agéntico multi-paso, visión, audio ni modo de pensamiento explícito (etiquetas think) en la información proporcionada.

## Casos de uso

- Apoyo al estudio de ecología de nivel universitario o de secundaria: el modelo actúa como compañero de estudio que explica conceptos, resuelve ejemplos paso a paso y genera preguntas de repaso; es adecuado por su especialización declarada y su ejecución local sin coste de API.
- Trabajo de campo sin conectividad: al ejecutarse con Ollama o llama.cpp desde un portátil, permite consultar conceptos de ecología en aviones, zonas rurales o lugares sin cobertura, gracias a que el fichero GGUF ocupa solo 1,9 GB.
- Cálculo conceptual de crecimiento poblacional: útil para obtener explicaciones y planteamientos iniciales de modelos de crecimiento que luego el usuario valida con herramientas numéricas o fuentes primarias.
- Evaluación divulgativa de cambios de hábitat: sirve para generar descripciones y marcos de análisis que un investigador puede contrastar y completar.
- Docencia y divulgación: el modelo puede redactar explicaciones sencillas y comparaciones entre opciones (por ejemplo, distintos enfoques de gestión de servicios ecosistémicos) para material didáctico preliminar.
- Preparación de entrevistas con expertos: ayuda a formular preguntas específicas para consultar a especialistas de verdad, sin sustituir la conversación con el profesional.
- Despliegue en entornos de pruebas y demos: al ser compatible con endpoints y con runners GGUF, puede integrarse en prototipos de asistentes temáticos con requisitos de privacidad (datos que no salen de la máquina).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

La única métrica reportada por el autor es la del "sealed exam receipt": un delta de +0,7224 en F1 medio por conjunto de tokens (mean token-set F1) respecto al modelo base SmolLM3-3B sobre un examen de ecología held-out con drills de plantilla in-distribution. El propio autor matiza que una puntuación de drill no constituye una garantía de rendimiento en campo.

| Evaluación | Este modelo vs. base | Contexto |
|---|---|---|
| Examen de ecología held-out (F1 medio por token-set) | +0,7224 sobre SmolLM3-3B | Drills con plantilla in-distribution; no extrapolable a campo |

## Requisitos de hardware

- Tamaño del fichero GGUF Q4_K_M: aproximadamente 1,9 GB; el repositorio completo ocupa 1,9 GB.
- VRAM/RAM estimada para inferencia: alrededor de 2–3 GB con la cuantización Q4_K_M (el tamaño del fichero más la sobrecarga de contexto y el runtime); no se publican cifras oficiales.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090 o incluso CPU con suficiente RAM, dado el tamaño reducido del modelo.
- No se requieren GPU de centro de datos (A100, H100) ni despliegues multi-GPU para el uso previsto.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-ecology`) y cualquier runner compatible con llama.cpp.
- Compatibilidad con endpoints declarada en los tags del Hub (`endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ecology Specialist (Demo) | ~3,075 B | No disponible | Ecología (adaptador fusionado sobre SmolLM3-3B) | Apache-2.0 | GGUF en Hugging Face y Ollama |
| SmolLM3-3B (modelo base) | ~3 B | No disponible en esta ficha | Propósito general | No disponible en esta ficha | Hugging Face |
| Otros especialistas GGUF del mismo autor o de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación verificable con la información disponible es frente a SmolLM3-3B, donde el autor reporta una mejora de +0,7224 en F1 medio por token-set en su examen de ecología held-out. No se dispone de datos para comparar con alternativas de la misma categoría (especialistas en ecología de tamaño similar), por lo que no es posible presentar comparativas adicionales fiables.

## Limitaciones y advertencias

- El propio autor advierte de que es un modelo demo pequeño y que "puede ser fluido y estar equivocado": riesgo de alucinación relevante en contenido científico.
- Recomendación explícita del autor: verificar cualquier dato que sostenga una decisión contra fuentes primarias.
- No es un sustituto del juicio profesional titulado, de las regulaciones vigentes ni de los procedimientos de sitio.
- Cobertura lingüística limitada al inglés; el uso en castellano no está soportado según los metadatos.
- Longitud de contexto, composición del dataset de entrenamiento y técnicas de alineación no están documentadas, lo que dificulta evaluar sesgos y comportamiento en temas fuera de dominio.
- El único benchmark publicado es interno, con plantilla in-distribution y declarado por el autor como no extrapolable a campo; no hay evaluación independiente.
- Licencia Apache-2.0: permisiva para uso comercial, pero conviene revisar las condiciones heredadas del modelo base SmolLM3-3B antes de producción.
- Repositorio con pocas descargas (139) y 0 likes: madurez y validación comunitaria reducidas.
- Solo se distribuye una cuantización (Q4_K_M), lo que limita el ajuste fino entre precisión y recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-ecology
- Demo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-ecology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
