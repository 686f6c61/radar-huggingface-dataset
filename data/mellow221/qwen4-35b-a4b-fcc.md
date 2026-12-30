# mellow221/Qwen4-35B-A4B-FCC

## Resumen

`mellow221/Qwen4-35B-A4B-FCC` es una versión comprimida mediante Fisher Cache Compression (FCC v3.2, Mode B) del modelo MoE `Qwen/Qwen4-35B-A3B` de Qwen. El autor, mellow221, publica un artefacto empaquetado propietario (`.fcc`) de 10,38 GiB y conversores a GGUF para `llama.cpp`, reduciendo un checkpoint original de 113,65 GB en BF16 a una fracción de su tamaño.

El modelo conserva el router reducido a 64 expertos enrutados por capa (más un experto compartido) frente a los 256 originales, con cuantización de `embed_tokens` y `lm_head` sin atar, compresión a 2 bits de la tabla PLE con vocabulario completo de 248.320 identidades y un ajuste QAT de 240 pasos para recuperar fluidez. La arquitectura base combina 40 capas: 30 Gated-DeltaNet y 10 de atención dispersa QSA, con conexiones hiperconectadas de 4 flujos.

Es relevante porque demuestra una técnica de compresión agresiva que mantiene vocabulario completo sin OOV y es ejecutable en `llama.cpp` estándar (con soporte `qwen4exp`), lo que permite desplegar un MoE de 35B en hardware de consumo. El repositorio no tiene descargas ni likes, y la licencia no está declarada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas (30 Gated-DeltaNet + 10 QSA Sparse Full-Attention), 4-stream Hyper-Connections, 64 expertos enrutados + 1 compartido por capa (tzrimado desde 256) |
| Parametros totales | 35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | Aprox. 3B-4B (A3B en el base; A4B en el nombre de este checkpoint, inferido de la nomenclatura) |
| Longitud de contexto | No disponible en la model card; el ejemplo GGUF sugiere ventana de 64k y el comando usa -c 16384/32768 |
| Tipos de cuantizacion | FCC 2-bit (PLE), 2.25-bit (expertos), 3/4-bit (embed_tokens), 4-bit (lm_head); GGUF F16, Q8_0, Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo), `.fcc` (formato propio FCCPackedQwen4MoEV32), GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B` (113,65 GB BF16 en 33 shards), un MoE de 40 capas con arquitectura híbrida: 30 capas de Gated-DeltaNet (atención lineal/recurrente) y 10 de QSA Sparse Full-Attention, más Hyper-Connections de 4 flujos y 256 expertos enrutados con 1 experto compartido por capa. El checkpoint original está tileado.

La compresión FCC v3.2 aplica varias etapas: Stage 0 (SG-MoE Oblique-Fisher Expert Carving) reduce de 256 a 64 expertos enrutados por capa, empaquetados en superbloques Hadamard-64 de 2.25 bits con núcleos Pullback-Fisher INT8 compartidos por capa; Stage 1 cuantiza de forma independiente `embed_tokens` (3/4 bits) y `lm_head` (4 bits con parche `Diag(gamma)^{-1}` de rango 64) manteniendo `tie_word_embeddings = false`; y el modo B preserva la tabla PLE de 3-gramas de la capa 1 a 2 bits con stream a GGUF, manteniendo los 248.320 IDs de vocabulario (0% OOV). Se realizó un ajuste QAT de 240 pasos que llevó la KL ponderada de 0,5172 a 0,8324 nats frente al profesor con PLE completo.

## Capacidades

- Generación de texto y código: válido como se ve en el ejemplo de `binary_search` en Python.
- Razonamiento técnico: explicación de conceptos complejos (KV-cache en serving de LLM) en viñetas.
- Soporte de tool calling vía `--jinja` en `llama.cpp` (el base Qwen4 lo soporta; no confirmado explícitamente para el checkpoint comprimido).
- Capacidades multilingües: no disponible.
- Ventana de contexto de 64k (según nombre del GGUF) con uso de `-c 16384` o `32768` en los comandos.
- Modo de pensamiento (thinking): no disponible en la información.
- Visión/audio: no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: desplegar el `.fcc` o el GGUF Q4_K_M en una RTX 4090 aprovechando el offload (`-ngl 99`) para chat interactivo con `llama-cli`.
- Servidor OpenAI-compatible local: lanzar `llama-server` con `--jinja` para integrarlo en aplicaciones que consuman la API de OpenAI sin depender de servicios en la nube.
- Generación de código asistida en IDE: la salida de funciones Python demuestra competencia en tareas de programación, apto para autocompletado y revisión en local sin fuga de datos.
- Exploración de técnicas de compresión: el repositorio sirve como referencia reproducible para investigar Fisher Cache Compression, carving de expertos MoE y QAT de bajo rango.
- Educación y prototipado de serving: los ejemplos sobre KV-cache y el servidor HTTP permiten demostrar conceptos de despliegue de LLM en equipos modestos.
- Investigación sobre eficiencia de MoE: analizar la degradación KL (0,5172 → 0,8324 nats) tras comprimir de 256 a 64 expertos y conservar el vocabulario completo sin OOV.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas de la etapa QAT: la divergencia KL ponderada frente al profesor con PLE completo pasa de 0,5172 a 0,8324 nats tras 240 pasos, y la tasa de OOV es del 0,000 % con los 248.320 tokens de vocabulario conservados.

## Requisitos de hardware

- VRAM estimada: el `.fcc` ocupa 10,38 GiB (10630,4 MiB); un GGUF Q4_K_M de 64k debería rondar ~10-12 GiB, aunque el dato exacto del GGUF no está disponible.
- GPU recomendadas: H100 o A100 para throughput alto con offload completo; RTX 4090 (24 GB) permite el `.fcc` o Q4_K_M con margen.
- GPU de consumo: previsiblemente cabe en RTX 3090/4090 (24 GB) y en tarjetas de 12-16 GB con offload parcial; la model card no confirma cifras exactas.
- Despliegue: `llama.cpp` estándar con soporte `qwen4exp` (PR #27742 / #27880), vía `llama-cli` y `llama-server`; no se documentan vLLM, Ollama ni TGI para el formato `.fcc`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato principal | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A4B-FCC (este) | 35B (act. ~4B) | 64k (según GGUF) | no disponible | `.fcc` + GGUF | Comprimido 113,65 GB → 10,38 GB; 64 expertos/layer |
| Qwen/Qwen4-35B-A3B | 35B (act. ~3B) | no disponible | no disponible | safetensors BF16 | Modelo base sin comprimir; 256 expertos/layer |
| Otros MoE de ~35B (p. ej. Mixtral 8x7B) | 46,7B (act. 12,9B) | 32k | Apache 2.0 | safetensors, GGUF | Arquitectura anterior sin atención lineal; referencia de categoría |

La comparativa detallada con modelos de la misma serie no está disponible más allá del modelo base proporcionado.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- La compresión agresiva (2 bits en PLE, 2,25 bits en expertos, 64 expertos en vez de 256) introduce pérdida de calidad medida solo por KL frente al profesor, sin benchmarks públicos de tareas.
- El ejemplo de salida del prompt sobre KV-cache contiene afirmaciones incorrectas (crecimiento "exponencial" del KV-cache, "1M×1M → ~4×"), lo que evidencia riesgo de alucinación.
- El uso requiere una build reciente de `llama.cpp` con `qwen4exp`; no hay soporte documentado en otros runtimes.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni evidencia de estabilidad en producción.
- El formato `.fcc` es propietario (FCCPackedQwen4MoEV32 / FCCUniversalEngine); su ecosistema de herramientas es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/mellow221/Qwen4-35B-A4B-FCC
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp (PR #27742 y #27880 para soporte `qwen4exp`)
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
