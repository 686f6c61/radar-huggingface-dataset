# cx-cmu/ReScraper

## Resumen

ReScraper es un modelo de lenguaje de 0,6B de parámetros desarrollado por cx-cmu (Carnegie Mellon University) que sustituye la pila heurística de extracción HTML-a-texto de un pipeline de datos de preentrenamiento —un scraper basado en reglas seguido de filtros de limpieza también basados en reglas— por un único modelo de lenguaje pequeño. El modelo lee el texto visible de una página web renderizada (un bloque por línea, con identificadores `<lid:n>`) y genera un programa corto compuesto por un bloque `<extract>` de eliminaciones de líneas y una etiqueta de operación por página (`<keep>`, `<edit>`, `<delete>` o `<rewrite>`).

Se trata de un ajuste fino del modelo base Qwen/Qwen3-0.6B, entrenado en dos etapas supervisadas mediante destilación de tres profesores: un extractor de contenido principal, un profesor de refinamiento que decide la operación y edita el texto, y un profesor de reescritura para páginas informativas pero mal redactadas. Su relevancia radica en que unifica extracción y limpieza en una sola pasada de inferencia, eliminando la cascada de etapas separadas que caracteriza a los pipelines de curación de datos web, con un modelo lo bastante pequeño como para ejecutarse a gran escala en infraestructura modesta.

