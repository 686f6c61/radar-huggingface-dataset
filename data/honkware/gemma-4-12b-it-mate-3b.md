# Honkware/gemma-4-12B-it-MATE-3b

## Resumen

gemma-4-12B-it-MATE-3b es una cuantizacion de 3 bits del modelo multimodal google/gemma-4-12B-it, publicada por Honkware bajo el formato propietario MATE (CPTC-TQIR con estructura de trellis). El objetivo es reducir el peso del checkpoint original de 12B parametros hasta 5,88 GB (3,00 bits por peso) manteniendo la torre de vision en BF16, de modo que el modelo completo quepa en una GPU de 12 GB de VRAM con una ventana de contexto de 32K tokens.

El modelo hereda la arquitectura hibrida de atencion de Gemma 4 (combinacion de atencion de ventana deslizante y atencion global) y su caracter multimodal, e incorpora un esquema de compresion de KV cache basado en una cache compacta `k_eq_v` de 640 filas, aliasado de capas compartidas y cuantizacion rotada de 4 bits (R4KV). La decodificacion se acelera con kernels CUDA especificos (`trellis_gemv_v3`) y decodificacion especulativa configurada automaticamente por el runtime.

Es relevante porque demuestra que un modelo de 12B con vision puede desplegarse en hardware de consumo (RTX 4090, 4080 de 12-16 GB) sin renunciar a contexto largo, a costa de una degradacion medible de perplejidad (+0,715 en wikitext-2) y un KLD de 0,1704 respecto al modelo base en BF16. La licencia es Gemma, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion de ventana deslizante y global (Gemma 4), multimodal con torre de vision |
| Parametros totales | 12B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantizacion | MATE 3-bit CPTC-TQIR trellis (3,00 bpw); pesos de texto cuantizados, `lm_head`, embeddings, norms y torre de vision en BF16/FP16 |
| Idiomas soportados | en (segun model card) |
| Licencia | gemma |
| Formato de pesos | MATE (libreria `mate`); repo de 13,1 GB, checkpoint cuantizado de 5,88 GB |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-12B-it es un transformer hibrido que alterna capas de atencion de ventana deslizante con capas de atencion global, e incluye una torre de vision para entrada multimodal. Esta version no reentrena el modelo: aplica un pipeline de cuantizacion post-entrenamiento sobre las proyecciones lineales de texto, manteniendo en BF16/FP16 el `lm_head`, los embeddings, las capas de normalizacion y el codificador visual.

El pipeline de cuantizacion combina GPTAQ asimetrico secuencial con LDLQ, YAQA con aproximacion de Hessiano 2D de Kronecker (`H_G`), refinamiento JARQ, plegado Hadamard por cabeza V-O (`R2`), suavizado AWQ sin perdida en las MLP y destilacion pura de escala por divergencia KL. Las proyecciones de texto usan transformada FWHT 2D con `B=64` y trellis de profundidad 10. En el lado de inferencia, el runtime implementa una KV cache compacta de 640 filas `k_eq_v` con aliasado entre capas de ventana deslizante y globales, cuantizacion rotada R4KV de 4 bits y kernels CUDA graficos (`trellis_gemv_v3`, `t2tc`) para decode.

## Capacidades

