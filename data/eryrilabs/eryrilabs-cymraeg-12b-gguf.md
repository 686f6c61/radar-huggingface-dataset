# EryriLabs/EryriLabs-cymraeg-12B-GGUF

## Resumen

EryriLabs-cymraeg-12B-GGUF es la distribucion cuantizada en formato GGUF (Q8_0) del modelo EryriLabs-cymraeg-12B, un ajuste fino en galés (cymraeg) de Gemma 4 12B desarrollado por EryriLabs, proyecto personal de investigación de Dwain Barnes. El modelo original cuenta con 11.907.350.576 parámetros y esta orientado a generación de texto conversacional en galés e inglés.

El repositorio GGUF, de 12,7 GB, esta pensado para su ejecución local con llama.cpp y llama-server, e incluye una única cuantización Q8_0 que requiere aproximadamente 14 GB de VRAM con una ventana de contexto de 16.384 tokens. Su relevancia radica en que ofrece un modelo afinado específicamente para galés (un idioma con escasos recursos) ejecutable en hardware de consumo, con resultados medidos en el benchmark propio CymraegBench v0.1: 62,36 global (60,72 en razonamiento y 64,00 en galés práctico).

La licencia es CC-BY-NC-4.0, restringida a uso no comercial, y el autor publica el modelo como trabajo independiente y experimental, sin garantías.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Gemma 4 12B (familia del modelo base); detalles específicos no disponibles |
| Parametros totales | 11.907.350.576 (~11,9 B) |
| Parametros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | 16.384 tokens recomendados en el comando de ejemplo (`-c 16384`); contexto máximo nativo de Gemma 4 12B no disponible |
| Tipos de cuantizacion | Q8_0 (única variante publicada) |
| Idiomas soportados | Galés (cy) e inglés (en) |
| Licencia | CC-BY-NC-4.0 (uso no comercial) |
| Formato de pesos | GGUF (convertido con llama.cpp b12019) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino en galés de Gemma 4 12B, es decir, mantiene la arquitectura transformer del modelo base Gemma 4 de aproximadamente 11,9 mil millones de parámetros. Esta versión publicada no contiene cambios de arquitectura: es una conversión de los pesos del modelo `EryriLabs/EryriLabs-cymraeg-12B` a formato GGUF Q8_0 realizada con llama.cpp b12019, lista para inferencia con llama-server.

La model card de este repositorio GGUF no incluye detalles del proceso de entrenamiento (composición del dataset, número de tokens, uso de RLHF/DPO u otras técnicas). El autor remite explícitamente a la model card del repositorio principal `EryriLabs/EryriLabs-cymraeg-12B` para consultar los datos de entrenamiento, resultados y debilidades conocidas. La tag `gemma4` indica la familia base, y las etiquetas `cy` y `en` confirman el enfoque bilingüe galés-inglés.

## Capacidades

