# bartowski/migtissera_Tess-4.5-Qwen4-35B-A3B-GGUF

## Resumen

Tess-4.5-Qwen4-35B-A3B es un modelo de chat ajustado (fine-tune) a partir del modelo de mezcla de expertos Qwen4-35B-A3B, orientado a programación agéntica e ingeniería de software en inglés, con soporte de uso de herramientas y esfuerzo de razonamiento ajustable. Lo desarrolla migtissera, y la versión que aquí se documenta es la cuantización GGUF realizada por bartowski con llama.cpp e imatrix.

El modelo mantiene el backbone con capacidad de visión del modelo base, que el ajuste dejó prácticamente sin cambios. Según los metadatos del Hub, el checkpoint de origen tiene 56.376.690.560 parámetros totales (aproximadamente 57B), lo que encaja con el nombre comercial de 35B-A3B: es un MoE con muchos parámetros totales y un subconjunto reducido de parámetros activos por token. Su relevancia actual reside en que ofrece capacidades agénticas y de codificación con decodificación especulativa mediante MTP, todo ello en formato GGUF ejecutable en local con llama.cpp, bajo licencia Apache 2.0.

La información proporcionada no detalla longitud de contexto, composición del dataset de ajuste ni resultados de benchmarks, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre un transformer de Qwen4, con backbone con capacidad de visión; incluye MTP para decodificación especulativa |
| Parametros totales | 56.376.690.560 (metadatos del Hub); la model card indica 57B en el checkpoint de origen |
| Parametros activos | No disponible; el nombre del modelo sugiere 3B activos (35B-A3B), sin confirmación en la información disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, Q4_1, IQ4_NL, IQ4_XS, Q4_0, Q3_K_L, IQ3_M, Q3_K_M, Q3_K_S (cuantización con imatrix y llama.cpp b13714) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones de bartowski); el modelo base está en safetensors en el repositorio de migtissera |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) derivado de Qwen4-35B-A3B, con backbone multimodal (imagen-texto-a-texto) según el pipeline del Hub y la model card, que indica que la capacidad de visión se conserva del modelo base y el fine-tune la dejó mayormente sin cambios. El modelo incorpora MTP (multi-token prediction) para decodificación especulativa, lo que puede mejorar la latencia de generación. La cuantización GGUF aplicada por bartowski se realizó con imatrix usando llama.cpp release b13714, lo que típicamente reduce la pérdida de calidad en cuantizaciones bajas.

El ajuste está orientado a programación agéntica e ingeniería de software en inglés, con soporte de tool use y esfuerzo de razonamiento ajustable. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si se emplearon técnicas de RLHF o DPO; la model card indica que el ajuste parte del modelo base Qwen4-35B-A3B y que la descripción textual fue generada por IA.

## Capacidades

- Generación de texto y conversación (pipeline configurado como image-text-to-text).
- Razonamiento con esfuerzo ajustable (recomendación de la model card: "adjustable reasoning effort").
- Programación y tareas de ingeniería de software en inglés.
- Uso de herramientas (tool use / function calling).
- Comportamiento agéntico y razonamiento multi-paso (tags: agentic, tool-use).
- Capacidad de visión heredada del modelo base, con soporte de entrada de imagen mediante archivo mmproj.
- Decodificación especulativa mediante MTP.
- Capacidades multilingües: únicamente inglés declarado.

## Casos de uso

