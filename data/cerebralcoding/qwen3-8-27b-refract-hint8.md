# CerebralCoding/Qwen3.8-27B-Refract-HINT8

## Resumen

Qwen3.8-27B-Refract-HINT8 es un checkpoint cuantizado en 8 bits del modelo Qwen3.8-27B, empaquetado por el usuario CerebralCoding en el formato propietario RFRT v1 para el motor de inferencia Refract, escrito en Zig y Metal 4 y diseñado exclusivamente para Apple Silicon. El modelo base es un transformer híbrido denso de 26,9B parámetros con 64 capas (48 de Gated DeltaNet y 16 de atención completa), torre de visión multimodal de 27 capas, cabeza MTP-1 y un drafter de difusión por bloques DFlash-2 para decodificación especulativa.

La relevancia de esta ficha es acotada: se trata de un empaquetado experimental de comunidad, no afiliado a Qwen/Alibaba Cloud, Inco AI, Fujitsu ni Apple, con 0 descargas en el momento de la consulta y publicado bajo la etiqueta "experimental". Su interés técnico reside en la cuantización HINT8-PC (rotación Hadamard de 256 puntos más INT8 simétrico por canal) y en la ejecución W8A8 nativa sobre los Neural Accelerators del Apple M5, pero no es un artefacto listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 64 capas (48 Gated DeltaNet + 16 atención completa), más torre de visión ViT de 27 capas |
| Parámetros totales | 26,9B (modelo base Qwen3.8-27B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantización | HINT8-PC: INT8 simétrico por canal con rotación Hadamard FWHT-256; embeddings en FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RFRT v1 (archivo único `qwen38-27b-hint8.rfrt`, 34.968.129.504 bytes / 32,57 GiB) |

Datos adicionales verificados: 1.370 tensores (496 `hint8_pc`, 333 de visión, 81 de DFlash-2), `hidden_size` 5.120, `intermediate_size` 17.408, `vocab_size` 248.320, `rope_theta` 10.000.000, `lm_head` no atado, SHA-256 del archivo `7189a13d7b96595d6828671e830bd9f2203ac1f8bf37438b5db17d77e5e052be`.

## Arquitectura y entrenamiento

El backbone combina 48 capas de Gated DeltaNet (atención lineal con estado recurrente) y 16 capas de atención completa, una configuración híbrida que reduce el coste de memoria de la caché KV en contextos largos. Se incluyen cuatro capas "PHOTON coarse" en los índices [15, 19, 55, 59] con ventana de atención deslizante de 128 tokens, `chunk = 16` y `prefix = 2`, con recall exacto por defecto y cuantización KV en i8.

La torre de visión embebe 27 capas ViT (922,3 MB) con `hidden_size` 1.152, `intermediate_size` 4.304, 16 cabezas, `head_dim` 72 y salida proyectada a 5.120, usando 3D M-RoPE con secciones [11, 11, 10]. El drafter DFlash-2 (3,85 GB) es un modelo de difusión por bloques de 5 capas que toma activaciones de las capas [5, 19, 33, 47, 61] con `selector_top_k = 16` y opera con `block_size = 16` más cascada SuffixDecoding.

La cuantización HINT8-PC aplica una rotación Hadamard firmada determinista de 256 puntos (`H_256 · D(seed)`, semilla 0x52454652) sobre las proyecciones lineales 2D con K múltiplo de 256, seguida de INT8 simétrico con una escala FP32 por canal. El prefill y la verificación especulativa usan GEMMs nativas `int8 × int8 → int32` en los Neural Accelerators del M5, mientras que la decodificación token a token usa GEMV con cuantización FWHT-256 fusionada. La verificación especulativa emplea buffers ping-pong para los estados recurrentes de Gated DeltaNet, con intercambio de punteros en O(1) ante aceptación completa.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o si el modelo base recibió RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante la torre de visión embebida con 3D M-RoPE.
- Contexto nativo de 256K tokens, adecuado para documentos extensos y conversaciones largas.
- Decodificación especulativa integrada con drafter DFlash-2 y cabeza MTP-1, orientada a reducir la latencia de generación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling y modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos con imágenes: el contexto de 256K tokens y la torre de visión permiten procesar informes con gráficos o capturas en una sola pasada, sin trocear el contenido.
- Asistente conversacional local en Mac: el checkpoint cabe en 31,01 GiB de asignación GPU total con contexto de 32K, por lo que puede ejecutarse en un Mac con 48 GiB de memoria unificada sin depender de la nube.
- Prototipado de decodificación especulativa: el drafter DFlash-2 embebido permite experimentar con verificación especulativa y cascada SuffixDecoding sobre un modelo de 27B en hardware de consumo Apple.
- Investigación en cuantización de bajo bit: la combinación de rotación Hadamard y INT8 por canal sirve como referencia reproducible para estudiar el impacto de la cuantización W8A8 en modelos híbridos de atención lineal.
- Extracción de información de capturas y diagramas técnicos: la torre ViT de 27 capas con M-RoPE 3D está pensada para entradas de imagen y texto combinadas, útil en tareas de documentación técnica.
- Evaluación comparativa de motores de inferencia: al ser un empaquetado específico de Refract, permite medir rendimiento de kernels Metal 4 frente a otras rutas (MLX, llama.cpp) en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 48 GiB o más en Apple Silicon; el modelo ocupa 28,88 GiB en pesos GPU y 31,01 GiB de asignación total con contexto de 32K.
- Sistema operativo: macOS 26.0 o superior, arm64.
- GPU recomendada: Apple M5 (serie M5 Max verificada) para aprovechar los Neural Accelerators con kernels W8A8; en generaciones anteriores el rendimiento será inferior o no estará soportado.
- No es compatible con GPU NVIDIA, AMD ni con despliegue en CUDA.
- Opciones de despliegue: exclusivamente el motor Refract (Zig + Metal 4); no hay soporte para vLLM, llama.cpp, Ollama ni TGI, y el runtime no tiene dependencias de Python, MLX ni PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Refract-HINT8 | 26,9B | 256K | RFRT v1 (INT8) | Apache 2.0 | Hugging Face, experimental |
| Qwen/Qwen3.8-27B | 26,9B | 256K | Safetensors BF16 | Apache 2.0 | Hugging Face, oficial |
| incoai/Qwen3.8-27B-DFlash2 | No disponible | No disponible | No disponible | No disponible | Hugging Face |

El checkpoint oficial en BF16 es la referencia directa: misma arquitectura y contexto, pero sin cuantizar y sin el empaquetado específico para Apple Silicon. DFlash-2 es el drafter de decodificación especulativa que este checkpoint incorpora.

## Limitaciones y advertencias

- Software experimental: Refract 0.1.0-experimental y el esquema RFRT v1 no son estables; los formatos binarios, las opciones de CLI y las APIs de servicio pueden cambiar antes de la versión 1.0.
- No apto para producción según el propio autor.
- Dependencia total de Apple Silicon y Metal 4: no hay ruta de ejecución en otras plataformas.
- Empaquetado de comunidad sin afiliación ni respaldo de Qwen/Alibaba Cloud, Inco AI, Fujitsu ni Apple.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el modelo base no incluye datos de evaluación en esta ficha.
- Idiomas soportados: no disponibles; conviene verificar el comportamiento multilingüe antes de usarlo en producción.
- La licencia Apache 2.0 del checkpoint no exime de revisar los términos del modelo base y del drafter de terceros.
- Con 0 descargas y 1 like, no existe evidencia comunitaria de validación del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/CerebralCoding/Qwen3.8-27B-Refract-HINT8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter DFlash-2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Repositorio del motor Refract: https://github.com/CerebralCoding/refract