- Generación de texto conversacional en galés e inglés (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta a preguntas, evaluado en el benchmark propio CymraegBench v0.1 (puntuación de razonamiento 60,72).
- Galés práctico (uso cotidiano del idioma), con puntuación de 64,00 en CymraegBench v0.1.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Ejecución local con llama.cpp / llama-server, con soporte de plantillas de chat (`--jinja`) y control del modo de razonamiento (`--reasoning off`).
- Capacidad de tool calling / function calling: no disponible (no se menciona en la información proporcionada).
- Capacidades multimodales (visión, audio): no disponible (no se mencionan).
- Modo de pensamiento ("thinking"): el comando de ejemplo incluye un indicador de razonamiento que se desactiva mediante un flag; no se documentan más detalles.

## Casos de uso

- Generación de contenido en galés: redacción de textos, resúmenes o borradores en cymraeg con calidad superior a modelos genéricos, aprovechando el ajuste fino específico del modelo en este idioma.
- Atención al público bilingüe galés-inglés: conversaciones multi-turno en gales con conmutación a inglés gracias a su naturaleza bilingüe y a una ventana de 16.384 tokens que permite mantener contexto de conversación extenso.
- Investigación lingüística sobre idiomas de bajos recursos: evaluación de modelos afinados para galés, comparación con modelos base y análisis de rendimiento en tareas controladas mediante CymraegBench v0.1.
- Educación y materiales en cymraeg: asistencia en la creación de ejercicios, explicaciones y material didáctico en galés para entornos no comerciales (colegios, proyectos de preservación lingüística), cumpliendo la licencia CC-BY-NC-4.0.
- Desarrollo de prototipos locales sin conexión: uso de llama-server en una estación de trabajo con GPU de gama alta para pruebas de concepto privadas en galés, sin depender de APIs externas.
- Traducción asistida galés-inglés en flujos documentales: integración en pipelines locales de procesamiento de texto donde se requiera privacidad de datos y ejecución on-premise, con revisión humana posterior.
- Chatbot experimental para comunidades galoparlantes: despliegue en foros o proyectos comunitarios no comerciales que necesiten asistencia conversacional en galés.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen del benchmark propio del autor, CymraegBench v0.1, medidos sobre el archivo Q8_0:

| Benchmark | Puntuacion | Notas |
|---|---|---|
| CymraegBench v0.1 (global) | 62,36 | Ejecución local sobre Q8_0 |
| CymraegBench v0.1 (razonamiento) | 60,72 | Ejecución local sobre Q8_0 |
| CymraegBench v0.1 (galés práctico) | 64,00 | Ejecución local sobre Q8_0 |
| CymraegBench v0.1 (ronda anterior, mismo setup) | 57,87 | Referencia comparativa citada por el autor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 14 GB para la cuantización Q8_0 con contexto de 16.384 tokens (dato del autor).
- GPU recomendadas: el comando de ejemplo usa `-ngl 99` (todas las capas en GPU); el autor no especifica modelos concretos de GPU.
- GPU de consumo: con ~14 GB de VRAM, caben en tarjetas de 16 GB o más (por ejemplo RTX 4080/4090, RTX 5080 o similares); en GPUs de 12 GB o menos no entra la Q8_0 completa y habría que descargar capas a CPU o recurrir a cuantizaciones menores no publicadas en este repositorio.
- Opciones de despliegue: llama.cpp / llama-server (documentado por el autor con `--jinja --reasoning off -c 16384 -ngl 99`); otras herramientas compatibles con GGUF (Ollama, text-generation-inference con backend GGUF) no están mencionadas explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EryriLabs-cymraeg-12B-GGUF (Q8_0) | ~11,9 B | 16.384 recomendados | CymraegBench v0.1: 62,36 global | CC-BY-NC-4.0 | Hugging Face GGUF |
| EryriLabs-cymraeg-12B (pesos completos) | ~11,9 B | No disponible | No disponible en esta informacion | CC-BY-NC-4.0 (según modelo base) | Hugging Face safetensors (según repositorio principal) |
| Gemma 4 12B (modelo base) | No disponible en la informacion | No disponible | No disponible en la informacion | Licencia del modelo base (no disponible en esta informacion) | Hugging Face |

La información proporcionada no incluye otros modelos galés de comparación directa; los datos de Gemma 4 12B y de los pesos completos de EryriLabs-cymraeg-12B no figuran en el material disponible.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: uso exclusivamente no comercial; cualquier despliegue comercial requiere permisos adicionales no documentados en esta información.
- Riesgo de alucinación: el autor advierte explícitamente que los modelos de lenguaje pueden generar contenido inexacto, incompleto o sesgado; no debe usarse para decisiones de alto riesgo ni como asesoramiento legal, médico o financiero.
- Alcance lingüístico limitado a galés e inglés; el rendimiento en otros idiomas no está documentado.
- Sin datos de rendimiento en benchmarks estándar (MMLU, HumanEval, GSM8K): la única evaluación pública es el benchmark propio CymraegBench v0.1, que puede estar sesgado hacia las tareas entrenadas por el autor.
- Distribución en GGUF Q8_0 única: no hay cuantizaciones más pequeñas en este repositorio, lo que limita el uso en GPUs con menos de ~14 GB de VRAM.
- Soporte de tool calling, visión, audio y otras capacidades avanzadas no documentado.
- Proyecto independiente y de hobby sin garantías: el autor declina toda responsabilidad sobre estabilidad del sistema, fallos de memoria, pérdida de datos o uso de las salidas del modelo.
- El contexto recomendado (16.384 tokens) es menor que el de algunos modelos contemporáneos de tamaño similar; el contexto máximo nativo no está documentado.
- Posibles sesgos derivados tanto del ajuste fino como del modelo base Gemma 4; no se documentan análisis de sesgo específicos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-12B-GGUF
- Repositorio principal (pesos completos): https://huggingface.co/EryriLabs/EryriLabs-cymraeg-12B
- Sitio web del proyecto: https://asiant.ai/