- Asistente de programación en local: el modelo puede ejecutarse con llama.cpp a partir de los GGUF cuantizados para completar código, explicar errores y refactorizar, aprovechando su ajuste específico en programación y su licencia Apache 2.0 que permite uso comercial.
- Automatización de tareas de ingeniería de software: su soporte de tool use permite conectarlo a herramientas de repositorio, ejecución de tests o terminales para tareas multi-paso de edición de código en inglés.
- Agentes de razonamiento con esfuerzo ajustable: en tareas donde el coste de cómputo importa, se puede reducir el esfuerzo de razonamiento; en debugging complejo, aumentarlo, siempre que se conozca la configuración que expone el modelo base.
- Análisis de capturas o diagramas: al conservar el backbone de visión y avecinar mmproj de llama.cpp, puede procesar imágenes junto con texto en flujos de documentación técnica o revisión de UI.
- Pipelines de CI/CD con revisión automatizada: integrado mediante servidores compatibles con OpenAI (tag endpoints_compatible) para generar parches o revisar diffs en inglés como paso del pipeline.
- Despliegue en entornos con Apple Silicon u hardware modesto: las cuantizaciones IQ4_XS (32,23 GB) o Q4_K_M (36,13 GB) permiten servirlo localmente sin GPU de gama alta, apoyándose en la decodificación especulativa MTP para mejorar el throughput.
- Evaluaciones de código en entornos aislados: al distribuirse en GGUF, el modelo puede ejecutarse en máquinas sin acceso a red, útil para datos sensibles de un repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: bf16 completo ocupa 112,81 GB; la referencia Q4_K_M ocupa 36,13 GB; IQ4_XS ocupa 32,23 GB; Q8_0 ocupa 60,31 GB. A esos pesos hay que sumar el margen para la caché KV, cuyo tamaño no se puede calcular porque la longitud de contexto no está disponible.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de pesos, las cuantizaciones de 32-36 GB encajan en GPU de 40-48 GB o en configuraciones de dos GPU de 24 GB, aunque esta es una estimación a partir de los tamaños de archivo, no un dato del autor.
- En GPU de consumo: no es un modelo que quepa cómodamente en una única GPU de consumo de 24 GB con cuantizaciones de 32-36 GB; sería necesario recurrir a cuantizaciones de 3 bits o a descarga parcial a RAM.
- Opciones de despliegue: llama.cpp (versión b13714 usada por bartowski), compatible con endpoints OpenAI (tag endpoints_compatible), y otras herramientas GGUF no detalladas; no constan archivos específicos para vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles; el modelo declara soporte de decodificación especulativa MTP, que según la model card está disponible para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tess-4.5-Qwen4-35B-A3B (original) | 56,38B totales | No disponible | Apache 2.0 | https://huggingface.co/migtissera/Tess-4.5-Qwen4-35B-A3B |
| Tess-4.5-Qwen4-35B-A3B-GGUF (this) | Mismo modelo cuantizado | No disponible | Apache 2.0 | https://huggingface.co/bartowski/migtissera_Tess-4.5-Qwen4-35B-A3B-GGUF |
| Qwen4-35B-A3B (base) | No disponible (nombre comercial 35B) | No disponible | No disponible en esta ficha | No disponible en la información proporcionada |

No se dispone de resultados de rendimiento ni de contexto para comparar alternativas con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no hay información sobre sesgos en la model card.
- Riesgo de alucinación: no se han reportado tasas de alucinación; como cualquier modelo de generación de texto y código, requiere verificación de salidas, especialmente en tool use y razonamiento multi-paso.
- Limitaciones de idioma: solo declara inglés, por lo que su uso en castellano u otros idiomas no está cubierto.
- Limitaciones de contexto: la longitud de contexto no está disponible, lo que impide dimensionar el uso en tareas largas y la memoria de la caché KV.
- Licencia: Apache 2.0 permite uso comercial, redistribución y modificación, con las obligaciones habituales de aviso de licencia; el modelo base Qwen4-35B-A3B también debe respetarse.
- Caveats de producción: la cuantización GGUF no conserva la precisión bf16; las cuantizaciones de 3 bits (Q3_K_L, IQ3_M, Q3_K_M, Q3_K_S) están etiquetadas como de calidad baja o media-baja por bartowski. La vision requiere el archivo mmproj correspondiente. El formato de prompt no está incluido en la model card y se remite a la página del modelo original. La capacidad de visión heredada no ha sido validada por el autor del fine-tune.

## Enlaces

- Hugging Face (cuantización GGUF): https://huggingface.co/bartowski/migtissera_Tess-4.5-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/migtissera/Tess-4.5-Qwen4-35B-A3B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release llama.cpp usada para la cuantización: https://github.com/ggml-org/llama.cpp/releases/tag/b13714
- Archivo Q4_K_M (36,13 GB): https://huggingface.co/bartowski/migtissera_Tess-4.5-Qwen4-35B-A3B-GGUF/blob/main/migtissera_Tess-4.5-Qwen4-35B-A3B-Q4_K_M.gguf
