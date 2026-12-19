# AtomicChat/Qwen4-35B-A3B-GGUF

## Resumen

AtomicChat/Qwen4-35B-A3B-GGUF es la colección de cuantizaciones GGUF publicada por AtomicChat sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer multimodal de tipo Mixture-of-Experts (MoE) con arquitectura Qwen4 y capacidad image-text-to-text. El repositorio ofrece builds de precisión mixta denominados "Atomic Dynamic" (AD), con variantes desde IQ1 hasta Q6, orientadas a ejecución local con llama.cpp.

La versión destacada (15 de diciembre de 2026) elimina la cabeza de predicción multi-token (MTP) especulativa e incluye PLE (tabla de búsqueda n-gram) en un único archivo GGUF, de modo que basta una descarga para generar texto. El autor reporta que, en 87 ventanas de texto multilingüe, cada build NoMTP obtuvo un KLD medio inferior frente a BF16 que su modelo de comparación ligeramente más grande.

Su relevancia radica en que permite ejecutar un MoE multimodal de gran tamaño en hardware de consumo mediante cuantización agresiva, con métricas de fidelidad publicadas (KLD frente a BF16) y compatibilidad con endpoints de la API de Atomic Chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal image-text-to-text |
| Parametros totales | 55.518.065.792 (según metadatos del Hub; el nombre comercial indica 35B) |
| Parametros activos | No disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar en la información) |
| Longitud de contexto | No disponible (el ejemplo de ejecución usa `-c 4096`) |
| Tipos de cuantizacion | GGUF: IQ1, IQ2, 25.49GB, 27.64GB, IQ3, Q4, Q5, Q6 (precisión mixta AD) |
| Idiomas soportados | No disponible (el autor menciona pruebas en 87 ventanas multilingües) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); existe variante MLX 4-bit separada |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts de tipo transformer con capacidad multimodal (pipeline image-text-to-text). Los metadatos del Hub registran 55.518.065.792 parámetros en los pesos completos, aunque el nombre comercial del modelo indica 35B y el sufijo A3B sugiere aproximadamente 3B parámetros activos por token; no se dispone de confirmación oficial de estos datos en la información proporcionada.

Los builds de AtomicChat son cuantizaciones post-entrenamiento con precisión mixta (imatrix) que eliminan la cabeza MTP especulativa en la versión NoMTP e incorporan PLE en un único archivo. El autor reporta pruebas de fidelidad sobre 61 GGUFs de Qwen4-35B-A3B (8 propios, 8 de ISTA-DASLab GSQ-RCO y 45 de 16 publicadores externos): en cada uno de los ocho tamaños de descarga, ningún archivo externo de igual o menor tamaño obtuvo un KLD medio inferior. Los KLD medios frente a BF16 van de 0,216158 (IQ1, 20,355 GB) a 0,026685 (Q6, 48,949 GB). No se detallan datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta `conversational`).
- Procesamiento multimodal image-text-to-text (pipeline declarado).
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: el autor menciona evaluación en 87 ventanas de texto multilingües, sin listado de idiomas.
- Modo thinking: no disponible.
- Compatibilidad con endpoints de la API de Atomic Chat (`endpoints_compatible`).
- Streaming y chat de dos turnos verificados en Linux con H100 y llama.cpp 88405c1.

## Casos de uso

- Ejecución local en estación de trabajo: descargar un único GGUF (por ejemplo AD-Q4-NoMTP, 35,148 GB) y servir con `llama-server --jinja -c 4096 -np 1` para chat local sin dependencia de la nube.
- Asistente multimodal de escritorio: el pipeline image-text-to-text permite consultas sobre imágenes en aplicaciones de escritorio, con cuantización IQ3 o Q4 para ajustar el consumo de memoria.
- Despliegue en Apple Silicon: la variante MLX 4-bit y el backend b13171 de Atomic Chat 2.6.15 permiten inferencia en Mac con memoria unificada.
- Servicio de chat con API compatible: al estar marcado `endpoints_compatible`, puede exponerse tras una API estilo OpenAI para integrarse en aplicaciones existentes.
- Evaluación de cuantizaciones en pipelines de investigación: los ocho niveles AD con KLD medido permiten elegir el punto de equilibrio tamaño/fidelidad para estudios de compresión.
- Prototipado de agentes conversacionales con contexto medio (4K tokens en el ejemplo): adecuado para pruebas de concepto donde el coste de GPU dedicada no está justificado.
- Generación de texto multilingüe: el autor reporta fidelidad medida en ventanas multilingües, útil para aplicaciones con varios idiomas europeos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de cuantización (KLD medio frente a BF16 sobre 87 ventanas multilingües):

