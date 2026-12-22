# ahrazzle/holosphere-v3-unified-sm86-15m

## Resumen

HoloSphere-V3 Unified 15M es un modelo de lenguaje a nivel de byte (byte-level) de 15,2 millones de parámetros desarrollado por Moissanite Labs / Foundation-0 (publicado bajo el usuario ahrazzle) como checkpoint de investigación para estudiar memoria de contexto largo y kernels de GPU a bajo nivel. Su rasgo más distintivo es la ausencia total de tabla de embeddings de entrada: cada byte se transforma en un vector de 256 dimensiones mediante una transformada de Walsh-Hadamard fija (etiquetada como H_256 x bent4), complementada con una convolución causal sobre bytes.

La arquitectura, denominada HoloSphereV3ForCausalLM, emplea un estado recurrente de tamaño constante O(1) en lugar de la caché KV creciente habitual, lo que le permite operar de forma nativa con una ventana de 8192 tokens manteniendo el consumo de memoria plano. Los pesos se entrenan desde el primer paso con cuantización A16 Block-H4 de unos 4,5 bits por valor, con corrección de errores Extended Hamming, y los kernels CUDA para Ampere sm_86 incorporan reparación en vivo de errores de memoria de un bit y rollback de 16 bytes ante errores de dos bits.

El autor lo presenta explícitamente como un checkpoint de investigación para estudiar memoria de contexto largo y kernels bare-metal, no como un asistente general ni un modelo de seguimiento de instrucciones. Su relevancia radica en la demostración empírica de que un estado O(1) puede superar en calidad a una línea base RoPE-nGPT en contexto largo (2,5832 BPB frente a 3,5933 BPB a T=8192) con una compresión de caché de 215,58 veces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HoloSphereV3ForCausalLM (transformer con estado recurrente O(1) tipo Woodbury, sin tabla de embeddings de entrada, convolución causal de bytes) |
| Parametros totales | 15.234.817 (metadatos del Hub: 1.528.256; la model card indica 15.234.817 totales/no-embedding) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens nativa, con memoria de estado O(1) |
| Tipos de cuantizacion | A16 Block-H4 [16, 11, 4] Extended Hamming, 4,50 bits por valor (bpw) |
| Idiomas soportados | Inglés (en) y código (code) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch); artefacto de 8.963.044 bytes |

Datos adicionales de configuración: D=512, H=16 cabezas, L=6 capas, d_ff=800, V=260, C=32. La convolución de bytes tiene 2048 parámetros (4*D). SHA-256 de `model.safetensors`: `aebf0f8f3465ab5e20e0370eabbb9e2e65da2a6bcdc36b54fbd1b3d3744d9323`.

## Arquitectura y entrenamiento

El modelo combina tres innovaciones principales. Primero, la inyección de bytes sin embeddings: cada byte se convierte en un patrón fijo de 256 dimensiones mediante una transformada de Walsh-Hadamard enmascarada con Maiorana-McFarland bent4, seguida de una convolución depthwise estrictamente causal de 2048 parámetros (4*D) que permite interactuar a bytes vecinos sin fuga de tokens futuros. Segundo, la holonomía Cayley SU(2) sin funciones trigonométricas y un estado recurrente Woodbury de tamaño constante (S_fast en FP32 con recurrencia Chunk32) que sustituye a la caché KV creciente; según la model card, el estado ocupa 0,8906 MiB frente a los 192,0 MiB de una caché KV RoPE con B=2 y T=8192, una compresión de 215,58 veces. Tercero, la cuantización Step-0 A16 Block-H4: los 55 bloques y matrices de cabeza se entrenan desde el paso cero con un estimador straight-through y AdamW con retroalimentación de error (beta_ef=0,99, histéresis de 0,1*s, ||ef||_inf <= 2*s), exportando 0 errores de síndrome Extended Hamming sobre 945.280 bloques y 0,0 de deriva en la dequantización.

En el plano de hardware, los kernels CUDA para Ampere sm_86 (sin spill, con delta_logit máximo de 2,861e-06) ejecutan reparaciones SEC en línea (16/16, con 0,0 de deriva) y rollback DED de 16 bytes mediante un digest Pi_{t0} (64/64 tokens recuperados exactamente). La model card menciona 51 teoremas formales verificados en Lean 4.36.0 con axiomas puros de Init. No se detalla en la información disponible el volumen total de tokens de entrenamiento ni la composición del dataset, ni si hubo fases de RLHF o DPO; el autor indica que no es un modelo de seguimiento de instrucciones.

## Capacidades

- Generación de texto a nivel de byte (predicción del siguiente byte), orientada a modelado de lenguaje y no a instrucciones.
- Contexto largo nativo de 8192 tokens con memoria de estado constante O(1), sin crecimiento de la caché.
- Procesamiento de código como dominio declarado junto al inglés (etiquetas `en` y `code`).
- Inferencia en una única GPU de consumo (NVIDIA RTX 3080 Laptop de 8 GiB) y también en CPU mediante la referencia portable de PyTorch.
- Kernels CUDA sm_86 con recuperación en vivo de errores de memoria (SEC inline y rollback DED de 16 bytes).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento; la model card lo describe como un checkpoint de investigación, no como asistente.
- Capacidad multilingüe: no disponible más allá de las etiquetas inglés y código.

## Casos de uso

