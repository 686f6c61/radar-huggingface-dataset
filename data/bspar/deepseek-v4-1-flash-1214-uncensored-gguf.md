# bspar/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GGUF es una conversión a formato GGUF del modelo OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored, que a su vez es una abliteración de DeepSeek V4.1 Flash. Lo publica el usuario bspar en Hugging Face y está pensado para ejecutarse en llama.cpp (arquitectura `deepseek41`). El modelo es un transformer MoE multimodal (texto e imagen) con 196.613.849.600 parámetros totales según los metadatos del Hub, y la conversión se presenta como "lossless": los expertos enrutados se mantienen en MXFP4 nativo y los tensores FP8 se expanden de forma exacta a BF16.

La relevancia de esta ficha radica en dos aspectos. Primero, es una de las pocas conversiones GGUF de un modelo de esta escala que conserva la precisión del formato original (MXFP4 para expertos, BF16 para el resto) e incluye componentes opcionales separados: tablas Engram (n-gramas), cabeza MTP DSpark para decodificación especulativa y torre de visión (`mmproj`). Segundo, el modelo base ha sido "abliterado" para eliminar comportamientos de rechazo, lo que lo hace útil para investigación sobre alineación y seguridad, pero también conlleva riesgos importantes si se despliega sin filtros adicionales.

