# fraQtl/Qwen3.5-9B-NPU-GGUF

## Resumen

Qwen3.5-9B-NPU-GGUF es una cuantización GGUF Q4_0 del modelo Qwen3.5-9B, publicada por el usuario fraQtl y optimizada específicamente para ejecutarse en la NPU Hexagon de los SoC Snapdragon (Qualcomm) mediante el backend Hexagon de llama.cpp. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer denso de 8.953.803.264 parámetros (aproximadamente 9B) con licencia Apache 2.0 y capacidades de tool calling, conversación y razonamiento. La aportación de esta ficha no es el modelo en sí, sino el proceso de cuantización: el autor emplea redondeo GPTQ ponderado por Hessiano y una selección medida de tensores a subir a Q8_0, dentro del presupuesto de bytes de la cuantización de referencia de unsloth.

El objetivo declarado es conseguir que todos los matmuls del archivo se ejecuten en la NPU Hexagon de un Snapdragon 8 Elite Gen 6 (SM8975) sin operaciones rechazadas, manteniendo la velocidad de decodificación y prefill del archivo rival de unsloth y mejorando ligeramente la fidelidad respecto al modelo original en bf16. El autor reporta mejoras en BFCL v4 live (1.721 frente a 1.685) y en MMLU-Pro (6.303 frente a 6.165) respecto al Q4_0 de unsloth, con un tamaño de archivo ligeramente inferior (5.375.223.008 bytes frente a 5.379.417.312).

Es relevante ahora porque demuestra que la cuantización selectiva guiada por medidas —en lugar de reglas heurísticas como `use_more_bits` de llama.cpp— puede reducir la degradación respecto al modelo original sin coste de velocidad en hardware móvil. El archivo es un único GGUF de 5,4 GB, compatible con llama.cpp estándar, y está pensado tanto para la NPU Hexagon como para CPU y GPU convencionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-9B); cuantización GGUF para llama.cpp |
| Parámetros totales | 8.953.803.264 (8,95B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Q4_0 mayoritario con 5 tensores en Q8_0; tipos de matmul soportados por Hexagon NPU |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único `Qwen3.5-9B-fraQtl-NPU-Q4_0.gguf`) |
| Tamaño del archivo | 5.375.223.008 bytes (5,4 GB) |
| sha256 | `36399979a37c130cd1b5f2959b189cc1b3fd9f1a71c794d02229d3c7394a1024` |
| Modelo base | Qwen/Qwen3.5-9B |
| Backend objetivo | llama.cpp Hexagon (NPU Snapdragon); también CPU/GPU |
| Descargas | 331 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-9B, un transformer denso de aproximadamente 9B parámetros desarrollado por el equipo Qwen. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO; estos datos corresponden a la model card del modelo base, que no se incluye en la información disponible.

La innovación técnica de esta ficha reside en el proceso de cuantización, documentado por el autor en cuatro pasos. Primero, se sustituye el redondeo round-to-nearest por redondeo GPTQ ponderado por Hessiano (Frantar et al., 2022), con una importance matrix construida a partir de una mezcla de calibración de conversaciones de chat y de uso de herramientas renderizadas con la plantilla de chat propia de Qwen. Segundo, se parte del type map de unsloth para Q4_0, pero se convierten sus tensores Q5_K a Q4_0 para que todos los matmuls sean ejecutables en la NPU Hexagon. Tercero, se suben 5 tensores a Q8_0 seleccionados por error medido por tensor, respetando el presupuesto de bytes de unsloth (el archivo final es incluso 4.194.304 bytes menor que el de unsloth). Cuarto, se verifica que cada tipo de matmul es soportado por Hexagon y que el archivo carga en llama.cpp estándar.

El autor incluye un experimento de control frente a la regla `use_more_bits` de llama.cpp: un archivo construido sobre la misma base pero subiendo 2 tensores `ffn_down` en el orden de esa regla obtiene un KL retenido de 0,0877 frente al 0,0816 del archivo de fraQtl, pese a recibir un 9 % más de bytes de mejora. Esto sugiere que la selección medida de tensores es más eficiente que la heurística por capas.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.5-9B.
- Tool calling y function calling: evaluado en BFCL v4 live con 2.251 prompts, incluyendo llamadas simples, múltiples, paralelas y paralelas-múltiples, además de irrelevancia (saber cuándo no llamar) y relevancia.
- Razonamiento y conocimiento general: evaluado en MMLU-Pro con 12.032 preguntas.
- Razonamiento matemático: evaluado en GSM8K con 1.319 problemas.
- Seguimiento de instrucciones: evaluado en IFEval strict con 541 prompts.
- Generación de código: evaluado en EvalPlus con 563 problemas.
- Modo thinking: las evaluaciones se realizan con thinking desactivado (greedy); el modelo base soporta etiquetas think, aunque el autor no documenta su comportamiento en este archivo.
- Capacidades multilingües: no documentadas en la información disponible para este archivo.
- Ejecución en NPU Hexagon sin operaciones rechazadas, según la tabla de rendimiento en dispositivo.

