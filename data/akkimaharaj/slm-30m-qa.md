# AkkiMaharaj/slm-30m-qa

## Resumen

SLM-30M-QA es un modelo de lenguaje de tipo decoder-only con 30 millones de parámetros, desarrollado por AkkiMaharaj como proyecto personal de aprendizaje. Se trata de un ajuste fino (fine-tuning) del modelo base slm-30m-base, un GPT construido desde cero, adaptado específicamente para tareas de respuesta a preguntas (question-answering) en inglés. El modelo se distribuye bajo licencia MIT y su repositorio ocupa 0,8 GB.

El modelo no pretende competir con asistentes de producción: su autor lo describe explícitamente como un artefacto educativo orientado a comprender el proceso completo de ajuste por instrucciones, incluyendo la mezcla de datasets, el enmascaramiento de la función de pérdida y la evaluación más allá de la validation loss. La relevancia de esta ficha es, por tanto, documental y pedagógica: sirve como referencia de un pipeline de fine-tuning de extremo a extremo sobre un modelo minúsculo.

La información disponible sobre arquitectura interna, longitud de contexto y detalles de preentrenamiento es escasa; el autor remite al modelo base para esos datos, que no se incluyen en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT construido desde cero) |
| Parámetros totales | 30 millones (aproximado, según el nombre del modelo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`finetuned.pt`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de aproximadamente 30 millones de parámetros, construido desde cero por el autor y preentrenado en el modelo base slm-30m-base. El ajuste fino se realizó sobre una mezcla de tres fuentes: Databricks Dolly-15k (filtrado a categorías cortas y directas), Alpaca-Cleaned (aproximadamente 4.000 ejemplos muestreados) y pares de pregunta-respuesta anclados en Wikipedia extraídos de las frases iniciales de los artículos.

El autor documenta dos decisiones técnicas destacables. La primera es la corrección de un bug de alineación de objetivos: los pesos de embedding y de salida estaban atados (tied), lo que permitía al modelo aprender un atajo trivial de "copiar el token actual"; se implementó el desplazamiento correcto del objetivo next-token con enmascaramiento del prompt mediante `-100`. La segunda es la selección de checkpoints: en lugar de fiarse solo de la validation loss con teacher forcing (que oculta la degeneración), cada checkpoint se evaluó con generación libre sobre preguntas de prueba, aceptándose únicamente aquellos cuyas salidas no fueran repetitivas ni vacías.

No se dispone de información sobre el número de tokens de preentrenamiento, la composición del corpus del modelo base ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y respuesta a preguntas en inglés, con el formato de prompt `### Question:\n<tu pregunta>\n\n### Answer:\n`.
- Ajuste por instrucciones sobre datasets de tipo Dolly y Alpaca, orientado a respuestas cortas y directas.
- Inferencia con temperature scaling, top-k sampling y penalización de repetición para mitigar bucles degenerativos.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Docencia y formación en fine-tuning: el modelo sirve como ejemplo reproducible de un pipeline completo que abarca mezcla de datasets, enmascaramiento del prompt en la pérdida y evaluación con generación libre, adecuado para cursos y tutoriales.
- Pruebas de infraestructura de inferencia: por su tamaño mínimo, permite validar scripts de carga de pesos PyTorch, plantillas de prompt y parámetros de muestreo en entornos sin GPU antes de escalar a modelos mayores.
- Experimentos de alineación de objetivos: el bug de pesos atados documentado por el autor convierte al modelo en un caso de estudio útil para entender por qué el target shifting y el masking son imprescindibles en modelos con embeddings atados.
- Prototipado de evaluación cualitativa: su selección de checkpoints mediante generación libre sobre preguntas de prueba ilustra una metodología aplicable a modelos mayores donde la validation loss no refleja la calidad real.
- Demostraciones educativas de QA de dominio acotado: con preguntas sencillas y respuestas cortas, puede usarse en talleres para mostrar las diferencias entre un modelo de 30M y asistentes instruidos de mayor tamaño.
- Referencia de licencia permisiva: al distribuirse bajo MIT, puede integrarse en materiales docentes, repositorios de ejemplo y plantillas de proyecto sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado el tamaño de 30 millones de parámetros (aproximadamente 120 MB en FP32); no se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también es viable la inferencia en CPU, como sugiere el propio ejemplo del autor con `map_location="cpu"`.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: el autor solo documenta carga directa con `torch.load` sobre un fichero `finetuned.pt`; no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| SLM-30M-QA | ~30M | No disponible | MIT | QA educativo, decoder-only |
| slm-30m-base | ~30M | No disponible | No disponible | Modelo base del mismo autor |
| Alternativas de tamaño similar | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría con la que contrastar rendimiento.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo no está pensado como sistema de QA de producción y debe tratarse como un artefacto de aprendizaje.
- El reducido número de parámetros y los datos de ajuste limitados producen respuestas inconsistentes o superficiales en comparación con modelos instruidos de mayor tamaño.
- Riesgo elevado de alucinación y de respuestas incorrectas, especialmente fuera del dominio de las preguntas cortas y directas de los datasets de ajuste.
- Idiomas: solo inglés; no se documenta soporte para castellano ni otras lenguas.
- Longitud de contexto no documentada, lo que impide planificar conversaciones multi-turno largas.
- Sesgos conocidos: no documentados, pero previsiblemente heredados de Dolly-15k, Alpaca-Cleaned y Wikipedia.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías; conviene conservar el aviso de copyright.
- No se documenta compatibilidad con formatos GGUF ni con motores de inferencia optimizados, lo que limita su despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AkkiMaharaj/slm-30m-qa
- Modelo base: https://huggingface.co/AkkiMaharaj/slm-30m-base
