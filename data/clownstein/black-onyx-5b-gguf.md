# Clownstein/Black-Onyx-5B-GGUF

## Resumen

Black-Onyx-5B-GGUF es un modelo de lenguaje especializado en ciberseguridad, publicado por el usuario Clownstein en Hugging Face. Se distribuye exclusivamente en formato GGUF y deriva de google/gemma-4-E2B-it, el modelo instructivo de la familia Gemma 4 de Google. Con 4.628.569.635 parámetros totales, el autor lo presenta como un modelo orientado a generación de código seguro, detección de vulnerabilidades y análisis de inteligencia de amenazas.

El modelo se enmarca en la categoría de ajustes de dominio sobre una base generalista: en lugar de entrenar desde cero, se parte de un checkpoint instructivo de Gemma y se especializa mediante ajuste fino en tareas de seguridad. El repositorio tiene un tamaño de 38,3 GB, coherente con la inclusión de múltiples niveles de cuantización para el mismo conjunto de pesos.

La relevancia de este modelo es acotada y conviene ser explícito: cuenta con 1 descarga y 2 likes en el momento de la consulta, carece de model card detallada más allá de las etiquetas, no publica benchmarks y el acceso está restringido. Es un artefacto de nicho, útil como referencia de especialización vertical sobre Gemma, pero sin evidencia pública de rendimiento que respalde su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-4-E2B-it) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no especificados en la informacion disponible) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de google/gemma-4-E2B-it, un transformer decoder-only de la familia Gemma 4. No se dispone de información pública sobre la composición del dataset de ajuste fino, el número de tokens utilizados, ni si se emplearon técnicas de RLHF, DPO o ajuste supervisado clásico. Las etiquetas del repositorio indican especialización en ciberseguridad, generación de código seguro, inteligencia de amenazas y detección de vulnerabilidades, pero no se documenta el corpus ni la metodología.

Tampoco se detalla ninguna innovación técnica propia del ajuste: no hay mención a decodificación especulativa, atención lineal ni variantes arquitectónicas respecto al modelo base. El único dato diferencial verificable es el formato de distribución: el autor publica exclusivamente GGUF, lo que sugiere un flujo de trabajo orientado a inferencia local mediante llama.cpp u Ollama más que a despliegue en servidores con vLLM o TGI.

## Capacidades

- Generación de texto conversacional, heredada de la base instructiva Gemma 4.
- Generación de código orientada a prácticas de programación segura, según las etiquetas del repositorio.
- Detección y análisis de vulnerabilidades en código, según las etiquetas del repositorio.
- Análisis de inteligencia de amenazas, según las etiquetas del repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas soportados.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Revisión de código en pipelines de integración continua: el modelo puede integrarse como paso de análisis estático asistido por LLM para señalar patrones inseguros en diffs antes del merge, aprovechando su especialización declarada en generación de código seguro.
- Formación interna en desarrollo seguro: uso como asistente conversacional que explique vulnerabilidades comunes (inyección SQL, XSS, desbordamientos) y proponga remediaciones, apoyándose en la base instructiva de Gemma.
- Triage de hallazgos de escáneres: dado un informe de un analizador estático, el modelo puede resumir y priorizar los hallazgos en lenguaje natural para el equipo de seguridad.
- Enriquecimiento de alertas de threat intelligence: transformar indicadores y avisos técnicos en resúmenes legibles para analistas de nivel junior, dentro de un flujo SOC.
- Despliegue local en estaciones de trabajo de seguridad: al distribuirse en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos sin GPU dedicada, útil en entornos con requisitos de confidencialidad donde no se permite enviar código a APIs externas.
- Prototipado de asistentes de seguridad en aplicaciones: integración vía endpoint compatible con la API conversacional para construir chatbots internos de consulta sobre políticas de seguridad.
- Experimentación académica sobre especialización de dominio: servir de base para estudiar cómo el ajuste fino sobre Gemma 4 afecta al comportamiento en tareas de ciberseguridad, dado que el checkpoint base es identificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.628 millones de parámetros, en FP16 se requieren aproximadamente 9,3 GB solo para pesos; en cuantización Q8 en torno a 5 GB; en Q4 en torno a 2,8-3 GB. Estas cifras son estimaciones por tamaño de parámetros, no datos publicados por el autor.
- GPU recomendadas: para FP16, una RTX 4090 (24 GB) o A100 40 GB permite ejecución holgada con contexto amplio; para cuantizaciones Q4/Q5, GPUs de 8-12 GB como RTX 3060 12 GB o RTX 4070 son suficientes para los pesos.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4 y Q5 cabe en GPUs de 8 GB o más; en Q8 requiere al menos 8-10 GB.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF. No se distribuyen pesos safetensors, por lo que vLLM y TGI no son opciones directas sin conversión previa.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Especializacion |
|---|---|---|---|---|---|
| Black-Onyx-5B-GGUF | 4.628 M | no disponible | GGUF | Gemma | Ciberseguridad |
| google/gemma-4-E2B-it | no disponible en esta ficha | no disponible | safetensors y otros | Gemma | Generalista instructivo |
| Alternativas de seguridad de ~5B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría. La comparación con el modelo base es la única referencia fiable: Black-Onyx añade especialización de dominio y distribución en GGUF, pero no documenta métricas que cuantifiquen la mejora.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia pública de que el ajuste fino mejore al modelo base en tareas de seguridad; las capacidades declaradas en las etiquetas no están verificadas.
- Riesgo de alucinación: en tareas de detección de vulnerabilidades, una falsa negativa o una remediación incorrecta puede tener consecuencias de seguridad graves. No debe usarse como único mecanismo de revisión.
- Sesgos desconocidos: no se documenta la composición del dataset de ajuste, por lo que no es posible evaluar sesgos lingüísticos, culturales o de dominio.
- Idiomas no declarados: se desconoce si el ajuste conserva las capacidades multilingües de Gemma o las ha degradado hacia el inglés.
- Contexto no documentado: no se especifica la longitud de ventana efectiva, lo que impide planificar su uso en análisis de ficheros grandes.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use, que imponen restricciones y obligaciones de atribución; conviene revisarlas antes de cualquier despliegue en producto.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que añade fricción a la reproducibilidad.
- Madurez mínima: con 1 descarga y 2 likes, no hay comunidad, issues ni validación externa. Tratarlo como experimento, no como componente de producción.
- Solo GGUF: la ausencia de safetensors limita el uso con frameworks de serving de alto rendimiento sin conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/Clownstein/Black-Onyx-5B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