## Casos de uso

- Asistentes de voz y chat en dispositivos móviles: el archivo está diseñado para ejecutarse en la NPU Hexagon de un Snapdragon 8 Elite Gen 6 con 15,33 tok/s de decodificación y 1.031 tok/s de prefill (pp512), lo que permite conversaciones fluidas en local sin conexión a la nube.
- Agentes de tool calling en el borde: con una puntuación BFCL v4 live de 1.721 sobre 2.251 prompts, el modelo es adecuado para orquestar llamadas a APIs, funciones del sistema o servicios web desde una aplicación móvil, incluyendo la decisión de no llamar cuando no procede (633 aciertos de irrelevancia).
- Automatización de atención al cliente en local: la capacidad conversacional del modelo base y su ventana de contexto (no documentada aquí) permiten gestionar diálogos multi-turno; la cuantización Q4_0 reduce los requisitos de memoria a 5,4 GB, viable en hardware de gama alta.
- Procesamiento de documentos y extracción de información estructurada: el modelo puede usarse para resumir, clasificar y extraer campos de textos, con la ventaja de ejecutarse íntegramente en el dispositivo y evitar el envío de datos sensibles a servidores externos.
- Evaluación y prototipado de pipelines de cuantización: investigadores que comparan métodos de cuantización pueden usar este archivo como referencia reproducible, ya que el autor publica sha256, método, importance matrix y comparaciones pareadas con intervalos de confianza.
- Generación de código asistida en entornos con recursos limitados: la puntuación EvalPlus de 366 sobre 563 y el soporte de tool calling permiten integrar el modelo en asistentes de programación locales o en pipelines de CI/CD que requieran un modelo pequeño y rápido.
- Despliegue en CPU/GPU convencionales: aunque optimizado para Hexagon, el archivo carga en llama.cpp estándar, por lo que puede servir como modelo de 9B cuantizado para pruebas en portátiles o servidores sin NPU.

## Benchmarks y rendimiento

Resultados publicados por el autor. Todas las evaluaciones con thinking desactivado, greedy, misma ejecución para cada archivo y denominador fijo sin respuesta. Corrección de Holm sobre 12 tests pareados.

| Benchmark | fraQtl NPU Q4_0 | unsloth Q4_0 | Diferencia (Holm p) |
|---|---|---|---|
| BFCL v4 live (2.251) | 1.721 | 1.685 | +36 (cota inferior 95 %: +15,2) |
| MMLU-Pro (12.032) | 6.303 | 6.165 | +1,15 pt (0,001) |
| GSM8K (1.319) | 1.249 | 1.232 | +1,29 pt (0,13) |
| IFEval strict (541) | 453 | 455 | −0,37 pt (1,0) |
| EvalPlus (563) | 366 | 355 | +1,95 pt (1,0) |

Desglose de BFCL v4 live:

| Archivo | Bytes | Total | Tool calls | Sabe cuándo no llamar | Respuestas correctas rotas vs original |
|---|---|---|---|---|---|
| Original bf16 (Qwen/Qwen3.5-9B) | — | 1.761 | 1.062 | 686 | — |
| unsloth Q4_0 | 5.379.417.312 | 1.685 | 1.076 | 594 | 141 |
| fraQtl NPU Q4_0 | 5.375.223.008 | 1.721 | 1.074 | 633 | 88 |

Comparación de la selección de tensores frente a la regla `use_more_bits` de llama.cpp:

| Archivo | Bytes | KL retenido vs original | Respuestas MMLU-Pro cambiadas | MMLU-Pro correctas | BFCL live total |
|---|---|---|---|---|---|
| Control `use_more_bits` | 5.379.417.312 | 0,0877 | 2.186 | 6.314 | 1.709 |
| fraQtl NPU Q4_0 | 5.375.223.008 | 0,0816 | 2.092 | 6.303 | 1.721 |

Rendimiento en dispositivo (Snapdragon 8 Elite Gen 6, SM8975, backend Hexagon de llama.cpp; media de dos ejecuciones, orden fraQtl–rival–rival–fraQtl, sha256 verificado en dispositivo):

