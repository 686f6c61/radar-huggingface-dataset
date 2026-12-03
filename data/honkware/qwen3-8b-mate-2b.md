# Honkware/Qwen3-8B-MATE-2b

## Resumen

Qwen3-8B-MATE-2b es una cuantización de 2 bits del modelo denso Qwen/Qwen3-8B (8.200 millones de parámetros) realizada por Honkware mediante su método propietario CPTC-TQIR, una técnica de cuantización por trellis. El objetivo es reducir el peso del modelo de los aproximadamente 16 GB en BF16 a 4,05 GB manteniendo la mayor parte de la calidad posible, de modo que pueda ejecutarse en GPUs de consumo con tan solo 6 GB de VRAM a una ventana de contexto de 32.768 tokens.

El modelo emplea una receta de precisión mixta selectiva: las capas lineales se cuantizan a 2 bits (2,00 bits por peso), mientras que el `lm_head`, los embeddings y las capas de normalización permanecen en BF16/FP16. Además, incorpora una caché KV rotada de 4 bits (R4KV) que reduce el consumo de memoria de la caché de 4,50 GB a 1,26 GB a 32K de contexto, lo que permite el despliegue en hardware modesto.

Es relevante ahora porque demuestra que la cuantización agresiva a 2 bits con técnicas avanzadas (GPTAQ, JARQ, Hadamard folding, destilación KL) puede hacer viable la inferencia de un modelo de 8B en GPUs de 6-8 GB, aunque con una degradación medible de la perplejidad (+2,287 en WikiText-2) que lo sitúa por debajo de las variantes de 3 y 4 bits del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-8B) |
| Parametros totales | 8.200 millones (8,2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantizacion | 2 bits CPTC-TQIR trellis (2,00 bpw); precision mixta selectiva en lm_head, embeddings y norms (BF16/FP16); caché KV R4KV de 4 bits |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MATE (libreria `mate`), checkpoint de 4,05 GB |
| Tamano del repo | 7,8 GB |
| Metodo de cuantizacion | mate-cptc-tqir (trellis_depth=10, B=64 2D-FWHT) |
| Bits por peso | 2,00 |
| VRAM minima (32K contexto) | 6 GB |

## Arquitectura y entrenamiento

El modelo base, Qwen3-8B, es un transformer denso de 8.200 millones de parámetros con soporte de modo de razonamiento (thinking) y modo directo (non-thinking). Sobre esa base, Honkware aplica una cuantización post-entrenamiento (PTQ) sin reentrenamiento adicional: no se dispone de información sobre datos de entrenamiento, número de tokens ni procesos de RLHF/DPO en la model card proporcionada.

La innovación técnica reside en la receta de cuantización: cuantización trellis CPTC-TQIR con GPTAQ asimétrico secuencial (LDLQ), refinamiento JARQ, plegado Hadamard por cabeza V-O (R2), suavizado AWQ sin pérdida en el MLP y destilación de escala KL pura. Las capas lineales usan `B=64` con transformada 2D-FWHT y trellis de profundidad 10. El runtime implementa un kernel `trellis_gemv_v3` puro en ALU sin SMEM (dp4a + epílogo svh + Stream-K), junto con la caché KV rotada de 4 bits (R4KV) y decodificación especulativa configurable automáticamente por `mate run`.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Razonamiento con modo thinking (etiquetas think) y modo non-thinking (`/no_think`).
- Generación de código (el ejemplo de la model card incluye escribir un ring buffer lock-free en C++20).
- Soporte nativo de tool calling / function calling: `mate serve` parsea etiquetas tool_call de forma nativa.
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base Qwen3-8B.
- Inferencia con contexto largo de hasta 32K tokens gracias a la caché KV comprimida R4KV.
- Despliegue en servidor compatible con las APIs de OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`).

## Casos de uso

- **Asistente de código en estación de trabajo con GPU de 6-8 GB**: el modelo genera código en C++20, Python y otros lenguajes y cabe en GPUs de consumo, permitiendo un asistente local sin dependencia de la nube.
- **Atención al cliente automatizada**: gestiona conversaciones multi-turno con hasta 32K tokens de contexto, suficiente para historiales largos de soporte, y se sirve mediante la API compatible con OpenAI.
- **Agentes con tool calling en producción**: el runtime `mate serve` interpreta etiquetas tool_call de forma nativa, lo que facilita integrar el modelo en pipelines de agentes que invocan funciones externas.
- **Despliegue en hardware embebido o de bajo consumo**: con 6 GB de VRAM mínimos y soporte de CPU x86-64/ARM64 (AVX-512 VNNI, AVX2, NEON), puede ejecutarse en equipos sin GPU dedicada de gama alta.
- **Prototipado rápido de aplicaciones LLM**: el comando `mate run` configura automáticamente compresión KV, offload y decodificación especulativa, reduciendo el tiempo de puesta en marcha.
- **Procesamiento de documentos largos en chino e inglés**: la ventana de 32K permite resumir o extraer información de documentos extensos en ambos idiomas.
- **Servicio de inferencia de alto rendimiento con C++20**: el runtime bare-metal `mate-serve` con mmap sin Python, Jinja2 y HTTP/SSE por epoll permite desplegar en entornos donde no se desea una pila Python.

## Benchmarks y rendimiento

Evaluación de calidad sobre `wikitext-2-raw-v1:test` (seq_len=2048, perplejidad de referencia BF16: 9,570):

| Variante | bpw | Tamano | WT-2 PPL | KLD | Top-1 |
|---|---|---|---|---|---|
| 4b | 4,00 | 5,67 GB | 9,581 (+0,011) | 0,0315 | 93,23% |
| 3b | 3,00 | 4,86 GB | 10,008 (+0,438) | 0,1119 | 87,29% |
| **2b (este)** | 2,00 | 4,05 GB | 11,857 (+2,287) | 0,3980 | 76,91% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM mínima**: 6 GB a 32K de contexto (5,62 GB totales con R4KV: 4,36 GB de pesos + 1,26 GB de caché KV).
- **GPU recomendadas**: NVIDIA Blackwell (sm_120a) con soporte completo de DP4A, PDL, Stream-K y R4KV de 128 splits; Ada/Hopper (sm_89/sm_90) con CUDA-Graph y R4KV; Ampere (sm_80/sm_86) con DP4A GEMV y KV comprimida.
- **GPU de consumo**: cabe en GPUs de 6 GB o más; la variante de 4 bits requiere 8 GB y la de 3 bits 6-8 GB.
- **CPU**: x86-64 y ARM64 con AVX-512 VNNI, AVX2 o NEON mediante Mojo 1.2 / MAX 26.7 ops (`mate/libmate.so`), sin dependencia de `libmax.so`.
- **Opciones de despliegue**: `mate run` (CLI), `mate-serve` (runtime C++20 bare-metal con HTTP/SSE), API Python `FastDecodeRunner`, servidor compatible con OpenAI y Anthropic.
- **Latencia y throughput**: no disponibles en la información proporcionada; la model card indica que la variante 2b ofrece la máxima velocidad de decodificación de la familia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia |
|---|---|---|---|---|---|
| Qwen3-8B-MATE-2b | 8,2B | 32K | 2 bits (2,00 bpw) | 4,05 GB | Apache 2.0 |
| Qwen3-8B-MATE-3b | 8,2B | 32K | 3 bits (3,00 bpw) | 4,86 GB | Apache 2.0 |
| Qwen3-8B-MATE-4b | 8,2B | 32K | 4 bits (4,00 bpw) | 5,67 GB | Apache 2.0 |
| Qwen/Qwen3-8B (BF16) | 8,2B | 32K | Sin cuantizar | ~16 GB | Apache 2.0 |

Las tres variantes MATE comparten el mismo modelo base y contexto; la diferencia principal es el equilibrio entre calidad (PPL, KLD, Top-1) y huella de memoria. No se dispone de comparación con cuantizaciones de otros autores (GGUF, AWQ, GPTQ) en la información proporcionada.

## Limitaciones y advertencias

- **Degradación de calidad notable**: a 2 bits la perplejidad sube 2,287 puntos sobre la referencia BF16 y el Top-1 cae al 76,91%, frente al 93,23% de la variante de 4 bits; para tareas sensibles a la precisión conviene usar las variantes 3b o 4b.
- **Temperatura limitada**: a 2 bits se recomienda mantener la temperatura en 0,6 o inferior (o añadir un filtro `min_p` suave) para suprimir tokens de cola poco probables.
- **Modo thinking**: evitar la decodificación greedy (temperature=0.0) en modo thinking para prevenir bucles de repetición.
- **Idiomas**: solo inglés y chino están declarados; el rendimiento en castellano no está garantizado ni documentado.
- **Riesgo de alucinación**: inherente al modelo base y potencialmente amplificado por la cuantización agresiva; requiere validación en producción.
- **Sesgos**: no se documentan sesgos específicos en la model card; se heredan los del modelo base Qwen3-8B.
- **Licencia**: Apache 2.0, permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-8B.
- **Ecosistema**: requiere la librería `mate` y sus runtimes específicos; no es compatible directamente con vLLM, llama.cpp u Ollama según la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Honkware/Qwen3-8B-MATE-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio MATE: https://github.com/Honkware/mate-llm
- Colección MATE Quants: https://huggingface.co/collections/Honkware/mate-6b0e3271d4aca4338ff84c57
- Variante 4 bits: https://huggingface.co/Honkware/Qwen3-8B-MATE-4b
- Variante 3 bits: https://huggingface.co/Honkware/Qwen3-8B-MATE-3b
