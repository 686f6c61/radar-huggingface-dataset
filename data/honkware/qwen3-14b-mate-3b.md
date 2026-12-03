# Honkware/Qwen3-14B-MATE-3b

## Resumen

Qwen3-14B-MATE-3b es una cuantizacion de 3 bits del modelo denso Qwen3-14B de Alibaba Qwen, publicada por Honkware bajo el metodo propietario MATE (CPTC-TQIR con retícula trellis). El checkpoint reduce los pesos del modelo original de aproximadamente 29,6 GB en BF16 a 7,72 GB, lo que equivale a 3,00 bits por peso, manteniendo el `lm_head`, los embeddings y las capas de normalizacion en BF16/FP16. El objetivo es claro: hacer viable un modelo de 14.800 millones de parametros en GPUs de consumo con 12 GB de VRAM a 32K tokens de contexto, algo imposible con el modelo en precision completa.

La relevancia de esta ficha no esta en la arquitectura base, que es la conocida familia Qwen3, sino en la agresividad y el metodo de compresion. Frente a cuantizaciones GGUF de 4 bits tipicas (Q4_K_M), MATE-3b baja a 3 bits por peso con una perdida medida de perplejidad de +0,323 sobre wikitext-2, y lo combina con una cache KV rotada de 4 bits (R4KV) que reduce el coste de contexto de 5,00 GB a 1,40 GB a 32K tokens. El resultado es un modelo que cabe en una RTX 3060 de 12 GB o en una RTX 4070 con margen para contexto largo.

El ecosistema es, sin embargo, cerrado: requiere la libreria `mate-llm` o el runtime C++ `mate-serve`, no es compatible con llama.cpp, vLLM ni Ollama, y solo declara soporte para ingles y chino. La licencia Apache 2.0 del modelo base se mantiene, pero la practica de despliegue queda atada al toolchain del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizacion CPTC-TQIR trellis |
| Parametros totales | 14,8 mil millones (14.8B dense) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (32K) configurado en el ejemplo de despliegue |
| Tipos de cuantizacion | 3 bits por peso (3.00 bpw), retícula trellis con profundidad 10; capas lineales en trellis, `lm_head`/embeddings/norms en BF16/FP16 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MATE (formato propietario de la libreria `mate-llm`), no safetensors ni GGUF |
| Tamano del checkpoint | 7,72 GB en disco (repo de 15,4 GB) |
| Cache KV | 4-bit rotated KV cache (R4KV) |
| VRAM minima (32K contexto) | 12 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer denso de Qwen3-14B, sin modificaciones estructurales: la cuantizacion no cambia el grafo, solo la representacion numerica de los pesos lineales. MATE aplica una cuantizacion trellis (CPTC-TQIR) con profundidad 10 sobre bloques lineales, precedida de una transformada de Hadamard 2D (2D-FWHT) con tamano de bloque B=64. El pipeline de calibracion combina GPTAQ asimetrico secuencial con LDLQ, una aproximacion de Hessiano 2D Kronecker (YAQA `H_G`), refinamiento JARQ, plegado Hadamard V-O por cabeza (R2), suavizado AWQ sin perdida en las MLP y destilacion de escala puramente KL. Las capas sensibles (embeddings, `lm_head`, normalizaciones) se mantienen en BF16/FP16 para limitar la degradacion.