| Archivo | Decode tok/s (tg128) | Prefill tok/s (pp512) | Operaciones rechazadas por la NPU |
|---|---|---|---|
| unsloth Q4_0 | 15,24 | 1.029 | 0 |
| fraQtl NPU Q4_0 | 15,33 | 1.031 | 0 |

Las diferencias de velocidad están dentro del ruido entre ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,4 GB solo para los pesos en Q4_0; con overhead de contexto y KV cache, se recomienda al menos 6-8 GB de memoria disponible según la longitud de contexto.
- GPU recomendadas: el archivo está optimizado para la NPU Hexagon de Snapdragon 8 Elite Gen 6 (SM8975). Para CPU/GPU convencionales, funciona en cualquier GPU con al menos 6 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) y en GPUs de datacenter (A100, H100) sin problema de capacidad.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM, como RTX 3060, RTX 4060, RTX 4070 y superiores.
- Opciones de despliegue: llama.cpp (backend Hexagon para NPU Snapdragon; backend CPU/GPU estándar), y cualquier herramienta que consuma GGUF compatible con llama.cpp (Ollama, llama-cpp-python, entre otras). El autor indica que el archivo carga en llama.cpp estándar.
- Latencia y throughput: en Snapdragon 8 Elite Gen 6, 15,33 tok/s de decodificación (tg128) y 1.031 tok/s de prefill (pp512). No se publican datos de latencia o throughput para CPU/GPU convencionales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BFCL v4 live | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| fraQtl Qwen3.5-9B-NPU-GGUF (Q4_0) | 8,95B | No disponible | 1.721 | 6.303 | Apache 2.0 | Hugging Face, 331 descargas |
| unsloth Qwen3.5-9B-GGUF (Q4_0) | 8,95B | No disponible | 1.685 | 6.165 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (bf16 original) | 8,95B | No disponible | 1.761 | 6.434 | Apache 2.0 | Hugging Face |

La comparación se limita al mismo modelo base en distintas cuantizaciones, ya que la información proporcionada no incluye datos de otros modelos de tamaño similar. El archivo de fraQtl se sitúa entre el original en bf16 y el Q4_0 de unsloth en BFCL y MMLU-Pro, con un tamaño ligeramente inferior al de unsloth y la misma velocidad en NPU.

## Limitaciones y advertencias

- Solo modelo de texto: el autor indica explícitamente que el archivo es un modelo de texto, sin visión ni audio.
- Evaluación limitada: el alcance declarado cubre BFCL v4 live y cuatro pruebas de precisión (MMLU-Pro, GSM8K, IFEval, EvalPlus) sobre una única build del archivo. No hay evaluaciones de contexto largo, multilingüismo ni seguridad.
- Idiomas no documentados: la información disponible no especifica qué idiomas soporta el archivo; no se debe asumir el multilingüismo del modelo base sin verificación.
- Longitud de contexto no disponible: no se publica la ventana de contexto efectiva de esta cuantización.
- Sesgos y alucinaciones: no se documentan análisis de sesgo ni tasas de alucinación para este archivo; al derivar de Qwen3.5-9B, hereda los sesgos del modelo base, no evaluados aquí.
- Cuantización Q4_0: aunque el autor reporta menor degradación que el Q4_0 de unsloth, sigue siendo una cuantización de 4 bits; el original en bf16 obtiene 1.761 en BFCL y 6.434 en MMLU-Pro, por encima de este archivo.
- Dependencia de hardware específico: la optimización para Hexagon NPU está verificada solo en Snapdragon 8 Elite Gen 6 (SM8975); en otros SoC o backends el rendimiento puede diferir.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribuir al equipo Qwen, a unsloth y a llama.cpp según indica el autor.
- Repositorio con 0 likes y 331 descargas: la validación por parte de la comunidad es todavía escasa; conviene reproducir los benchmarks antes de adoptarlo en producción.
- El autor reconoce que la comparación de selección de tensores se hace solo contra la regla `use_more_bits` de llama.cpp, no contra todos los métodos de selección existentes.

## Enlaces

- Hugging Face: https://huggingface.co/fraQtl/Qwen3.5-9B-NPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Archivo comparador de unsloth: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- llama.cpp (formato GGUF y backend Hexagon): https://github.com/ggml-org/llama.cpp
- Paper de GPTQ (Frantar et al., 2022): https://arxiv.org/abs/2210.17323
- BFCL (Berkeley Function Calling Leaderboard): no disponible en la información proporcionada
- Imagen del repositorio: https://huggingface.co/fraQtl/Qwen3.5-9B-NPU-GGUF/resolve/main/Qwen3.5-9B-NPU-GGUF.png
