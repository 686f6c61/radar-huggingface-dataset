# GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-MTP

## Resumen
Este repositorio contiene únicamente los pesos del componente de predicción multi-token (MTP) de una versión cuantizada a MLX del modelo Qwen3.8-Flash-Next-FP8, con la capa de rechazo (abliteration) ajustada mediante Abliterix. Lo publica el usuario GCSA-AiLab y deriva del modelo base Qwen/Qwen3.8-Flash-Next-FP8 de Alibaba Qwen. Su función es servir de decodificación especulativa para el modelo principal correspondiente en formato MLX, de modo que una instalación 4bit, 6bit u 8bit pueda acelerar la generación aceptando propuestas de tokens del cabezal MTP.

El modelo Qwen3.8-Flash-Next original es un experimento multimodal que adelanta la arquitectura que se espera en Qwen4: un backbone de mezcla de expertos (MoE) de 48 capas y 125B de parámetros con 6B activos por token, más 51B en embeddings de n-gramas y 4B para el cabezal MTP, con atención dispersa por bloques que reduce el coste en entradas largas. La ventana nativa es de 262.144 tokens, ampliable hasta 1.000.000 con YaRN, y acepta texto, imágenes y vídeo como entrada.

La relevancia de este repositorio concreto es acotada: no es un modelo completo y no puede generar respuestas por sí solo, ya que requiere emparejarse con uno de los checkpoints principales MLX publicados por el mismo autor. La propia model card advierte de que el cargador MLX `qwen4_exp` no integraba este componente en el momento de la exportación, por lo que su uso efectivo queda en el terreno de la investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mezcla de expertos (MoE) de 48 capas, componente de decodificacion especulativa MTP; requiere modelo principal Qwen3.8-Flash-Next-FP8 |
| Parametros totales | 125B en el backbone de lenguaje, 51B en embeddings de n-gramas y 4B en el cabezal MTP del modelo upstream; el recuento de parametros de este repositorio es no disponible |
| Parametros activos | 6B por token en el backbone de lenguaje (dato upstream) |
| Longitud de contexto | 262.144 tokens de forma nativa; hasta 1.000.000 con YaRN (dato upstream; el contexto util depende de archivos, runtime y memoria) |
| Tipos de cuantizacion | 8-bit (FP8) en el modelo base; los checkpoints principales MLX del autor se publican en 4bit, 6bit y 8bit; este repo conserva los tensores MTP en la precision del origen |
| Idiomas soportados | multilingue |
| Licencia | qwen-community-license-1.0 (licencia "other") |
| Formato de pesos | safetensors; 14 shards e indice, mas `mtp_manifest.json`; tamano de los archivos de esta version 2,513 GiB (repo 2,7 GB) |

## Arquitectura y entrenamiento
El componente MTP proviene del modelo Qwen3.8-Flash-Next, un MoE de 48 capas con 125B de parámetros totales y 6B activos por token, complementado por 51B en embeddings de n-gramas y 4B en el cabezal de predicción multi-token. El modelo original usa atención dispersa que selecciona pasajes relevantes en bloques pequeños, lo que rebaja el coste de procesar entradas largas, y funciona como plateaforma experimental de modalidades (texto, imagen y vídeo) de cara a la arquitectura de Qwen4. El esfuerzo de razonamiento es configurable.

No hay información sobre datos de entrenamiento, composición del dataset, número de tokens procesados ni uso de RLHF o DPO en la documentación disponible. La intervención realizada por GCSA-AiLab sobre el modelo original consiste en un ajuste de comportamiento de rechazo (abliteration) aplicado con Abliterix sobre versiones GGUF y MLX del modelo, más la exportación separada de los pesos MTP en su precisión de origen. La documentación del autor indica que el cargador `qwen4_exp` de MLX no integraba el componente MTP durante la exportación, por lo que el mecanismo de decodificación especulativa debe engancharse manualmente.

## Capacidades
- Decodificación especulativa: propone varios tokens por paso para que el modelo principal los verifique, acelerando la generación.
- Requiere un modelo principal compatible (MLX 4bit, 6bit u 8bit del mismo autor) para generar cualquier salida; por sí solo no produce texto.
- El modelo upstream Qwen3.8-Flash-Next soporta entrada multimodal de texto, imágenes y vídeo con salida en texto o código.
- El modelo upstream puede emitir solicitudes de tool calling y function calling.
- El esfuerzo de razonamiento del modelo upstream es ajustable.
- Contexto largo: 262.144 tokens nativos y hasta 1.000.000 con YaRN en el modelo upstream.
- Capacidad multilingüe según la etiqueta del autor, sin detalle del conjunto de idiomas.
- No se documenta explícitamente soporte de vision en este repositorio MTP, ni el modo thinking; ambos dependen del modelo principal.

