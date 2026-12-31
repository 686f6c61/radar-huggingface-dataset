# gizai/Qwen3-VL-32B-L50-Gizlang-Q4

## Resumen

Qwen3-VL-32B-L50-Gizlang-Q4 es una conversión cuantizada del codificador de acondicionamiento multimodal Qwen3-VL-32B-Instruct, publicada por el usuario `gizai` bajo el identificador `gizai/Qwen3-VL-32B-L50-Gizlang-Q4`. El autor toma las primeras 50 capas del modelo base y las empaqueta en un formato propietario denominado Vok, con cuantización Q4_K, para servir como codificador de texto y referencia visual en los pipelines de generación de vídeo MiniMax-H3 y edición de imagen multi-referencia MiniMax-H3-Image, ejecutados por el motor local Vok.

No se trata de un modelo conversacional: su función es transformar prompts y aclaraciones visuales en representaciones que consumen los modelos de difusión. El repositorio ocupa 15,0 GB (14,96 GB declarados) e incluye un codificador de visión de 356,3 MB más configuraciones y tokenizador. Es relevante ahora porque permite ejecutar un codificador de 32B en GPUs de 8-16 GB mediante streaming entre VRAM y RAM del sistema, algo habitualmente inviable en el formato completo del modelo base.

La ficha siguiente distingue de forma explícita entre los datos del modelo base (Qwen3-VL-32B-Instruct, desarrollado por Qwen/Alibaba) y los datos propios de esta conversión cuantizada, e indica "no disponible" en todo aquello que no figura en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3-VL), recortado a las primeras 50 capas; la arquitectura interna detallada (atención, MoE, etc.) no se especifica para esta conversión |
| Parametros totales | No disponible (el tamaño de parámetros del recorte L50 no se declara; el modelo base es Qwen3-VL-32B) |
| Parametros activos | No disponible (no se indica si el modelo base es MoE) |
| Longitud de contexto | No disponible (la model card menciona la opción `--context` del servidor, sin cifra) |
| Tipos de cuantizacion | q4_k (Q4_K); la card indica además q6_k como opción declarada del layout Vok |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors con layout Vok (Vok safetensors); no directamente cargable en transformers, vLLM, llama.cpp, ComfyUI ni diffusers |
| Modelo base | Qwen/Qwen3-VL-32B-Instruct (relación: cuantizado) |
| Tamaño del repositorio | 15,0 GB (14,96 GB declarados: 14,60 GB capas 0-49 + 356,3 MB codificador de visión + 7,04 MB tokenizador/configs) |
| Pipeline | feature-extraction |
| Runtime mínimo | vok >= 0.4.6 |

## Arquitectura y entrenamiento

Esta conversión es un recorte del modelo Qwen3-VL-32B-Instruct que conserva las primeras 50 capas de texto junto con el codificador de visión y el tokenizador. Los bloques de cuantización son Q4_K (y Q6_K según la card), procedentes de bloques GGUF Q4_K/Q6_K remapeados al layout de pesos de Vok. El autor no documenta el número exacto de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO en su entrenamiento.

Lo destacable es el perfil de ejecución: el pack ocupa 14,96 GB y puede residir íntegro en 16 GB de VRAM o hacerse streaming hasta 8 GB de VRAM con 32 GB de RAM del sistema. La conversión está diseñada exclusivamente para servir como "text encoder" compartido de los pipelines `h3` (vídeo + audio) y `h3-image` (edición multi-referencia) mediante `vok serve --text`. El repositorio no contiene pesos de difusión: únicamente el codificador de acondicionamiento bajo licencia Apache-2.0.

## Capacidades

- Codificación de prompts de texto en representaciones de acondicionamiento para generación de vídeo y edición de imagen (función principal, pipeline `feature-extraction`).
- Procesamiento de imágenes de referencia: hasta 16 imágenes de referencia en el pipeline MiniMax-H3-Image, según la documentación del autor.
- Capacidad multimodal texto + imagen heredada del codificador de visión de Qwen3-VL-32B-Instruct.
- Cobertura multilingüe declarada: inglés, chino, coreano, japonés y etiqueta genérica "multilingual".
- No es un modelo de chat: la card indica explícitamente que no debe usarse como modelo conversacional.
- Tool calling, function calling, capacidades agénticas y modo de razonamiento extendido: no disponible para esta conversión.
- Salida de texto generativo: fuera del propósito declarado del pack.