- Investigación de memoria de contexto largo: el modelo permite estudiar cómo se comporta una arquitectura con estado O(1) frente a una caché KV creciente en secuencias de 8192 tokens, gracias a su ventana nativa y a su consumo de estado de 0,8906 MiB.
- Desarrollo y validación de kernels CUDA para Ampere sm_86: los kernels incluidos con reparación SEC en vivo y rollback DED sirven como banco de pruebas para técnicas de tolerancia a fallos en memoria GPU.
- Experimentos de cuantización Step-0: el esquema A16 Block-H4 con corrección Extended Hamming y entrenamiento desde el primer paso permite investigar cuantización con conciencia de error sin pérdida posterior de precisión.
- Modelado de lenguaje a nivel de byte: útil para tareas que requieren robustez ante cualquier secuencia de bytes (tokenización ausente), como análisis de flujos binarios o texto sin preprocesado, dentro del dominio inglés y código.
- Referencia educativa de arquitecturas sin embeddings: el diseño H_256 x bent4 con convolución causal de bytes es un caso de estudio reproducible para cursos o artículos sobre alternativas a las tablas de embeddings.
- Prototipado en hardware de consumo: al caber en una RTX 3080 Laptop de 8 GiB y disponer de referencia en CPU, sirve para probar ideas de arquitectura en equipos modestos antes de escalar.
- Evaluación de compresión de caché: la comparación de 0,8906 MiB de estado frente a 192,0 MiB de caché KV RoPE (215,58x) permite validar técnicas de compresión de memoria en inferencia de contexto largo.

## Benchmarks y rendimiento

| Metrica | HoloSphere-V3 Unified 15M | RoPE-nGPT (linea base) |
|---|---|---|
| Calidad a T=8192 (BPB) | 2,5832 | 3,5933 |
| Diferencia (BPB) | -1,0102 | referencia |
| Velocidad de entrenamiento | 15.813,6 tok/s | 39.260,5 tok/s (FlashAttn) |
| VRAM pico en entrenamiento | 2.895,78 MiB | 2.302,11 MiB |
| Memoria de estado / cache a B=2, T=8192 | 0,8906 MiB (estado O(1)) | 192,0 MiB (cache KV RoPE) |
| Compresion de memoria | 215,58x | referencia |
| Decodificacion | 2.138,5 tok/s | no disponible |
| Prefill | 74.163,44 tok/s | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son las métricas internas reportadas por el autor en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto de pesos ocupa 8.963.044 bytes (unos 8,6 MiB a 4,50 bpw), por lo que la inferencia cabe holgadamente en cualquier GPU de consumo; el autor la ejecuta en una NVIDIA RTX 3080 Laptop de 8 GiB.
- VRAM pico en entrenamiento: 2.895,78 MiB según la model card, también dentro de una GPU de consumo de 8 GiB.
- GPU recomendadas: NVIDIA RTX 3080 Laptop (8 GiB) es el hardware de referencia; los kernels están escritos para Ampere sm_86. No se documentan requisitos para A100, H100 u otras arquitecturas.
- Cabe en GPU de consumo: sí, en una RTX 3080 Laptop de 8 GiB; también existe una referencia portable en PyTorch que corre en CPU.
- Opciones de despliegue: la model card solo menciona PyTorch y kernels CUDA propios (repositorio Moissanite-Labs/kernels). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación de 2.138,5 tok/s y prefill de 74.163,44 tok/s en el hardware de referencia; entrenamiento a 15.813,6 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (BPB a T=8192) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HoloSphere-V3 Unified 15M | 15.234.817 | 8192 (estado O(1)) | 2,5832 | Apache 2.0 | Hugging Face (388 descargas) |
| RoPE-nGPT (linea base del autor) | no disponible | no disponible | 3,5933 | no disponible | linea base interna |
| FlashAttn baseline (entrenamiento) | no disponible | no disponible | no disponible | no disponible | linea base interna |

La única comparación publicada es con las líneas base internas del autor (RoPE-nGPT y FlashAttn). No se dispone de datos frente a otros modelos de 15M parámetros de la comunidad en la información proporcionada.

## Limitaciones y advertencias

- No es un asistente ni un modelo de seguimiento de instrucciones: el autor lo declara explícitamente como checkpoint de investigación para estudiar memoria de contexto largo y kernels bare-metal.
- Modelo a nivel de byte con vocabulario V=260 y solo 15,2M de parámetros: su calidad absoluta (2,5832 BPB) es propia de un modelo pequeño de investigación, no de un modelo de producción.
- Idiomas: solo inglés y código según las etiquetas; no hay evidencia de capacidades multilingües.
- Entrenamiento más lento que la línea base FlashAttn (15.813,6 tok/s frente a 39.260,5 tok/s) y mayor VRAM pico (2.895,78 frente a 2.302,11 MiB).
- Los kernels CUDA están orientados a Ampere sm_86; no se documenta compatibilidad con otras arquitecturas GPU.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de predicción de siguiente byte sin ajuste de instrucciones, no es adecuado para tareas factuales sin verificación.
- Sesgos conocidos: no disponibles en la documentación.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso; aun así, el propósito declarado es de investigación.
- Despliegue en producción: no se documentan integraciones con servidores de inferencia estándar (vLLM, TGI, llama.cpp, Ollama), lo que limita su uso fuera del stack PyTorch/CUDA propio.
- Inconsistencia de metadatos: los metadatos del Hub indican 1.528.256 parámetros de pesos, mientras la model card declara 15.234.817; conviene verificar el checkpoint antes de confiar en el recuento.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/holosphere-v3-unified-sm86-15m
- Model card alternativa (mlabs): https://huggingface.co/ahrazzle/Holosphere-v3-Unified-sm86-15M-mlabs
- Colección Aletheia (arquitecturas geométricas): https://huggingface.co/collections/ahrazzle/aletheia-frontier-architectures-geometric-models-6b0780934b8ce0469f85e9b2
- Repositorio de arquitectura y pruebas formales: https://github.com/Moissanite-Labs/holosphere
- Repositorio de kernels: https://github.com/Moissanite-Labs/kernels
- Perfil del autor: https://huggingface.co/ahrazzle
