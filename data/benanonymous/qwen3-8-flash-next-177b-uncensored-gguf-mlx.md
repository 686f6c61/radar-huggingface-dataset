# benANONYMOUS/Qwen3.8-Flash-Next-177B-Uncensored-GGUF.MLX

## Resumen

Qwen3.8-Flash-Next-177B-Uncensored-GGUF.MLX es un build comunitario derivado de Qwen/Qwen3.8-Flash-Next, publicado por el usuario benANONYMOUS. Se distribuye en formato GGUF y MLX con cuantizaciones agresivas (IQ1_M, IQ3_M, IQ3_XXS, Q3_K_XL, Q5_K_XL y BF16) y ha sido sometido a un proceso de "abliteration" para eliminar los mecanismos de rechazo del modelo base, de ahí la etiqueta "uncensored". El checkpoint declarado tiene 176.943.899.520 parámetros (designación comercial 177B) y la model card lo describe explícitamente como un modelo MoE con capacidades de razonamiento y de visión (pipeline image-text-to-text).

Su relevancia radica en que permite ejecutar un modelo de ~177B parámetros en hardware de consumo mediante cuantizaciones de 1 a 5 bits y en Apple Silicon vía MLX, además de ofrecer variantes "PLE-free" para los motores Maya y Strata. El repositorio ocupa 2.178,8 GB por la acumulación de múltiples copias (stock, Maya y Strata) y variantes de cuantización.

Conviene señalar que la propia model card advierte de que la arquitectura exacta, el número de parámetros activos, la longitud de contexto y los detalles del tokenizador no están verificados y deben consultarse en los ficheros de configuración del checkpoint. Esta ficha refleja únicamente lo que el autor publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) según las etiquetas del repositorio; arquitectura exacta no verificada por el autor |
| Parametros totales | 176.943.899.520 (metadatos del Hub); designación comercial 177B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; los ejemplos de ejecución de Maya/Strata usan `--max-context 16384` |
| Tipos de cuantizacion | GGUF: IQ1_M, IQ3_M, IQ3_XXS, Q3_K_XL, Q5_K_XL, BF16. MLX: IQ3_XXS, Q3_K_XL, Q5_K_XL, BF16 |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (etiqueta `license: other`) |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El repositorio etiqueta el modelo como MoE con capacidades de razonamiento ("reasoning", "efficient-thinking", "token-efficient") y de visión (pipeline image-text-to-text, con ficheros `mmproj` en F16 y BF16 incluidos en las carpetas `Maya/vision/` y `Strata/vision/`). La model card no detalla la arquitectura capa por capa: la ilustración de flujo de trabajo que incluye se describe explícitamente como "high-level workflow illustration, not a verified layer-by-layer architecture diagram". Tampoco se aportan datos sobre volumen de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica destacable está en el proceso de cuantización y empaquetado. Los GGUFs `iq1_m` e `iq3_m` son híbridos estrictos de clases 1/3/5 construidos con llama.cpp a partir del fichero BF16 del repositorio usando su imatrix: expertos gate/up en IQ1_M o IQ3_XXS, expertos down protegidos y tensores pequeños en Q3/Q5, token embedding en IQ3_S y salida en Q5_K. Se documentan excepciones forzadas por la forma de los tensores: los expertos down y el experto down compartido van en IQ4_NL (su forma de 640 columnas no admite un tipo de bloque 256), la tabla PLE (n-gram) va en Q4_0 en los ficheros stock (160 columnas, solo tipos de bloque 32), `ple_conv1d` en F16, y una capa `ple_key` en IQ3_S. Las normas y routers 1-D son copias F32. Los ficheros `iq1_m` y `iq3_m` stock pesan 71,4 GB (3,23 bpw efectivos) y 85,0 GB (3,84 bpw) respectivamente, con la PLE embebida.