## Casos de uso

- Generación de vídeo local en un equipo doméstico: el codificador se sirve con `vok serve --text h3=./qwen3-vl-32b-l50` y alimenta a MiniMax-H3 en GPUs de 8-16 GB; encaja porque el streaming de pesos permite ejecutar el codificador en 8 GB de VRAM.
- Edición de imagen con múltiples referencias: el mismo servidor atiende `h3-image` con hasta 16 imágenes de referencia, lo que resulta adecuado para tareas de composición y consistencia de sujeto.
- Ahorro de memoria en escritorios de trabajo: un único proceso de codificador compartido entre vídeo e imagen evita cargar dos codificadores distintos en la misma GPU.
- Integración en scripts de generación mediante la CLI `vok video` y `vok image`, sin dependencia de Python en tiempo de inferencia, según el autor.
- Despliegue en entornos con GPU modesta (tarjeta de 8 GB como RTX 4060 Laptop): el caso documentado en la model card muestra una ejecución completa a 113,7 s en caliente, frente a OOM sin streaming.
- Evaluación comparativa de motores de inferencia: sirve como caso de estudio para equipos que quieran medir el rendimiento de la disposición Vok frente a WanGP en un mismo pipeline de vídeo.

## Benchmarks y rendimiento

El autor indica que VokBench mide modelos de lenguaje y no incluye una página para este codificador. Los únicos datos publicados son de pipeline completo:

| Pipeline | Carga | Hardware | Vok (@vok/ai-media) | Baseline (mismo GPU) | Notas |
|---|---|---|---|---|---|
| MiniMax-H3 (vídeo + audio) | 832x480, 124 frames, 6 pasos (W4A8 + Turbo LoRA) | RTX 4070 Ti SUPER (16 GB) | 31,5 s (4,29 s/paso, 5,73 s VAE) | WanGP: 85 s (10,8 s/paso, ~13 s VAE) | 2,70x más rápido; mediana 40,5 s en frío |
| MiniMax-H3 (vídeo + audio) | 832x480, 124 frames, 6 pasos | RTX 4060 Laptop (8 GB) | 113,7 s en caliente (125,2 s en frío) | OOM antes de streaming | Streaming automático en 8 GB de VRAM |