| Build | Tamano (GB) | KLD medio ↓ | Referencia emparejada | Δ KLD |
|---|---:|---:|---|---:|
| AD-IQ1-NoMTP | 20,355 | 0,216158 | KarLexAI KLX-IQ1_M | -4,66% |
| AD-IQ2-NoMTP | 23,307 | 0,149704 | unbloat-ai UB-IQ2_XXS | -1,88% |
| AD-25.49GB-NoMTP | 25,493 | 0,120067 | Unsloth UD-IQ2_S | -25,78% |
| AD-27.64GB-NoMTP | 27,639 | 0,103276 | Unsloth UD-Q2_K_XL | -10,71% |
| AD-IQ3-NoMTP | 30,832 | 0,064084 | Xylolabs Q3_K_M | -3,90% |
| AD-Q4-NoMTP | 35,148 | 0,041574 | Xylolabs Q4_K_M | -2,27% |
| AD-Q5-NoMTP | 42,365 | 0,030941 | Xylolabs Q5_K_M | -0,29% |
| AD-Q6-NoMTP | 48,949 | 0,026685 | ggml-org Q8_0 | -2,84% |

## Requisitos de hardware

- VRAM/RAM estimada: el autor advierte que el tamaño del archivo no predice el pico de RAM. Los archivos van de 20,355 GB (IQ1) a 48,949 GB (Q6); el pico real será superior al tamaño del GGUF por la caché KV y buffers.
- GPU recomendadas: H100 probada por el autor para los ocho builds (chat de dos turnos y streaming en Linux). GPU de consumo: no se especifican modelos concretos; con builds IQ2/IQ3 (23–31 GB) es plausible en GPUs de 24–32 GB, sin confirmación del autor.
- Apple Silicon: soportado vía backend b13171 (Atomic Chat 2.6.15) y variante MLX 4-bit; el autor solo probó modelos sintéticos reducidos en macOS.
- Despliegue: llama.cpp (build reciente con pre-tokenizer `qwen4`; el backend b12722 falla al cargar el vocabulario), llama-server, Atomic Chat. vLLM, Ollama y TGI no se mencionan.
- Offload parcial a GPU: probado satisfactoriamente por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtomicChat Qwen4-35B-A3B-GGUF | 55,5B totales (metadatos) | No disponible | KLD 0,027–0,216 según build | Apache 2.0 | GGUF, MLX 4-bit, API |
| ISTA-DASLab GSQ-RCO (Qwen4-35B-A3B) | Mismo base | No disponible | Inferior en KLD a igual tamaño según el autor | No disponible | GGUF |
| Unsloth UD-Q2_K_XL / UD-IQ2_S | Mismo base | No disponible | KLD 0,103–0,120 (referencias del autor) | No disponible | GGUF |
| Xylolabs Q3_K_M / Q4_K_M / Q5_K_M | Mismo base | No disponible | KLD 0,031–0,064 (referencias del autor) | No disponible | GGUF |

No se dispone de comparación con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El backend llama.cpp b12722 falla al cargar el vocabulario; se requiere un build reciente que reconozca el pre-tokenizer `qwen4`.
- Los builds NoMTP omiten la cabeza de predicción multi-token especulativa; para MTP integrado hay que usar las releases anteriores.
- IQ1 es un "research option" según el autor: fidelidad muy baja (KLD 0,216).
- El tamaño del archivo no predice el pico de memoria RAM; planificar margen adicional.
- Las pruebas en macOS se limitaron a modelos sintéticos reducidos, no al modelo completo.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Existe una variante "Uncensored" separada; sus implicaciones de seguridad no se detallan.
- El repositorio ocupa 1.040,8 GB en total por incluir todos los builds; descargar solo el archivo deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-locally
- Variante MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-MLX-AD-4bit
- Variante Uncensored GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Colección Qwen4 de AtomicChat: https://huggingface.co/collections/AtomicChat/qwen-4-35b-a3b-6b1266868eebb7a64cd95391
- API de Qwen4-35B-A3B Uncensored: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Sitio de Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- Commit de llama.cpp probado: https://github.com/ggml-org/llama.cpp/commit/88405c1afe4557e6e90e078650d94d61a3a568aa
