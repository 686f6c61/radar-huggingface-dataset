# CerebralCoding/Qwen3.8-27B-Refract-HINT8

## Resumen

Qwen3.8-27B-Refract-HINT8 es un checkpoint cuantizado a 8 bits puro del modelo multimodal Qwen3.8-27B, empaquetado por el proyecto comunitario CerebralCoding en el formato de contenedor propio RFRT v1 (variante HINT8-PC). Incluye el backbone lingüístico híbrido completo (26.900 millones de parámetros densos, 64 capas), la torre de visión multimodal de 27 capas, una cabeza MTP-1 nativa y el draft model DFlash-2 integrado para decodificación especulativa, todo en un único fichero de 32,57 GiB.

El modelo está pensado exclusivamente para inferencia sobre Apple Silicon con Metal 4 (macOS 26.0+), usando el motor Refract, escrito en Zig y Metal sin dependencias de Python, MLX, PyTorch ni llama.cpp. La cuantización emplea una rotación Hadamard de 256 puntos firmada y cuantización simétrica per-channel INT8, con kernels W8A8 nativos que aprovechan los Neural Accelerators de la familia Apple M5.

Es relevante porque demuestra una vía alternativa de despliegue de un modelo de 27B con contexto de 256K y capacidades de visión en hardware de consumo Apple, sin el stack habitual de MLX o llama.cpp. Conviene señalar que se trata de un pre-release experimental (Refract 0.5.9-experimental) no apto para producción y sin afiliación con Qwen, Alibaba, z-lab ni Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 48 capas Gated DeltaNet (atención lineal) + 16 capas de atención completa; torre de visión ViT de 27 capas; draft model DFlash-2 de 5 capas (block diffusion); cabeza MTP-1 |
| Parametros totales | 26,9B (backbone denso) + torre de visión + drafter DFlash-2 integrados; 1.370 tensores en el contenedor |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (256K) nativos; `max_position_embeddings = 262.144`, `rope_theta = 10.000.000` |
| Tipos de cuantizacion | HINT8-PC (8 bits puro): rotación Hadamard firmada de 256 puntos + INT8 simétrico per-channel con escalas FP32; pesos 496 tensores `hint8_pc`, embeddings en FP16, MTP comprimido on-the-fly a Q4-G64 en modo `--draft-mode mtp` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RFRT v1 (`qwen38-27b-hint8.rfrt`, 34.968.129.504 bytes, SHA-256 `bab5368b222eb18493ca76883dc08254f18776f552bc8715e52e45cf122889a1`) |

## Arquitectura y entrenamiento

El backbone proviene de Qwen/Qwen3.8-27B, con `hidden_size = 5.120`, `intermediate_size = 17.408`, `vocab_size = 248.320` y `lm_head` no atado (untied). Las 64 capas se reparten en 48 capas de Gated DeltaNet (atención lineal recurrente) y 16 capas de atención completa, lo que reduce el coste de memoria de la KV cache a largo contexto. Las capas híbridas PHOTON Coarse se localizan en los índices [15, 19, 55, 59] con `swa_window = 128`, `chunk = 16` y `prefix = 2`, con recall `.exact` sin pérdida y `kv_quant = i8` por defecto.

La torre de visión embebida tiene 27 capas, `hidden_size = 1.152`, `intermediate_size = 4.304`, 16 cabezas con `head_dim = 72`, `out_hidden_size = 5.120` y M-RoPE 3D intercalado con `mrope_section = [11, 11, 10]`. El draft model DFlash-2 (5 capas, taps en [5, 19, 33, 47, 61], `selector_top_k = 16`) funciona con `block_size = 16` y cascada SuffixDecoding. La verificación especulativa del estado recurrente GDN usa buffers ping-pong sin blits y replay WY-16 diferido en aceptación parcial.

No se dispone de datos sobre el proceso de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) ni sobre los pasos de cuantización más allá de la descripción del método HINT8-PC. El checkpoint es una conversión directa desde los safetensors BF16 oficiales.

## Capacidades

