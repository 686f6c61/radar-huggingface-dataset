# mradermacher/Tenet-32B-Qwen3-Unslop-v2-i1-GGUF

## Resumen

Tenet-32B-Qwen3-Unslop-v2-i1-GGUF es la versión cuantizada en formato GGUF del modelo Tenet-32B-Qwen3-Unslop-v2, desarrollado por mr-andrey-isachenko y cuantizado por mradermacher. Se trata de un modelo de 32.762 millones de parámetros (32,7B) construido sobre la base de Qwen3, orientado a razonamiento con modo thinking, uso de herramientas (tool-use), codificación y flujos agénticos. La versión que nos ocupa emplea cuantización con imatrix (denominada i1), lo que permite ejecutar el modelo en hardware de consumo con pérdidas de calidad controladas.

El modelo incorpora las etiquetas think propias de la familia Qwen3 para separar el razonamiento interno de la respuesta final, y ha sido ajustado mediante GRPO (Group Relative Policy Optimization) sobre datasets propios del autor, entre ellos Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. Esto sugiere un entrenamiento orientado a mejorar la coherencia, reducir el "slop" (verbosidad y relleno) y reforzar tareas de tipo agéntico y SQL.

La relevancia de esta ficha radica en que ofrece un abanico amplio de cuantizaciones GGUF (desde IQ1_S de 7,4 GB hasta Q6_K de 27 GB) bajo licencia Apache 2.0, lo que facilita su despliegue local con llama.cpp u Ollama y su uso comercial sin restricciones adicionales. El repositorio completo ocupa 351,9 GB e incluye tanto los pesos originales en safetensors como los ficheros GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3), con modo de razonamiento thinking |
| Parámetros totales | 32.762.123.264 (32,7B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix); también existen cuantizaciones estáticas en el repo hermano |
| Idiomas soportados | Inglés (en), chino (zh), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura transformer de Qwen3, con 32,7B parámetros densos y un modo de razonamiento explícito que emplea etiquetas think para delimitar la cadena de pensamiento. El ajuste fino se realizó mediante GRPO, una técnica de optimización por refuerzo que compara grupos de respuestas para mejorar la calidad sin necesidad de un modelo recompensador separado. Los datasets empleados incluyen Tenet-Contrast-TriAnchor (probablemente orientado a contrastes y anclajes de razonamiento), Tenet-Unslop-Arena-Bench (para reducir verbosidad y respuestas de relleno) y Tenet-Incident-SQL-RLVR (entrenamiento con refuerzo verificable para consultas SQL).

La cuantización i1 de mradermacher utiliza ficheros imatrix generados a partir del modelo original, lo que mejora la preservación de pesos importantes en comparaciones con cuantizaciones estáticas equivalentes. El autor indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamaño similar, y proporciona un grafo comparativo de perplejidad para los tipos de menor calidad. No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre la composición detallada del dataset más allá de los nombres de los tres conjuntos citados.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento explícito con modo thinking (etiquetas think) para problemas complejos.
- Codificación y generación de código, con etiqueta específica coding en el modelo.
- Uso de herramientas y function calling (tool-use), adecuado para pipelines agénticos.
- Razonamiento multi-paso y flujos agénticos (agentic).
- Consultas y razonamiento sobre SQL, reforzado mediante el dataset Tenet-Incident-SQL-RLVR.
- Capacidades multilingües limitadas a inglés, chino y ruso según la model card.
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue en vLLM y OpenRouter según los tags del autor.

## Casos de uso

- Asistente de atención al cliente multi-turno: el modelo puede mantener conversaciones con contexto amplio y razonamiento interno para resolver incidencias, gracias a su modo thinking y a su entrenamiento orientado a reducir respuestas vacías.
- Generación de código en producción: su soporte de tool calling y su especialización en coding permiten integrarlo en pipelines de CI/CD para autocompletar, revisar o generar pruebas unitarias.
- Agente autónomo para tareas multi-paso: la combinación de razonamiento explícito y tool-use lo hace adecuado para orquestar llamadas a APIs y encadenar acciones con verificación intermedia.
- Análisis y generación de SQL: el ajuste con Tenet-Incident-SQL-RLVR lo orienta a traducir preguntas en lenguaje natural a consultas SQL y a diagnosticar incidencias en bases de datos.
- Despliegue local en estaciones de trabajo: las cuantizaciones i1-Q4_K_M (19,9 GB) e i1-Q4_K_S (18,9 GB) permiten ejecutarlo en GPUs de consumo con 24 GB de VRAM, ideal para prototipado y pruebas offline.
- Investigación en razonamiento y RLHF/GRPO: al estar bajo Apache 2.0 y con pesos abiertos, sirve como base para experimentos de ajuste fino y evaluación de técnicas de razonamiento.
- Procesamiento de documentación técnica en inglés, chino o ruso: su cobertura trilingüe permite resumir y extraer información de documentación en esos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero GGUF más el overhead de contexto. Orientativamente: i1-IQ1_S ~7,4 GB; i1-IQ2_M ~11,5 GB; i1-IQ3_M ~15 GB; i1-Q4_K_M ~19,9 GB; i1-Q5_K_M ~23,3 GB; i1-Q6_K ~27 GB.
- GPU recomendadas: A100 40/80 GB o H100 para FP16/BF16 y contextos largos; RTX 4090 (24 GB) para cuantizaciones Q4 y Q5; RTX 3090 (24 GB) para Q4.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB solo con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (para pesos safetensors del modelo base), TGI y endpoints compatibles con OpenAI según los tags del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-32B-Qwen3-Unslop-v2-i1-GGUF | 32,7B | No disponible | Apache 2.0 | GGUF | Cuantización imatrix, orientado a razonamiento y tool-use |
| Qwen3-32B (base) | 32,7B | No disponible | Apache 2.0 | safetensors, GGUF | Modelo original de Qwen; sin el ajuste Unslop ni GRPO |
| Modelos densos de ~30B de la familia Llama | ~30B | No disponible | Licencia Llama | safetensors, GGUF | Alternativa común en despliegue local; licencia más restrictiva |

La comparación con Qwen3-32B es la más directa, ya que Tenet-32B-Qwen3-Unslop-v2 se construye sobre él y añade ajuste GRPO y datasets propios. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3, puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: presente como en cualquier LLM; el modo thinking no elimina las respuestas incorrectas.
- Limitaciones de contexto o idioma: solo se declaran inglés, chino y ruso; no se especifica la longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3 y de los datasets empleados.
- Caveat para producción: las cuantizaciones IQ1 e IQ2 (7,4–11,5 GB) degradan la calidad de forma notable; el autor recomienda Q4_K_M o superior para uso serio. La cuantización i1 puede presentar diferencias de comportamiento frente al modelo en safetensors.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/mradermacher/Tenet-32B-Qwen3-Unslop-v2-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen3-Unslop-v2
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Tenet-32B-Qwen3-Unslop-v2-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Tenet-32B-Qwen3-Unslop-v2-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24845085
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