El contexto soportado según el ejemplo de uso oficial es de 32.768 tokens (`max_model_len=32768` en vLLM), y el repositorio ocupa 2,4 GB en formato Hugging Face con pesos safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, ajuste fino de Qwen/Qwen3-0.6B (según model card) |
| Parametros totales | 0,6B (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (según el ejemplo de uso con vLLM) |
| Tipos de cuantizacion | no disponible de forma explícita; el ejemplo usa bfloat16 |
| Idiomas soportados | inglés (`en`) |
| Licencia | MITNC-1.0 (`license: other`); porciones base bajo Apache-2.0 |
| Formato de pesos | safetensors (formato Hugging Face) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen3-0.6B y se entrena en dos etapas supervisadas (supervised fine-tuning) mediante destilación de tres profesores: un extractor de contenido principal, un profesor de refinamiento que decide la operación a aplicar a cada página y edita el texto, y un profesor de reescritura para páginas informativas pero mal escritas. Ambos conjuntos de entrenamiento se publican en el dataset `cx-cmu/ReScraper-Data`.

La innovación técnica principal no reside en la arquitectura —que hereda íntegramente del transformer Qwen3-0.6B— sino en la interfaz de salida: el modelo emite un programa ejecutable por un executor externo. Primero un bloque `<extract>` con eliminaciones de líneas (por ejemplo `rm 1-4`, `rm 6`) que descarta cabeceras, menús, texto boilerplate y otras líneas sin contenido útil; después una etiqueta de operación por página: `<keep>` (conservar el texto extraído tal cual), `<edit>` (eliminar más líneas y fragmentos ruidosos dentro de la página), `<delete>` (descartar la página entera) o `<rewrite>` (reescribir una página mal redactada pero informativa). El prompt de sistema y el executor que aplica el programa generado están en el repositorio de código, junto con el pipeline completo (renderizado, inferencia, post-filtrado, deduplicación y tokenización).

## Capacidades

- Generación de texto orientada a la producción de programas de extracción y limpieza sobre páginas web renderizadas.
- Extracción de contenido principal mediante eliminación de líneas identificadas con `<lid:n>`.
- Clasificación de la acción de limpieza por página en cuatro categorías: keep, edit, delete y rewrite.
- Edición de texto a nivel de línea y de fragmento interno para eliminar ruido.
- Reescritura de páginas informativas pero mal redactadas.
- Salida estructurada en forma de programa ejecutable por un executor externo.
- Soporte de conversación con rol de sistema y rol de usuario (uso mediante `llm.chat` en vLLM).
- Capacidad de tool calling / function calling: no disponible de forma explícita; el mecanismo de actuación es la generación de un programa interpretado por un executor.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Curación de datos de preentrenamiento a gran escala: el modelo procesa páginas web renderizadas una a una y genera el programa de extracción y limpieza, sustituyendo la cascada de scraper y filtros heurísticos por una sola pasada de inferencia sobre un modelo de 0,6B.
- Construcción de corpus de texto limpio para entrenamiento de LLMs: usar la etiqueta `<delete>` para descartar páginas sin valor y `<extract>` para retirar menús, cabeceras y boilerplate, reduciendo el ruido del corpus antes de la tokenización.
- Mejora de páginas de bajo valor editorial: la etiqueta `<rewrite>` permite recuperar páginas informativas pero mal escritas en lugar de descartarlas, aumentando el rendimiento del corpus.
- Pipeline de scraping en producción: el executor aplica el programa generado y el pipeline del repositorio cubre renderizado, inferencia, post-filtrado, deduplicación y tokenización, lo que permite integrarlo como etapa única y auditable.
- Procesamiento de páginas largas con vistas completas: con 32.768 tokens de contexto el modelo puede recibir páginas extensas sin necesidad de trocearlas previamente.
- Filtrado de baja latencia en entornos con GPU de consumo: al ser un modelo de 0,6B en bfloat16, puede desplegarse en vLLM sobre hardware modesto para clasificar y limpiar páginas a alto throughput.
- Investigación reproducible en curación de datos: el dataset `cx-cmu/ReScraper-Data`, el código y los pesos están publicados, lo que permite reproducir el entrenamiento y auditar las decisiones del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,6B parámetros en bfloat16 el peso ocupa aproximadamente 1,2 GB, además de la caché KV para hasta 32.768 tokens.
- GPU recomendadas: no especificadas por el autor; el ejemplo de uso emplea vLLM con `dtype="bfloat16"` y `max_model_len=32768`.
- GPU de consumo: no disponible de forma explícita; por el tamaño del modelo (0,6B de parámetros) el despliegue en GPU de consumo es viable, aunque el autor no publica requisitos concretos.
- Opciones de despliegue: vLLM (documentado en la model card); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Restricción de generación: el ejemplo oficial fija `max_tokens=3072`, `temperature=1.0` y `top_p=1.0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cx-cmu/ReScraper | 0,6B | 32.768 tokens | Extracción y limpieza de páginas web (programas de acción) | MITNC-1.0 (base Apache-2.0) | Hugging Face y GitHub |
| Qwen/Qwen3-0.6B | 0,6B | no disponible en la información | Generación de texto general | Apache-2.0 | Hugging Face |
| Alternativas específicas de curación de datos web | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con su modelo base Qwen/Qwen3-0.6B, del que hereda arquitectura y tamaño pero al que se ha especializado mediante dos etapas de SFT y destilación de tres profesores para la tarea de generación de programas de extracción y limpieza.

## Limitaciones y advertencias

- El modelo está entrenado solo en inglés; las páginas en otros idiomas quedan fuera de su dominio declarado.
- Está especializado en una tarea muy concreta (generar programas de extracción y limpieza sobre páginas renderizadas); fuera de ese dominio su utilidad como modelo de texto general no está documentada.
- Requiere un prompt de sistema específico (`prompts/student_system_stage2.txt` del repositorio de código) y un executor externo para interpretar la salida; sin ellos el programa generado no tiene efecto.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad de las eliminaciones de líneas ni de las decisiones de la etiqueta de operación; el modelo podría generar rangos `rm` incorrectos o etiquetas inadecuadas.
- Licencia MITNC-1.0: es una licencia "other" con condiciones propias; es necesario consultar `LICENSE` antes de uso comercial. Las porciones derivadas de Qwen3-0.6B permanecen bajo Apache-2.0.
- No hay resultados de benchmarks publicados, por lo que no se dispone de evidencia cuantitativa de mejora frente a la pila heurística a la que sustituye.
- La model card no detalla sesgos conocidos, composición del dataset ni métricas de calidad de los datos de entrenamiento.
- No se documentan procesos de RLHF o DPO; el entrenamiento es exclusivamente supervisado mediante destilación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cx-cmu/ReScraper
- Dataset de entrenamiento: https://huggingface.co/datasets/cx-cmu/ReScraper-Data
- Repositorio de código: https://github.com/cxcscmu/ReScraper
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
