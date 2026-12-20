# 1bit-MONSTER/BlackMamba-1.5B-GGUF

## Resumen

BlackMamba-1.5B-GGUF es la conversion a formato GGUF del modelo Zyphra/BlackMamba-1.5B, una arquitectura hibrida que combina capas Mamba (state space models) con mezcla de expertos (MoE). El repositorio lo mantiene el usuario 1bit-MONSTER como parte de su catalogo de conversiones para el motor 1bit, e incluye una implementacion nueva de BlackMamba en un fork de llama.cpp, ya que esta arquitectura no estaba soportada previamente por la herramienta.

El modelo base tiene 1.458.462.072 parametros y esta publicado bajo licencia Apache 2.0. El repositorio ofrece 22 cuantizaciones distintas, desde BF16 (2,72 GiB) hasta IQ1_M (0,66 GiB), con metricas de calidad (KLD, same top-1, PPL) medidas frente a la referencia BF16 sobre wikitext-2. Es relevante para desarrolladores que quieran ejecutar modelos Mamba/MoE en hardware modesto o en el motor 1bit, y destaca por la transparencia de sus mediciones de cuantizacion y por la validacion de 96/96 tokens contra la implementacion PyTorch original de Zyphra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba / MoE (state space + mezcla de expertos) |
| Parametros totales | 1.458.462.072 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XXS, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Zyphra/BlackMamba-1.5B emplea una arquitectura hibrida que combina capas Mamba (state space models con estado recurrente) y capas de mezcla de expertos (MoE). La model card de la conversion documenta varios detalles no evidentes en el `config.json` original: la activacion declarada como `swiglu` es en realidad una erf-GELU con compuerta (`F.gelu`), el router MoE tiene un `Linear` con sesgo, la normalizacion final es una `LayerNorm` con sesgo en lugar de RMSNorm, la clave de embeddings del checkpoint es `embedding.word_embeddings.weight`, y el `config.json` no declara campo `architectures`.

La conversion a GGUF se realizo desde cero con el conversor del fork de llama.cpp del autor (commit `53ddec80`) sobre el checkpoint `116873c0` de Zyphra, y se valido con 96/96 coincidencias de tokens en modo teacher-forced frente a la implementacion PyTorch de referencia (ejecutada en CPU con los kernels Triton/CUDA sustituidos por stubs). Cada cuantizacion se genero desde el BF16 con importance matrix (`llama-quantize --imatrix`, 64 x 512 tokens de calibracion sin solapamiento con el texto de test). No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva mediante arquitectura Mamba/MoE.
- Razonamiento y respuesta a prompts de conocimiento general (validado con prompts de capitales, secuencias numericas y dias de la semana).
- No se documentan capacidades de codigo, matematicas avanzadas, vision ni audio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).
- No se documenta modo thinking ni etiquetas think.
- Ejecucion en el motor 1bit mediante la ruta GGUF de llama.cpp sobre GPU HRX.

## Casos de uso

- Prototipado de arquitecturas Mamba/MoE en local: permite experimentar con un modelo hibrido Mamba+MoE de 1,5B en CPU o GPU consumer sin necesidad de infraestructura de servidor, usando las cuantizaciones Q6_K o Q8_0 para mantener la fidelidad respecto al BF16.
- Evaluacion de cuantizaciones: el repositorio publica KLD, same top-1 y PPL para cada archivo, lo que permite estudiar el impacto de la cuantizacion en un modelo Mamba/MoE concreto y comparar curvas de degradacion frente a transformers clasicos.
- Integracion en el motor 1bit sobre GPU HRX: el modelo esta pensado para ejecutarse en la ruta llama.cpp del motor 1bit en hardware HRX (Strix Halo), con un rendimiento medido de 4.474 tok/s en prefill y 241 tok/s en decode para Q8_0.
- Investigacion sobre state space models: util como banco de pruebas para comparar el comportamiento de capas Mamba frente a atencion clasica en tareas de generacion de texto y perplejidad sobre wikitext-2.
- Despliegue en entornos con memoria muy limitada: las variantes de 2 y 3 bits (0,67-0,84 GiB) permiten ejecutar el modelo en dispositivos con menos de 1 GiB de RAM/VRAM, aceptando una degradacion notable (same top-1 entre 66 % y 85 %).
- Validacion de conversiones GGUF: el repositorio sirve como referencia para verificar que una conversion de una arquitectura no soportada por llama.cpp mantiene coherencia con la implementacion PyTorch original (96/96 tokens teacher-forced).

## Benchmarks y rendimiento

Metricas de cuantizacion medidas el 2026-11-28 con `llama-perplexity --kl-divergence` frente a los logits BF16 sobre wikitext-2 test (16 x 512 tokens), en CPU con llama.cpp `7c4f4885`:

