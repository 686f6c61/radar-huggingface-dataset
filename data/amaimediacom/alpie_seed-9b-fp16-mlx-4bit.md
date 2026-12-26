# AMAImediacom/Alpie_seed-9B-FP16-MLX-4bit

## Resumen

Alpie_seed-9B-FP16-MLX-4bit es una cuantización en 4 bits del modelo Alpie_seed de 9B, empaquetada específicamente para inferencia local con MLX y Metal en Apple Silicon (M1 y posteriores). El modelo original, publicado por el usuario 169Pi/Alpie_seed el 23 de octubre de 2026, se distribuye aquí por AMAImediacom (Ilia Bolotnikov) como parte de la plataforma NOESIS Professional Multilingual Dubbing Automation Platform, un conjunto de herramientas de doblaje multilingüe automatizado.

La arquitectura declarada por el autor es Qwen3_5ForConditionalGeneration, lo que sugiere un modelo multimodal de la familia Qwen 3.5 con capacidad de procesamiento de texto y entrada audiovisual (el repositorio incluye preprocessor_config.json y video_preprocessor_config.json). El paquete pesa 5,7 GB en el repositorio, con 5,3 GB dentro de la carpeta, distribuidos en dos shards de safetensors.

Es relevante porque ilustra el flujo habitual de cuantización en formato MLX para ejecutar modelos de 9B en ordenadores Apple sin necesidad de GPU dedicada, manteniendo los tensores no cuantizados en FP16 y aplicando cuantización afín de 4 bits con group size 128 sobre los pesos cuantizables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, presumiblemente texto y vídeo/audio) |
| Parámetros totales | 9B según el nombre del modelo; no verificado en tarjeta |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits afín (group_size=128); tensores no cuantizados en FP16/BF16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (heredada del repositorio original 169Pi/Alpie_seed) |
| Formato de pesos | safetensors (2 shards), MLX |
| Tamaño del repo | 5,7 GB (carpeta local 5,3 GB) |
| Librería | mlx |
| Precisión real de los tensores | BF16=24, F16=986, U32=250 (no exclusivamente FP16) |
| Modelo base | 169Pi/Alpie_seed |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, una implementación de la familia Qwen 3.5 soportada por el runtime de MLX. El repo incluye preprocessor_config.json, processor_config.json y video_preprocessor_config.json, lo que apunta a capacidades multimodales (procesamiento de vídeo y audio además de texto), coherente con su uso como pieza de una plataforma de doblaje multilingüe automatizada.

No se dispone de detalles de entrenamiento del modelo original: no se especifica el número de tokens, la composición del dataset, si hubo etapas de RLHF, DPO o post-entrenamiento. Tampoco se documenta ninguna innovación técnica como atención lineal, decodificación especulativa o mecanismos de razonamiento extendido.

La cuantización aplicada por AMAImediacom es de 4 bits con group_size=128 para los pesos cuantizables, manteniendo en su precisión original (F16 o BF16) los pesos no cuantizados, las escalas y los sesgos. El autor advierte explícitamente que no se realizó conversión silenciosa de dtypes, de modo que los tensores del repo conservan la precisión del upstream donde esta existe.

## Capacidades

- Generación de texto en inglés al menos según los archivos de tokenizador y vocabulario presentes; no se documenta el conjunto completo de idiomas.
- Procesamiento multimodal: el repositorio incluye configuraciones de preprocesado de vídeo y de audio, lo que indica capacidad de manejar entradas audiovisuales, coherente con un caso de uso de doblaje y transcripción.
- Doblaje automatizado y traducción: es el uso previsto dentro de la plataforma NOESIS declarada por el autor.
- No se documenta explícitamente soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documenta modo de razonamiento extendido (no aparecen etiquetas think en la model card).
- No se documenta capacidad de visión estática (solo configuración de vídeo; visión en imagen no confirmada).

## Casos de uso

