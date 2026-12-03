# Honkware/Qwen3-14B-MATE-4b

## Resumen

Qwen3-14B-MATE-4b es una cuantización de 4 bits del modelo denso Qwen3-14B de Alibaba Qwen, publicada por Honkware bajo el método propietario MATE (CPTC-TQIR con trellis de 4 bits). Reduce el peso del modelo original de aproximadamente 29 GB en BF16 a 9,26 GB con 4,00 bits por peso, manteniendo el `lm_head`, los embeddings y las capas de normalización en BF16/FP16. El objetivo es permitir el despliegue de un modelo de 14.800 millones de parámetros en GPUs de consumo con 12-16 GB de VRAM a 32K de contexto, gracias también a una caché KV rotada de 4 bits (R4KV) que recorta el coste de memoria de 5,00 GB a 1,40 GB.

El modelo conserva la arquitectura transformer densa del Qwen3-14B original, con modo de razonamiento (etiquetas think) y modo directo (`/no_think`), soporte de tool calling y una ventana de contexto nativa de 32.768 tokens. La cuantización declara una degradación mínima de perplejidad sobre wikitext-2 (8,505 frente a 8,451 en BF16, +0,055) y un KLD de 0,0231 con un 94,08% de coincidencia top-1 respecto al modelo de referencia.

Su relevancia actual radica en que combina una calidad cercana al original con un runtime propio (`mate-llm`) que incluye kernels CUDA nativos para Blackwell, Ada/Hopper y Ampere, backend CPU vía Mojo/MAX y un servidor C++20 sin dependencia de Python. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado con trellis CPTC-TQIR de 4 bits |
| Parametros totales | 14,8 mil millones (dense) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantizacion | 4 bits CPTC-TQIR trellis (4,00 bpw); variantes 3b (3,00 bpw) y 2b (2,00 bpw) del mismo autor |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | MATE (libreria `mate`, no safetensors ni GGUF); repo de 18,7 GB |
| Bits por peso | 4,00 |
| Tamano de pesos cuantizados | 9,26 GB |
| Cache KV | 4 bits rotada (R4KV), 1,40 GB a 32K de contexto |
| VRAM minima (32K contexto) | 12-16 GB |
| Precisión selectiva | `lm_head`, embeddings y norms en BF16/FP16; bloques lineales cuantizados |
| Runtime | `mate-llm` (Python), `mate-serve` (C++20), backend CPU Mojo/MAX |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer denso de Qwen3-14B, con atención completa y las innovaciones del modelo original (modo de pensamiento y plantilla de chat con etiquetas think). Sobre esa base, Honkware aplica una cadena de cuantización post-entrenamiento: GPTAQ asimétrico secuencial con LDLQ, una transformada de Hadamard 2D Kronecker (YAQA) para el Hessiano, refinamiento JARQ, plegado Hadamard por cabeza V-O (R2), suavizado AWQ sin pérdida en las MLP y destilación de escala basada puramente en KL. Los bloques lineales usan una transformada FWHT 2D con B=64 y trellis CPTC-TQIR con profundidad 10.