## Casos de uso
- Aceleración de una instalación MLX local: combinar estos pesos MTP con el checkpoint principal 4bit, 6bit u 8bit en un Mac con Apple Silicon para reducir la latencia de generación en tareas de chat o resumen.
- Evaluación de decodificación especulativa en investigación: medir la tasa de aceptación de tokens propuestos por el cabezal MTP frente a la generación autoregresiva estándar en entornos de laboratorio.
- Análisis de documentos largos en el modelo upstream: aprovechar la ventana de 262.144 tokens para tareas de lectura y síntesis de corpus, siempre con el modelo principal emparejado.
- Procesamiento de código multiarchivo: el modelo upstream se describe como capaz de analizar código entre documentos, tarea a la que contribuye la aceleración del MTP en ficheros extensos.
- Interpretación de gráficos y vídeo (dependiente del modelo principal): el upstream acepta imagen y vídeo como entrada, útil para descripción y extracción de información en pipelines multimedia.
- Integración de tool calling en prototipos agenticos: el upstream puede emitir solicitudes de herramientas y el MTP reduce la latencia de las cadenas de varios pasos, aunque el uso en producción está desaconsejado por la propia documentación.
- I+D sobre abliteration: analizar el efecto del ajuste de rechazo comparando las versiones con y sin intervención del mismo autor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que las puntuaciones oficiales de referencia se aplican solo al modelo sin modificar y que no hay tasas de rechazo ni puntuaciones de capacidad comparables para estas versiones modificadas.

## Requisitos de hardware
- VRAM/RAM para el repositorio MTP: los archivos ocupan 2,513 GiB; el conjunto completo (modelo principal más MTP) depende de la cuantización elegida, no disponible en detalle.
- El modelo upstream es un MoE de 125B totales con 6B activos, más 51B de embeddings de n-gramas y 4B de MTP: no cabe en GPU de consumo en precisión completa.
- GPU recomendadas: no disponible; el autor publica variantes MLX orientadas a Apple Silicon, y también versiones GGUF para CPU/GPU.
- Despliegue: MLX en Apple Silicon mediante el loader `qwen4_exp`, y opciones GGUF del mismo autor; no se documenta vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-MTP | pesos MTP del modelo base (125B totales, 6B activos upstream; recuento del repo no disponible) | 262.144 tokens (1.000.000 con YaRN, upstream) | qwen-community-license-1.0 | Hugging Face, requiere modelo principal MLX |
| GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-4bit/6bit/8bit | modelo completo abliterado en MLX, 125B totales (upstream) | 262.144 tokens (upstream) | qwen-community-license-1.0 | Hugging Face |
| GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Original-Archive | modelo completo en GGUF | 262.144 tokens (upstream) | qwen-community-license-1.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next-FP8 (oficial) | 125B MoE, 6B activos, 51B n-gram, 4B MTP | 262.144 tokens nativos | qwen-community-license-1.0 | Hugging Face |

No se dispone de comparativas con modelos equiparables de terceros en la información proporcionada.

## Limitaciones y advertencias
- El repositorio contiene solo pesos MTP y no genera respuestas por sí solo: exige un modelo principal compatible.
- El cargador `qwen4_exp` de MLX no integraba el componente MTP al exportar; puede requerir integración manual.
- El ajuste de comportamiento de rechazo (abliteration) reduce el filtrado de seguridad: riesgo de salidas sensibles o controvertidas.
- No es apto para entornos públicos, usuarios menores ni aplicaciones con altos requisitos de seguridad según su propia documentación.
- Riesgo de alucinación no cuantificado; no hay benchmarks de este fork.
- No se documentan sesgos conocidos ni restricciones específicas de idioma más allá de la etiqueta "multilingue".
- La licencia qwen-community-license-1.0 condiciona el uso comercial; consultar el texto completo antes de producción.
- La documentación recomienda uso en investigación o entornos controlados y revisión manual y monitorización de las salidas.
- El tamaño del repositorio (2,7 GB) y los shards MTP no reflejan el consumo de memoria del modelo completo.

## Enlaces
- Repositorio: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Configuración oficial: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/main/config.json
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Checkpoint principal MLX 4bit: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-4bit
- Checkpoint principal MLX 6bit: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit
- Checkpoint principal MLX 8bit: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-8bit
- Archivo técnico GGUF: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Original-Archive/blob/main/docs/technical-en.md#files
- Archivo técnico MLX: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/main/docs/technical-en.md#mlx-quantization
- Docs en inglés: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-MTP/blob/main/docs/en.md
- Docs en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-MTP/blob/main/docs/zh-CN.md
- Docs en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-MTP/blob/main/docs/zh-TW.md
- Docs en japonés: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-MTP/blob/main/docs/ja.md
- Docs en coreano: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-MTP/blob/main/docs/ko.md
- Docs en francés: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-MTP/blob/main/docs/fr.md
- Docs en portugués: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-MTP/blob/main/docs/pt.md
