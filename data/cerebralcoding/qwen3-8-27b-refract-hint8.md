# CerebralCoding/Qwen3.8-27B-Refract-HINT8

## Resumen

Qwen3.8-27B-Refract-HINT8 es un checkpoint cuantizado a 8 bits del modelo multimodal Qwen3.8-27B, empaquetado por el usuario independiente CerebralCoding para el motor de inferencia Refract, un runtime escrito en Zig con kernels Metal 4 nativos para Apple Silicon. El modelo base es un transformer híbrido de 26,9B parámetros densos que combina 48 capas de atención lineal Gated DeltaNet con 16 capas de atención completa, e incorpora una torre de visión de 27 capas y una cabeza MTP-1 para decodificación especulativa. El checkpoint añade además el drafter de difusión por bloques DFlash-2 de Inco AI, todo en un único fichero de 32,57 GiB.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de un lanzamiento oficial de Qwen/Alibaba Cloud, sino de un empaquetado comunitario experimental (Refract 0.1.0-experimental) que convierte los pesos BF16 oficiales al formato propietario RFRT v1 con cuantización HINT8-PC (W8A8 con rotación Hadamard de 256 puntos). Su interés práctico reside en ejecutar un modelo de 27B con visión y contexto de 256K en un Mac con memoria unificada, sin dependencias de Python, MLX, PyTorch ni llama.cpp.

El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, el repositorio reporta 0,0 GB y el autor advierte explícitamente de que el software no está listo para producción. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 64 capas (48 Gated DeltaNet de atención lineal + 16 de atención completa), con torre de visión ViT de 27 capas, cabeza MTP-1 y drafter DFlash-2 de 5 capas |
| Parametros totales | 26,9B (backbone denso); tensor count del checkpoint: 1.370 tensores |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (256K), `max_position_embeddings`; `rope_theta = 10.000.000` |
| Tipos de cuantizacion | HINT8-PC: W8A8, int8 simétrico por canal con escala FP32, rotación Hadamard firmada de 256 puntos (`H_256 · D(seed)`, seed `0x52454652`); embeddings en f16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RFRT v1 (`qwen38-27b-hint8.rfrt`, magic `RFRT`, format_version 1, arch_tag `qwen38-hybrid-photon`); no safetensors ni GGUF |

Otras especificaciones verificadas por el autor: tamaño exacto del fichero 34.968.129.504 bytes (32,57 GiB), SHA-256 completo `7189a13d7b96595d6828671e830bd9f2203ac1f8bf37438b5db17d77e5e052be`, asignación GPU de pesos 29.571,5 MiB (28,88 GiB) y asignación total con contexto de 32K de 31.757,1 MiB (31,01 GiB). Dimensiones del backbone: `hidden_size = 5.120`, `intermediate_size = 17.408`, `vocab_size = 248.320`, `lm_head` no atado. Torre de visión: 333 tensores, 922,3 MB, `hidden_size = 1.152`, `intermediate_size = 4.304`, 16 cabezas, `head_dim = 72`, `out_hidden_size = 5.120`, M-RoPE 3D con `mrope_section = [11, 11, 10]`. Drafter DFlash-2: 81 tensores, 3,85 GB, taps `[5, 19, 33, 47, 61]`, `selector_top_k = 16`, `block_size = 16` en tiempo de ejecución más cascada SuffixDecoding. Capas PHOTON coarse en `[15, 19, 55, 59]` con `swa_window = 128`, `chunk = 16`, `prefix = 2`, y `kv_quant = i8` por defecto.

## Arquitectura y entrenamiento