No se especifica en la información disponible el volumen de tokens de entrenamiento del modelo base ni la composición exacta de su dataset; esos datos corresponden a la model card original de Qwen3-14B. La innovación destacable de esta ficha es el par cuantización-runtime: kernels `trellis_gemv_v3` puramente ALU (sin shared memory, con `dp4a`, epílogo `svh` y Stream-K), caché KV rotada de 4 bits, decodificación especulativa configurada automáticamente por `mate run` y un merge de 128 splits para Blackwell. El resultado declarado es una pérdida de calidad de solo +0,055 de perplejidad sobre el modelo en BF16.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento explícito en modo thinking (etiquetas think) y modo directo con `/no_think`.
- Generación de código: el ejemplo de la model card incluye la escritura de un ring buffer lock-free en C++20.
- Tool calling / function calling: `mate serve` parsea de forma nativa las etiquetas de tool call.
- Razonamiento multi-paso y uso como agente, apoyado en el modo thinking y en la ventana de 32K.
- Matemáticas y tareas de razonamiento general heredadas del Qwen3-14B base.
- Servicio compatible con las APIs de OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`).
- Despliegue en GPU NVIDIA (Blackwell, Ada, Hopper, Ampere) y en CPU x86-64/ARM64.
- No dispone de visión ni audio: es un modelo exclusivamente de texto.

## Casos de uso

- Asistencia de código en local: un desarrollador con una RTX 4090 (16 GB o más) puede ejecutar el modelo a 32K de contexto con `mate run` y usarlo para completar, revisar y explicar código sin enviar datos a la nube.
- Atención al cliente automatizada: la ventana de 32K y la caché KV de 4 bits permiten mantener conversaciones multi-turno largas en una sola GPU de 12-16 GB, con el servidor `mate-serve` exponiendo un endpoint compatible con OpenAI.
- Agentes con tool calling: el parseo nativo de etiquetas de tool call en `mate serve` permite integrar el modelo en flujos de agentes que consultan APIs o bases de datos, con el modo thinking para planificación multi-paso.
- Procesamiento de documentos largos en chino e inglés: resumen, extracción y preguntas sobre contratos o informes de hasta 32K tokens, con un coste de memoria de 11,47 GB total (pesos más caché KV).
- Despliegue en entornos con GPU de gama media: la variante 4b cabe en 12 GB a 32K de contexto y las variantes 3b y 2b bajan a 12 GB y 8 GB respectivamente, lo que habilita inferencia de un modelo de 14B en tarjetas consumer.
- Servicio de inferencia de baja latencia sin Python: el runtime `mate-serve` en C++20 con mmap cero-Python, tokenizador BPE/Unigram y HTTP/SSE sobre epoll reduce la sobrecarga del stack para producción en edge o servidores dedicados.
- Investigación sobre cuantización: el repo incluye receta de reproducción y métricas KLD/top-1, útil para estudiar el compromiso entre bpw y calidad en trellis quantization.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas de calidad de cuantización sobre `wikitext-2-raw-v1:test` (seq_len=2048, referencia BF16 con PPL 8,451). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Variante | bpw | Tamano | WT-2 PPL | KLD | Top-1 |
|---|---|---|---|---|---|
| 4b (esta) | 4,00 | 9,26 GB | 8,505 (+0,055) | 0,0231 | 94,08% |
| 3b | 3,00 | 7,72 GB | 8,774 (+0,323) | 0,0826 | 89,34% |
| 2b | 2,00 | 6,19 GB | 10,341 (+1,890) | 0,3490 | 78,33% |

## Requisitos de hardware

- VRAM estimada: 12-16 GB para inferencia a 32K de contexto (9,26 GB de pesos más 1,40 GB de caché KV R4KV; 11,47 GB en total). Con caché KV en FP16 el total sube a 15,06 GB.
- GPU recomendadas: NVIDIA Blackwell (sm_120a), Ada/Hopper (sm_89/sm_90) y Ampere (sm_80/sm_86), todas con kernels CUDA nativos.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más (por ejemplo RTX 4090) a 32K de contexto; en 12 GB con la variante 4b si se ajusta el contexto, y con holgura usando las variantes 3b (12 GB) y 2b (8 GB).
- CPU: soporte x86-64 y ARM64 con AVX-512 VNNI, AVX2 o NEON mediante Mojo 1.2 / MAX 26.7, sin dependencia de `libmax.so`.
- Opciones de despliegue: `mate run` (Python, con configuración automática de compresión KV, offload y decodificación especulativa), servidor `mate-serve` en C++20 con batching (`--max-batch 64`) y paginación KV (`--max-kv-pages 1024`), y API Python `FastDecodeRunner`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bpw | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-14B-MATE-4b | 14,8B dense | 32K | MATE, 4,00 bpw, 9,26 GB | Apache 2.0 | PPL 8,505 (+0,055), top-1 94,08% |
| Qwen3-14B (BF16 original) | 14,8B dense | 32K | safetensors BF16 | Apache 2.0 | Referencia de calidad: PPL 8,451 |
| Qwen3-14B-MATE-3b | 14,8B dense | 32K | MATE, 3,00 bpw, 7,72 GB | Apache 2.0 | PPL 8,774 (+0,323), top-1 89,34% |
| Qwen3-14B-MATE-2b | 14,8B dense | 32K | MATE, 2,00 bpw, 6,19 GB | Apache 2.0 | PPL 10,341 (+1,890), top-1 78,33% |

No se dispone de comparación con cuantizaciones de otros formatos (GGUF, AWQ, GPTQ) en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente al modelo base; la cuantización añade una degradación medible (KLD 0,0231, top-1 94,08%) que puede acumularse en tareas de razonamiento largo.
- En modo thinking, la model card advierte de bucles de repetición si se usa decodificación greedy (`temperature=0.0`); se recomienda temperatura 0,6, top-p 0,95 y top-k 20.
- El formato MATE no es compatible con los ecosistemas estándar (safetensors, GGUF); requiere la librería `mate-llm` o el runtime `mate-serve`, lo que limita la portabilidad frente a vLLM, llama.cpp u Ollama.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo cuantizado en producción.
- El repo ocupa 18,7 GB, más que el tamaño de los pesos (9,26 GB), probablemente por incluir artefactos adicionales; conviene verificar el contenido antes de descargarlo.
- Solo 286 descargas y 0 likes en el momento de la consulta: ecosistema pequeño y poca validación independiente de las métricas declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Honkware/Qwen3-14B-MATE-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio del runtime MATE: https://github.com/Honkware/mate-llm
- Colección de cuantizaciones MATE: https://huggingface.co/collections/Honkware/mate-6b0e3271d4aca4338ff84c57
- Variante 3b: https://huggingface.co/Honkware/Qwen3-14B-MATE-3b
- Variante 2b: https://huggingface.co/Honkware/Qwen3-14B-MATE-2b