- Generacion de texto conversacional con plantilla de chat propia del tokenizer (hereda los defaults de Gemma 4: temperature 1.0, top-p 0.95, top-k 64).
- Razonamiento y respuesta a instrucciones, al ser una variante instruction-tuned del modelo base.
- Capacidades multimodales: la torre de vision se conserva en BF16, por lo que el modelo mantiene entrada de imagenes.
- Contexto largo de hasta 32K tokens con KV cache comprimida.
- Decodificacion especulativa gestionada automaticamente por el runtime `mate`.
- Servidor compatible con las APIs de OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`).
- Ejecucion en CPU x86-64/ARM64 mediante operadores Mojo/MAX, y runtime C++20 sin dependencia de Python (`mate-serve`).
- Capacidades de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en GPU de 12 GB: el checkpoint de 5,88 GB mas la KV cache comprimida permite servir chat multi-turno con 32K de contexto en una RTX 4090 o similar, sin depender de la nube.
- Analisis de documentos largos con imagenes: al conservar la torre de vision en BF16 y soportar 32K tokens, puede procesar informes escaneados o capturas junto con texto extenso en una sola pasada.
- Despliegue en estaciones de trabajo con una sola GPU: el runtime `mate-serve` en C++20 permite servir el modelo con batching (`--max-batch 64`) y paginacion de KV (`--max-kv-pages 1024`) sin stack Python.
- Prototipado de agentes con API compatible OpenAI: al exponer `/v1/chat/completions`, se integra directamente en frameworks que ya hablan ese protocolo, con contexto suficiente para trayectorias multi-paso.
- Evaluacion de tecnicas de cuantizacion extrema: util como referencia practica para comparar 2/3/4 bits sobre el mismo modelo base midiendo PPL, KLD y Top-1.
- Inferencia en CPU para entornos sin GPU: los operadores Mojo/MAX con AVX-512 VNNI, AVX2 y NEON permiten ejecutar el modelo en servidores x86-64 o ARM64, a costa de mayor latencia.
- Generacion de codigo en local: el modelo base instruction-tuned responde a peticiones de codigo (el ejemplo de la model card pide un ring buffer lock-free en C++20), aunque la cuantizacion de 3 bits degrada la fidelidad frente al BF16.

## Benchmarks y rendimiento

Evaluacion de calidad sobre `wikitext-2-raw-v1:test` con `seq_len=2048` y referencia BF16 con PPL 13,295.

| Variante | bpw | Tamano | WT-2 PPL | KLD | Top-1 |
|---|---|---|---|---|---|
| MATE-4b | 4,00 | 7,14 GB | 13,283 (-0,013) | 0,0682 | 90,97% |
| MATE-3b (esta) | 3,00 | 5,88 GB | 14,011 (+0,715) | 0,1704 | 85,79% |
| MATE-2b | 2,00 | 4,61 GB | 18,504 (+5,208) | 0,6316 | 72,47% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM minima: 12 GB para contexto de 32K con esta variante de 3 bits.
- Pesos cuantizados: 6,04 GB incluyendo la torre de vision en BF16.
- GPU recomendadas: NVIDIA Blackwell (`sm_120a`), Ada/Hopper (`sm_89`/`sm_90`) y Ampere (`sm_80`/`sm_86`) con soporte nativo CUDA de los kernels `trellis_gemv_v3`, `r4kv` y `t2tc`.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas (RTX 4090, RTX 4080, RTX 4070 Ti y equivalentes).
- CPU: x86-64 o ARM64 con AVX-512 VNNI, AVX2 o NEON mediante operadores Mojo 1.2 / MAX 26.7.
- Opciones de despliegue: `mate run` (CLI con autoconfiguracion), API Python (`HybridFastDecodeRunner`), servidor HTTP/SSE `mate-serve` en C++20, y endpoints compatibles con OpenAI y Anthropic.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Calidad | Licencia |
|---|---|---|---|---|---|
| gemma-4-12B-it-MATE-3b | 12B | 32K | MATE 3-bit / 5,88 GB | PPL 14,011; KLD 0,1704 | gemma |
| gemma-4-12B-it-MATE-4b | 12B | 32K | MATE 4-bit / 7,14 GB | PPL 13,283; KLD 0,0682 | gemma |
| gemma-4-12B-it-MATE-2b | 12B | 32K | MATE 2-bit / 4,61 GB | PPL 18,504; KLD 0,6316 | gemma |
| google/gemma-4-12B-it (BF16) | 12B | no disponible | BF16 | PPL 13,295 (referencia) | gemma |

Las tres variantes MATE comparten arquitectura, contexto y licencia; la eleccion depende del presupuesto de VRAM y de la tolerancia a la degradacion de calidad. No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de calidad medible: +0,715 de perplejidad y KLD de 0,1704 frente al BF16; el Top-1 cae al 85,79%, lo que puede afectar a tareas sensibles a la fidelidad exacta (codigo, matematicas, extraccion literal).
- Cuantizacion de 3 bits: mayor riesgo de alucinacion y de errores sutiles que en 4 bits, especialmente en generaciones largas.
- Idiomas: la model card declara solo `en`; el rendimiento en castellano u otros idiomas no esta verificado y puede degradarse respecto al modelo base.
- Dependencia de ecosistema propietario: requiere la libreria `mate` y kernels CUDA especificos; no hay pesos en GGUF, safetensors ni integracion con vLLM, llama.cpp, Ollama o TGI.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google para la familia Gemma; conviene revisarlos antes de produccion.
- Contexto maximo de 32K: superarlo no esta soportado por la configuracion de KV cache descrita.
- Modelo base de fecha futura respecto al conocimiento habitual: la informacion disponible no permite verificar detalles adicionales del Gemma 4 original (composicion del dataset, RLHF, etc.).
- Sesgos conocidos: no disponible en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Honkware/gemma-4-12B-it-MATE-3b
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio del runtime MATE: https://github.com/Honkware/mate-llm
- Coleccion de cuantizaciones MATE: https://huggingface.co/collections/Honkware/mate-6b0e3271d4aca4338ff84c57
- Variante 4 bits: https://huggingface.co/Honkware/gemma-4-12B-it-MATE-4b
- Variante 2 bits: https://huggingface.co/Honkware/gemma-4-12B-it-MATE-2b
