# Honkware/Qwen3-8B-MATE-4b

## Resumen

Qwen3-8B-MATE-4b es una cuantizacion de 4 bits del modelo denso Qwen3-8B de Alibaba Qwen, publicada por Honkware bajo el metodo propio MATE (CPTC-TQIR con trellis). El objetivo es reducir el peso del checkpoint original de aproximadamente 16 GB en BF16 a 5,67 GB (4,00 bits por peso) manteniendo una calidad muy cercana al modelo de referencia, de forma que un transformer de 8.200 millones de parametros pueda servirse en GPUs de 8 GB de VRAM con una ventana de contexto de 32.000 tokens.

La relevancia de esta ficha no esta en el modelo base, ampliamente conocido, sino en la tecnica de compresion: combina cuantizacion trellis con GPTAQ asimetrico secuencial, refinamiento JARQ, plegado Hadamard por cabeza V-O y una cache KV rotada de 4 bits (R4KV) que reduce el coste de contexto largo de 4,50 GB a 1,26 GB. El resultado declarado es una perplejidad en wikitext-2 de 9,581 frente a 9,570 en BF16, con un KLD de 0,0315 y un 93,23 % de coincidencia top-1.

El modelo conserva la arquitectura, el tokenizador y las capacidades del Qwen3-8B original (razonamiento con modo thinking, generacion de codigo, tool calling, multilingue limitado a ingles y chino), pero requiere el runtime `mate-llm` en lugar de las herramientas habituales de inferencia, ya que el formato de pesos es propietario y no es compatible con llama.cpp, vLLM ni transformers estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), pesos cuantizados con trellis CPTC-TQIR |
| Parametros totales | 8,2 mil millones (dense) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (soportado por el runtime MATE) |
| Tipos de cuantizacion | 4 bits por peso (4,00 bpw), trellis con profundidad 10; variantes 3b y 2b del mismo autor |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario MATE (no safetensors estandar, no GGUF) |
| Tamano del checkpoint | 5,67 GB (repo de 32,8 GB por incluir variantes y artefactos) |
| Cache KV | Rotada de 4 bits (R4KV), 1,26 GB a 32K de contexto |
| Precisión mixta | `lm_head`, embeddings y norms en BF16/FP16; bloques lineales cuantizados |
| Runtime requerido | `mate-llm` (Python) o `mate-serve` (C++20) |
| Backends | CUDA sm_80/86/89/90/120a, CPU x86-64 y ARM64 (AVX-512 VNNI, AVX2, NEON) |

## Arquitectura y entrenamiento

El modelo base Qwen3-8B es un transformer denso decoder-only con 8.200 millones de parametros, entrenado por Alibaba Qwen con un pipeline que incluye preentrenamiento masivo, ajuste supervisado y optimizacion por preferencias, y con soporte nativo de modo thinking mediante etiquetas think y de tool calling. Esta ficha no modifica esa arquitectura: solo sustituye los pesos lineales por representaciones trellis de 4 bits.

La cuantizacion aplicada por Honkware es el punto diferenciador. Emplea CPTC-TQIR (trellis con `trellis_depth=10`), precedido de un GPTAQ asimetrico secuencial basado en LDLQ, un refinamiento JARQ, un plegado Hadamard 2D de Kronecker (`H_G`) mediante YAQA, un plegado Hadamard por cabeza V-O (`R2`) y un suavizado AWQ sin perdida en las capas MLP, cerrando con destilacion de escalas puramente KL. El kernel de inferencia, `trellis_gemv_v3`, funciona sin shared memory usando instrucciones `dp4a` y un epilogo `svh` con Stream-K, y se acompana de una cache KV rotada de 4 bits. No se documentan en la informacion disponible los datos de entrenamiento del modelo base ni el numero de tokens utilizados en el proceso de calibracion de la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento explicito en modo thinking mediante etiquetas think, con muestreo recomendado de temperatura 0,6, top-p 0,95 y top-k 20.
- Modo no-thinking (`/no_think`) para chat general, codigo y llamadas a herramientas, con temperatura 0,7, top-p 0,80 y top-k 20.
- Generacion de codigo en multiples lenguajes, incluyendo ejemplos C++20 en la propia model card.
- Tool calling y function calling: el servidor `mate serve` parsea de forma nativa las etiquetas think y tool_call.
- Razonamiento multi-paso y uso como agente dentro de pipelines con contexto largo de hasta 32K tokens.
- Capacidades matematicas y de razonamiento heredadas del Qwen3-8B original.
- Sin soporte de vision ni audio (el modelo base es solo texto).
- Multilingue limitado: la model card solo declara ingles y chino, aunque el Qwen3 base tiene cobertura mas amplia que la cuantizacion no garantiza preservar.

## Casos de uso

