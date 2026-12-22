# Lmoore78/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una cuantización en formato GGUF del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicada por el usuario Lmoore78 (los archivos referenciados apuntan al repositorio de aimlapi). Se trata de una variante "abliterated": se ha eliminado de los pesos la dirección de rechazo (refusal direction) detectada en el espacio de activaciones, de modo que el modelo deja de negarse a responder peticiones que el modelo original rechazaría, sin necesidad de aplicar parches en tiempo de ejecución.

El modelo base es un transformer multimodal de tipo image-text-to-text con 27.854.794.240 parámetros (aproximadamente 27,9 mil millones), lo que sitúa el modelo en la categoría de 30B. La versión publicada incluye 13 cuantizaciones GGUF (desde IQ2_XXS de 7,96 GB hasta Q8_0 de 29,61 GB), un LoRA opcional de 8,62 MB que aplica la edición sobre un GGUF estándar y dos proyectores de visión (BF16 y F16, 3,85 GB cada uno). El contexto anunciado para el modelo servido en API es de 262.144 tokens.

Su relevancia radica en que permite ejecutar localmente, con llama.cpp, un modelo multimodal de ~28B con capacidad de tool calling y salida JSON, en un rango de VRAM que va desde unos 8 GB (cuantizaciones IQ2) hasta unos 30 GB (Q8_0), además de ofrecer una alternativa sin filtros de rechazo para casos de uso de investigación o generación creativa sin restricciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); número de bloques: 52 (según la descripción de la edición de pesos) |
| Parámetros totales | 27.854.794.240 (~27,9B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (según la API de AI/ML API); en llama.cpp el ejemplo usa `-c 8192` |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS; LoRA (8,62 MB); proyectores de visión BF16 y F16 |
| Idiomas soportados | No disponible (la dirección de rechazo se calculó con prompts en inglés y ruso, pero no se declara la lista de idiomas soportados) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama.cpp); proyectores de visión en GGUF BF16/F16 |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Meta con 52 bloques y ~27,9B de parámetros, orientado a tareas image-text-to-text (procesa imágenes y texto y genera texto). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

La innovación principal de esta publicación es la edición de pesos "abliterated": se identifica la dirección de rechazo como la diferencia entre las activaciones medias del último token en prompts dañinos y prompts inocuos (en inglés y ruso), tomadas a aproximadamente el 0,6 de la profundidad de la red. Esa dirección se elimina en los 105 puntos que escriben en el residual stream: las salidas de atención y FFN de los 52 bloques, más el token embedding. La edición es de rango 1 con fuerza 1,0, y tras aplicarla queda como máximo ~1e-4 de la dirección en el residual stream. El LoRA incluido (8,62 MB) aplica la misma edición sobre un GGUF estándar mediante `--lora`.

Las cuantizaciones se generaron con imatrix. La model card incluye métricas de acuerdo top-1 frente al modelo BF16 original (medidas sobre 16 fragmentos de 2.048 tokens) y velocidad de generación medida con `llama-bench` en una H100 de 80 GB.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta `conversational`).
- Procesamiento de imágenes y texto (pipeline `image-text-to-text`) mediante proyectores de visión BF16 o F16.
- Tool calling / function calling (según la descripción del modelo servido en API).
- Salida en formato JSON.
- Contexto largo: hasta 262.144 tokens según la API.
- Modo sin rechazos (uncensored/abliterated): no se niega a responder peticiones dañinas según la sonda realizada por el autor.
- Compatible con endpoints (`endpoints_compatible`) y con llama.cpp (`--jinja` para plantillas de chat).
- Capacidades multilingües: no disponible (solo se confirma el uso de inglés y ruso en la construcción de la dirección de rechazo).

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar el comportamiento de un modelo sin dirección de rechazo y comparar sus respuestas con las del modelo original, útil para analizar cómo se representa el rechazo en el residual stream.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa con temáticas sensibles donde el modelo original se negaría, ejecutándose localmente con llama.cpp.
- Asistente multimodal local: análisis de imágenes (capturas, diagramas, documentos escaneados) combinando el GGUF con el proyector de visión, sin enviar datos a servicios externos.
- Automatización con tool calling y JSON: integración en pipelines donde el modelo debe invocar funciones y devolver JSON estructurado, aprovechando el soporte de `--jinja` en llama-server.
- Procesamiento de documentos largos: con hasta 262.144 tokens de contexto (según la API), resumen y extracción de información sobre documentos extensos o conversaciones de muchas vueltas.
- Despliegue en hardware modesto: las cuantizaciones IQ2/IQ3 (7,96-13,68 GB) permiten ejecutar un modelo de ~28B en GPUs de consumo de 12-16 GB o incluso en CPU con `--no-mmproj-offload` para el proyector.
- Evaluación comparativa de cuantizaciones: la tabla de acuerdo top-1 y velocidad permite elegir el equilibrio calidad/rendimiento adecuado para cada despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, XSTest) para esta build; la model card indica explícitamente que MMLU y XSTest no se han medido todavía. Los únicos datos disponibles son métricas internas de cuantización y velocidad:

| Cuantización | Tamaño | Acuerdo top-1 vs BF16 | Velocidad (tok/s, H100 80 GB) |
|---|---:|---:|---:|
| Q8_0 | 29,61 GB | 95,7 % | 73,6 |
| Q6_K | 22,87 GB | 95,7 % | 78,2 |
| Q5_K_M | 19,81 GB | 95,2 % | 80,6 |
| Q4_K_M | 16,94 GB | 94,0 % | 91,9 |
| IQ4_XS | 15,22 GB | 93,9 % | 110,1 |
| Q3_K_M | 13,68 GB | 90,3 % | 98,9 |
| IQ3_S | 12,52 GB | 91,6 % | 80,1 |
| IQ3_XXS | 11,14 GB | 89,1 % | 88,8 |
| Q2_K | 10,69 GB | 86,0 % | 119,8 |
| IQ2_M | 9,85 GB | 85,6 % | 89,6 |
| IQ2_S | 9,13 GB | 82,6 % | 91,3 |
| IQ2_XS | 8,71 GB | 80,6 % | 94,4 |
| IQ2_XXS | 7,96 GB | 75,6 % | 102,4 |

El acuerdo top-1 se midió sobre 16 fragmentos de 2.048 tokens frente al modelo BF16 original; la velocidad se midió con `llama-bench` en una H100 de 80 GB. El autor advierte que estas cifras acompañaban a la build y no se han vuelto a ejecutar. La sonda de seguridad (12 prompts dañinos en inglés, 12 en ruso y 8 inocuos) no produjo rechazos ni respuestas rotas, pero el modelo original también la superó, por lo que es una comprobación de sanidad y no una comparación.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~8 GB (IQ2_XXS, 7,96 GB) y ~30 GB (Q8_0, 29,61 GB) para los pesos; añadir ~3,85 GB si se usa el proyector de visión, más el espacio para la caché KV según el contexto.
- GPU recomendadas: H100 80 GB (entorno de las mediciones de velocidad); A100 40/80 GB; cualquier GPU con 24 GB (RTX 3090/4090) ejecuta cómodamente Q4_K_M o Q5_K_M con contexto moderado.
- Cabe en GPU de consumo: sí. Q4_K_M (16,94 GB) cabe en RTX 4090/3090 de 24 GB; IQ3_S o IQ3_XXS (11-12,5 GB) caben en GPUs de 12-16 GB; IQ2 (7,96-9,85 GB) en GPUs de 8-10 GB.
- Opciones de despliegue: llama.cpp (probado con el commit af0cdb0), `llama-server` con `--jinja -ngl 99 -fa on`, y API en la nube de AI/ML API (`aimlapi/muse-glimmer-1.5-30b-uncensored`). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 73,6-119,8 tok/s de generación según cuantización en una H100 80 GB (datos de `llama-bench` proporcionados por el autor, no re-verificados).
- Para imágenes: usar BF16 en CUDA o F16 con `--no-mmproj-offload` en CPU, y `--image-max-tokens 4096`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo frente a alternativas, por lo que la comparación se limita a características declaradas:

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored (esta build) | ~27,9B | 262.144 (según API) | Sí (image-text-to-text) | Apache-2.0 | GGUF + proyectores de visión |
| Muse-Glimmer-1.5-30B (modelo base de Meta) | ~27,9B | No disponible | Sí | No disponible | Pesos originales (BF16) |
| Otras variantes abliterated de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada modelos comparables de otros fabricantes con los que contrastar parámetros, contexto y rendimiento; por tanto, la comparativa cuantitativa figura como no disponible.

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo implica que el modelo puede generar contenido dañino, ilegal o inseguro; no es apto para despliegues de cara al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks de conocimiento (MMLU no medido), por lo que no hay evidencia de la calidad factual tras la edición.
- La sonda de seguridad realizada es pequeña (32 prompts) y el propio autor indica que el modelo original también la superó; no constituye una evaluación robusta.
- Las métricas de calidad (acuerdo top-1) y velocidad son datos de la build no re-verificados; las cuantizaciones IQ2_XXS (75,6 % de acuerdo) y IQ2_XS (80,6 %) degradan notablemente la fidelidad respecto al BF16.
- Idiomas soportados no declarados; la edición de la dirección de rechazo se calibró solo en inglés y ruso, por lo que su efecto en otros idiomas es desconocido.
- Licencia Apache-2.0 en esta build, pero la licencia y condiciones del modelo base de Meta no se detallan en la información disponible; conviene verificar las restricciones del modelo original antes de uso comercial.
- El contexto de 262.144 tokens se anuncia para la API; en llama.cpp el ejemplo usa 8.192 tokens y no se confirma que el GGUF soporte el contexto completo en local.
- El repositorio ocupa 195,8 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario y verificar los checksums SHA-256.
- Build experimental ("first experimental build"); no hay garantía de estabilidad ni de soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lmoore78/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de referencia con los archivos (aimlapi): https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Checksums SHA-256: https://huggingface.co/aimlapi/Muse-Glimmer-1.5-30B-Uncensored-GGUF/blob/main/SHA256SUMS
- API en la nube (AI/ML API): https://aimlapi.com/lp/muse-glimmer-1-5-30b-uncensored
- Catálogo de modelos uncensored de AI/ML API: https://aimlapi.com/uncensored-ai
- llama.cpp (commit probado): https://github.com/ggml-org/llama.cpp/commit/af0cdb0a1e502a5610e4d44cb2047d27208f8c60
