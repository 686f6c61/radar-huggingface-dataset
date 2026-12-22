# ModaLeap/Clotho-4B

## Resumen

Clotho-4B es un modelo multimodal de aproximadamente 4.000 millones de parámetros desarrollado por ModaLeap, construido mediante ajuste fino sobre Qwen/Qwen3.5-4B (licencia Apache 2.0). Su propósito es la comprensión narrativa de formato largo: novelas en siete idiomas, manga (con detección y ampliación de bocadillos de diálogo), flujos de vídeo de anime en H.264 y flujos audiovisuales nativos a 12,5 Hz.

El modelo destaca por su enfoque de "kernel fino" (thin kernel): sustituye pipelines de filtrado heurístico y prompts extensos por una DSL determinista de una sola pasada que emite eventos 5W1H direccionales, entidades, alias, diálogos y transiciones de estado. Incorpora además decodificación especulativa mediante la cabeza MTP nativa, un detector PixelFPN de bocadillos ejecutable en MLX puro y una extensión de audio nativo que alimenta audio continuo al backbone sin ASR intermedio.

Es relevante ahora porque demuestra que un modelo de 4B puede gestionar streaming audiovisual simultáneo con memoria narrativa rodante en hardware de consumo Apple Silicon (16 GB de RAM unificada), con un factor de tiempo real de 0,339×–0,505× (2,0×–2,95× más rápido que tiempo real) y un pico de memoria de 5,10 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de lenguaje híbrido (atención lineal + atención completa) con codificador de visión intacto; cabeza MTP nativa |
| Parametros totales | ~4B (recuento sin verificar; no se infiere tamaño de pesos ni VRAM a partir de él) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (PyTorch), 4-bit MLX (Apple Silicon), 4-bit MTP drafter |
| Idiomas soportados | zh, en, ja, fr, de, es, ru (novelas en 7 idiomas; manga en EN/JP/ZH) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 fragmentado ~8,8 GB; MLX 4-bit ~2,9 GB; MTP 4-bit ~84 MB; cabezas auxiliares ~30 MB) |

## Arquitectura y entrenamiento

Clotho-4B parte de Qwen/Qwen3.5-4B, un backbone de lenguaje híbrido que combina atención lineal con atención completa, y conserva el codificador de visión del modelo base. Sobre esa base se añaden cabezas auxiliares de visión y enrutamiento (`clotho_heads.safetensors`, ~30 MB), entre ellas un detector PixelFPN de bocadillos y paneles de 6,16M de parámetros. La extensión de audio (`omni-audio/`, ~109 MB) integra un codificador `openai/whisper-large-v3-turbo` block-causal de 2,0 s (128 mel, fusión de características de 4 capas) con un LoRA Top-8 de Whisper de 1,9 MB fusionado antes de la cuantización (0,0 ms de sobrecoste en inferencia), un proyector de audio causal 4× sin pérdida (31 MB, 12,5 tokens/s) y un adaptador LoRA modular con visión congelada (76 MB, 297 tensores de visión intactos).

El post-entrenamiento emplea GRPO estratificado con recompensas verificables: internalización determinista de filtros y consistencia de grafo 5W1H, que penalizan incumplimientos de esquema canónico, exigen inmunidad a alias duplicados, recall de nombres de un solo carácter y transliterados sin pistas de regex, aislamiento de observadores pasivos en escenas multi-actor, desambiguación de descriptores del mismo género, cierre de hilos argumentales por paráfrasis semántica e inmunidad a memoria obsoleta tras cortes duros. La cabeza MTP nativa se ajusta para decodificación especulativa estructurada (84 MB en 4-bit), manteniendo el codificador de visión intacto.

## Capacidades

