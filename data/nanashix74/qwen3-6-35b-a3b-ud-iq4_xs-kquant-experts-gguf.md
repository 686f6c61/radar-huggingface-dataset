# nanashix74/Qwen3.6-35B-A3B-UD-IQ4_XS-Kquant-experts-GGUF

## Resumen

Qwen3.6-35B-A3B-UD-IQ4_XS-Kquant-experts-GGUF es una cuantizacion GGUF modificada del modelo Qwen3.6-35B-A3B de Alibaba, publicada por el usuario nanashix74. El modelo base es un transformer de arquitectura Mixture-of-Experts (MoE) con 35.505.251.456 parametros totales, de los cuales solo una fraccion se activa por token (A3B implica aproximadamente 3.000 millones de parametros activos). El checkpoint esta disenado para ejecutarse en llama.cpp con los expertos MoE descargados a memoria del sistema (`--n-cpu-moe`), lo que permite inferencia en GPUs de consumo con poca VRAM.

La modificacion respecto al archivo original de Unsloth `UD-IQ4_XS` afecta unicamente a los tensores de expertos enrutados: los tensores `ffn_gate_exps` y `ffn_up_exps` (78 tensores) se convierten de IQ3_S a Q3_K, y `ffn_down_exps` se convierte a Q4_K. El motivo es que los formatos IQ decodifican mediante tablas de busqueda, lentas en CPUs x86, mientras que los K-quants disponen de kernels AVX2 rapidos, lo cual importa cuando los expertos residen en CPU.

