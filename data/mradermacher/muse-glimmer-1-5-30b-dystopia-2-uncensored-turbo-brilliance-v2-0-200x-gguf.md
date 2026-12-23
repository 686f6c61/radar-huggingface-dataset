# mradermacher/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF generado por mradermacher a partir del modelo original DavidAU/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x. Se trata de un modelo conversacional de aproximadamente 27.850 millones de parámetros (según los metadatos del Hub) orientado a generación de texto sin filtros de contenido, lo que explica la etiqueta "UNCENSORED" en su nombre.

El repositorio no contiene un modelo entrenado desde cero, sino una colección de ficheros GGUF en múltiples niveles de cuantización (desde Q2_K hasta Q8_0 y x-f16) pensados para ejecutar el modelo en hardware de consumo mediante llama.cpp y motores compatibles. El tamaño total del repositorio es de 68,9 GB, coherente con la suma de todas las variantes cuantizadas.

La relevancia de esta ficha radica en que permite evaluar rápidamente qué cuantizaciones están disponibles, qué requisitos de hardware implican y qué limitaciones presenta un modelo derivado de terceros sin documentación técnica propia. La información disponible sobre arquitectura, entrenamiento y licencia es muy escasa: la model card solo indica que son cuantizaciones estáticas del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, no confirmado en la información) |
| Parametros totales | 27.854.794.240 (aprox. 27,85 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas, quantize_version 2, convert_type hf) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo original más allá de lo que sugiere el nombre (Muse-Glimmer 1.5, 30B). No se documenta el tipo de transformer, el número de capas, la dimensión de los embeddings ni si emplea mecanismos de atención lineal o decodificación especulativa. Tampoco se indica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

El repositorio de mradermacher es exclusivamente un conjunto de cuantizaciones estáticas generadas con una herramienta de conversión (se observa `convert_type: hf`, `quantize_version: 2` y `skip_mmproj: 1` en los metadatos de la model card). No hay información sobre el proceso de entrenamiento del modelo original DavidAU ni sobre modificaciones de fine-tuning que justifiquen los sufijos "Dystopia-2", "Turbo-Brilliance-V2.0" o "200x".

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Compatible con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Ejecución local mediante llama.cpp y motores que consumen GGUF.
- Múltiples niveles de cuantización para ajustar memoria y calidad.
- Capacidades de razonamiento, código, matemáticas, visión, tool calling o agentes: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Ejecución local en equipos de sobremesa: las variantes Q4_K_M o Q4_K_S permiten cargar un modelo de ~28B parámetros en GPUs de consumo con 16-24 GB de VRAM, útil para pruebas de conversación sin depender de la nube.
- Prototipado de chatbots sin filtros: el modelo está etiquetado como "UNCENSORED", por lo que puede emplearse en entornos de investigación sobre generación de contenido sin restricciones, siempre que se cumplan las obligaciones legales y éticas aplicables.
- Evaluación comparativa de cuantizaciones: al ofrecer desde Q2_K hasta x-f16, permite medir la degradación de calidad frente al tamaño de fichero en un mismo modelo base.
- Integración en pipelines con llama.cpp: los GGUF son compatibles con servidores locales tipo llama-server, lo que facilita exponer el modelo como API compatible con OpenAI en entornos de desarrollo.
- Fine-tuning posterior o destilación: la variante x-f16 puede servir como base para experimentos de ajuste fino con herramientas que acepten GGUF de precisión casi completa.
- Investigación sobre sesgos y seguridad: al tratarse de un modelo explícitamente sin censura, es útil para estudiar cómo se comportan los modelos sin alineación en tareas sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según cuantización y longitud de contexto):
  - x-f16: en torno a 56-60 GB.
  - Q8_0: en torno a 30-32 GB.
  - Q6_K: en torno a 23-25 GB.
  - Q5_K_M / Q5_K_S: en torno a 20-22 GB.
  - Q4_K_M / Q4_K_S: en torno a 17-19 GB.
  - Q3_K_L / Q3_K_M / Q3_K_S: en torno a 13-15 GB.
  - Q2_K: en torno a 10-11 GB.
  - IQ4_XS: en torno a 15-17 GB.
- GPU recomendadas: A100 80 GB o H100 para x-f16 y Q8_0; RTX 4090 (24 GB) para Q5_K_M y Q4_K_M; RTX 3090 (24 GB) para Q4_K_M; GPUs de 16 GB para Q3_K_M o IQ4_XS; GPUs de 12 GB solo con Q2_K y contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y similares con cuantizaciones Q4 o inferiores; en GPUs de 12 GB únicamente con Q2_K.
- Opciones de despliegue: llama.cpp, llama-server, Ollama (importando el GGUF), LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x (GGUF) | ~27,85B | no disponible | no disponible | Hugging Face (mradermacher) |
| Modelo original DavidAU/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x | ~27,85B (según metadatos) | no disponible | no disponible | Hugging Face (DavidAU) |
| Alternativas de ~30B en GGUF (p. ej. familias Qwen, Llama o Mistral de tamaño similar) | ~30B | variable | variable | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al tratarse de un modelo "UNCENSORED" es esperable una menor alineación de seguridad y mayor probabilidad de generar contenido sensible o inapropiado.
- Riesgo de alucinación: no cuantificado; los modelos de ~28B sin benchmarks publicados suelen presentar alucinaciones notables en tareas factuales.
- Limitaciones de contexto e idioma: no disponibles; no se puede confirmar la ventana de contexto ni los idiomas soportados.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene consultar la licencia del modelo original DavidAU antes de cualquier despliegue en producción.
- El repositorio es una cuantización de terceros; la calidad final depende del modelo base y de la herramienta de cuantización empleada.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad respecto a Q4_K_M o superiores.
- No hay información sobre el proceso de entrenamiento ni sobre posibles datos contaminados o sesgados en el modelo original.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x-GGUF
- Modelo original: https://huggingface.co/DavidAU/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