No se han publicado métricas de benchmarks de lenguaje o visión (MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible. Tampoco están desglosadas las latencias de codificación de prompt/imagen ni el consumo de VRAM solo del codificador.

## Requisitos de hardware

- VRAM recomendada: 16 GB para servir el modelo residente; streaming hasta 8 GB de VRAM con 32 GB de RAM del sistema.
- GPU medidas por el autor en VokBench: RTX 5090, RTX 4090, RTX PRO 6000, H100 y Strix Halo; también recomiendan RTX 3090, RTX 4070 Ti SUPER y RTX 4080 en uso diario.
- GPUs reportadas por usuarios: RTX 5080, GTX 1080 Ti, RX 9070 XT, RX 6800, RTX 5060 Ti, RTX 3080 Ti, RTX 3060, A10, DGX Spark y M4 Pro.
- Cabe en GPU de consumo: sí, desde 8 GB (con streaming) y sin problemas en 16 GB o más; el caso medido de 8 GB es una RTX 4060 Laptop.
- GPUs no probadas: RTX 5070 y 5070 Ti, RTX 4060 y 4070, RTX 3070 y 3080, RTX 20, GTX 16, otras GTX 10, A100, H200, B200, RX 9070, serie RX 7000, serie RX 6000, Instinct MI300X y Apple M1-M5.
- Sin soporte actual: Intel Arc y Windows on ARM; Alpine Linux e Intel Mac usan solo CPU.
- Plataformas: Linux (x86-64 y ARM64), Windows x64 y macOS (Apple Silicon e Intel). AMD usa ROCm en Linux y HIP SDK en Windows.
- Despliegue: únicamente el motor Vok (vok >= 0.4.6) con `vok serve --text`; no es compatible con vLLM, llama.cpp, TGI, transformers, diffusers ni ComfyUI.
- Palancas de memoria en caso de OOM: reducir `--slots`, `--context` o `--kv`, o añadir `--drafts 0 --no-vision`.
- Latencia medida: 31,5 s de pipeline completo en RTX 4070 Ti SUPER a 832x480 con 124 frames y 6 pasos; 113,7 s en caliente en RTX 4060 Laptop.
- Nota: las cifras de VRAM son estimaciones del autor; no se publica una medición aislada del codificador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / motor | Licencia | Relación con esta ficha |
|---|---|---|---|---|---|
| gizai/Qwen3-VL-32B-L50-Gizlang-Q4 | No disponible (recorte L50 de Qwen3-VL-32B) | No disponible | Safetensors layout Vok, Q4_K | Apache-2.0 | Modelo descrito |
| Qwen/Qwen3-VL-32B-Instruct | 32B (modelo base) | No disponible en la información | Safetensors (transformers, vLLM) | Apache-2.0 | Base sin recortar; uso conversacional y multimodal generalista |
| vok-sh/Qwen3-VL-32B-L50-Vok-Q4 | No disponible (recorte L50) | No disponible | Safetensors layout Vok, Q4_K | Apache-2.0 | Conversión de referencia del mismo recorte en el repositorio oficial del motor |
| WanGP (baseline en pipeline) | No disponible | No disponible | No disponible | No disponible | Alternativa de ejecución comparada en la tabla de rendimiento del autor |

No se proporcionan datos de benchmarks ni de contexto de los modelos comparados más allá de las cifras de tiempo del pipeline MiniMax-H3 frente a WanGP; cualquier otra comparación queda como "no disponible".

## Limitaciones y advertencias

- No es un modelo de chat: usarlo como modelo conversacional va contra el propósito declarado por el autor.
- Formato incompatible con el ecosistema estándar: no carga directamente en transformers, vLLM, llama.cpp, ComfyUI ni diffusers; requiere Vok >= 0.4.6.
- El repositorio no incluye pesos de difusión: para generar vídeo o imagen hay que descargar MiniMax-H3 o MiniMax-H3-Image de forma separada y bajo sus propias licencias y condiciones territoriales.
- Recorte de arquitectura a 50 capas: las prestaciones del codificador pueden diferir del modelo base completo en tareas de comprensión o prompts largos; no hay evaluación publicada de esa pérdida.
- Riesgo de alucinación: no mensurable en esta conversión porque el modelo no genera texto libre en su uso previsto.
- Sesgos: no se publica análisis de sesgos del recorte, ni composición del dataset del modelo base.
- Idiomas: cobertura declarada en en, zh, ko, ja y "multilingual"; no hay evaluación de calidad multilingüe en esta conversión.
- Parámetros no verificados: la propia fuente advierte de que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Compatibilidad de hardware sin confirmar: A100, H200, B200 e Intel Arc figuran como no probadas o sin soporte; las expectativas de latencia en tarjetas antiguas (GTX 10, RX 6000) son peores según el autor.
- Dependencia de un formato propietario (layout Vok): reduce la portabilidad y la capacidad de reproducir el modelo fuera del motor.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen3-VL-32B-L50-Gizlang-Q4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Conversión de referencia en el repositorio del motor: https://huggingface.co/vok-sh/Qwen3-VL-32B-L50-Vok-Q4
- Repositorio del motor Vok: https://github.com/vok-sh/vok
- Documentación del formato de pesos: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Página de instalación: https://vok.sh/install
- Paquetes verificados: https://vok.sh/packages
- Releases: https://github.com/vok-sh/vok/releases/latest
- VokBench (LLM): https://bench.vok.sh/llm
- Issues del motor: https://github.com/vok-sh/vok/issues/new?template=bug.yml
- Issue de Intel Arc: https://github.com/vok-sh/vok/issues/14
