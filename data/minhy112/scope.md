# minhy112/SCOPE

## Resumen

SCOPE es un repositorio de checkpoints de investigación del proyecto SCOPE-KG, desarrollado por el usuario minhy112. No se trata de un modelo base independiente, sino de un conjunto de cabezas lectoras (reader heads) y adaptadores entrenados sobre el backbone compartido Qwen/Qwen3-8B, junto con pesos de retriever y selector cuando corresponde. El objetivo declarado es la comparación controlada de métodos sobre ScienceQA y sobre un resplit documentado texto-imagen de MultiModalQA, enmarcado en tareas de question answering multimodal con apoyo en grafos de conocimiento.

El repositorio se publica como material de investigación en progreso (work-in-progress) y el propio autor advierte explícitamente de que la existencia de un checkpoint no constituye evidencia de que SCOPE supere a MIRA ni de que el artículo esté completo. Los checkpoints incluyen configuración y procedencia SHA-256, pero no los pesos del modelo base, las imágenes o textos de los datasets ni artículos de terceros. La selección de checkpoint se realiza únicamente con validación, y las puntuaciones de test no deben guiar entrenamientos posteriores.

Por su naturaleza, SCOPE es relevante para investigadores que quieran reproducir o auditar experimentos de QA multimodal con recuperación sobre grafos de conocimiento, más que para desarrolladores que busquen un modelo listo para producción. El tamaño del repositorio (14,9 GB) y la ausencia de licencia y de pipeline declarados limitan su uso fuera del contexto de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores y cabezas lectoras sobre backbone transformer Qwen3-8B |
| Parametros totales | No disponible (depende del backbone Qwen3-8B más adaptadores; no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y vietnamita (vi) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repo contiene checkpoints con configuración y SHA-256; no se detalla el formato) |

## Arquitectura y entrenamiento

SCOPE se construye sobre un backbone compartido Qwen3-8B, un transformer de 8 mil millones de parámetros. Sobre él se entrenan adaptadores y cabezas lectoras específicas del proyecto, y en los casos aplicables también pesos de retriever y selector, lo que sugiere una arquitectura de recuperación aumentada orientada a grafos de conocimiento (SCOPE-KG). Los checkpoints publicados no son modelos Qwen autónomos salvo que se indique lo contrario.

El entrenamiento se organiza en ejecuciones controladas sobre ScienceQA y sobre un resplit texto-imagen de MultiModalQA. Cada ejecución registra modelo, dataset, semilla, época seleccionada, alcance de evaluación y dependencias upstream. El 10 de octubre de 2026 el propietario solicitó un reinicio limpio de experimentos: los artefactos históricos de rutas anteriores no corresponden a la nueva ejecución, que entrena un adaptador compartido desde cero y repite todos los métodos, reutilizando el preprocesado de datos solo tras verificación de hash. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Question answering multimodal sobre imágenes y texto, en el marco de ScienceQA y MultiModalQA.
- Recuperación apoyada en grafos de conocimiento mediante retriever y selector entrenados por el proyecto.
- Comparación controlada de métodos bajo un backbone compartido (Qwen3-8B) y semillas documentadas.
- Soporte de inglés y vietnamita según los metadatos del repositorio.
- Trazabilidad de experimentos mediante configuración y hashes SHA-256 por checkpoint.
- No se documentan capacidades de tool calling, agentes, modo thinking, audio ni otras modalidades más allá de texto e imagen.

## Casos de uso

- Reproducción de experimentos académicos: el repositorio permite reejecutar comparaciones controladas sobre ScienceQA y MultiModalQA con semillas y épocas registradas, útil para auditar resultados de investigación.
- Evaluación de recuperación sobre grafos de conocimiento: los pesos de retriever y selector permiten estudiar cómo afecta la recuperación estructurada al rendimiento del lector en preguntas científicas multimodales.
- Investigación en QA educativo: ScienceQA plantea preguntas de ciencia con apoyo visual, un escenario realista para probar cabezas lectoras sobre un backbone de 8B.
- Análisis de resplit texto-imagen: el resplit documentado de MultiModalQA sirve para estudiar la robustez del modelo ante distintas distribuciones de modalidad.
- Baseline para nuevos métodos: al compartir backbone y preprocesado verificado por hash, SCOPE puede actuar como referencia controlada frente a propuestas como MIRA.
- Auditoría de procedencia de modelos: la inclusión de configuración y SHA-256 facilita verificar la integridad de checkpoints en flujos de investigación reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que los experimentos están en progreso y que un checkpoint no evidencia superioridad frente a MIRA ni la completitud del artículo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al apoyarse en Qwen3-8B, la inferencia del backbone en FP16 requeriría del orden de 16 GB, y en cuantizaciones de 8 o 4 bits podría reducirse, pero el repositorio no documenta cuantizaciones ni requisitos.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; dependería de la cuantización del backbone Qwen3-8B, no documentada aquí.
- Opciones de despliegue: no se especifican (vLLM, llama.cpp, Ollama o TGI no aparecen en la model card); los checkpoints son adaptadores y cabezas que requieren el backbone y el código del proyecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SCOPE (minhy112) | Backbone Qwen3-8B + adaptadores | No disponible | QA multimodal con KG, investigación | No disponible | Hugging Face, repo de investigación |
| Qwen3-8B (base) | 8B | No disponible en esta ficha | LLM generalista | No disponible en esta ficha | Hugging Face |
| MIRA | No disponible | No disponible | Método comparado en el proyecto | No disponible | No disponible |

La comparación con MIRA solo se menciona como referencia metodológica del proyecto; no se dispone de datos de rendimiento comparables. No se identifican en la información proporcionada otras alternativas directas de QA multimodal con grafos de conocimiento.

## Limitaciones y advertencias

- Los checkpoints no son modelos autónomos: requieren el backbone Qwen3-8B y las dependencias upstream del proyecto.
- Los experimentos están en progreso y el autor advierte que no deben interpretarse como evidencia de superioridad frente a MIRA.
- Los artefactos históricos anteriores al reinicio del 10 de octubre de 2026 no corresponden a la nueva ejecución y no deben citarse como resultados.
- La selección de checkpoint usa solo validación; usar puntuaciones de test para entrenamiento o selección invalidaría la metodología.
- No se incluyen imágenes ni textos de los datasets, ni artículos de terceros, lo que complica la reproducción completa sin acceso externo.
- Licencia no disponible: no puede confirmarse el uso comercial.
- Idiomas limitados a inglés y vietnamita según los metadatos.
- Riesgo de sesgos y alucinaciones inherente al backbone Qwen3-8B, no evaluado en la información disponible.
- Cero descargas y un solo like en el momento de la consulta: adopción y validación externa mínimas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/minhy112/SCOPE
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
