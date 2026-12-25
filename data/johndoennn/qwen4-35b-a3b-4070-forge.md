# JohnDOeNNN/qwen4-35b-a3b-4070-forge

## Resumen

Qwen4-35B-A3B 4070 Forge (V2 On-Policy KL-Healed) es una familia de cuantizaciones GGUF derivadas de Qwen/Qwen4-35B-A3B, publicada por el usuario JohnDOeNNN. El modelo base es un transformer MoE (mixture of experts) de Qwen con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos, segun la nomenclatura A3B. La aportacion de esta ficha no es el modelo base, sino un proceso de poda no uniforme con REAP (router-based expert pruning), destilacion de conocimiento y "sanado" mediante KL on-policy, orientado a ejecutar el modelo en GPU de 8 GB de VRAM (RTX 4070 Laptop) junto a CPUs con AVX-512 (Ryzen 7 7745HX).

El autor publica dos variantes principales: H96-V2-Q3K4K (7,9 GiB, 96 expertos retenidos) y H64-V2-Q3K (5,9 GiB, 64 expertos retenidos), ademas de dos troncos maestros en Q8_0 (16,8 GB y 12,5 GB) para recuantizacion personalizada y matrices de importancia de 80 chunks. Los tensores sensibles no MoE (atencion, SSM, embeddings, salida) se mantienen en Q6_K, y se preserva la cabeza MTP nativa (blk.40) para decodificacion especulativa con llama.cpp.

La relevancia actual reside en que el autor documenta, con correcciones explicitas, que la poda de expertos degrada de forma medible las capacidades de codigo y matematicas frente al modelo sin podar (por ejemplo, HumanEval+ baja de 90,8 % a 81,6 % en H96 y a 70,6 % en H64). El valor practico esta en la velocidad: hasta 209,9 t/s de pico en una RTX 4070 Laptop con 4,9 GB de RAM para H64, a cambio de una perdida de calidad considerable en razonamiento matematico y codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con componentes SSM y MTP nativa (blk.40); poda REAP no uniforme de expertos |
| Parametros totales | 35B en el modelo base Qwen4-35B-A3B (metadatos del Hub: 11.721.312.128 parametros en los pesos publicados) |
| Parametros activos | Aproximadamente 3B (nomenclatura A3B); k=8 expertos activos por token |
| Longitud de contexto | Hasta 32.768 tokens con cache KV q4_0 en la configuracion de referencia del autor |
| Tipos de cuantizacion | Q3_K, Q4_K, Q6_K (tensores sensibles) y Q8_0 (troncos maestros); kernels K-quant nativos para Zen 4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas MoE dispersas, del que esta ficha hereda la estructura. Sobre el se aplica un pipeline propio del autor: seleccion de expertos mediante perfiles de saliencia del router (REAP) en cuatro dominios (codigo, uso de herramientas/agentes, matematicas y prosa), combinacion por consenso no uniforme para obtener mascaras hyb64 y hyb96, destilacion desde un profesor Q8_0 de 256 expertos (top-32 logprobs en cache, teacher_val_ppl = 2.9679) y una fase de sanado KL on-policy (heal_qwen4.py) que ajusta los modelos podados para reducir la divergencia respecto al profesor.

El proceso se ejecuta sobre corpus on-policy generados con build_onpolicy_corpus.py y se apoya en un puente PyTorch-GGUF (qwen4_gguf_bridge.py), un slicer de troncos (slice_qwen4_v2.py) y un selector hibrido (select_hybrid_reap.py). Los tensores sensibles (attn_*, ssm_*, shexp, hc_*, ple_*, nextn.*, output) se congelan en Q6_K para no degradar la atencion ni el flujo residual, mientras que las capas MoE intermedias usan Q3_K o Q4_K segun la variante. Ademas, el modelo requiere el fichero engram n-gram de Qwen4 (Qwen4-35B-A3B-engram-Q8_0.gguf_file) cargado via --ple, y una parcheada de llama.cpp (contra el commit 7a7142b) que soporta conteo de expertos variable por capa.

## Capacidades

- Generacion de texto conversacional en ingles y, presumiblemente, multilenguaje (idiomas no documentados en la ficha).
- Razonamiento con modo "thinking" mediante etiquetas think; el autor evalua con el modo activado y desactivado.
- Generacion de codigo (HumanEval+, MBPP+) y matematicas (GSM8K, MATH-500), con degradacion medible respecto al modelo sin podar.
- Tool calling y function calling, evaluado con BFCL multiple (84,9 % en H96 y 83,4 % en H64 frente a 90,5 % del Q8_0 sin podar).
- Razonamiento multi-paso y uso en flujos agenticos con el formato de plantilla Jinja (--jinja).
- Decodificacion especulativa nativa: MTP (multi-token prediction) y n-gram speculative decoding disponibles en llama.cpp.
- Carga de conocimiento externo via engram n-gram (--ple) y embeddings de contexto largo.
- No se documentan capacidades de vision, audio ni multimodalidad en la informacion disponible.

## Casos de uso

