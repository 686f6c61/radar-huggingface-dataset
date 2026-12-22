# maykef/Qwen3.5-122B-A10B-W5A16-Humming

## Resumen

Qwen3.5-122B-A10B-W5A16-Humming es una conversión cuantizada en precisión mixta del modelo Qwen3.5-122B-A10B, publicada por el usuario maykef en Hugging Face. Se trata de un checkpoint de 84,9 GB que comprime los 12.288 expertos enrutados del modelo MoE a 5 bits, manteniendo en 8 bits los expertos compartidos y las proyecciones de atención completa, y en BF16 el resto de componentes (embeddings, cabeza de salida, routers, normas y codificador de visión).

El objetivo es permitir la ejecución completa del modelo base en una única GPU NVIDIA RTX PRO 6000 Blackwell de 96 GB, usando vLLM estándar con kernels Humming. Según el autor, la conversión no requirió datos de calibración, entrenamiento ni ajuste fino, y la perplejidad aumentó solo un 0,15 % respecto al modelo BF16 original sobre 65.536 tokens de texto evaluados.

Es relevante porque demuestra que un MoE de 122.000 millones de parámetros totales con 10.000 millones activos puede servirse en hardware de gama profesional de un solo nodo con pérdida mínima de calidad, lo que reduce de forma sustancial el coste de despliegue frente a configuraciones multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 MoE (transformer con atención completa y DeltaNet de atención lineal) |
| Parametros totales | 122B (según el nombre del modelo base) |
| Parametros activos | 10B (según el nombre del modelo base) |
| Longitud de contexto | 32.768 tokens por secuencia en el lanzador probado (límite configurado, no necesariamente el máximo del modelo base) |
| Tipos de cuantizacion | Precisión mixta: expertos enrutados a 5 bits empaquetados (escala BF16 cada 64 pesos); expertos compartidos y proyecciones Q/K/V/O de atención completa a 8 bits; embeddings, cabeza de salida, routers, normas, codificador de visión y resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (49 archivos, 84,9 GB en disco) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-122B-A10B es un transformer con mezcla de expertos (MoE) de 48 capas y 12.288 expertos enrutados, de los cuales cada token activa ocho por capa. Combina atención completa con DeltaNet, un mecanismo de atención lineal, lo que reduce el coste de contexto largo. Esta conversión no modifica la arquitectura: solo cambia la representación numérica de los pesos.

La cuantización se aplica de forma selectiva. Los expertos enrutados, que concentran la mayor parte del peso, se almacenan como enteros de 5 bits empaquetados con una escala BF16 por cada 64 pesos, ocupando 76,1 GB en total. Los expertos compartidos y las proyecciones de atención completa (Q, K, V y salida) se guardan a 8 bits con el mismo esquema de escalas. Las proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj` de DeltaNet también van a 8 bits. Embeddings, cabeza de salida, routers, normas, codificador de visión y tensores restantes se copian en su precisión original, mayoritariamente BF16. Las activaciones de las capas lineales se mantienen en BF16, sin rotación Hadamard. El módulo opcional de predicción multi-token del modelo base se omite.

El proceso de conversión no usó datos de calibración ni ajuste posterior. El autor indica que esta es una conversión independiente y que el equipo de Qwen no la produjo ni la respalda.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat compatible con la API de OpenAI.
- Modo de razonamiento (thinking) activado por defecto, desactivable mediante `enable_thinking: false` en `chat_template_kwargs`; emplea etiquetas think.
- Procesamiento de imagen y texto: el pipeline declarado es `image-text-to-text` y el codificador de visión se conserva en BF16. El autor validó una imagen simple por petición; el vídeo no se probó.
- Soporte de contexto largo de hasta 32.768 tokens por secuencia en la configuración del lanzador.
- Servicio concurrente: el lanzador programa hasta ocho secuencias compartiendo la caché KV (capacidad efectiva de seis a siete secuencias completas de 32K en modo solo texto).
- Ejecución con vLLM estándar y kernels Humming, con endpoint compatible con OpenAI en `http://127.0.0.1:8000/v1`.
- Capacidades de tool calling, agentes y multilingüismo: no disponible en la información proporcionada (dependen del modelo base, no verificadas en esta conversión).

