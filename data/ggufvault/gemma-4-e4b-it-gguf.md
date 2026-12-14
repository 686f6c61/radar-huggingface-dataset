# ggufvault/gemma-4-E4B-it-GGUF

## Resumen

`ggufvault/gemma-4-E4B-it-GGUF` es un repositorio de cuantizaciones en formato GGUF del modelo `google/gemma-4-E4B-it`, la variante instruct de la familia Gemma 4 de Google con aproximadamente 8.000 millones de parámetros. El autor de la cuantización es ggufvault, que publica versiones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp para su uso en entornos locales como Ollama, LM Studio, Jan o llama.cpp.

El modelo base se distribuye bajo licencia Apache 2.0 y su arquitectura declarada es `Gemma4ForConditionalGeneration`, lo que indica que la familia Gemma 4 incorpora capacidades multimodales (etiquetas `image-text-to-text` y `any-to-any` en el repositorio). El repositorio ocupa 27,8 GB en total y ofrece ficheros individuales de entre 6,18 GB (Q4_K_M) y 8,00 GB (Q8_0), pensados para ejecución en GPU de consumo con cuantización de 4 a 8 bits.

Es relevante ahora porque permite desplegar un modelo de 8B con capacidades multimodales y soporte de tool calling en hardware modesto, sin depender de API externas, con una licencia permisiva y compatibilidad directa con el ecosistema llama.cpp/Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, según el repositorio) |
| Parámetros totales | 8,00 B (7.518.069.290 según metadatos del Hub) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los ejemplos de ejecución usan `-c 8192`) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado `ggufvault/gemma-4-E4B-it-i1-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base está en safetensors/transformers |

## Arquitectura y entrenamiento

La arquitectura declarada es `Gemma4ForConditionalGeneration`, la clase de generación condicional de la familia Gemma 4, que según las etiquetas del repositorio (`image-text-to-text`, `any-to-any`) admite entradas de imagen y texto. El repositorio no detalla el número de capas, la dimensión de atención ni otros hiperparámetros internos, y tampoco se indica si la familia emplea mezcla de expertos: los 8,00 B de parámetros se presentan como parámetros totales sin mención de parámetros activos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO en el modelo base. La cuantización de este repositorio es una conversión estática K-Quant mediante llama.cpp, sin reentrenamiento ni ajuste posterior. El prompt format documentado es el de Gemma con `<bos><start_of_turn>user ... <end_of_turn><start_of_turn>model`, y existe una variante con rol `developer` y etiquetas de declaración de herramientas para function calling.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el repositorio).
- Capacidades multimodales de imagen a texto (`image-text-to-text`, `any-to-any`), aunque el pipeline del repositorio se declara como `text-generation`.
- Soporte de tool calling / function calling mediante el formato de prompt con rol `developer` y declaración de herramientas (`<|tool>declaration:...`), y mediante `--jinja` en llama-server.
- Integración con servidores compatibles con OpenAI a través de `llama-server`.
- Ejecución local en Ollama, llama.cpp, LM Studio, Jan, KoboldCpp y Open WebUI.
- Capacidades multilingües: no disponibles (no se documentan idiomas).
- Modo de razonamiento o thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede atender conversaciones multi-turno en local mediante Ollama o llama-server, con un contexto de ejemplo de 8192 tokens configurado en las instrucciones del repositorio, lo que permite mantener historial de diálogo sin salir del equipo.
- Automatización con tool calling: el formato de prompt documentado con rol `developer` y declaración de herramientas permite integrar el modelo en flujos donde debe invocar funciones (consultas a bases de datos, APIs internas) usando `llama-server --jinja`.
- Procesamiento de documentos con imágenes: las etiquetas `image-text-to-text` y `any-to-any` sugieren que el modelo base puede recibir imágenes junto a texto, útil para extracción de información de capturas o documentos escaneados en pipelines locales.
- Prototipado de agentes en estación de trabajo: con Q4_K_M (6,18 GB) cabe en GPU de consumo de 8-12 GB, lo que permite iterar sobre prompts y flujos de agentes sin coste de API.
- Despliegue en entornos sin conectividad: al ser GGUF y ejecutarse con llama.cpp, el modelo funciona en máquinas aisladas o con requisitos de soberanía de datos, usando la cuantización Q4_K_M o Q5_K_M según la memoria disponible.
- Servicio interno compatible con OpenAI: `llama-server` expone un endpoint `/v1`, de modo que aplicaciones existentes que consumen la API de OpenAI pueden apuntar a `http://127.0.0.1:8080/v1` sin cambios de código.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece cuatro niveles K-Quant con tamaños y requisitos de memoria documentados, lo que facilita medir la degradación de calidad entre Q8_0 y Q4_K_M en una tarea concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima estimada según el repositorio: Q8_0 ~9,8 GB; Q6_K ~8,7 GB; Q5_K_M ~8,1 GB; Q4_K_M ~7,6 GB.
- Tamaño de fichero: Q8_0 8,00 GB; Q6_K 7,05 GB; Q5_K_M 6,60 GB; Q4_K_M 6,18 GB.
- GPU recomendadas: no se especifican modelos concretos en la información; por tamaño de fichero, Q4_K_M y Q5_K_M encajan en GPU de consumo de 8-12 GB, y Q8_0 requiere alrededor de 10 GB de VRAM.
- Cabe en GPU de consumo: sí, con Q4_K_M y Q5_K_M en tarjetas de 8 GB o más; Q8_0 requiere tarjetas de 10-12 GB o más.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI mediante conexión compatible con OpenAI.
- Latencia y throughput: no disponibles.
- Nota de ejecución: el repositorio recomienda `-ngl 99` para descarga completa en GPU y activar Flash Attention cuando esté soportado; si el fichero está dividido en shards, se debe pasar solo el shard `00001`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-E4B-it (GGUF, este repo) | 8,00 B | no disponible | apache-2.0 | GGUF (Q4_K_M a Q8_0) | Multimodal según etiquetas; tool calling documentado |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos comparativos |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base ni de la cuantización.
- Riesgo de alucinación: no se han publicado evaluaciones ni benchmarks en la información disponible, por lo que no hay datos para acotar este riesgo.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento en castellano.
- Longitud de contexto: no disponible; los ejemplos de ejecución usan 8192 tokens, pero no se confirma el máximo del modelo.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-E4B-it` en su propia model card.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen pérdida de precisión respecto a BF16; el repositorio no publica métricas de degradación.
- El repositorio tiene 67 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- El pipeline declarado es `text-generation`, aunque las etiquetas indican capacidades multimodales; la ejecución multimodal en llama.cpp puede requerir ficheros adicionales (proyector) no listados en este repositorio.
- La fecha de creación del repositorio es 2026-12-14 según los metadatos del Hub.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Linaje upstream: https://huggingface.co/google/gemma-4-E4B
- Repositorio de cuantizaciones iMatrix: https://huggingface.co/ggufvault/gemma-4-E4B-it-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