El modelo esta pensado para desarrolladores que quieren ejecutar un MoE de 35B en un portatil con GPU de 8 GB y 24 GB de RAM, con un contexto de hasta 64K tokens y soporte de vision mediante el proyector multimodal. La licencia es Apache 2.0 y el archivo GGUF ocupa 18,51 GB (17,24 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Qwen3.6 (tipo qwen35moe en llama.cpp) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | Aproximadamente 3.000 millones (indicado por el sufijo A3B; cifra exacta no disponible) |
| Longitud de contexto | Hasta 65.536 tokens en la configuracion recomendada por el autor (contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | GGUF UD-IQ4_XS con expertos en K-quant: Q3_K para gate/up, Q4_K para down; KV cache q8_0 en la configuracion recomendada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico `Qwen3.6-35B-A3B-UD-IQ4_XS-q3k-q4kdown.gguf`, 18,51 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.505 millones de parametros totales y aproximadamente 3.000 millones activos por token. Esta cuantizacion conserva intactos todos los tensores del archivo original de Unsloth salvo los expertos enrutados: `ffn_gate_exps` y `ffn_up_exps` pasan de IQ3_S a Q3_K, y `ffn_down_exps` a Q4_K. La cuantizacion se genero con calibracion imatrix (etiqueta `imatrix` en el repositorio).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineamiento. El autor documenta mediciones de calidad de la cuantizacion: frente al archivo original, la variante con K-quants presenta una divergencia KL de 0,046, un 92,5% de coincidencia en el token top-1 y una perplejidad de 4,049 frente a 4,053 del original, medidas con `llama-perplexity` sobre 16x512 tokens de codigo y prosa mezclados.

La innovacion practica del archivo es el uso de decodificacion especulativa MTP (multi-token prediction) con 2-3 tokens de borrador y n-gram drafting, que eleva la velocidad de decodificacion de 31,1 a 42,0 tok/s sin alterar la salida. Tambien se documenta un parche no fusionado de llama.cpp (PR #34600) para balanceo de expertos en CPUs hibridas (P-cores y E-cores), con ganancias del 9% en escritura y del 12% en edicion de codigo.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generacion de codigo, con edicion de archivos de codigo documentada por el autor (hasta 60,9 tok/s en edicion de codigo con la configuracion recomendada).
- Capacidad multimodal de vision mediante el proyector `Qwen3.6-35B-A3B-mmproj-F16.gguf` (0,9 GB, disponible en el repositorio de Unsloth): el autor verifico 6/6 respuestas correctas sobre 3 capturas de pantalla con `--image-max-tokens 512`, en 11-16 s por imagen.
- Contexto largo: la configuracion recomendada soporta 64K tokens con KV cache q8_0 en 8 GB de VRAM.
- Decodificacion especulativa MTP y n-gram drafting integrada en llama.cpp para acelerar la generacion.
- Modo de pensamiento (thinking): no confirmado en la informacion disponible; el modelo base Qwen3.6 podria incluirlo, pero la model card no lo documenta.
- Tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes multi-paso: no documentado explicitamente; la configuracion con dos slots (`-np 2 -kvu`) esta orientada a agentes de codigo con peticiones laterales.

## Casos de uso

- Asistente de programacion en portatil con GPU de 8 GB: el modelo ejecuta edicion de codigo a 60,9 tok/s y escritura a 50,2 tok/s con la configuracion recomendada, gracias a mantener los expertos MoE en RAM y solo las capas densas y la KV cache en VRAM. Es adecuado para desarrolladores sin acceso a GPUs de datacenter.
- Agentes de codigo con peticiones laterales: la configuracion `-np 2 -kvu` con dos slots compartiendo un pool de KV evita que las peticiones secundarias del agente expulsen la conversacion principal de la cache; el autor midio 0,4 s frente a 8,4 s al volver a la conversacion principal.
- Procesamiento de documentos largos: con 64K tokens de contexto y lectura de prompts a 1.287 tok/s (con `-ub 3072` y q8_0 KV), el modelo puede analizar archivos extensos de codigo o documentacion en una sola pasada.
- Analisis de capturas de pantalla y UI: con el proyector de vision y `--image-max-tokens 512`, el modelo responde preguntas sobre imagenes en 11-16 s, util para revision de interfaces o extraccion de informacion de capturas.
- Servidor local de inferencia para equipos pequenos: llama-server con `--jinja` y dos slots permite servir a varios usuarios o procesos en un portatil con 24 GB de RAM, con throughput de lectura superior a 1.200 tok/s.
- Evaluacion y experimentacion con cuantizaciones MoE: el repositorio documenta metodos de medicion (KL divergence, perplejidad, coincidencia top-1) que sirven de referencia para quien quiera comparar tecnicas de cuantizacion de expertos.
- Prototipado de asistentes conversacionales multilingues: aunque los idiomas no estan documentados en la ficha, el modelo base Qwen3.6 esta orientado a uso general; conviene validar el rendimiento en espanol antes de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones de velocidad y calidad de cuantizacion en hardware concreto:

| Metrica | Valor |
|---|---|
| Decodificacion, archivo original (llama-bench tg128) | 21,3 / 18,0 tok/s |
| Decodificacion, solo gate/up en Q3_K | 23,1 / 24,2 tok/s (aproximadamente +20%) |
| Decodificacion, Q3_K gate/up + Q4_K down (este archivo) | 31,1 tok/s |
| Decodificacion con MTP drafting (2 tokens) | 42,0 tok/s |
| Divergencia KL frente al original | 0,046 |
| Coincidencia token top-1 | 92,5% |
| Perplejidad (16x512 tokens, codigo y prosa) | 4,049 frente a 4,053 del original |

Rendimiento por tarea en portatil con RTX 4060 Laptop (8 GB), i7-13650HX, 24 GB DDR5-4800, contexto 64K:

| Configuracion | Escritura | Edicion de codigo | Lectura 12K |
|---|---|---|---|
| Original de Unsloth, valores por defecto | 26,4 tok/s | 26,6 tok/s | 376 tok/s |
| Este archivo (expertos K-quant) | 35,8 tok/s | 36,6 tok/s | 379 tok/s |
| + MTP drafting (2 tokens) | 41,5 tok/s | 49,3 tok/s | 370 tok/s |
| + `-ub 2048 -b 2048`, GPU sampling | 45,5 tok/s | 54,0 tok/s | 980 tok/s |
| + balanceo CPU MoE (PR #34600) | 49,5 tok/s | 60,4 tok/s | 970 tok/s |
| + `-ub 3072 -b 3072`, KV q8_0 | 50,2 tok/s | 60,9 tok/s | 1.224 tok/s |
| + MTP 3 tokens + n-gram drafting | 44,5 tok/s | 75,8 tok/s | 1.200 tok/s |
| + memoria privada (`--load-mode none`) | 50,8 tok/s | 74,5 tok/s | 1.287 tok/s |

## Requisitos de hardware

- VRAM estimada: 8 GB suficientes para el modelo con `-ngl 99 --n-cpu-moe 36`, 64K de contexto y KV cache q8_0; los expertos MoE residen en RAM del sistema. El archivo GGUF ocupa 18,51 GB.
- RAM del sistema: 24 GB documentados por el autor; el proyector de vision anade 0,9 GB.
- GPU recomendadas: RTX 4060 Laptop (8 GB) verificada por el autor; cualquier GPU con 8 GB o mas deberia funcionar con el mismo esquema de offload de expertos. El rendimiento escala con la VRAM disponible porque permite mas capas en GPU.
- CPU: se recomienda CPU con AVX2 para los kernels K-quant; el autor usa un i7-13650HX (6P+8E). En CPUs hibridas, el parche PR #34600 de llama.cpp mejora el balanceo de expertos (no fusionado aun).
- Cabe en GPU de consumo: si, en GPUs de 8 GB o mas con 24 GB de RAM. En Windows es necesario `--load-mode none` para evitar fallos de pagina que ralentizan el trabajo de expertos en CPU aproximadamente 3x.
- Opciones de despliegue: llama.cpp (llama-server, llama-bench, llama-perplexity); LM Studio (el autor advierte que no tiene `--n-cpu-moe` por capas y sera mas lento). vLLM, TGI y Ollama no estan documentados para este archivo.
- Latencia y throughput: 50,8 tok/s en escritura, 74,5 tok/s en edicion de codigo y 1.287 tok/s en lectura de prompts de 12K con la configuracion recomendada; 11-16 s por imagen en vision con 512 tokens de imagen.
- Configuracion recomendada por el autor (8 GB GPU, 24 GB RAM): `llama-server -m Qwen3.6-35B-A3B-UD-IQ4_XS-q3k-q4kdown.gguf -ngl 99 --n-cpu-moe 36 -c 65536 -fa on -ctk q8_0 -ctv q8_0 -ub 3072 -b 3072 -np 2 -kvu --threads 14 --threads-batch 20 --jinja --load-mode none --backend-sampling --cache-ram 0 --spec-type draft-mtp,ngram-mod --spec-draft-n-max 3 --spec-ngram-mod-n-min 4 --spec-ngram-mod-n-max 16 --temp 0.6 --top-p 0.95 --top-k 20 --min-p 0.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este archivo (nanashix74) | 35,5B totales, aprox. 3B activos | 64K en configuracion recomendada | GGUF Q3_K/Q4_K en expertos | Apache 2.0 | Optimizado para offload de expertos en CPU; 50,8 tok/s en escritura en RTX 4060 Laptop |
| unsloth/Qwen3.6-35B-A3B-GGUF (UD-IQ4_XS original) | 35,5B totales, aprox. 3B activos | No disponible | GGUF IQ4_XS | Apache 2.0 | Referencia del autor; 26,4 tok/s en escritura en el mismo hardware, con expertos IQ lentos en CPU |
| Qwen/Qwen3.6-35B-A3B (pesos originales) | 35,5B totales, aprox. 3B activos | No disponible | No disponible (pesos completos) | Apache 2.0 | Modelo base; requiere hardware de mayor capacidad para inferencia en precision completa |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: divergencia KL de 0,046 y 92,5% de coincidencia en el token top-1 frente al archivo original; aceptable para uso general, pero conviene validar en tareas sensibles.
- El rendimiento depende fuertemente de la CPU y la RAM: los expertos se ejecutan en CPU, por lo que una CPU sin AVX2 o con poca RAM degradara drasticamente la velocidad.
- En Windows, el mapeo de memoria por defecto provoca fallos de pagina (25.000-48.000 por segundo) que ralentizan el trabajo de expertos aproximadamente 3x; es obligatorio usar `--load-mode none`.
- El parche de balanceo para CPUs hibridas (PR #34600) no esta fusionado en llama.cpp; sin el, las cifras de rendimiento bajan aproximadamente un 9% en escritura y un 12% en edicion de codigo.
- La cache de prompts por defecto de 8 GB en RAM (`--cache-ram`) puede hacer caer el servidor con 24 GB de RAM y un navegador abierto; el autor recomienda `--cache-ram 0`.
- LM Studio no soporta `--n-cpu-moe` por capas, por lo que el rendimiento sera inferior al de llama-server.
- Los idiomas soportados no estan documentados; no hay garantia de calidad en espanol sin evaluacion previa.
- No hay datos publicados de benchmarks estandar ni de sesgos conocidos; el riesgo de alucinacion es el habitual en modelos de este tamano y no se ha caracterizado.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen3.6 deben verificarse en su repositorio original.
- La cuantizacion es un trabajo de terceros (nanashix74) sin validacion independiente; las mediciones provienen del propio autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nanashix74/Qwen3.6-35B-A3B-UD-IQ4_XS-Kquant-experts-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- GGUF original de Unsloth: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- PR de llama.cpp para balanceo de expertos en CPUs hibridas: https://github.com/ggml-org/llama.cpp/pull/34600