## Casos de uso

- Asistente interactivo de un solo usuario con respuestas largas: el checkpoint alcanza 122,5 tokens/s en decodificación con un prompt de 512 tokens, por lo que es adecuado para sesiones donde una persona genera textos extensos y valora la velocidad de decodificación.
- Despliegue en un único servidor con una RTX PRO 6000 Blackwell de 96 GB: los pesos residentes ocupan 78,4 GiB en modo solo texto y 79,2 GiB con visión, lo que deja margen para buffers y caché KV sin necesidad de multi-GPU.
- Análisis de documentos largos de hasta 32K tokens: mantiene 118,5 tokens/s de decodificación con prompts de 16K y un tiempo total de 3,80 s para prompts de 16K, adecuado para resúmenes y preguntas sobre contratos o informes.
- Atención al cliente automatizada con concurrencia moderada: el lanzador admite hasta ocho secuencias simultáneas con una salida agregada de 263 tokens/s en ocho prompts de 4K, suficiente para un equipo pequeño de agentes conversacionales.
- Procesamiento de imagen y texto en un solo paso: con `--limit-mm-per-prompt '{"image": 1, "video": 0}'` se habilita una imagen por petición, útil para descripción de capturas, extracción de datos de formularios o moderación visual básica.
- Evaluación e investigación de cuantización de MoE: al publicar la receta exacta por componente y las métricas frente a GPTQ INT4 y NVFP4, sirve como referencia reproducible para estudiar el equilibrio entre precisión, memoria y velocidad en modelos de mezcla de expertos.
- Inferencia con restricción energética: 3,33 J por token decodificado medidos con el contador NVML de la GPU, relevante en entornos donde el consumo por petición es un criterio de diseño.

## Benchmarks y rendimiento

El autor publica comparativas de velocidad y energía frente a Qwen GPTQ INT4 y Red Hat NVFP4, todas ejecutadas en la misma RTX PRO 6000 Blackwell con límite de 400 W, mismo build de vLLM y sin decodificación especulativa. Medianas de cinco ejecuciones con 256 tokens de salida, caché de prefijo desactivada.

| Carga de trabajo | W5 (este) | GPTQ INT4 | NVFP4 |
|---|---:|---:|---:|
| Decodificación, prompt de 512 tokens (tokens/s) | 122,5 | 95,8 | 102,2 |
| Decodificación, prompt de 16K (tokens/s) | 118,5 | 93,4 | 99,7 |
| Energía de decodificación, prompt de 512 (J/token) | 3,33 | 4,28 | 3,96 |
| Tiempo hasta el primer token, prompt de 512 (ms) | 70 | 63 | 73 |
| Prefill, prompt de 4K (tokens/s) | 11.067 | 11.089 | 16.899 |
| Tiempo total, prompt de 4K (s) | 2,47 | 3,05 | 2,75 |
| Tiempo total, prompt de 16K (s) | 3,80 | 4,44 | 3,73 |
| Ocho prompts concurrentes de 4K, salida agregada (tokens/s) | 263 | 257 | 299 |
| Pesos residentes solo texto (GiB) | 78,4 | 67,7 | 70,5 |

