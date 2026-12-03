# mradermacher/Tenet-32B-Qwen3-Unslop-v2-i1-GGUF

## Resumen

Tenet-32B-Qwen3-Unslop-v2-i1-GGUF es la versión cuantizada en formato GGUF del modelo Tenet-32B-Qwen3-Unslop-v2, desarrollado originalmente por mr-andrey-isachenko y cuantizado por mradermacher. Se trata de un ajuste fino sobre una base Qwen3 de 32.762 millones de parámetros, orientado a razonamiento (modo thinking), uso agéntico, tool calling y generación de código, con un proceso de "unslop" y abliteración que reduce los rechazos y el estilo sobreajustado típico de los modelos alineados de forma agresiva. El modelo se distribuye con licencia Apache 2.0.

La relevancia de esta ficha concreta radica en que ofrece el modelo en múltiples cuantizaciones GGUF (desde IQ1_S de 7,4 GB hasta Q6_K de 27,0 GB), lo que permite desplegarlo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta servidores con aceleradores profesionales. Las cuantizaciones i1 (imatrix) están generadas con un fichero imatrix propio, lo que habitualmente mejora la calidad respecto a cuantizaciones estáticas equivalentes en tamaño.

El modelo base emplea la arquitectura Qwen3, con soporte declarado para inglés, chino y ruso, y está etiquetado para su uso con vLLM, OpenRouter y endpoints compatibles. Esta versión GGUF está pensada para inferencia local mediante llama.cpp y derivados (Ollama, LM Studio, etc.).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 (no se especifica configuración de capas ni atención en la información disponible) |
| Parámetros totales | 32.762.123.264 (32,76 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; también disponible versión estática en el repo Tenet-32B-Qwen3-Unslop-v2-GGUF |
| Idiomas soportados | en, zh, ru (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 32,76 mil millones de parámetros construido sobre Qwen3. La model card del repositorio cuantizado no detalla la configuración interna (número de capas, dimensiones ocultas, mecanismo de atención), por lo que esos datos no están disponibles en la información proporcionada. Las etiquetas indican que el modelo incorpora modo de razonamiento (thinking) y está optimizado para uso agéntico y tool calling.

El entrenamiento del modelo base incluye varias fases documentadas a través de los datasets referenciados: Tenet-Contrast-TriAnchor (probablemente datos de contraste/alineación), Tenet-Unslop-Arena-Bench (evaluación de estilo y "des-slopificación") y Tenet-Incident-SQL-RLVR (datos de RLVR con tareas SQL). La etiqueta grpo sugiere el uso de Group Relative Policy Optimization como método de ajuste por refuerzo. El modelo ha sido además "abliterated" (ablacionado para reducir rechazos) y "uncensored", lo que implica que se han atenuado las capas de rechazo del modelo original. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento explícito en modo thinking (etiqueta reasoning/thinking).
- Generación y razonamiento sobre código (etiqueta coding).
- Tool calling y function calling (etiqueta tool-use).
- Flujos agénticos y razonamiento multi-paso (etiqueta agentic).
- Capacidades multilingües limitadas a inglés, chino y ruso según la model card.
- Modelo "uncensored"/abliterated: menor tendencia a rechazar peticiones.
- Compatible con endpoints y despliegue en vLLM/OpenRouter según etiquetas (para la versión base en safetensors; la GGUF requiere llama.cpp y derivados).
- Capacidades de visión, audio o multimodal: no disponibles.

## Casos de uso

- Asistente de código en local: con cuantización Q4_K_M (19,9 GB) puede ejecutarse en una GPU de 24 GB y emplearse como autocompletado y generación de código en IDE, aprovechando su entrenamiento orientado a coding y tool calling.
- Agentes autónomos con herramientas: el modelo soporta tool-use y razonamiento multi-paso, lo que permite construir agentes que consulten APIs, ejecuten consultas SQL (dada la presencia de Tenet-Incident-SQL-RLVR en el entrenamiento) y encadenen acciones.
- Análisis de incidentes y consultas SQL: el dataset de RLVR específico de SQL sugiere buen desempeño en generación y depuración de consultas en entornos de operaciones; útil para asistentes de bases de datos.
- Despliegue en hardware de consumo: las cuantizaciones IQ2/IQ3 (9-15 GB) permiten ejecutar el modelo en GPUs de 12-16 GB o incluso en CPU con llama.cpp, habilitando asistentes privados sin conexión.
- Procesamiento de documentación técnica multilingüe: con soporte para inglés, chino y ruso, adecuado para equipos que gestionan documentación en esos idiomas.
- Experimentación en investigación sobre alineación y abliteración: al ser un modelo abliterated y con datasets de "unslop", sirve como base para estudiar el efecto de estas técnicas en el comportamiento del modelo.
- Generación de contenido sin filtros en entornos controlados: para prototipado creativo o pruebas internas donde se requiere baja tasa de rechazos, siempre con las salvaguardas adecuadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización (tamaño del fichero + overhead de contexto/KV cache):
  - IQ1_S (7,4 GB): ~8-10 GB de VRAM; ejecutable en GPUs de 8-10 GB o en CPU.
  - IQ2_M (11,5 GB): ~12-14 GB; cabe en RTX 3060 12 GB / RTX 4070 con contexto moderado.
  - IQ3_M (15,0 GB): ~16-18 GB; requiere 16 GB o parcial en GPU con offload.
  - Q4_K_M (19,9 GB): ~21-23 GB; ideal para RTX 4090 (24 GB) o A5000.
  - Q5_K_M (23,3 GB): ~25 GB; requiere 24 GB justos o A6000.
  - Q6_K (27,0 GB): ~29 GB; requiere A100 40 GB, A6000 48 GB o dos GPUs.
- GPUs recomendadas: RTX 4090 (Q4_K_M), RTX 3090 (Q4_K_S/IQ4_XS), A100/H100 (Q6_K o safetensors en fp8), A6000 para cuantizaciones altas.
- Cabe en GPU de consumo: sí, desde IQ1_S/IQ2 hasta Q4_K_M en tarjetas de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; para la versión base en safetensors, vLLM y TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-32B-Qwen3-Unslop-v2 (este) | 32,76 B | No disponible | Apache 2.0 | GGUF (i1) | Abliterated, thinking, tool-use, en/zh/ru |
| Qwen3-32B (base) | 32,8 B | No disponible en esta ficha | Apache 2.0 | safetensors/GGUF | Modelo original alineado; mayor tasa de rechazos |
| Gemma 3 27B | ~27 B | No disponible en esta ficha | Gemma license | safetensors/GGUF | Alternativa densa de tamaño similar, multilingüe amplio |
| Mistral Small 3 24B | ~24 B | No disponible en esta ficha | Apache 2.0 | safetensors/GGUF | Menor tamaño, orientado a instrucciones y código |

Los datos de contexto y benchmarks de los modelos comparables no están disponibles en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad de formato.

## Limitaciones y advertencias

- Al ser un modelo abliterated/uncensored, la tasa de rechazos es baja y puede generar contenido inapropiado o dañino; requiere moderación externa en producción.
- Riesgo de alucinación inherente a los modelos de 32 B; no debe usarse como fuente de verdad sin verificación.
- Idiomas soportados limitados a inglés, chino y ruso; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La longitud de contexto no está especificada en la información disponible; conviene verificarla en el modelo base antes de diseñar aplicaciones con ventanas largas.
- Las cuantizaciones por debajo de Q4 (especialmente IQ1/IQ2) degradan notablemente la calidad; la model card advierte explícitamente de "very low quality" en Q2_K_S y "for the desperate" en IQ1_S.
- Licencia Apache 2.0 permite uso comercial, pero el carácter uncensored traslada al desplegador la responsabilidad legal y ética del contenido generado.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.
- El repositorio ocupa 351,9 GB por incluir todas las cuantizaciones; la descarga selectiva es imprescindible.

## Enlaces

- Repositorio Hugging Face (GGUF i1): https://huggingface.co/mradermacher/Tenet-32B-Qwen3-Unslop-v2-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen3-Unslop-v2
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Tenet-32B-Qwen3-Unslop-v2-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Tenet-32B-Qwen3-Unslop-v2-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI de referencia: https://doi.org/10.5281/zenodo.24705758
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
