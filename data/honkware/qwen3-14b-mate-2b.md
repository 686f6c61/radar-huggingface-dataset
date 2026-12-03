# Honkware/Qwen3-14B-MATE-2b

## Resumen

Qwen3-14B-MATE-2b es una cuantización de 2 bits del modelo denso Qwen3-14B de Alibaba, publicada por Honkware bajo el método propietario MATE (CPTC-TQIR con cuantización de trellis). El objetivo es claro: comprimir un transformer denso de 14.800 millones de parámetros hasta 6,19 GB de pesos (2,00 bits por peso) para que pueda ejecutarse en GPUs de consumo con 8 GB de VRAM manteniendo una ventana de contexto de 32.000 tokens. El checkpoint se distribuye en formato MATE, un formato propio que requiere la librería `mate-llm`, no es compatible directamente con llama.cpp, vLLM ni Ollama.

La pieza técnica diferenciadora es la combinación de cuantización de pesos en trellis de 2 bits con una caché KV rotada de 4 bits (R4KV), que reduce el coste de la caché de 5,00 GB a 1,40 GB a 32K de contexto. El resultado es un consumo total de 8,61 GB en ese escenario, lo que permite cargar el modelo en tarjetas de 8 GB. A cambio, la degradación de calidad es notable: la perplejidad en wikitext-2 sube de 8,451 (BF16) a 10,341, y el KLD frente a la referencia alcanza 0,3490.

