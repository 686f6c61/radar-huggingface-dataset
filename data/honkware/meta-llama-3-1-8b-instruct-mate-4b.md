# Honkware/Meta-Llama-3.1-8B-Instruct-MATE-4b

## Resumen

Meta-Llama-3.1-8B-Instruct-MATE-4b es una cuantizacion de 4 bits del modelo NousResearch/Meta-Llama-3.1-8B-Instruct, publicada por el usuario Honkware dentro de su coleccion de cuantizaciones MATE. El modelo base es el conocido Llama 3.1 8B Instruct de Meta, un transformer denso de 8.000 millones de parametros con ventana de contexto de 128K tokens, aqui reducido a un checkpoint de 5,33 GB mediante una tecnica propietaria de cuantizacion en rejilla (trellis) denominada CPTC-TQIR.

La propuesta de valor de esta ficha es el ahorro de memoria: con 4,00 bits por peso y una cache KV rotada de 4 bits (R4KV), el autor afirma que el modelo completo con contexto de 32K cabe en una GPU de 8 GB de VRAM. Frente a la alternativa FP16, que requeriria 9,76 GB solo para pesos mas cache KV a 32K, esta version ocupa 6,88 GB en el mismo escenario. Es, por tanto, una opcion pensada para hardware de consumo y para despliegues donde la VRAM es el cuello de botella.

El modelo se distribuye en un formato propio (MATE) que requiere la libreria `mate-llm`, con soporte para runtime en Python, servidor HTTP compatible con las APIs de OpenAI y Anthropic, y un binario C++20 para inferencia sin Python. La licencia es la Llama 3.1 Community License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), cuantizado con trellis CPTC-TQIR |
| Parametros totales | 8.000 millones (8.0B dense) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en la configuracion recomendada (modelo base soporta 128K) |
| Tipos de cuantizacion | 4 bits CPTC-TQIR trellis (4,00 bpw); variantes 3b (3,00 bpw) y 2b (2,00 bpw) del mismo autor |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | MATE (checkpoint propio de la libreria `mate-llm`), no safetensors ni GGUF |
| Tamano del checkpoint | 5,33 GB (pesos cuantizados) |
| Cache KV | 4-bit rotated KV cache (R4KV), 1,12 GB a 32K de contexto |
| Precision mixta | `lm_head`, embeddings y normas en BF16/FP16; bloques lineales en 4 bits |
| Backends soportados | CUDA (Blackwell sm_120a, Ada/Hopper sm_89/sm_90, Ampere sm_80/sm_86), CPU x86-64/ARM64 (AVX-512 VNNI, AVX2, NEON) |
| Libreria | `mate-llm` (Python) y `mate-serve` (C++20) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de la familia Llama 3.1, con 8.000 millones de parametros, atencion por cabezas agrupadas (GQA) y RoPE para codificacion posicional. Sobre esa arquitectura, Honkware aplica una cuantizacion post-entrenamiento (PTQ) en formato trellis denominada CPTC-TQIR, con profundidad de trellis 10 y bloques de 64 elementos transformados mediante 2D-FWHT (Fast Walsh-Hadamard Transform). El pipeline de calibracion combina GPTAQ asimetrico secuencial con LDLQ, refinamiento JARQ, plegado Hadamard por cabeza V-O (R2), suavizado AWQ en las MLP y destilacion de escala por divergencia KL pura.