- Asistente conversacional en produccion sobre GPU de gama media: con 8 GB de VRAM y 32K de contexto, el modelo puede gestionar dialogos multi-turno largos en una RTX 3060 Ti o RTX 4060, algo inviable con el checkpoint BF16 de 16 GB.
- Generacion de codigo en pipelines de CI/CD: el soporte nativo de tool calling y el modo no-thinking permiten integrarlo como paso de revision o generacion de parches en flujos automatizados, con el servidor `mate-serve` exponiendo una API compatible con OpenAI y Anthropic.
- Agentes con contexto documental extenso: la cache KV R4KV reduce el coste de memoria a 1,26 GB para 32K tokens, lo que permite inyectar documentacion tecnica o historiales de conversacion largos sin agotar la VRAM.
- Despliegue en CPU x86-64 o ARM64: el backend Mojo/MAX y el runtime C++20 sin Python permiten servir el modelo en servidores sin GPU, util para entornos de desarrollo o edge con AVX-512 VNNI o NEON.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden comparar las variantes 2b, 3b y 4b del mismo autor sobre el mismo modelo base para medir el impacto de bpw en perplejidad, KLD y coincidencia top-1.
- Prototipado rapido con `mate run`: el comando inspecciona GPU y RAM, configura compresion de KV, offload y decodificacion especulativa de forma automatica, lo que reduce el tiempo de puesta en marcha en entornos de investigacion.
- Servicio local con API compatible: al exponer `/v1/chat/completions` y `/v1/messages`, se puede conectar a clientes existentes que esperan OpenAI o Anthropic sin reescribir integraciones.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de calidad de cuantizacion sobre `wikitext-2-raw-v1:test` con `seq_len=2048` y referencia BF16 con perplejidad 9,570.

| Variante | bpw | Tamano | WT-2 PPL | KLD | Top-1 |
|---|---|---|---|---|---|
| 4b (esta) | 4,00 | 5,67 GB | 9,581 (+0,011) | 0,0315 | 93,23 % |
| 3b | 3,00 | 4,86 GB | 10,008 (+0,438) | 0,1119 | 87,29 % |
| 2b | 2,00 | 4,05 GB | 11,857 (+2,287) | 0,3980 | 76,91 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se documentan metricas de latencia o throughput medidas.

## Requisitos de hardware

- VRAM minima: 8 GB para 32K de contexto con la variante 4b, segun el autor.
- Desglose a 32K: 5,72 GB de pesos cuantizados mas 1,26 GB de cache KV R4KV (frente a 4,50 GB en FP16, un ahorro de 3,24 GB).
- GPUs recomendadas: NVIDIA Blackwell (sm_120a) con soporte completo de DP4A, PDL, Stream-K y R4KV de 128 splits; Ada y Hopper (sm_89, sm_90) con CUDA-Graph decode y R4KV; Ampere (sm_80, sm_86) con GEMV DP4A y KV comprimida.
- Cabe en GPUs de consumo: RTX 3060 de 12 GB, RTX 4060 Ti de 8/16 GB, RTX 4070 y superiores; las variantes 3b y 2b reducen el requisito a 6-8 GB y 6 GB respectivamente.
- Despliegue: `mate-llm` (Python, `pip install mate-llm[hf]`), `mate run` para lanzamiento automatico, `mate-serve` como binario C++20 sin Python, y backend Mojo 1.2 / MAX 26.7 para CPU.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato de pesos propietario.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-MATE-4b | 8,2B dense, 4 bpw | 32K | MATE propietario | Apache 2.0 | Requiere runtime `mate-llm`; 8 GB VRAM a 32K |
| Qwen/Qwen3-8B (BF16) | 8,2B dense | 32K (128K nativo segun Qwen3) | safetensors | Apache 2.0 | Referencia de calidad; ~16 GB de pesos, no cabe en 8 GB |
| Qwen3-8B-MATE-3b | 8,2B dense, 3 bpw | 32K | MATE propietario | Apache 2.0 | Menor calidad (PPL 10,008), 6-8 GB VRAM |
| Qwen3-8B-MATE-2b | 8,2B dense, 2 bpw | 32K | MATE propietario | Apache 2.0 | Mayor degradacion (PPL 11,857), 6 GB VRAM |

No se dispone en la informacion proporcionada de comparaciones con cuantizaciones estandar (GPTQ, AWQ, GGUF Q4_K_M) del mismo Qwen3-8B, por lo que no es posible contrastar el KLD de 0,0315 frente a esas alternativas.

## Limitaciones y advertencias

- El formato de pesos es propietario de MATE: no se puede cargar con transformers, llama.cpp, vLLM, Ollama ni TGI, lo que limita la portabilidad y crea dependencia del runtime de Honkware.
- La model card solo declara ingles y chino; el rendimiento en castellano u otros idiomas no esta verificado y puede degradarse respecto al Qwen3-8B original.
- La cuantizacion a 4 bits introduce una degradacion medible: +0,011 de perplejidad, KLD de 0,0315 y un 6,77 % de tokens con top-1 distinto al modelo BF16, lo que puede afectar a tareas sensibles a la precision como matematicas o generacion de codigo complejo.
- En modo thinking se desaconseja el muestreo greedy (temperatura 0,0) por riesgo de bucles de repeticion, segun el propio autor.
- No se documentan sesgos especificos de esta cuantizacion; los sesgos heredados del Qwen3-8B base no estan detallados en la informacion disponible.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- El repo ocupa 32,8 GB pese a que el checkpoint 4b pesa 5,67 GB, probablemente por incluir variantes adicionales y artefactos; conviene descargar solo los ficheros necesarios.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia del runtime `mate-llm` y su licencia deben verificarse por separado antes de desplegar en produccion.
- No hay resultados publicados de benchmarks de tareas ni de latencia, por lo que la idoneidad para produccion debe validarse con pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Honkware/Qwen3-8B-MATE-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del runtime MATE: https://github.com/Honkware/mate-llm
- Coleccion de cuantizaciones MATE: https://huggingface.co/collections/Honkware/mate-6b0e3271d4aca4338ff84c57
- Variante 3b: https://huggingface.co/Honkware/Qwen3-8B-MATE-3b
- Variante 2b: https://huggingface.co/Honkware/Qwen3-8B-MATE-2b