No hay informacion sobre el dataset de entrenamiento original de Qwen3-14B en la model card proporcionada, ni sobre tokens de preentrenamiento, RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aqui. La innovacion tecnica destacable es doble: por un lado, el kernel `trellis_gemv_v3` sin shared memory, puramente ALU, con `dp4a`, epilogo `svh` y Stream-K, que evita el cuello de botella de memoria de las cuantizaciones de muy baja precision; por otro, la cache KV rotada R4KV con merge de 128 splits en Blackwell, que reduce el coste de contexto de 5,00 GB a 1,40 GB a 32K. El runtime incluye decodificacion especulativa automatica gestionada por `mate run`.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento en modo thinking, activable mediante etiquetas think, con muestreo recomendado de temperatura 0,6, top-p 0,95 y top-k 20.
- Modo no-thinking mediante `/no_think`, orientado a chat general, codigo y llamadas a herramientas, con temperatura 0,7, top-p 0,80 y top-k 20.
- Soporte nativo de tool calling y function calling: `mate serve` parsea etiquetas de llamada a herramienta de forma nativa.
- Razonamiento multi-paso y uso como agente, heredado del modelo base Qwen3.
- Generacion de codigo, incluido codigo de sistemas (el ejemplo de la model card pide un ring buffer lock-free en C++20).
- Capacidades matematicas y de resolucion de problemas, propias de Qwen3-14B.
- Sin capacidades de vision ni audio declaradas.
- Multilingue limitado a ingles y chino segun los metadatos del modelo.

## Casos de uso

