# BroomAI/Gemma-4-26B-A4B-1.58-Bitnet-CPU

## Resumen

Broom-Core 26B-A4B es una adaptación del modelo Gemma 4 de Google, empaquetada por BroomAI (Kushagra Singh) en un contenedor binario propietario de 8,63 GiB denominado `.broom` v1. El modelo original, de 25,8 mil millones de parámetros con arquitectura MoE (3,8 mil millones activos), se ha cuantizado a 1.58 bits ternarios en sus 3.840 expertos MoE, manteniendo el resto de componentes en INT4/INT8 y el codificador visual en FP16/FP32. El resultado es un motor de inferencia multimodal que funciona íntegramente en CPU, sin Python, sin PyTorch y sin GPU.

La propuesta diferencial es el motor `broom_cli`: un binario C++17 de 159 KB con kernels AVX2 `pshufb` LUT para la multiplicación ternaria, tokenizador BPE nativo y cargador de imágenes PPM P6. Esto permite arrancar el modelo en menos de 5 ms mediante `mmap` y ejecutar generación de texto, razonamiento, código y visión sobre un portátil convencional. El modelo conserva las capacidades del Gemma 4 original, incluyendo etiquetas think para razonamiento, tool calling y comprensión de imágenes.

Es relevante porque demuestra que un modelo multimodal de escala 26B puede desplegarse en hardware de consumo sin GPU, a costa de un throughput bajo (2-3 tok/s en CPU de 4 núcleos) y de un formato binario cerrado que requiere el motor propietario del autor. La licencia es la de Gemma, con restricciones de uso comercial que deben consultarse en el aviso incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gemma 4), con atención deslizante y global, más codificador visual de 27 capas |
| Parametros totales | 25,8 mil millones (26B) |
| Parametros activos | 3,8 mil millones (top-8 de 128 expertos por capa) |
| Longitud de contexto | No disponible (ventana de atención deslizante de 1024 tokens; contexto total no especificado) |
| Tipos de cuantizacion | Ternaria 1.58-bit (`BROOM_T2B_G64`) en expertos MoE; INT4 simétrico G64 en atención y MLPs compartidos; INT8 simétrico G64 en embeddings y LM head; FP16/FP32 en visión y normas |
| Idiomas soportados | Inglés, hindi (según model card) |
| Licencia | Gemma (license: other, license_name: gemma) |
| Formato de pesos | Contenedor binario propietario `.broom` v1 (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 con arquitectura MoE: 30 capas, de las cuales 25 usan atención deslizante (16 cabezas Q, 8 KV, `head_dim=256`, ventana de 1024, theta 10k) y 5 usan atención global (capas 5, 11, 17, 23 y 29, con 16 Q, 2 KV, `head_dim=512`, K=V y `partial_rotary=0.25`). Cada capa contiene 128 expertos MoE enrutados top-8 con GeGLU paralelo (`moe_intermediate=704`) más un MLP de experto compartido (`intermediate=2112`). Los embeddings y el LM head están atados con vocabulario de 262.144 tokens. El codificador visual tiene 27 capas, `hidden=1152`, 16 cabezas, `head_dim=72`, RoPE axial 2D y pooling espacial 3x3.

No se especifican en la información disponible los datos de entrenamiento originales (número de tokens, composición del dataset, fases de RLHF/DPO), que corresponden a Gemma 4 y no al proceso de BroomAI. La contribución técnica de BroomAI es la cuantización guiada por calibración (Profile C) sin QAT ni fine-tuning, que preserva el razonamiento con etiquetas think (KL = 0.0000 reportado), la sintaxis de tool calling y la fluidez multilingüe. Los kernels AVX2 `pshufb` LUT implementan la multiplicación ternaria `{-1, 0, +1}` sobre bloques de 4 KB alineados por experto (1.675.264 bytes/expert) con streaming `madvise(MADV_WILLNEED)`. El tokenizador BPE nativo en C++17 alcanza coincidencia exacta del 100% con el tokenizador de referencia.

## Capacidades

- Generación de texto conversacional multi-turno en inglés e hindi.
- Razonamiento matemático con etiquetas think (verificado con un problema de velocidad media).
- Generación de código Python (función `is_prime` verificada funcional).
- Comprensión de imágenes: identificación de formas y colores en imágenes PPM P6 mediante el codificador visual nativo.
- Tool calling / function calling: la model card indica que la cuantización preserva la sintaxis de tool calling.
- Capacidades multilingües limitadas a inglés e hindi según los metadatos.
- Inferencia 100% en CPU sin dependencias de Python, PyTorch, OpenBLAS, SentencePiece ni GPU.
- Carga instantánea del modelo mediante `mmap` (< 5 ms) y tokenizador cargado en ~0,51 s.

## Casos de uso

- Despliegue en portátiles sin GPU: el motor `broom_cli` y el archivo `.broom` de 8,63 GiB permiten ejecutar un modelo multimodal de 26B en un portátil convencional con 8-12 núcleos, útil para entornos air-gapped o de campo donde no hay aceleradores disponibles.
- Asistentes de código en local: la generación de funciones Python verificada y la preservación de tool calling permiten integrar el modelo en editores o scripts de automatización sin conexión a la nube, aceptando el throughput de 2-3 tok/s.
- Procesamiento de documentos con imágenes: el codificador visual nativo y el cargador PPM P6 permiten extraer descripciones de diagramas o capturas en pipelines batch donde la latencia no es crítica.
- Razonamiento matemático asistido: el modo think produce cadenas de razonamiento paso a paso útiles para tutoría o verificación de cálculos, con la salvedad de la velocidad de decodificación.
- Prototipado e investigación en cuantización extrema: el formato `.broom` y los kernels ternarios sirven como referencia reproducible para estudiar el impacto de 1.58 bits en modelos MoE multimodales.
- Aplicaciones multilingües inglés-hindi: respuestas verificadas en devanagari lo hacen adecuado para atención al cliente o FAQ en esos dos idiomas, sin soporte para castellano.
- Educación y demos interactivas: el notebook de Kaggle permite probar el modelo sin infraestructura propia, útil para talleres sobre inferencia en CPU.

## Benchmarks y rendimiento

Datos verificados por el autor en CPU Intel Xeon de 4 núcleos a 2,20 GHz, sin GPU:

| Prueba | Arranque/carga | Prefill/visión | Decodificación | Resultado |
|---|---|---|---|---|
| Python (`is_prime`) | 0,52 s | 13-33 s | 2,45-3,19 tok/s | Función correcta |
| Razonamiento matemático (think) | 0,52 s | 13,1 s | 2,52 tok/s (pico 2,66) | 72 km/h exacto |
| Hindi multilingüe | 0,52 s | 9,2 s | 2,50 tok/s (pico 2,71) | Respuesta correcta en devanagari |
| Visión multimodal | 0,51 s | 9,8 s en caliente / 24,6 s en frío | 2,14 tok/s | Identificación correcta de formas y colores |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor estima 6-10 tok/s en CPUs de 8-12 núcleos modernas (Ryzen 7, Intel Core Ultra, Apple Silicon) con NVMe local.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU. El archivo `.broom` ocupa 8,63 GiB en disco y se mapea en memoria mediante `mmap`, por lo que se recomienda al menos 16 GiB de RAM.
- GPU: no requiere GPU; no se documenta soporte para CUDA, ROCm ni Metal.
- CPU: requiere AVX2 (kernels `pshufb`). Verificado en Xeon de 4 núcleos a 2,20 GHz; se recomiendan 8-12 núcleos para 6-10 tok/s.
- Almacenamiento: SSD NVMe recomendado para el streaming `madvise(MADV_WILLNEED)` de los bloques MoE.
- Despliegue: exclusivamente mediante el binario propietario `broom_cli` (C++17). No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.broom` no es compatible con esos ecosistemas.
- Latencia: arranque < 5 ms, carga del tokenizador ~0,51 s, prefill de 9-33 s según tarea, decodificación de 2-3 tok/s en 4 núcleos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Despliegue |
|---|---|---|---|---|---|
| Broom-Core 26B-A4B (este) | 25,8B totales / 3,8B activos | No disponible | 1.58-bit ternaria + INT4/INT8 | Gemma | Binario C++ propietario, solo CPU |
| Gemma 4 26B-A4B (original) | 25,8B totales / 3,8B activos | No disponible en esta ficha | BF16 | Gemma | PyTorch, GPU/TPU |
| BitNet b1.58 (Microsoft) | Varía (2B-3.9B en papers) | No disponible | 1.58-bit ternaria | MIT (referencia) | llama.cpp y frameworks de investigación |
| Modelos MoE cuantizados GGUF (p. ej. Mixtral 8x7B Q4) | 46,7B totales / 12,9B activos | 32k | INT4 GGUF | Apache 2.0 | llama.cpp, Ollama, CPU/GPU |

La comparativa con BitNet y con modelos GGUF es orientativa: Broom-Core se distingue por combinar multimodalidad, MoE de gran escala y cuantización ternaria en un único binario, pero pierde interoperabilidad al no usar formatos estándar.

## Limitaciones y advertencias

- Throughput muy bajo: 2-3 tok/s en CPU de 4 núcleos limita su uso interactivo; incluso en CPUs de 8-12 núcleos se estiman 6-10 tok/s, insuficiente para muchas aplicaciones en tiempo real.
- Formato cerrado: el contenedor `.broom` v1 solo lo lee el motor `broom_cli` del autor; no hay soporte en llama.cpp, vLLM, Ollama ni otras herramientas estándar.
- Idiomas limitados: solo inglés e hindi según los metadatos; no se documenta soporte para castellano.
- Contexto no especificado: la ventana deslizante es de 1024 tokens, pero la longitud total de contexto no se detalla en la información disponible.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de sesgos; el proceso de cuantización ternaria de los expertos (coseno ~0,90) introduce degradación respecto al BF16 original.
- Licencia Gemma: el uso comercial está sujeto a los términos de Google para Gemma, con restricciones y obligaciones que deben revisarse en el enlace NOTICE del repositorio.
- Madurez: 63 descargas y 6 likes en el momento de la consulta; proyecto de un único autor, sin validación independiente de los benchmarks reportados.
- Sin soporte GPU: no se puede acelerar con CUDA, ROCm ni Metal, lo que descarta su uso en infraestructura con aceleradores.

## Enlaces

- Hugging Face: https://huggingface.co/BroomAI/Gemma-4-26B-A4B-1.58-Bitnet-CPU
- Aviso de licencia: https://huggingface.co/BroomAI/Gemma-4-26B-A4B-1.58-Bitnet-CPU/blob/main/NOTICE
- Demo interactiva en Kaggle: https://www.kaggle.com/code/kushagrasingh95/broom-26b-bitnet-interactive-cpu-demo