En perplejidad, el autor informa de un incremento del 0,15 % respecto al modelo BF16 original sobre 65.536 tokens de texto puntuados, usando el mismo método capa por capa. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 78,4 GiB de pesos residentes en modo solo texto y 79,2 GiB con visión habilitada, más buffers de ejecución y caché KV. El tamaño en disco del repositorio es de 84,9 GB.
- GPU recomendada: NVIDIA RTX PRO 6000 Blackwell de 96 GB, único hardware validado por el autor. Otras GPU, runtimes y versiones no se han validado.
- Cabe en GPU consumer: no disponible; el tamaño de pesos supera la VRAM de cualquier GPU de consumo actual.
- Opciones de despliegue: vLLM 0.30.1rc1.dev143+g29468dde8 con `humming-kernels 0.1.16`, driver NVIDIA 595.84, Linux y Docker con acceso a GPU. El lanzador `serve.sh` expone un endpoint compatible con OpenAI. No se mencionan soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 122,5 tokens/s de decodificación con prompt de 512 tokens; 70 ms hasta el primer token; 11.067 tokens/s de prefill con prompt de 4K; 263 tokens/s agregados con ocho prompts concurrentes de 4K.
- Arranque: la primera ejecución tardó más de tres minutos en compilar kernels; las posteriores, unos 66 segundos con la caché de kernels intacta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Decodificación (512 tokens, tokens/s) | Peso residente (GiB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-122B-A10B-W5A16-Humming | 122B totales / 10B activos | 32.768 (configuración del lanzador) | 122,5 | 78,4 | Apache 2.0 | Hugging Face, vLLM |
| Qwen3.5-122B-A10B-GPTQ-Int4 | 122B totales / 10B activos | no disponible | 95,8 | 67,7 | Apache 2.0 | Hugging Face, vLLM (Marlin) |
| Red Hat Qwen3.5-122B-A10B-NVFP4 | 122B totales / 10B activos | no disponible | 102,2 | 70,5 | Apache 2.0 | Hugging Face, vLLM (FlashInfer) |
| Qwen3.5-122B-A10B (BF16 original) | 122B totales / 10B activos | no disponible | no disponible | 250,2 GB en disco | Apache 2.0 | Hugging Face |

Las tres alternativas cuantizadas son del mismo modelo base y se compararon en el mismo hardware. W5 gana en velocidad de decodificación y energía por token, mientras que GPTQ INT4 y NVFP4 dejan más memoria libre para contexto y NVFP4 es más rápido en prefill y en concurrencia.

## Limitaciones y advertencias

- Conversión independiente: el equipo de Qwen no produjo ni respaldó este checkpoint; conviene validar su comportamiento antes de usarlo en producción.
- Validación restringida: solo se probó en una RTX PRO 6000 Blackwell de 96 GB con un build concreto de vLLM y kernels Humming; otros entornos no han sido verificados.
- Capacidad de contexto efectiva: el lanzador limita a 32.768 tokens por secuencia y la caché compartida no permite ocho secuencias completas de 32K a la vez (capacidad real de seis a siete).
- Visión limitada: solo se comprobó una imagen simple por petición; el vídeo no se probó y la modalidad visual está desactivada por defecto.
- Módulo de predicción multi-token omitido: no se incluye la capacidad de decodificación especulativa del modelo base.
- Prefill y concurrencia inferiores a NVFP4: en prompts largos y en cargas concurrentes, NVFP4 rinde mejor, y GPTQ INT4 consume menos memoria residente.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; son heredados del modelo base y no se han evaluado en esta conversión.
- Idiomas soportados: no disponible; no se ha verificado el rendimiento multilingüe del checkpoint cuantizado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre la calidad de la cuantización.
- Integridad de los pesos: el repositorio incluye un archivo `SHA256SUMS` que el autor recomienda verificar antes de arrancar el servidor.

## Enlaces

- Hugging Face: https://huggingface.co/maykef/Qwen3.5-122B-A10B-W5A16-Humming
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B/blob/main/LICENSE
- Qwen GPTQ INT4: https://huggingface.co/Qwen/Qwen3.5-122B-A10B-GPTQ-Int4
- Red Hat NVFP4: https://huggingface.co/RedHatAI/Qwen3.5-122B-A10B-NVFP4