- Asistente de codigo local en portatil con GPU de 8 GB: ejecutar la variante H64-V2-Q3K con llama-server, 32k de contexto y cache KV q4_0 permite autocompletado y refactorizacion con latencias de 63-210 t/s, apto para desarrollo offline sin enviar codigo a la nube.
- Agente de herramientas en escritorio: con tool calling a 63-69 t/s y contexto de 32k tokens, el modelo puede encadenar llamadas a funciones en flujos agenticos basicos (busqueda, calculo, edicion de archivos) siempre que el esquema de herramientas sea simple.
- Prototipado y evaluacion de tecnicas de poda de MoE: el repositorio incluye perfiles REAP, mascaras, caches de destilacion y scripts, lo que lo convierte en una plataforma para reproducir experimentos de poda + destilacion en hardware consumer.
- Recuantizacion personalizada: los troncos maestros Q8_0 (16,8 GB y 12,5 GB) permiten generar variantes Q4_K_M, Q5_K_M u otras para GPU de 12-24 GB con mejor fidelidad que las forjadas.
- Despliegue edge con RAM limitada: H64 consume unos 4,9 GB de RAM y ningun swap, apropiado para mini-PC, NUC con iGPU o portatiles con 16 GB de RAM compartida.
- Investigacion sobre decodificacion especulativa MTP: la cabeza MTP nativa mas n-gram speculative puede servir para estudiar aceleracion en MoE con cuantizacion agresiva.
- Purposes de comparativa de cuantizacion: permite medir el efecto de la poda frente a la cuantizacion (el autor documenta que la perdida en codigo viene de la poda, no del bit-depth).

## Benchmarks y rendimiento

Resultados publicados por el autor el 2026-12-24 con thinking off, generacion greedy y limite de 2.048 tokens salvo indicacion:

| Test | Q8_0 sin podar | H96-V2-Q3K4K | H64-V2-Q3K | UD-Q3_K_XL sin podar |
|---|---:|---:|---:|---:|
| HumanEval+ (163/164) | 90,8 % | 81,6 % | 70,6 % | 91,4 % |
| MBPP+ (200 de 378) | 78,0 % | 67,5 % | 60,0 % | 76,5 % |
| GSM8K (200) | 96,0 % | 88,5 % | 92,0 % | 95,0 % |
| MATH-500 (200) | 94,0 % | 72,5 % | 50,5 % | 92,0 % |
| BFCL multiple (199/200) | 90,5 % | 84,9 % | 83,4 % | 88,4 % |
| HumanEval+ (thinking on, 10.240) | 92,0 % | 74,2 % | 58,9 % | en ejecucion |
| MATH-500 (thinking on, 10.240) | 95,0 % | 81,5 % | 41,5 % | en ejecucion |

Desglose propio del autor sobre HumanEval+ y MBPP+ combinados (363 problemas): Q8_0 304 aciertos, H96 podado sin sanar 261, H96 sanado en 8 bits 269, H96 sanado en 3/4 bits 268. Conclusion explicita: la ganancia del sanado esta dentro del ruido y la perdida en codigo proviene de la poda de expertos, no de la cuantizacion.

Perplejidad de codigo (16 chunks): H96-V2-Q3K4K 3,1643; H64-V2-Q3K 3,4693; troncos Q8_0 sanados 3,1426 y 3,3993.

Rendimiento medido en RTX 4070 Laptop 8 GB + Ryzen 7 7745HX en modo powersave, 32k q4_0 KV cache, ub=512, 8 hilos:

| Configuracion | RAM / Swap | Prosa think (T=1,0) | Codigo frio (T=1,0) | Refactor 1,7k | Tool-call omp | Media 4 tareas | Pico |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline GSQ-RCO-REAP128 (DFlash2) | 7,7 GB / 0 | 21,8 t/s | 26,8 t/s | 47,3 t/s | 16,7 t/s | 28,1 t/s | 47,3 t/s |
| H96-V2-Q3K4K (MTP n=1, ub=16) | 7,0 GB / 0 | 62,6 t/s | 64,3 t/s | 73,5-116,1 t/s | 63,6 t/s | 66,0-73,9 t/s | 116,1 t/s |
| H64-V2-Q3K (MTP n=2, ub=16) | 4,9 GB / 0 | 65,8 t/s | 63,4 t/s | 209,9 t/s | 69,3 t/s | 102,1 t/s | 209,9 t/s |

## Requisitos de hardware