- Doblaje automatizado de vídeo: integración dentro del pipeline NOESIS para traducir y sincronizar audio o subtítulos, aprovechando que el repositorio incluye configuración de preprocesado de vídeo y está empaquetado para el runtime MLX que utiliza la plataforma.
- Inferencia local en macOS con Apple Silicon: ejecutar un modelo de 9B en M1 Max o superior sin GPU dedicada, usando `mlx_lm.load` o el cargador `mlx_audio` correspondiente, con un peso en memoria de varios GB gracias a la cuantización 4-bit.
- Prototipos de traducción y generación de texto en local: aprovechar la cuantización 4-bit para iterar rápido en equipos Apple sin costes de nube ni dependencia de servicios externos.
- Evaluación de la cuantización MLX frente al original: comparar la calidad de las salidas del modelo cuantizado con el repositorio base 169Pi/Alpie_seed para validar el impacto de la cuantización 4-bit antes de desplegar.
- Pipeline de investigación de modelos multimodales: servir como checkpoint ligero para experimentos con entradas de vídeo y audio en entornos donde solo hay hardware Apple.
- Generación de subtítulos y pistas de audio en proyectos de accesibilidad: usar el procesador de vídeo y audio del modelo como primera etapa de transcripción y traducción antes de un postprocesado humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: alrededor de 5,7 GB en disco; en memoria, aproximadamente entre 6 y 7 GB considerando pesos cuantizados 4-bit y overhead de runtime MLX. No hay mediciones concretas de pico en la información proporcionada.
- GPU recomendadas: Apple Silicon con Metal (M1 Max o superior según el autor). En el ecosistema MLX no aplica el concepto de VRAM de GPU NVIDIA.
- Cabe en Apple Silicon consumer: sí, en chips M1 o posteriores con al menos 8 GB de memoria unificada; el autor menciona M1 Max como objetivo.
- No es compatible con GPU NVIDIA mediante MLX; para NVIDIA habría que buscar la versión GGUF o BF16 equivalente, que no se referencia en la información disponible.
- Opciones de despliegue: `mlx_lm` (para carga y generación de modelos causales) y `mlx_audio` para arquitecturas de audio/TTS. El autor indica que la carpeta se carga directamente con `mlx_lm.load` sin necesidad de copia GGUF intermedia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| AMAImediacom/Alpie_seed-9B-FP16-MLX-4bit | 9B (según nombre) | no disponible | Apache-2.0 | HF, 35 descargas | safetensors MLX 4-bit |
| 169Pi/Alpie_seed (upstream) | 9B (según nombre) | no disponible | Apache-2.0 | HF | safetensors BF16 (probable) |
| Qwen3.5 oficial (familia 9B) | no disponible en esta ficha | no disponible | no disponible en esta ficha | HF | safetensors |

La comparativa con otras cuantizaciones 4-bit de Qwen 3.5 (por ejemplo, GGUF Q4_K_M) no se puede establecer con datos concretos porque la información disponible solo documenta este repositorio y su modelo base.

## Limitaciones y advertencias

- La cuantización 4-bit introduce degradación frente al modelo original en BF16; el autor sostiene que preserva "calidad casi original", pero no aporta métricas comparativas.
- La precisión real de los tensores no es homogénea: hay 24 tensores BF16, 986 F16 y 250 U32, por lo que el nombre "FP16" del repositorio no debe interpretarse como una conversión completa a FP16.
- Solo es ejecutable en macOS con Apple Silicon mediante MLX; no es portable a CUDA ni a `llama.cpp`.
- No se declara el pipeline en la ficha de Hugging Face (`pipeline: no disponible`), lo que dificulta el uso automático en herramientas de la plataforma.
- No hay información sobre sesgos, alucinaciones, idiomas soportados ni contexto máximo. Debe verificarse antes de cualquier despliegue en producción.
- Es un modelo publicado hace dos días (22 de diciembre de 2026) con 35 descargas y 0 likes, sin validación de la comunidad.
- El repositorio incluye archivos no técnicos (`.DS_Store`, un `.mhtml` de captura de la página de Hugging Face), lo que sugiere un empaquetado manual y no reproducido mediante script.
- Aunque la licencia heredada es Apache-2.0, el modelo base Alpie_seed podría tener condiciones adicionales; conviene revisar el archivo LICENSE incluido.
- El modelo base está fechado en octubre de 2026 y procede de un usuario no verificado; no hay evidencia independiente de su entrenamiento ni de sus datos.

## Enlaces

- Hugging Face: https://huggingface.co/AMAImediacom/Alpie_seed-9B-FP16-MLX-4bit
- Modelo base: https://huggingface.co/169Pi/Alpie_seed
- Web del autor/organización: https://www.amaimedia.com
- X: https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
- Repositorios de MLX: no referenciados en la información disponible
- Paper: no disponible