El backbone es un transformer híbrido que alterna dos tipos de capa: 48 capas de Gated DeltaNet (atención lineal con estado recurrente) y 16 capas de atención completa, sobre un `hidden_size` de 5.120 y `intermediate_size` de 17.408. Esta mezcla busca reducir el coste de atención en contextos largos manteniendo capacidad de recuperación exacta en las capas full-attention. El vocabulario es de 248.320 tokens y el `lm_head` no está atado a los embeddings. La torre de visión es un ViT de 27 capas con M-RoPE 3D intercalado, lo que permite codificar posición en las tres dimensiones (temporal, altura, anchura) para entradas de imagen y vídeo. La cabeza MTP-1 nativa permite decodificación especulativa multi-token, y el drafter DFlash-2, un modelo de difusión por bloques de 5 capas, actúa como proponente de tokens en una cascada especulativa junto con SuffixDecoding.

Sobre el entrenamiento no hay información en la documentación disponible: no se indica número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. Lo que sí documenta el autor es el proceso de cuantización: cada proyección lineal 2D del backbone con `K % 256 == 0` (496 tensores en las 64 capas) se convierte desde los safetensors BF16 oficiales aplicando primero una rotación Hadamard firmada determinista de 256 puntos (`H_256 · D(seed)`) para eliminar valores atípicos por canal, y después una cuantización int8 simétrica con una única escala FP32 por canal (`amax / 127.0`), lo que evita la desquantización por grupo en los bucles internos de Metal 4. La ejecución usa GEMM nativos `int8 × int8 → int32` (W8A8) en prefill (`M >= 64`) y verificación especulativa (`M = 2..16`), con GEMV int8 fusionado con FWHT-256 en decodificación de token único. La verificación especulativa usa buffers ping-pong para los estados recurrentes de Gated DeltaNet (cero blits de captura y restauración, intercambio de punteros O(1) en aceptación total) y SDPA NAX GQA de 32 filas y 8 grupos SIMD.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con ventana nativa de 256K tokens.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), con torre de visión ViT de 27 capas y M-RoPE 3D.
- Decodificación especulativa integrada mediante cabeza MTP-1 y drafter DFlash-2 con cascada SuffixDecoding, orientada a reducir latencia de generación.
- Atención lineal Gated DeltaNet en 48 de las 64 capas, pensada para eficiencia en contextos largos.
- Cuantización W8A8 con kernels nativos en Apple M5 Neural Accelerator (`MTLGPUFamilyApple10`).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos en local: con 256K tokens de contexto, el modelo puede ingerir contratos, informes o expedientes completos en un solo paso sobre un Mac con memoria unificada, sin fragmentar el texto ni recurrir a recuperación externa.
- Análisis de imágenes con texto asociado: la torre de visión integrada permite describir capturas, extraer datos de gráficos o responder preguntas sobre diagramas técnicos en el mismo flujo conversacional que el texto.
- Asistencia de desarrollo en estación de trabajo Apple: al ejecutarse sobre Metal 4 sin Python ni PyTorch, se puede integrar en un flujo de trabajo local para revisión de código y explicación de fragmentos, manteniendo el código en la máquina.
- Prototipado de investigación en contextos largos: la combinación de Gated DeltaNet y atención completa permite experimentar con tareas de recuperación en ventanas de cientos de miles de tokens midiendo el efecto de la atención lineal frente a la completa.
- Evaluación de decodificación especulativa: el checkpoint incluye MTP-1 y DFlash-2, por lo que sirve para medir empíricamente la tasa de aceptación y el speedup de la cascada especulativa en hardware Apple M5.
- Despliegue de demostraciones offline: al ser un único fichero autocontenido de 32,57 GiB, se puede distribuir y ejecutar en entornos sin conectividad ni gestores de dependencias, útil para demos en ferias o entornos aislados.
- Procesamiento por lotes de imágenes y texto en local: para clasificación o extracción de información de capturas y documentos escaneados en un Mac de sobremesa con 48 GiB o más.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de tamaño y asignación de memoria (32,57 GiB de fichero, 28,88 GiB de pesos en GPU, 31,01 GiB de asignación total con contexto de 32K), sin cifras de MMLU, HumanEval, GSM8K ni de tasa de aceptación del drafter.

