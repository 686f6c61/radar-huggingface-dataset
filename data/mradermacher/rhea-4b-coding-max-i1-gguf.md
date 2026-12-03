# mradermacher/Rhea-4B-Coding-max-i1-GGUF

## Resumen

Rhea-4B-Coding-max-i1-GGUF es la versión cuantizada en formato GGUF del modelo Rhea-4B-Coding-max, un modelo de lenguaje de 4.022 millones de parámetros (aproximadamente 4B) especializado en generación de código y flujos agénticos. Lo desarrolla el usuario roskosmos19 a partir de los datasets Aquiles-ai/Athenea-Coding-100k y roskosmos19/Rhea-Coding, y la cuantización corre a cargo de mradermacher, un creador habitual de quants GGUF con técnica imatrix. El modelo se distribuye bajo licencia Apache 2.0 y está etiquetado como "uncensored", "agent", "reasoning" y "multi-pass".

El interés principal de esta ficha radica en que se trata de una cuantización con imatrix (importancia matricial) que ofrece un abanico muy amplio de niveles de compresión, desde IQ1_S (1,2 GB) hasta Q6_K (3,4 GB), lo que permite ejecutar un modelo de código de 4B en hardware muy modesto, incluidos portátiles sin GPU dedicada. La etiqueta "max" y "xhigh" sugiere una variante entrenada con mayor esfuerzo de razonamiento o pasadas múltiples, aunque la model card no detalla el proceso.

No se dispone de información sobre la arquitectura interna, la longitud de contexto, los datos exactos de entrenamiento ni resultados de benchmarks en la información proporcionada. El modelo base es roskosmos19/Rhea-4B-Coding-max, y esta versión es únicamente una redistribución cuantizada del mismo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, presumiblemente decoder-only; no confirmado) |
| Parámetros totales | 4.022.468.096 (4B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con imatrix) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. Por el tamaño (4.022 millones de parámetros) y el ecosistema (transformers, GGUF), se trata presumiblemente de un transformer decoder-only, pero no se confirma el tipo de atención, la presencia de capas MoE ni innovaciones como decodificación especulativa o atención lineal.

Respecto al entrenamiento, la model card cita dos datasets: Aquiles-ai/Athenea-Coding-100k y roskosmos19/Rhea-Coding, orientados a código. Las etiquetas "agent", "reasoning", "multi-pass" y "Claude"/"Mythos" sugieren un ajuste orientado a tareas agénticas y razonamiento multi-paso, posiblemente con datos sintéticos generados por modelos tipo Claude, pero no se especifica el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO. La cuantización de mradermacher usa pesos imatrix (importancia matricial) generados a partir de un fichero imatrix propio, lo que mejora la calidad de los quants de baja precisión frente a los quants estáticos.

## Capacidades

- Generación de código: el modelo está especializado en tareas de programación, según los datasets de entrenamiento y las etiquetas "code" y "Coding".
- Razonamiento multi-paso: las etiquetas "reasoning" y "multi-pass" indican capacidad para cadenas de razonamiento y pasadas múltiples.
- Uso agéntico: etiqueta "agent", orientado a flujos con herramientas y planificación.
- Modo "uncensored": el autor lo etiqueta como sin censura, lo que implica menor rechazo a peticiones, con los riesgos asociados.
- Multilingüe: limitado a inglés según el campo `language: en`.
- Tool calling / function calling: no confirmado explícitamente en la información disponible.
- Visión, audio o multimodal: no disponible.

## Casos de uso

