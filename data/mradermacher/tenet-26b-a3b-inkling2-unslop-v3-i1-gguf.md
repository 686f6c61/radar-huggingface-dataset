# mradermacher/Tenet-26B-A3B-Inkling2-Unslop-v3-i1-GGUF

## Resumen

Tenet-26B-A3B-Inkling2-Unslop-v3-i1-GGUF es la versión cuantizada con imatrix del modelo Tenet-26B-A3B-Inkling2-Unslop-v3, publicada por el usuario mradermacher. Se trata de un modelo de lenguaje conversacional y orientado a agentes, con 26.070.385.152 parámetros totales (aproximadamente 26B) y una nomenclatura A3B que sugiere una arquitectura de mezcla de expertos (MoE) con unos 3B de parámetros activos por token, aunque la model card no confirma explícitamente esta cifra. El modelo base fue desarrollado por mr-andrey-isachenko y está etiquetado con términos como tenet, lancet, unslop, fp8, vllm, grpo, agentic, tool-use y coding.

La relevancia de esta publicación reside en que ofrece el modelo en formato GGUF con cuantizaciones ponderadas mediante matriz de importancia (imatrix), lo que permite ejecutar un modelo de 26B en hardware de consumo y en entornos de inferencia local como llama.cpp u Ollama. Además, la model card indica que el modelo es multimodal de visión, con archivos mmproj disponibles en el repositorio estático del mismo autor.

La licencia es Apache 2.0, lo que facilita su uso comercial. Los idiomas declarados en la model card son inglés, chino y ruso. El repositorio ocupa 311,6 GB e incluye un amplio abanico de cuantizaciones que van desde IQ1_S (8,7 GB) hasta Q5_K_S (18,7 GB) y superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) segun la nomenclatura A3B; no confirmado explicitamente en la model card |
| Parametros totales | 26.070.385.152 (aproximadamente 26B) |
| Parametros activos | Aproximadamente 3B segun la nomenclatura A3B; no confirmado en la model card |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S y superiores; tambien disponible el archivo imatrix |
| Idiomas soportados | Ingles, chino y ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base. La nomenclatura A3B y las etiquetas MoE implícitas apuntan a un transformer con mezcla de expertos, con aproximadamente 26B de parámetros totales y unos 3B activos por token, lo que reduciría el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. No se dispone de información sobre el número de capas, la dimensión oculta, el número de expertos ni el mecanismo de enrutamiento.

En cuanto al entrenamiento, las etiquetas grpo, agentic, tool-use y coding, junto con los datasets referenciados (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR), sugieren un proceso de ajuste con aprendizaje por refuerzo (GRPO) orientado a tareas agénticas, uso de herramientas, generación de código y consultas SQL. No se especifica el volumen de tokens de entrenamiento ni la composición exacta del corpus. La model card menciona fp8 y vllm como etiquetas, lo que indica que el modelo base puede desplegarse en FP8 con vLLM, aunque no se detalla si el entrenamiento se realizó en ese formato.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a asistentes y diálogo.
- Razonamiento agéntico y multi-paso, con etiquetas agentic y tool-use en la model card.
- Uso de herramientas y function calling, adecuado para pipelines automatizados.
- Generación de código y tareas de programación, según la etiqueta coding.
- Capacidades de visión: la model card indica que es un modelo de visión y que los archivos mmproj están en el repositorio estático.
- Soporte multilingüe para inglés, chino y ruso.
- Entrenamiento con GRPO, lo que sugiere optimización mediante refuerzo para tareas de razonamiento y agentes.
- Compatible con endpoints y con despliegue en vLLM y OpenRouter según las etiquetas.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en inglés, chino o ruso, con capacidad de mantener contexto conversacional y derivar a herramientas externas cuando sea necesario.
- Agentes autónomos de resolución de incidencias: gracias a su orientación agentic y tool-use, puede encadenar pasos de razonamiento, consultar APIs y ejecutar acciones en flujos de soporte técnico.
- Generación de código en producción: la etiqueta coding y el ajuste con GRPO permiten integrarlo en pipelines de CI/CD para autocompletar, revisar o generar pruebas, con soporte de function calling para invocar herramientas del entorno.
- Asistencia en consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento específico para generar y depurar consultas SQL en entornos de bases de datos, útil en herramientas de análisis y observabilidad.
- Procesamiento de documentos con visión: al ser un modelo multimodal, puede extraer información de imágenes y documentos escaneados en flujos de digitalización o atención al cliente.
- Despliegue local en hardware de consumo: las cuantizaciones GGUF desde 8,7 GB permiten ejecutar el modelo en estaciones de trabajo con GPU de gama alta o incluso en CPU con llama.cpp, útil para prototipado y entornos con requisitos de privacidad.
- Evaluación comparativa y experimentación: el archivo imatrix y el amplio conjunto de cuantizaciones facilitan estudios de compromiso entre tamaño, velocidad y calidad en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8,7 GB (i1-IQ1_S) y 18,7 GB (i1-Q5_K_S) para las cuantizaciones listadas; las cuantizaciones superiores no se detallan en el fragmento disponible, pero el repositorio completo ocupa 311,6 GB.
- GPU recomendadas: para cuantizaciones de 4 bits (16-18 GB) se recomienda una RTX 4090 (24 GB) o una A100/H100 para despliegues con mayor contexto o concurrencia; para cuantizaciones de 2-3 bits (10-14 GB) bastan GPU de 16 GB como RTX 4080 o RTX 4060 Ti de 16 GB.
- Cabe en GPU de consumo: sí, en cuantizaciones IQ1 a Q4 en GPU con 12-24 GB de VRAM; las cuantizaciones más bajas (8,7-11 GB) pueden ejecutarse en GPU de 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (el modelo base está etiquetado con vllm y fp8), y servicios compatibles con endpoints; los archivos mmproj para visión están en el repositorio estático.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría. Los modelos comparables serían otros MoE de aproximadamente 26B con unos 3B activos, pero no se han identificado en la información proporcionada. No disponible.

## Limitaciones y advertencias

- La model card no detalla la arquitectura exacta ni el contexto máximo, por lo que el comportamiento en ventanas largas es incierto.
- Los idiomas declarados son inglés, chino y ruso; el rendimiento en castellano no está documentado y podría ser limitado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- Las cuantizaciones de baja precisión (IQ1, IQ2, Q2_K_S) degradan la calidad de forma notable, según advierte la propia model card (por ejemplo, "very low quality" para Q2_K_S).
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datasets utilizados, ya que la model card no incluye detalles sobre restricciones adicionales.
- El repositorio tiene un tamaño de 311,6 GB, lo que exige planificación de almacenamiento y ancho de banda para la descarga.
- No se han publicado resultados de benchmarks, por lo que no es posible validar el rendimiento frente a modelos de tamaño similar.
- La fecha de creación indicada (2026-11-28) es posterior a la fecha actual, lo que puede indicar un error en los metadatos o una fecha programada; conviene verificar la vigencia del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Tenet-26B-A3B-Inkling2-Unslop-v3-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Tenet-26B-A3B-Inkling2-Unslop-v3-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#Tenet-26B-A3B-Inkling2-Unslop-v3-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI: https://doi.org/10.5281/zenodo.24705758