La model card no detalla el dataset de calibracion ni el numero de tokens empleados en el proceso de cuantizacion. Tampoco se documenta un proceso de RLHF o DPO adicional: las capacidades conversacionales provienen integramente del modelo base NousResearch/Meta-Llama-3.1-8B-Instruct. La innovacion tecnica destacable es el kernel `trellis_gemv_v3`, que opera en ALU pura sin memoria compartida (zero-SMEM) usando instrucciones `dp4a` y un epilogo `svh` con Stream-K, junto con la cache KV rotada de 4 bits que reduce el coste de memoria del contexto largo.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, heredada del modelo Instruct de Llama 3.1.
- Razonamiento general y respuesta a instrucciones siguiendo la plantilla de chat de Llama 3.1.
- Generacion de codigo en multiples lenguajes (el autor incluye ejemplos con C++20 y recomienda temperatura 0,2 para codigo).
- Capacidad matematica y de razonamiento de nivel Llama 3.1 8B Instruct (no se documentan mejoras ni degradaciones especificas).
- Soporte de contexto largo hasta 32K tokens en la configuracion recomendada, con opcion de extenderse si la VRAM lo permite.
- Servidor compatible con las APIs de OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`), lo que facilita la integracion con clientes existentes.
- Decodificacion especulativa configurable automaticamente por `mate run`.
- No se documenta soporte nativo de tool calling, function calling, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente conversacional en GPU de consumo: con 8 GB de VRAM y contexto de 32K, el modelo puede gestionar conversaciones multi-turno en una RTX 3070/4060 Ti o similar, algo invviable con el checkpoint FP16.
- Generacion de codigo en local: el autor proporciona ejemplos de generacion de estructuras C++ (ring buffer lock-free) y recomienda temperatura 0,2 para salidas deterministas; encaja en flujos de autocompletado o generacion de snippets en estaciones de trabajo sin GPU de datacenter.
- Despliegue de bajo coste en servidores con una sola GPU Ampere: el soporte de `sm_80`/`sm_86` con DP4A GEMV permite servir el modelo en A10, A40 o RTX A-series sin necesidad de H100.
- Sustitucion de API en prototipos: al exponer endpoints compatibles con OpenAI y Anthropic, se puede apuntar una aplicacion existente al servidor local cambiando solo la URL base, util para desarrollo y pruebas sin coste por token.
- Procesamiento de documentos largos: la ventana de 32K con cache KV comprimida permite resumir o extraer informacion de contratos, articulos o transcripciones de decenas de paginas en una sola pasada.
- Inferencia en CPU para entornos sin GPU: el backend Mojo/MAX para x86-64 y ARM64 con AVX-512 VNNI o NEON permite ejecutar el modelo en servidores sin acelerador, aunque con latencia mayor.
- Embedding de un asistente en aplicaciones de escritorio: el runtime C++20 `mate-serve` sin dependencia de Python facilita distribuir un binario autonomo con el modelo empaquetado.

## Benchmarks y rendimiento

La model card solo publica metricas de calidad de cuantizacion sobre `wikitext-2-raw-v1:test` (seq_len 2048, referencia BF16 con PPL 7,217). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Variante | bpw | Tamano | WT-2 PPL | KLD | Top-1 |
|---|---|---|---|---|---|
| 4b (esta) | 4,00 | 5,33 GB | 7,378 (+0,161) | 0,0277 | 93,13% |
| 3b | 3,00 | 4,51 GB | 7,894 (+0,677) | 0,1035 | 86,87% |
| 2b | 2,00 | 3,70 GB | 11,002 (+3,784) | 0,4850 | 73,34% |

La variante 4b presenta la menor deriva de perplejidad (+0,161) y la mayor fidelidad Top-1 (93,13%) de la familia, lo que la convierte en la opcion por defecto recomendada por el autor para GPUs de 8 GB o mas.

## Requisitos de hardware

- VRAM minima: 8 GB para contexto de 32K con la variante 4b (pesos 5,76 GB + cache KV R4KV 1,12 GB = 6,88 GB).
- VRAM con cache KV FP16: 9,76 GB a 32K de contexto (5,76 GB de pesos + 4,00 GB de KV).
- GPUs recomendadas: NVIDIA Blackwell (sm_120a), Ada/Hopper (sm_89/sm_90) y Ampere (sm_80/sm_86); el autor documenta rutas nativas CUDA para todas ellas.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4070/4080; en 8 GB (RTX 3070, RTX 4060) solo con la configuracion R4KV y contexto limitado.
- CPU: x86-64 con AVX-512 VNNI o AVX2, y ARM64 con NEON, mediante el backend Mojo 1.2 / MAX 26.7.
- Opciones de despliegue: `mate run` (Python), `mate-serve` (C++20, sin Python), servidor HTTP compatible con OpenAI y Anthropic; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Meta-Llama-3.1-8B-Instruct-MATE-4b | 8B denso | 32K (recomendado) | 4,00 bpw trellis | 5,33 GB | Llama 3.1 | Hugging Face, libreria `mate-llm` |
| Meta-Llama-3.1-8B-Instruct (FP16) | 8B denso | 128K | 16 bits | ~16 GB | Llama 3.1 | Hugging Face, transformers/vLLM |
| Meta-Llama-3.1-8B-Instruct-GGUF (Q4_K_M) | 8B denso | 128K | 4 bits GGUF | ~4,9 GB | Llama 3.1 | Hugging Face, llama.cpp/Ollama |
| Mistral-7B-Instruct-v0.3 (AWQ/GPTQ) | 7B denso | 32K | 4 bits | ~4,5 GB | Apache 2.0 | Hugging Face, vLLM/TGI |

La ventaja principal frente a las alternativas GGUF y AWQ/GPTQ es la cache KV comprimida a 4 bits, que reduce el coste de contexto largo; la desventaja es el ecosistema cerrado de `mate-llm` frente a la compatibilidad universal de llama.cpp o vLLM.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano no esta evaluado y probablemente sea inferior al del modelo base sin cuantizar.
- La cuantizacion a 4 bits introduce una deriva de perplejidad de +0,161 y una fidelidad Top-1 del 93,13%, lo que implica un riesgo no despreciable de degradacion en tareas sensibles a la precision (matematicas, codigo complejo).
- El formato MATE es propietario: no es compatible con safetensors, GGUF, vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y ata el despliegue a la libreria `mate-llm`.
- La libreria `mate-llm` y el runtime C++20 son proyectos de un unico autor (Honkware) con 291 descargas y 0 likes en el momento de la consulta; no hay evidencia de mantenimiento a largo plazo ni auditoria independiente.
- Riesgo de alucinacion heredado del modelo base Llama 3.1 8B Instruct, sin mitigaciones adicionales documentadas.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales, obligacion de atribucion y de nombrar el modelo "Llama 3.1"), ademas de politicas de uso aceptable.
- No se documenta soporte de tool calling ni function calling; si la aplicacion depende de ello, conviene validarlo empiricamente antes de adoptar el modelo.
- La model card no detalla el dataset de calibracion de la cuantizacion, lo que impide evaluar posibles sesgos introducidos en el proceso.
- El contexto recomendado es 32K, no los 128K del modelo base; usar contextos mayores puede exceder la VRAM declarada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Honkware/Meta-Llama-3.1-8B-Instruct-MATE-4b
- Modelo base: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B-Instruct
- Repositorio de la libreria MATE: https://github.com/Honkware/mate-llm
- Coleccion MATE Quants: https://huggingface.co/collections/Honkware/mate-6b0e3271d4aca4338ff84c57
- Variante 3b: https://huggingface.co/Honkware/Meta-Llama-3.1-8B-Instruct-MATE-3b
- Variante 2b: https://huggingface.co/Honkware/Meta-Llama-3.1-8B-Instruct-MATE-2b