## Requisitos de hardware

- Memoria unificada: se recomienda un Mac Apple Silicon con al menos 48 GiB; la asignación total reportada con contexto de 32K es de 31,01 GiB, por lo que 32 GiB de memoria unificada quedaría al límite y sin margen para el sistema.
- GPU: Apple M5 series recomendada por sus unidades Neural Accelerator con soporte nativo de kernels W8A8; el autor verificó el arranque en un M5 Max. No hay soporte para GPU NVIDIA, AMD ni para CPU x86.
- Sistema operativo: macOS 26.0 o superior, arm64.
- Cabe en GPU de consumo: no aplica en el sentido habitual; el equivalente es memoria unificada de Apple Silicon, donde 48 GiB o más es el requisito práctico.
- Opciones de despliegue: exclusivamente el motor Refract (Zig + Metal 4). No hay soporte para vLLM, llama.cpp, Ollama, TGI ni MLX, y el formato RFRT v1 no es convertible a GGUF con las herramientas documentadas.
- Latencia y throughput: no disponibles. El autor menciona decodificación especulativa con `block_size = 16` y cascada SuffixDecoding, pero no publica tokens por segundo ni tasas de aceptación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Refract-HINT8 (este) | 26,9B densos | 256K | RFRT v1, Refract + Metal 4 | Apache 2.0 | 0 descargas, experimental |
| Qwen/Qwen3.8-27B (base oficial) | 26,9B densos | 256K | safetensors BF16 | Apache 2.0 (según checkpoint) | Modelo de referencia del que deriva este |
| incoai/Qwen3.8-27B-DFlash2 | No disponible | No disponible | No disponible | No disponible | Drafter integrado en este checkpoint |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con alternativas de otros fabricantes, por lo que la comparación se limita a parámetros, contexto, formato y licencia. Cualquier comparación de calidad o velocidad sería especulativa.

## Limitaciones y advertencias

- Software experimental: el autor declara explícitamente que Refract y el esquema RFRT v1 no están listos para producción y que los formatos binarios, flags de CLI y APIs de servicio pueden cambiar antes de la versión 1.0.
- Empaquetado comunitario sin afiliación ni respaldo de Qwen/Alibaba Cloud, Inco AI, Fujitsu ni Apple; no debe presentarse como una release oficial.
- Exclusivo de Apple Silicon con macOS 26.0+; inutilizable en cualquier otro hardware, lo que limita su portabilidad y su uso en servidores convencionales.
- El repositorio reporta 0,0 GB de tamaño, incoherente con el fichero de 32,57 GiB descrito en la model card; conviene verificar la integridad mediante el SHA-256 publicado antes de usar el checkpoint.
- Sin datos de benchmarks, evaluaciones de calidad ni tasas de aceptación del drafter: no hay evidencia publicada sobre la degradación introducida por la cuantización int8 ni sobre el comportamiento del modelo en tareas concretas.
- Idiomas soportados no documentados; no se puede asumir un rendimiento multilingüe concreto, incluido el castellano.
- Sin información sobre tool calling, capacidades de agente o modo de razonamiento, pese a que el modelo base podría soportarlas.
- Riesgo de alucinación y sesgos: no documentados en esta ficha; al no haber evaluación publicada, deben asumirse los riesgos habituales de un modelo de lenguaje de este tamaño sin verificación independiente.
- La licencia Apache 2.0 se hereda del modelo base, pero el formato RFRT y el motor Refract son software independiente cuya licencia de uso no se detalla en la información disponible.
- El uso comercial del checkpoint queda sujeto a la licencia del modelo base y a la del motor Refract; conviene revisar ambas antes de desplegarlo.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/CerebralCoding/Qwen3.8-27B-Refract-HINT8
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter DFlash-2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Repositorio del motor Refract: https://github.com/CerebralCoding/refract