Es relevante ahora porque demuestra que la cuantización extrema (2 bpw) sobre modelos densos de 14B es viable en hardware de gama media, aunque con un coste de fidelidad que lo aleja del uso en tareas de precisión. La licencia Apache 2.0 del modelo base se mantiene, y el autor ofrece variantes de 3 y 4 bits para quienes prioricen calidad sobre huella de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado con CPTC-TQIR trellis |
| Parámetros totales | 14,8B (modelo base Qwen3-14B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (soportado por la runtime MATE) |
| Tipos de cuantización | 2 bits (2,00 bpw) en bloques lineales; `lm_head`, embeddings y norms en BF16/FP16; caché KV en 4 bits (R4KV) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | MATE (formato propietario de Honkware); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen3-14B, un transformer denso de 14.800 millones de parámetros con atención estándar y modo de razonamiento (thinking). Sobre él, Honkware aplica una receta de cuantización post-entrenamiento (PTQ) denominada MATE, basada en cuantización de trellis CPTC-TQIR con profundidad 10. Los bloques lineales usan una transformada 2D-FWHT con `B=64` antes de la cuantización, mientras que `lm_head`, embeddings y capas de normalización se mantienen en BF16/FP16 (precisión mixta selectiva). El pipeline de calidad incluye GPTAQ asimétrico secuencial con LDLQ, YAQA con Kronecker 2D `H_G`, refinamiento JARQ, folding Hadamard V-O por cabeza (`R2`), suavizado AWQ en las MLP y destilación de escala por KL pura.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre el dataset de calibración usado en la cuantización (la model card corta la sección de receta en "sequenti..."). La innovación técnica destacable es el kernel `trellis_gemv_v3`, una implementación puramente ALU sin uso de memoria compartida (zero-SMEM) que combina `dp4a`, epílogo `svh` y Stream-K, junto con la caché KV rotada R4KV de 4 bits y un merge de 128 splits para Blackwell. Hay backends nativos CUDA para Blackwell (`sm_120a`), Ada/Hopper (`sm_89`/`sm_90`) y Ampere (`sm_80`/`sm_86`), además de CPU x86-64/ARM64 vía Mojo 1.2/MAX 26.7 y un runtime C++20 bare-metal (`mate-serve`).

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Modo de razonamiento (thinking) activable mediante etiquetas think, con parámetros de muestreo recomendados distintos (temperatura 0,6, top-p 0,95, top-k 20).
- Modo no-thinking (`/no_think`) para chat general, código y tool calls.
- Soporte de tool calling / function calling: `mate serve` parsea nativamente las etiquetas de tool call.
- Razonamiento multi-paso y uso como agente, heredado de Qwen3-14B.
- Generación de código (el ejemplo de la model card incluye un ring buffer lock-free en C++20).
- Capacidades matemáticas y de razonamiento heredadas del modelo base, aunque degradadas por la cuantización a 2 bits.
- No se documentan capacidades de visión ni audio (Qwen3-14B es solo texto).

## Casos de uso

- Despliegue en GPUs de 8 GB: el caso de uso central. Permite ejecutar un modelo de 14B con 32K de contexto en tarjetas como RTX 3060 Ti, RTX 4060 o RTX 3070, donde un 14B en FP16 no cabría.
- Prototipado y experimentación local: investigadores que quieran probar el comportamiento de Qwen3-14B en su estación de trabajo sin acceso a clústeres, aceptando la pérdida de fidelidad a cambio de la huella reducida.
- Servicio de chat ligero: `mate serve` expone endpoints compatibles con OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`), lo que permite integrarlo como backend en aplicaciones existentes sin reescribir clientes.
- Generación de código asistida en entornos con recursos limitados: el modelo conserva tool calling y modo no-thinking, adecuado para autocompletado y generación de fragmentos, aunque la tasa de acierto top-1 (78,33%) aconseja revisión humana.
- Procesamiento de documentos largos en inglés o chino: la ventana de 32K con caché R4KV permite resumir o extraer información de documentos extensos en una GPU de 8 GB.
- Evaluación de técnicas de cuantización: sirve como referencia práctica para comparar trellis de 2 bits frente a otras aproximaciones (GPTQ, AWQ, GGUF Q2) en términos de perplejidad y KLD.
- Despliegue en CPU x86-64 o ARM64: el backend Mojo/MAX permite ejecutar el modelo sin GPU, útil para entornos edge o servidores sin acelerador.

## Benchmarks y rendimiento

Evaluación de calidad sobre `wikitext-2-raw-v1:test` (`seq_len=2048`, referencia BF16 con PPL 8,451):

| Variante | bpw | Tamaño | WT-2 PPL | KLD | Top-1 |
|---|---|---|---|---|---|
| 4b | 4,00 | 9,26 GB | 8,505 (+0,055) | 0,0231 | 94,08% |
| 3b | 3,00 | 7,72 GB | 8,774 (+0,323) | 0,0826 | 89,34% |
| 2b (este) | 2,00 | 6,19 GB | 10,341 (+1,890) | 0,3490 | 78,33% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM mínima: 8 GB para 32K de contexto (8,61 GB totales con pesos de 7,21 GB y caché R4KV de 1,40 GB).
- Sin compresión de caché (FP16 KV) a 32K: 12,21 GB, lo que exige una GPU de 12-16 GB.
- GPUs recomendadas: cualquier NVIDIA con al menos 8 GB. Backends nativos para Blackwell (`sm_120a`), Ada/Hopper (`sm_89`/`sm_90`) y Ampere (`sm_80`/`sm_86`). Ejemplos: RTX 3060 Ti, RTX 4060, RTX 3070, RTX 4090, A100, H100.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más.
- Opciones de despliegue: `mate-llm` (Python, `pip install mate-llm[hf]`), `mate run` con servidor OpenAI/Anthropic, runtime C++20 `mate-serve` (mmap sin Python, HTTP/SSE con epoll), backend Mojo/MAX para CPU x86-64/ARM64. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El kernel `trellis_gemv_v3` está optimizado para decodificación (GEMV) con Stream-K y merge de 128 splits, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / bpw | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-MATE-2b | 14,8B denso | 32K | MATE, 2,00 bpw | Apache 2.0 | HF + runtime MATE |
| Qwen3-14B-MATE-3b | 14,8B denso | 32K | MATE, 3,00 bpw | Apache 2.0 | HF + runtime MATE |
| Qwen3-14B-MATE-4b | 14,8B denso | 32K | MATE, 4,00 bpw | Apache 2.0 | HF + runtime MATE |
| Qwen3-14B (base) | 14,8B denso | 32K (nativo) | safetensors BF16 | Apache 2.0 | HF, vLLM, llama.cpp |

Frente al base, la variante 2b reduce el tamaño de ~29 GB en BF16 a 6,19 GB, a costa de +1,890 de perplejidad y un top-1 del 78,33%. La variante 4b (9,26 GB) es la opción por defecto recomendada por el autor para GPUs de 16 GB o más, con una degradación mucho menor (+0,055 PPL, 94,08% top-1). No se dispone de comparación con cuantizaciones GGUF Q2_K o IQ2 de la comunidad para el mismo modelo base en la información proporcionada.

## Limitaciones y advertencias

- Degradación de calidad significativa: +1,890 de perplejidad y KLD de 0,3490 frente a la referencia BF16; el top-1 cae al 78,33%, lo que implica que aproximadamente una de cada cinco predicciones de token difiere del modelo original.
- A 2 bits, el autor recomienda mantener la temperatura en 0,6 o inferior (o aplicar un filtro `min_p`) para suprimir tokens de cola poco fiables.
- En modo thinking, evitar la decodificación greedy (temperatura 0,0) para prevenir bucles de repetición.
- Idiomas limitados a inglés y chino; no se garantiza un rendimiento aceptable en castellano ni en otras lenguas.
- Formato propietario MATE: no es compatible con el ecosistema estándar (llama.cpp, vLLM, Ollama, TGI). Requiere la librería `mate-llm` o el runtime `mate-serve`, lo que crea dependencia de un único proveedor.
- Riesgo de alucinación heredado del modelo base, acentuado por la pérdida de fidelidad de la cuantización; no recomendado para tareas de alta precisión (código en producción sin revisión, cálculos críticos, atención al cliente sin supervisión).
- Sesgos: no se documentan sesgos específicos en la model card, pero se heredan los del modelo base Qwen3-14B.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del runtime MATE, que es software separado del checkpoint.
- No se publican cifras de throughput ni latencia, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Honkware/Qwen3-14B-MATE-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio MATE: https://github.com/Honkware/mate-llm
- Colección MATE Quants: https://huggingface.co/collections/Honkware/mate-6b0e3271d4aca4338ff84c57
- Variante 4b: https://huggingface.co/Honkware/Qwen3-14B-MATE-4b
- Variante 3b: https://huggingface.co/Honkware/Qwen3-14B-MATE-3b