El repositorio ocupa 708,3 GB y se distribuye en varios archivos GGUF (modelo principal, Engram, DSpark y proyector de visión). La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto e imagen), con tablas Engram (n-gramas), cabeza MTP DSpark y torre de visión; arquitectura GGUF `deepseek41` en llama.cpp |
| Parametros totales | 196.613.849.600 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en las mediciones; no se indica máximo oficial) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, grupo 32), BF16 (lineales de atención y expertos compartidos expandidos desde FP8, embeddings, cabezas, normas, gates, tablas Engram), F32 (algunas normas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 40 capas y 384 expertos enrutados por capa, según la tabla de componentes de la model card. Los expertos enrutados se almacenan en MXFP4 con grupo de cuantización 32 (268,9 GiB). Los lineales de atención y de expertos compartidos venían en FP8 (e4m3) con escalas de bloque 32x32 (6,4 GiB) y se han expandido exactamente a BF16 (12,2 GiB). Embeddings, cabeza de salida, normas y gates del router se mantienen en BF16 y F32 (2,9 GiB).

Además de la pila MoE, el modelo incorpora componentes adicionales: tablas Engram (n-gramas) de 366,2 GiB en BF16, que se cargan con `--ple` y, por defecto, se leen del disco bajo demanda; una cabeza MTP DSpark de 3 bloques (6,7 GiB en expertos MXFP4 más lineales BF16) para decodificación especulativa; y una torre de visión más aligner (0,9 GiB) en un archivo `mmproj` separado. La atención trabaja en parte sobre ventana deslizante fija y en parte sobre posiciones comprimidas, lo que explica que la caché KV sea pequeña: 30 MiB para la ventana deslizante (40 capas, 768 celdas) y 100 MiB a 32.768 tokens para las cachés comprimidas (3 capas a 16.384 celdas y 1 capa a 32.768 celdas), con un crecimiento lineal de unos 3.200 bytes por token.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card indica que el modelo base es una abliteración de DeepSeek V4.1 Flash realizada por OpenUncensored, y que esta conversión hereda esa edición sin cambios propios; los tensores laterales `basis.*` y `strength.*` del upstream no se incluyen. La conversión se hizo con `convert_hf_to_gguf.py --outtype bf16` de llama.cpp build b13418.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento activado por defecto (se desactiva por petición con `"chat_template_kwargs": {"enable_thinking": false}`).
- Entrada de imagen: la torre de visión y el aligner se cargan con `--mmproj`; el pipeline del Hub es `image-text-to-text`.
- Decodificación especulativa mediante la cabeza MTP DSpark (`--spec-type draft-dspark`), con aproximadamente un 37% de tokens de borrador aceptados en las mediciones.
- Tablas Engram (n-gramas) para memoria de secuencia larga, cargadas con `--ple` y leídas del disco bajo demanda con `--lazy-mode auto`.
- Comportamiento sin rechazos (abliterado): el modelo no filtra salidas.
- Soporte de tool calling, function calling, agentes y capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo cambia el comportamiento al eliminar los mecanismos de rechazo mediante abliteración, comparando respuestas con y sin modo de pensamiento.
- Evaluación de cuantización y formatos: al ser una conversión "lossless" con componentes separados (MXFP4, BF16, Engram, DSpark, mmproj), sirve para validar el soporte de la arquitectura `deepseek41` en llama.cpp y medir el impacto de cada componente en memoria y latencia.
- Experimentos de decodificación especulativa: la cabeza DSpark incluida permite medir tasas de aceptación y ganancias de throughput en distintos hardware y configuraciones de contexto.
- Procesamiento de documentos con imagen y texto: la torre de visión permite tareas de image-text-to-text, como descripción de capturas o extracción de información de figuras, siempre que se cargue el archivo `mmproj`.
- Prototipado de asistentes conversacionales con contexto de 32.768 tokens: la caché KV comprimida (unos 3,2 kB por token) hace viable mantener conversaciones largas con un consumo de memoria moderado para el tamaño del modelo.
- Análisis de arquitecturas híbridas de atención: la combinación de ventana deslizante y posiciones comprimidas, junto con las tablas Engram, permite estudiar alternativas a la atención completa en modelos MoE de gran escala.
- Generación de código o matemáticas en entornos de investigación: la model card verifica que `17*23` devuelve `391` con el pensamiento activado y desactivado, lo que sugiere utilidad para pruebas básicas de razonamiento aritmético.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye mediciones de rendimiento en inferencia (no de calidad):

| Configuración | Decodificación (respuesta de 800 tokens) | Prefill (prompt de 4.026 tokens) |
|---|---|---|
| llama.cpp, sin borrador | 31,3 tok/s | 1.115 tok/s |
| llama.cpp, borrador DSpark | 33,9 tok/s (≈37% de tokens aceptados) | 1.103 tok/s |
| oMLX 0.8.6rc2, build MLX con MTP (mismos pesos) | 52,9 tok/s | 3.198 tok/s |

Medido en un Mac Studio M5 Ultra de 512 GB con llama.cpp b13418 (Metal, `-fa on`, `-c 32768`), un solo flujo, pensamiento desactivado, temperatura 0, mediana de 3 ejecuciones.

## Requisitos de hardware

- VRAM/RAM estimada: el proceso de llama-server ocupó 290 GiB residentes tras la carga y 313 GiB tras un prompt de 24.348 tokens, con la tabla Engram leída del disco bajo demanda. El repositorio completo ocupa 708,3 GB, aunque el modelo principal sin Engram son 306 GB.
- GPU recomendadas: no hay datos específicos para GPU; las mediciones se hicieron en un Mac Studio M5 Ultra de 512 GB con Metal. Por el tamaño, se requiere hardware con al menos ~300 GB de memoria unificada o VRAM, o bien configuraciones multi-GPU.
- ¿Cabe en GPU de consumo? No: con ~300 GB de memoria necesaria, no cabe en RTX 4090 ni en GPUs de consumo convencionales.
- Opciones de despliegue: llama.cpp b13418 o posterior (objetivo principal, arquitectura `deepseek41`); build MLX/oMLX con los mismos pesos (bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ4e-ngram-mtp). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (31,3–33,9 tok/s en llama.cpp; 52,9 tok/s en MLX; prefill de ~1.100–3.200 tok/s).
- Almacenamiento: se recomienda SSD rápido, ya que con `--lazy-mode auto` la tabla Engram de 393 GB se lee del disco bajo demanda.
- Caché KV: 30 MiB (ventana deslizante) + 100 MiB a 32.768 tokens (cachés comprimidas, ~3.200 bytes/token) + 4,5 MiB (contexto del borrador DSpark).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GGUF (este) | 196.613.849.600 | 32.768 (usado) | MIT | GGUF | Conversión lossless, abliterado, componentes separados |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | no disponible | safetensors | Modelo base del que deriva esta conversión |
| bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ4e-ngram-mtp | no disponible | no disponible | no disponible | MLX/oMLX | Mismos pesos en build MLX; 52,9 tok/s medidos |
| DeepSeek V4.1 Flash (original) | no disponible | no disponible | no disponible | no disponible | Modelo sin abliterar; no se detalla en la información |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está abliterado: se ha eliminado el comportamiento de rechazo y las salidas no están filtradas. El uso y las consecuencias son responsabilidad del usuario.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad o de tendencia a alucinar; la única comprobación manual mencionada es una operación aritmética simple.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento multilingüe.
- Restricciones de licencia: MIT, lo que permite uso comercial, pero la abliteración puede entrar en conflicto con políticas de uso responsable o con requisitos regulatorios en determinados contextos.
- Requisitos de hardware muy elevados (~300 GB de memoria residente), lo que limita el despliegue a estaciones de trabajo de gran memoria o entornos multi-GPU.
- La tabla Engram (393 GB) se lee del disco bajo demanda por defecto; sin un SSD rápido, el rendimiento puede degradarse notablemente.
- Dependencia de una versión concreta de llama.cpp (b13418 o posterior) para la arquitectura `deepseek41`; la compatibilidad con otras herramientas no está garantizada.
- Los tensores laterales `basis.*` y `strength.*` de la abliteración upstream no se incluyen, por lo que no es posible revertir la edición a partir de este repositorio.
- No se dispone de información sobre sesgos conocidos ni sobre el proceso de entrenamiento del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bspar/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Build MLX/oMLX con los mismos pesos: https://huggingface.co/bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ4e-ngram-mtp
- llama.cpp (repositorio): https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b13418: https://github.com/ggml-org/llama.cpp/releases/tag/b13418