- VRAM: la variante H96 ocupa 5,36 GiB de tensores MoE (7,9 GiB en disco) y requiere unos 4,6-7,0 GB de VRAM/RAM en funcion de --moe-cache-mib; H64 ocupa 3,30 GiB de MoE (5,9 GiB en disco) y unos 4,9 GB de RAM.
- GPU objetivo: RTX 4070 Laptop 8 GB (el autor compensa con -cmoe y --moe-cache-cpu-share 0,99 descargando parte de expertos a CPU); no se prueban A100/H100 ni GPU de escritorio, aunque cabria razonablemente en RTX 4060 Ti 16 GB, RTX 4070 Ti o superiores.
- GPU consumer: si, en cualquier GPU con 8 GB de VRAM o mas, aunque con GPU de 12 GB o superior se puede incrementar --moe-cache-mib y reducir la lanzadera a CPU.
- CPU: Ryzen 7 7745HX con AVX-512 demuestran 63-210 t/s; sin AVX-512 el autor no documenta rendimiento.
- Motor de despliegue: llama.cpp parcheado (commit 7a7142b con soporte de per-layer expert count), llama-server con --jinja, MTP, n-gram speculative y engram n-gram via --ple. Compatible con cualquier frontend OpenAI (endpoints_compatible).
- Latencia/throughput: 62,6-64,3 t/s en generacion continua y 209,9 t/s pico en H64 con MTP n=2; H96 se queda en 116,1 t/s pico.
- Memoria adicional: el KV cache a 32k con q4_0, cache de RAM 0 y una compilacion de llama.cpp con parche, mas el fichero engram Qwen4-35B-A3B-engram-Q8_0.gguf_file (~12-13 GB en disco).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Code/Math | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen4-35B-A3B Q8_0 sin podar | 35B (A3B) | 32k+ | 90,8 % HumanEval+, 94,0 % MATH-500 | Apache 2.0 | HF Qwen |
| Qwen4-35B-A3B UD-Q3_K_XL sin podar | 35B (A3B) | 32k+ | 91,4 % HumanEval+, 92,0 % MATH-500 | Apache 2.0 | HF |
| H96-V2-Q3K4K (esta ficha) | 35B (A3B), poda 96 expertos | 32k | 81,6 % HumanEval+, 72,5 % MATH-500 | Apache 2.0 | 7,9 GiB GGUF |
| H64-V2-Q3K (esta ficha) | 35B (A3B), poda 64 expertos | 32k | 70,6 % HumanEval+, 50,5 % MATH-500 | Apache 2.0 | 5,9 GiB GGUF |
| Baseline GSQ-RCO-REAP128 (del autor) | 35B (A3B), poda 128 expertos | 32k | no disponible en la ficha | Apache 2.0 | 28,1 t/s media |

La comparativa relevante es dentro del mismo modelo base: la variante UD-Q3_K_XL sin podar mantiene 91,4 % en HumanEval+ y 92,0 % en MATH-500 con un tamano manejable, mientras que H96 (7,9 GiB) y H64 (5,9 GiB) sacrifican 9-20 puntos en codigo y 20-43 puntos en matematicas a cambio de 2,5-4 veces mas throughput en una RTX 4070 Laptop. No se han identificado alternativas claras de otros autores con el mismo perfil hardware-matched.

## Limitaciones y advertencias

- Perdida severa de calidad en razonamiento matematico y codigo: H96 cae de 94 % a 72,5 % en MATH-500 y H64 a 50,5 %; la poda es la causa, no la cuantizacion.
- Respuestas que no terminan: en MATH (thinking off), 46 de 200 de H96 y 79 de 200 de H64 agotan el limite de 2.048 tokens; los re-runs con limite ampliado son optimistas segun el propio autor (24 de 26 pasos ocurren antes del limite original).
- Thinking activado degrada los resultados medidos: HumanEval+ H96 pasa de 81,6 % a 74,2 % con thinking on.
- Dependencia de un motor parcheado: hay que recompilar llama.cpp contra 7a7142b aplicando el patch de eval_2026-12-24/engine/; las builds estandar de llama.cpp no cargan los GGUF correctamente.
- Requiere el fichero engram de Qwen4 (--ple); sin el, la carga fallara.
- El autor advierte que la afirmacion inicial de que H96 "empataba con Q8_0 de 38 GB" era incorrecta y provenia de un test de 16 preguntas.
- Idiomas soportados no documentados: la ficha no declara cobertura multilingue verificada; los benchmarks publicados son todos en ingles.
- Sesgos y alucinaciones: no hay evaluacion publicada de sesgos ni de tasas de alucinacion en la informacion disponible; al estar podado frente al original, cabe esperar mayor propension a errores factuales y codigo no ejecutable.
- Licencia Apache 2.0 del modelo base; los pesos derivados declaran la misma licencia, pero el autor no aporta terminos adicionales ni notas sobre redistribucion comercial.
- Estado de evaluacion incompleto: algunos resultados con thinking on para UD-Q3_K_XL seguian en ejecucion en la ultima actualizacion (2026-12-24).

## Enlaces

- Hugging Face: https://huggingface.co/JohnDOeNNN/qwen4-35b-a3b-4070-forge
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ficheros de evaluacion, scripts, perfiles REAP y caches de destilacion: directorios eval_2026-12-24/, reap_profiles/, selections_hyb/, distill_v2/ y scripts/ dentro del repo de Hugging Face.
- Documentacion de llama.cpp: https://github.com/ggml-org/llama.cpp (commit de referencia 7a7142b con el patch de per-layer expert count incluido en eval_2026-12-24/engine/).