- Generación de texto y comprensión narrativa de formato largo en novelas (7 idiomas), manga y vídeo de anime.
- Emisión en una sola pasada de una DSL de línea (`clotho_dsl.py`) con anclas causales 5W1H direccionales, entidades, alias, diálogos, relaciones, transiciones de estado e hilos argumentales.
- Detección y ampliación de bocadillos de manga en MLX puro (18,2 ms/página en Apple M4) con supresión de cabeceras y márgenes legales, y hook opcional `ocr_engine="auto"` con `manga-ocr`.
- Streaming audiovisual nativo a 12,5 Hz: audio continuo directo al backbone sin ASR intermedio, con `RollingNarrativeMemory`, caché de características de visión 3D M-RoPE para fotogramas estáticos (153 ms → 0,8 ms) y `stream_audiovisual()` con RAM O(1).
- Manejo de code-switching chino-inglés (CAiRE/ASCEND, 44,7% CER), música balanceada en 10 géneros (50%), prioridad voz-sobre-BGM de +0 a +15 dB, anti-repetición en diapositivas estáticas y anti-alucinación en BGM puro (0/12 diálogos fabricados).
- Decodificación especulativa con la cabeza MTP nativa: 49–63 tok/s en Apple M4.
- Generación de línea temporal HTML interactiva offline (`clotho_av_report.py`).
- Soporte de tool calling / function calling y de agentes: no disponible en la información proporcionada.
- Modo de razonamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Digitalización y resumen de manga: el detector PixelFPN localiza bocadillos en orden de lectura japonés de derecha a izquierda, los recorta a 2–3× de nitidez y los empaqueta en una tira de alta densidad junto a la página completa, mejorando la precisión en kanji verticales pequeños y números grabados sin memoria adicional.
- Traducción y adaptación de novelas ligeras: al soportar siete idiomas y emitir entidades, alias y relaciones en una sola pasada, permite construir grafos de personajes y tramas consistentes entre capítulos sin post-procesado heurístico.
- Análisis de episodios de anime en streaming: el modelo procesa flujos H.264 con memoria narrativa rodante y caché de visión M-RoPE, manteniendo coherencia entre planos y resistiendo cortes duros de escena.
- Accesibilidad audiovisual: la extensión de audio nativo transcribe y describe simultáneamente audio y vídeo a 12,5 Hz, útil para generar subtítulos descriptivos o resúmenes de episodios en un solo pase.
- Monitorización de contenido en tiempo real en Apple Silicon: con 0,339×–0,505× RTF y 5,10 GB de pico en un M4 de 16 GB, es viable ejecutar análisis narrativo continuo en portátiles sin GPU dedicada.
- Generación de líneas temporales interactivas para catalogación: `clotho_av_report.py` produce un HTML offline con eventos 5W1H, útil para archivos, editoriales o equipos de localización.
- Investigación en comprensión narrativa: la DSL determinista y las recompensas verificables de GRPO sirven como banco de pruebas reproducible para evaluar consistencia de grafos de personajes y cierre de hilos argumentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una imagen de tarjeta de benchmarks (`clotho_benchmark_card.png`) pero no se han proporcionado los valores numéricos.

## Requisitos de hardware

- Pesos PyTorch BF16: ~8,8 GB en disco; inferencia en GPU con VRAM suficiente para BF16 (no se especifica la cifra exacta en la información disponible).
- Pesos Apple Silicon MLX 4-bit: ~2,9 GB + 84 MB del drafter MTP 4-bit + ~30 MB de cabezas auxiliares + ~109 MB de la extensión de audio.
- Pico de memoria unificada en Apple M4 (16 GB): 3,46–5,10 GB.
- Throughput en Apple M4: 49–63 tok/s con decodificación especulativa MTP; streaming audiovisual a 0,339×–0,505× RTF (2,0×–2,95× más rápido que tiempo real).
- Detección de bocadillos PixelFPN en MLX puro: 18,2 ms/página en Apple M4.
- Caché de características de visión en fotogramas estáticos: 153 ms → 0,8 ms.
- Opciones de despliegue: `transformers` (CUDA/Linux/MPS) con `torch>=2.5`, `transformers>=4.51`, `accelerate`, `safetensors` y `pillow`; runtime MLX 4-bit para Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- GPU recomendadas (A100, H100, RTX 4090): no disponible en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (multimodales de ~4B orientados a comprensión narrativa).

## Limitaciones y advertencias

- El recuento de parámetros (~4B) figura como no verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- La longitud de contexto no está especificada, lo que impide planificar cargas de documentos o episodios largos sin pruebas previas.
- El soporte de manga se limita a EN/JP/ZH; el resto de idiomas solo están cubiertos en novelas.
- La extensión de audio y el streaming audiovisual están documentados principalmente para Apple Silicon (MLX); el rendimiento en CUDA no se detalla.
- Riesgo de alucinación en audio: la model card reporta 0/12 diálogos fabricados en BGM puro, pero no se ofrecen métricas equivalentes para otros escenarios.
- El code-switching chino-inglés presenta un 44,7% CER en CAiRE/ASCEND, lo que indica margen de mejora en ese caso concreto.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B impone sus propias condiciones que conviene revisar.
- Sesgos conocidos: no disponible en la información proporcionada.
- El tamaño del repositorio (46,4 GB) incluye múltiples formatos de pesos; conviene seleccionar solo los artefactos necesarios para el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/ModaLeap/Clotho-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Codificador de audio: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de code-switching: https://huggingface.co/datasets/CAiRE/ASCEND