El repositorio se organiza en tres copias: la raíz con los GGUF stock, `Maya/` con troncos GGUF sin PLE (42,6 / 56,2 GB) más directorios `pack/` en formato iq_pack con `--compat-bf16`, un fichero Engram compartido IQ4_NL de 28,8 GB y un `expert-profile.bin` por modelo; y `Strata/` con `pack/` en formato iq_pack de Strata, Engram Q8_0 de 54,4 GB y mmproj BF16. El autor indica que este GGUF no incluye bloque NextN/MTP, por lo que no se pueden construir packs de drafting MTP en modo servidor; el modo `--spec` de Maya utiliza suffix drafting.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`).
- Razonamiento en modo "thinking" con etiquetas think, con énfasis declarado en eficiencia de tokens ("efficient-thinking", "token-efficient").
- Procesamiento de imagen y texto (pipeline image-text-to-text, con mmproj incluido en las carpetas Maya y Strata).
- Capacidades de código y matemáticas: no confirmadas explícitamente en la model card, aunque el modelo base Qwen3.8 las suele incluir; no disponible como dato verificado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas del Hub está vacío).
- Comportamiento "uncensored": el proceso de abliteration elimina los rechazos del modelo base, lo que amplía el rango de respuestas pero también el riesgo de contenido dañino.
- Compatibilidad con endpoints (`endpoints_compatible`) y con llama.cpp, MLX, Maya y Strata.

## Casos de uso

- Inferencia local de un modelo de ~177B en estación de trabajo: con la cuantización IQ1_M (71,4 GB) o IQ3_M (85,0 GB) y 121 GiB de RAM como en el hardware de referencia del autor, se puede servir el modelo completo en CPU/GPU híbrida sin infraestructura de datacenter.
- Ejecución en Apple Silicon mediante MLX: las variantes MLX (IQ3_XXS, Q3_K_XL, Q5_K_XL, BF16) permiten cargar el modelo con un loader MLX en Macs con memoria unificada suficiente, aprovechando la aceleración nativa de Apple.
- Investigación sobre alineación y seguridad: al ser un build abliterated, resulta útil para estudiar cómo cambia el comportamiento del modelo al eliminar los mecanismos de rechazo, comparando respuestas frente al Qwen3.8-Flash-Next original.
- Evaluación de cuantizaciones extremas: el repositorio ofrece una escalera de cuantización (IQ1_M a BF16) con detalle de bpw efectivo, lo que permite medir la degradación de calidad por bit y validar estrategias híbridas 1/3/5 con imatrix.
- Despliegue con motores Maya o Strata: los packs `iq_pack`, el Engram compartido y el `expert-profile.bin` permiten ejecutar el modelo con caché de expertos (`--expert-cache auto`), KV en int8 y PLE por mmap, útil para escenarios de contexto largo (16K en el ejemplo) con memoria limitada.
- Aplicaciones de visión-lenguaje: el pipeline image-text-to-text y los mmproj F16/BF16 permiten describir imágenes, responder preguntas sobre capturas o extraer información de documentos escaneados en local.
- Generación creativa sin filtros: para proyectos donde las políticas de rechazo del modelo base resultan un obstáculo (ficción, guiones, contenido sensible legítimo), el build uncensored evita negativas, siempre que el operador asuma la responsabilidad del filtrado posterior.

## Benchmarks y rendimiento

La model card incluye una sección de benchmarks con una medición fechada el 2026-12-22 en el hardware del autor (AMD Ryzen 9 5950X, 121 GiB de RAM, AMD Radeon RX 6800 XT 16 GB con ROCm/HIP, Ubuntu 26.04.1 LTS, ficheros del modelo en un espejo ZFS de 2x Seagate 16 TB HDD), pero el texto proporcionado se corta antes de mostrar los resultados numéricos. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: IQ1_M stock 71,4 GB (3,23 bpw), IQ3_M stock 85,0 GB (3,84 bpw); troncos Maya sin PLE de 42,6 GB (IQ1_M) y 56,2 GB (IQ3_M) más el Engram compartido (28,8 GB en IQ4_NL para Maya, 54,4 GB en Q8_0 para Strata). El BF16 completo requiere ~354 GB solo de pesos (176,9B parámetros a 2 bytes).
- Hardware de referencia del autor: Ryzen 9 5950X, 121 GiB de RAM y Radeon RX 6800 XT de 16 GB; el modelo se ejecuta con descarga de expertos a RAM/almacenamiento, no cabe íntegro en la GPU.
- GPU recomendadas: no disponibles como recomendación del autor. Por tamaño, un modelo de 71-85 GB no cabe en GPUs de consumo de 16-24 GB; requiere RAM del sistema amplia (≥96-128 GB) o GPUs de datacenter (A100 80 GB, H100 80 GB) para cargar variantes mayores.
- Cabe en GPU de consumo: no en su totalidad; solo mediante offload de expertos a RAM con motores tipo llama.cpp o Maya/Strata con `--expert-cache`.
- Opciones de despliegue: llama.cpp (GGUF stock), MLX (variantes MLX), motores Maya y Strata (packs iq_pack con Engram y expert-profile), transformers (safetensors, según la librería declarada).
- Latencia y throughput: no disponibles en la información proporcionada; la medición del autor está truncada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-177B-Uncensored (este) | 176,9B (activos no disponibles) | No disponible (ejemplo 16K en Maya) | qwen-community-1.0 | safetensors, GGUF, MLX | Build comunitario abliterated |
| Qwen/Qwen3.8-Flash-Next (base) | No disponible en la información | No disponible | qwen-community-1.0 | No disponible | Modelo original con alineación estándar |
| Alternativas de ~100-200B MoE abiertas | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos del modelo base: aumenta el riesgo de generar contenido dañino, ilegal o sesgado sin aviso, y traslada al operador la responsabilidad del filtrado.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; las cuantizaciones de 1 a 3 bits (IQ1_M, IQ3_M) degradan la calidad respecto al BF16, especialmente en razonamiento y código.
- La model card advierte de que la arquitectura, los parámetros activos, el contexto y el tokenizador no están verificados; no se debe asumir el comportamiento del Qwen3.8-Flash-Next original sin validación.
- Idiomas soportados no disponibles: no hay garantía de cobertura multilingüe más allá de lo que herede del modelo base.
- Licencia qwen-community-1.0: es una licencia comunitaria con condiciones específicas; hay que revisar el fichero LICENSE antes de uso comercial.
- El repositorio ocupa 2.178,8 GB por las tres copias y múltiples cuantizaciones; el almacenamiento necesario es considerable.
- El GGUF no incluye bloque NextN/MTP, por lo que no admite drafting MTP en modo servidor; el `--spec` de Maya usa suffix drafting.
- El hardware de referencia del autor incluye una GPU AMD RX 6800 XT con ROCm; el rendimiento en otras configuraciones no está verificado.
- No hay resultados de benchmarks de calidad publicados en la información disponible; las afirmaciones de "token-efficient" y "efficient-thinking" proceden de etiquetas del autor, no de mediciones verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/benANONYMOUS/Qwen3.8-Flash-Next-177B-Uncensored-GGUF.MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Discord de la comunidad: https://discord.gg/nW6XkHmd3W
- YouTube del autor: https://www.youtube.com/@frozennorthproductions
- Licencia: fichero LICENSE dentro del repositorio (qwen-community-1.0)