- Generación de texto y razonamiento multilingüe (idiomas concretos no disponibles).
- Comprensión de imágenes: entrada image-text-to-text mediante la torre de visión de 27 capas con M-RoPE 3D.
- Generación de código y matemáticas (capacidades esperadas del modelo base Qwen3.8-27B, sin benchmarks publicados en la información disponible).
- Decodificación especulativa nativa: drafter DFlash-2 embebido (block diffusion) y cabeza MTP-1 con modo `--draft-mode mtp`, compresión Q4-G64 y MTP-N con batching continuo (B = 1..8).
- Ventana de contexto de 256K tokens para conversaciones largas o documentos extensos.
- Modo experimental con prompts/etiquetas think (no se documentan detalles en la información proporcionada).
- Tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Atención al cliente con contexto largo: el modelo puede gestionar conversaciones multi-turno con hasta 256K tokens de contexto, suficiente para historiales largos y documentación de producto en una sola ventana.
- Análisis de documentos e imágenes: entrada image-text-to-text permite procesar capturas, diagramas o PDFs escaneados junto con texto, útil en pipelines de extracción y resumen.
- Generación y revisión de código en local: al ejecutarse en Apple Silicon sin dependencias de Python, es viable para desarrolladores que necesiten un asistente de código privado en su portátil con 48 GiB o más de memoria unificada.
- Research de modelos cuantizados: el checkpoint sirve como referencia para estudiar el efecto de la rotación Hadamard y la cuantización W8A8 en modelos híbridos de atención lineal, comparándolo con el BF16 oficial.
- Despliegue experimental de inferencia especulativa: permite probar los esquemas de decodificación especulativa (DFlash-2 + MTP) integrados en Refract y medir velocidad de aceptación.
- Prototipado multimodal local: para demos o pruebas internas de aplicaciones visión-lenguaje sin depender de APIs en la nube, siempre que se asuma el carácter experimental del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Datos de rendimiento reportados por el autor en Apple M5 Max: con `--draft-mode mtp` y DFlash-2 descargado, el modelo alcanza 194,0 tok/s en modo greedy y 181,3 tok/s con agregado de 8 streams en modo creativo, usando 28,57 GiB de memoria GPU total (`31.757,1 MiB` en arranque de servidor con contexto de 32K). No se especifican cifras de precisión (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM/unified memory estimada: 29.571,5 MiB de pesos GPU (`28,88 GiB`) y 31.757,1 MiB de asignación total GPU (`31,01 GiB`) con contexto de 32K.
- Hardware recomendado: Mac con Apple Silicon y al menos 48 GiB de memoria unificada; Apple M5 (serie) recomendado para los kernels NAX W8A8.
- Sistema operativo: macOS 26.0+ en arm64, con Metal 4.
- Cabe en GPU de consumo: sí, pero únicamente en Apple Silicon de gama alta con 48 GiB o más (M5 Pro/Max, M4 Max o similares). No es compatible con GPUs CUDA (NVIDIA/AMD) ni con llama.cpp.
- Opciones de despliegue: motor Refract (CLI `refract inspect` y servidor de inferencia), con `--draft-mode mtp` para el modo con batching continuo. No hay soporte de vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: 194,0 tok/s greedy y 181,3 tok/s agregado de 8 streams con MTP-N en M5 Max (según el autor); latencia individual no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Runtime | Licencia | Notas |
|---|---|---|---|---|---|---|
| Qwen3.8-27B (BF16 oficial) | 26,9B | 256K | BF16 | Cualquiera (PyTorch/MLX) | Apache 2.0 | Requiere más memoria; sin drafter embebido |
| CerebralCoding/Qwen3.8-27B-Refract-HINT8 | 26,9B + visión + DFlash-2 | 256K | HINT8-PC (W8A8) | Refract (Zig + Metal 4) | Apache 2.0 | Checkpoint experimental, solo Apple Silicon |
| z-lab/Qwen3.8-27B-DFlash2 | Drafter de 5 capas | N/A | No disponible | Según framework del autor | No disponible | Solo draft model, no modelo completo |

No se dispone de comparativas de rendimiento ni de modelos alternativos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Software experimental: Refract 0.5.9-experimental y el esquema binario RFRT v1 no son aptos para producción; los layouts binarios, flags CLI y APIs de serving pueden cambiar antes de la versión 1.0.
- Exclusividad de plataforma: solo funciona en Apple Silicon con Metal 4 y macOS 26.0+; no hay soporte para CUDA, ROCm ni x86.
- Empaquetado comunitario sin respaldo oficial: no está afiliado ni respaldado por Qwen/Alibaba Cloud, z-lab, Fujitsu Limited ni Apple.
- La información disponible no documenta sesgos, tasas de alucinación ni idiomas soportados; conviene evaluarlos antes de uso real.
- Cuantización a 8 bits con rotación Hadamard: puede introducir pérdida de precisión respecto al BF16 oficial, especialmente en tareas sensibles a valores atípicos; no hay benchmarks que cuantifiquen esa degradación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el aviso del autor indica que el runtime es experimental, lo que traslada el riesgo al usuario.
- La descarga del dataset de entrenamiento o del modelo base está sujeta a las condiciones de los respectivos repositorios.

## Enlaces

- Hugging Face: https://huggingface.co/CerebralCoding/Qwen3.8-27B-Refract-HINT8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter DFlash-2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Repositorio del motor Refract: https://github.com/CerebralCoding/refract