- Asistente de codigo en estacion de trabajo con GPU de 12 GB: el checkpoint de 7,72 GB permite cargar el modelo completo en una RTX 3060 o 4070 y generar codigo en C++, Python o Rust sin depender de la nube, con contexto de 32K para proyectos medianos.
- Atencion al cliente automatizada bilingue (ingles/chino): el modelo gestiona conversaciones multi-turno con 32K tokens de contexto y una cache KV de solo 1,40 GB, lo que deja espacio para historial largo en una unica GPU.
- Agente con tool calling en produccion: el runtime `mate-serve` expone endpoints compatibles con OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`), de modo que se puede integrar en pipelines existentes que ya usan esos SDK sin reescribir la capa de orquestacion.
- Procesamiento de documentos largos en ingles o chino: informes, contratos o articulos de hasta 32K tokens caben en 12 GB de VRAM, lo que permite resumen y extraccion de entidades en hardware de consumo.
- Despliegue en servidor sin Python: el runtime C++20 `mate-serve` con mmap, BPE/Unigram, Jinja2 y HTTP/SSE sobre epoll permite servir el modelo en entornos donde no se quiere instalar un stack de Python, con batching de hasta 64 peticiones y 1024 paginas KV.
- Inferencia en CPU x86-64 o ARM64: la ruta Mojo 1.2 / MAX 26.7 con AVX-512 VNNI, AVX2 o NEON permite ejecutar el modelo sin GPU, util para prototipos o entornos edge donde el rendimiento no es critico.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible para investigadores que quieran medir el impacto de 3 bits frente a 4 y 2 bits del mismo autor sobre una misma base.

## Benchmarks y rendimiento

Los unicos datos publicados son de calidad de cuantizacion sobre `wikitext-2-raw-v1:test` con `seq_len=2048` y referencia BF16 con PPL 8,451. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tarea en la informacion disponible.

| Variante | bpw | Tamano | WT-2 PPL | KLD | Top-1 |
|---|---|---|---|---|---|
| 4b | 4,00 | 9,26 GB | 8,505 (+0,055) | 0,0231 | 94,08% |
| 3b (esta) | 3,00 | 7,72 GB | 8,774 (+0,323) | 0,0826 | 89,34% |
| 2b | 2,00 | 6,19 GB | 10,341 (+1,890) | 0,3490 | 78,33% |

La variante 3b cuadruplica la divergencia KL respecto a 4b (0,0826 frente a 0,0231) y pierde casi cinco puntos de acierto top-1, un coste apreciable pero contenido para 3 bits. La variante 2b se degrada de forma abrupta y no es recomendable para produccion.

## Requisitos de hardware

- VRAM estimada: 12 GB minimos para 32K de contexto con R4KV; el desglose de la model card indica 8,65 GB de pesos cuantizados mas 1,40 GB de cache KV a 32K, total 10,06 GB, con margen para overhead del runtime.
- GPU recomendadas: NVIDIA Blackwell (`sm_120a`) con soporte completo de DP4A, PDL, Stream-K y merge de 128 splits; Ada y Hopper (`sm_89`, `sm_90`) con CUDA-Graph decode y R4KV; Ampere (`sm_80`, `sm_86`) con DP4A GEMV y KV comprimida.
- GPU de consumo: si, cabe en RTX 3060 12 GB, RTX 4070 12 GB y RTX 4070 Ti; en GPUs de 8 GB solo cabe la variante 2b.
- Opciones de despliegue: `mate-llm` (Python, `pip install mate-llm[hf]`), `mate run` con servidor OpenAI/Anthropic, runtime C++20 `mate-serve` con `libmate_runtime.so`, y ruta CPU via Mojo/MAX con `libmate.so`.
- No compatible con vLLM, llama.cpp, Ollama ni TGI: el formato MATE es propietario y requiere el toolchain del autor.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card menciona decodificacion especulativa automatica y batching de hasta 64 peticiones, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen3-14B-MATE-3b | 14,8B denso | 32K | 3,00 bpw, 7,72 GB | Apache 2.0 | mate-llm, mate-serve |
| Qwen3-14B (BF16) | 14,8B denso | 32K | 16 bits, ~29,6 GB | Apache 2.0 | vLLM, TGI, transformers |
| Qwen3-14B-GGUF Q4_K_M | 14,8B denso | 32K | ~4,5 bpw, ~9 GB | Apache 2.0 | llama.cpp, Ollama |
| Qwen3-14B-MATE-4b (mismo autor) | 14,8B denso | 32K | 4,00 bpw, 9,26 GB | Apache 2.0 | mate-llm, mate-serve |

Frente a un GGUF Q4_K_M, MATE-3b ocupa 1,3 GB menos y libera VRAM para contexto, pero pierde interoperabilidad total con el ecosistema llama.cpp. Frente a la variante 4b del mismo autor, gana 1,5 GB a costa de triplicar la divergencia KL. La comparacion con modelos de otros fabricantes de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible: +0,323 de perplejidad y top-1 del 89,34% frente a la referencia BF16, con divergencia KL de 0,0826; aceptable para chat, arriesgado para tareas de precision como matematicas o generacion de codigo critico.
- Ecosistema cerrado: el formato MATE solo lo lee `mate-llm` o `mate-serve`; no hay conversion a GGUF ni soporte en vLLM, lo que limita portabilidad y crea dependencia del mantenimiento del proyecto Honkware.
- Idiomas: solo ingles y chino declarados; el rendimiento en castellano no esta evaluado y probablemente sea inferior al del modelo base en ese idioma.
- Riesgo de alucinacion: inherente a Qwen3-14B y agravado por la cuantizacion de 3 bits, especialmente en modo no-thinking con temperatura alta.
- Modo thinking: la model card advierte explicitamente de no usar decodificacion greedy (temperatura 0,0) en modo thinking para evitar bucles de repeticion.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible; hereda los del modelo base, no auditados aqui.
- Licencia Apache 2.0 permite uso comercial, pero el toolchain `mate-llm` y `mate-serve` tiene su propia licencia y condiciones que no se detallan en la model card.
- Sin garantias de soporte: 294 descargas y 0 likes en el momento de la ficha; proyecto de un unico autor, sin comunidad consolidada.
- VRAM: los 12 GB son para 32K de contexto con R4KV; contextos mayores o batching alto incrementan el consumo y pueden exceder la GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Honkware/Qwen3-14B-MATE-3b
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio MATE: https://github.com/Honkware/mate-llm
- Coleccion MATE Quants: https://huggingface.co/collections/Honkware/mate-6b0e3271d4aca4338ff84c57
- Variante 4b: https://huggingface.co/Honkware/Qwen3-14B-MATE-4b
- Variante 2b: https://huggingface.co/Honkware/Qwen3-14B-MATE-2b