| Archivo | Tamano (GiB) | KLD medio vs BF16 | Same top-1 | PPL |
|---|---|---|---|---|
| BF16 | 2,72 | referencia | - | 18,26 |
| Q8_0 | 1,45 | 0,0049 | 97,5 % | 18,31 |
| Q6_K | 1,34 | 0,0084 | 96,4 % | 18,31 |
| Q5_K_M | 1,04 | 0,0131 | 94,2 % | 18,43 |
| Q5_K_S | 1,02 | 0,0138 | 93,5 % | 18,46 |
| Q4_K_M | 0,95 | 0,0259 | 90,9 % | 18,56 |
| Q4_K_S | 0,91 | 0,0285 | 90,4 % | 18,62 |
| Q4_1 | 0,88 | 0,0339 | 89,7 % | 18,74 |
| Q4_0 | 0,80 | 0,0556 | 86,8 % | 19,07 |
| IQ4_NL | 0,80 | 0,0378 | 89,5 % | 18,88 |
| IQ4_XS | 0,79 | 0,0403 | 89,9 % | 18,84 |
| Q3_K_L | 0,84 | 0,0756 | 85,2 % | 19,49 |
| Q3_K_M | 0,79 | 0,0801 | 84,5 % | 19,52 |
| Q3_K_S | 0,74 | 0,0994 | 82,5 % | 19,82 |
| IQ3_M | 0,77 | 0,0741 | 84,8 % | 19,10 |
| IQ3_S | 0,74 | 0,0801 | 83,3 % | 19,27 |
| IQ3_XXS | 0,72 | 0,1047 | 81,3 % | 19,61 |
| Q2_K | 0,74 | 0,1660 | 78,2 % | 20,56 |
| IQ2_M | 0,70 | 0,2043 | 75,3 % | 21,11 |
| IQ2_S | 0,69 | 0,2851 | 68,9 % | 23,03 |
| IQ2_XXS | 0,67 | 0,3962 | 66,3 % | 25,68 |
| IQ1_M | 0,66 | 0,5726 | 60,0 % | 30,39 |

Rendimiento en GPU (Strix Halo, HRX, `llama-bench -p 512 -n 128 -r 3` sobre Q8_0, medido el 2026-11-27 en AMD Ryzen AI Max+ 395 con Radeon 8060S, build `5776842df`, `--device HRX0 -ngl 99`):

| Test | Resultado |
|---|---|
| Prefill pp512 | 4.474 ± 534 tok/s |
| Decode tg128 | 241 ± 15,4 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 0,66 GiB (IQ1_M) y 2,72 GiB (BF16) solo para los pesos; anadir margen para el contexto y el estado recurrente de Mamba.
- GPU recomendadas: el autor reporta mediciones en AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo) mediante la ruta HRX del motor 1bit. No se documentan mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, dado que el modelo completo en Q8_0 ocupa 1,45 GiB y en Q6_K 1,34 GiB, cualquier GPU con 4 GB o mas de VRAM puede alojarlo con contexto razonable.
- Opciones de despliegue: llama.cpp (fork del autor con soporte BlackMamba), motor 1bit (ruta GGUF sobre llama.cpp), y en general cualquier runtime compatible con GGUF que incorpore la arquitectura BlackMamba. vLLM, Ollama y TGI no estan documentados como soportados.
- Latencia y throughput: 4.474 tok/s de prefill y 241 tok/s de decode para Q8_0 en Strix Halo con HRX. No hay mediciones para el resto de cuantizaciones en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BlackMamba-1.5B-GGUF (este) | 1,46 B | Mamba/MoE hibrida | no disponible | Apache 2.0 | GGUF en Hub, 22 cuantizaciones |
| Zyphra/BlackMamba-1.5B | 1,46 B | Mamba/MoE hibrida | no disponible | Apache 2.0 | pesos originales en Hub |
| Mamba-1.4B (state-spaces) | ~1,4 B | Mamba pura | no disponible | Apache 2.0 | pesos en Hub |
| Qwen2.5-1.5B | 1,54 B | Transformer decoder | 32.768 | Apache 2.0 | safetensors y GGUF |

La comparativa se limita a datos de parametros, arquitectura y licencia; no hay datos de rendimiento comparativo publicados en la informacion disponible.

## Limitaciones y advertencias

- El modelo pierde precision rapidamente al bajar de bits: desde Q5_K_M todas las cuantizaciones quedan por debajo del 95 % de same top-1, y desde Q4_1 el KLD medio supera 0,03. Las variantes de 2 y 3 bits predicen el siguiente token de forma distinta al BF16 entre el 15 % y el 34 % de las veces.
- La cuantizacion IQ1_M no supero la comprobacion de respuestas conocidas y no se publica como valida.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion disponible.
- Idiomas: no se documenta que idiomas soporta el modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; el modelo base es de Zyphra y la conversion es de 1bit-MONSTER.
- Caveats de produccion: la arquitectura BlackMamba solo esta soportada en el fork de llama.cpp del autor y en el motor 1bit; otros runtimes GGUF pueden no cargar el modelo. El `config.json` original no declara `architectures`, lo que puede romper herramientas de carga genericas.
- El repositorio ocupa 21,6 GB por incluir 22 cuantizaciones; en produccion conviene descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/BlackMamba-1.5B-GGUF
- Modelo base: https://huggingface.co/Zyphra/BlackMamba-1.5B
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Catalogo de familias 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#start-here