- Asistente de código en local: con la cuantización Q4_K_M (2,6 GB) el modelo cabe en un portátil con 8 GB de RAM y permite autocompletado, explicación y refactorización de código sin conexión ni coste de API.
- Agente de programación en pipelines CI/CD: su orientación agéntica permite integrarlo en scripts que generan parches, escriben tests o revisan diffs, ejecutándose en runners con recursos limitados.
- Generación de código en entornos con privacidad estricta: al ser Apache 2.0 y ejecutable en local, se puede desplegar en máquinas aisladas donde no se permite enviar código a servicios externos.
- Prototipado rápido de herramientas de desarrollo: la variedad de quants permite probar el modelo en una Raspberry Pi o en una CPU modesta (IQ1_S, 1,2 GB) antes de escalar a un servidor.
- Educación y experimentación: investigadores pueden estudiar el comportamiento de un modelo de código "uncensored" de 4B con distintas cuantizaciones para analizar el impacto de la compresión en la calidad.
- Chat técnico especializado en inglés: atención a dudas de programación en inglés, con la ventaja de bajo coste de despliegue en Ollama o llama.cpp.
- Generación de documentación técnica: redacción de comentarios, READMEs y docstrings a partir de fragmentos de código, ejecutable en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia según cuantización: IQ1_S ~1,2 GB; IQ2_M ~1,6 GB; IQ3_M ~2,1 GB; IQ4_XS ~2,4 GB; Q4_K_M ~2,6 GB; Q5_K_M ~3,0 GB; Q6_K ~3,4 GB. Añadir margen para el contexto KV cache (no disponible la longitud de contexto, por lo que el margen es incierto).
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) puede ejecutar los quants Q4-Q5; una RTX 4090 o A100 no aporta ventaja significativa por el tamaño reducido del modelo.
- Cabe en GPU de consumo: sí, en todas las GPU consumer modernas con al menos 4 GB de VRAM; también en CPU con 8 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). La model card menciona `endpoints_compatible`, lo que sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles. Por el tamaño (4B) y las cuantizaciones bajas, se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Rhea-4B-Coding-max-i1-GGUF | 4B | no disponible | Apache 2.0 | GGUF | Especializado en código, uncensored, quants imatrix |
| Qwen2.5-Coder-3B | 3B | 32K (según documentación pública del modelo) | Apache 2.0 | safetensors, GGUF | Referencia en código de tamaño similar; contexto conocido |
| DeepSeek-Coder-1.3B | 1,3B | 16K (según documentación pública) | DeepSeek License | safetensors, GGUF | Más pequeño, licencia con restricciones |
| CodeLlama-7B | 7B | 16K (según documentación pública) | Llama 2 License | safetensors, GGUF | Mayor tamaño, licencia restrictiva |

Nota: los datos de los modelos comparativos provienen de conocimiento general público; no se han verificado en esta búsqueda y pueden variar. Para Rhea-4B-Coding-max no hay datos de contexto ni benchmarks que permitan una comparación de rendimiento rigurosa.

## Limitaciones y advertencias

- Idiomas: solo inglés según la model card; el rendimiento en castellano no está garantizado.
- Contexto: longitud de contexto no documentada, lo que impide planificar aplicaciones con ventanas largas.
- Benchmarks: ausencia total de resultados publicados (MMLU, HumanEval, GSM8K), lo que dificulta evaluar su calidad real frente a alternativas.
- "Uncensored": la ausencia de censura implica riesgo de generar contenido inapropiado, código inseguro o instrucciones dañinas; requiere filtros adicionales en producción.
- Alucinación: como todo modelo de 4B, tiende a inventar APIs, librerías o sintaxis; validar siempre el código generado con tests.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el LICENSE del modelo base (enlace en la model card) por si hay condiciones adicionales.
- Cuantizaciones extremas: IQ1_S e IQ2_XXS degradan notablemente la calidad; para producción se recomienda Q4_K_M o superior.
- Fecha de creación: el modelo figura creado en 2026-09-21, fecha futura respecto a la información habitual; verificar la vigencia y el mantenimiento del repositorio.
- Sin información sobre sesgos: no hay documentación sobre sesgos de género, raza o código.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/mradermacher/Rhea-4B-Coding-max-i1-GGUF
- Modelo base: https://huggingface.co/roskosmos19/Rhea-4B-Coding-max
- Quants estáticos del mismo modelo: https://huggingface.co/mradermacher/Rhea-4B-Coding-max-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Rhea-4B-Coding-max-i1-GGUF
- Licencia del modelo base: https://huggingface.co/roskosmos19/Rhea-4B-Coding-max/blob/main/LICENSE
- Dataset Athenea-Coding-100k: https://huggingface.co/datasets/Aquiles-ai/Athenea-Coding-100k
- Dataset Rhea-Coding: https://huggingface.co/datasets/roskosmos19/Rhea-Coding
- FAQ y peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
