# 1bit-MONSTER/minicpm-v-4-loom

## Resumen

MiniCPM-V-4 es un modelo multimodal de la familia MiniCPM desarrollada por OpenBMB, orientado a tareas de vision-lenguaje (comprension de imagenes, OCR, descripcion visual y razonamiento multimodal). Esta ficha concreta no es el checkpoint original, sino un paquete de despliegue para el runtime Loom de AMD (orientado a GPUs integradas Strix Halo) que empaqueta el GGUF oficial `ggml-model-Q4_K_M.gguf` de OpenBMB/MiniCPM-V-4-gguf junto con un `model.json` y programas `.loom` para servirlo mediante `loom-serve`.

El paquete lo publica el usuario 1bit-MONSTER bajo licencia Apache 2.0 y esta pensado para ejecutar el modelo en un AMD Ryzen AI Max+ 395 ("Strix Halo") con el stack ROCm/HRX. Su relevancia practica es que ofrece una via de inferencia medida y reproducible en hardware AMD integrado, con comparativas directas frente a llama.cpp ROCm (hasta +122 % en prefill de 2k tokens y +7 % en decodificacion de prompt corto).

Un aviso importante del propio autor: el paquete se construye sobre la cuantizacion Q4_K_M, que no alcanza el umbral de calidad interno del proyecto (95 % de coincidencia top-1 frente a BF16); la Q4_K_M mide 89,85 %. La Q6_K del mismo repositorio si lo supera (95,37 %) y hay una reconstruccion del paquete en cola.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal vision-lenguaje de la familia MiniCPM-V; el paquete solo documenta el GGUF del tower de texto y el encoder de vision) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks del paquete cubren hasta 16k tokens de documento; 32k aparece como "n/a") |
| Tipos de cuantizacion | Q8_0 (3,83 GB), Q6_K (2,96 GB), Q5_K_M (2,56 GB), Q4_K_M (2,19 GB, el empaquetado en esta ficha), Q3_K_M local (1,79 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado en formato Loom `.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, el numero de parametros ni el proceso de entrenamiento en la informacion proporcionada. El paquete es un envoltorio de despliegue sobre el checkpoint oficial OpenBMB/MiniCPM-V-4-gguf, que combina un tower de texto (lenguaje) y un encoder de vision; el autor indica explicitamente que las metricas de calidad del paquete se miden solo sobre el tower de texto, sin incluir el encoder de vision.

La innovacion tecnica relevante de este paquete no esta en el modelo sino en el runtime: Loom (HRX System de ROCm) con `loom-serve`, que ofrece inferencia optimizada para GPUs AMD Strix Halo, con opciones como espera activa de completions en GPU (`completion_spin_ns`) y pool de memoria fijo (`--pool_backing=fixed`). El autor publica una escalera de cuantizaciones medida con `llama-perplexity --kl-divergence` frente a una referencia BF16 convertida con `convert_hf_to_gguf.py` desde el checkpoint original (`c0d840f2`), sobre 16 ventanas de 512 tokens de wikitext-2 en CPU.

## Capacidades

- Generacion de texto y razonamiento multimodal (el modelo base MiniCPM-V-4 es vision-lenguaje; el paquete sirve el GGUF completo).
- Comprension de imagenes, OCR y descripcion visual (capacidades del modelo base; no verificadas en esta ficha).
- Servido via API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve`.
- Soporte de multiples streams concurrentes (medido con 4 streams: 330,9 tok/s agregados en Loom frente a 259,0 en llama.cpp).
- No se documenta soporte de tool calling, function calling, modo thinking ni agentes multi-paso en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue local en AMD Strix Halo: el paquete esta disenado para ejecutarse en un Ryzen AI Max+ 395 con ROCm, permitiendo servir MiniCPM-V-4 en una GPU integrada sin depender de CUDA ni de GPUs dedicadas de gran VRAM.
- Inferencia de vision-lenguaje en equipo de escritorio: al empaquetar el GGUF multimodal completo, se puede usar para consultas sobre imagenes (OCR, descripcion, preguntas visuales) desde una API local compatible con OpenAI.
- Procesamiento de documentos largos con prefill rapido: Loom logra 2725,1 tok/s de prefill en documentos de 2k tokens (+122 % frente a llama.cpp), lo que resulta adecuado para analizar documentos o capturas extensas con baja latencia de entrada.
- Servicio multi-cliente local: con 4 streams concurrentes y 330,9 tok/s agregados, es viable atender varias peticiones simultaneas en un entorno de desarrollo o laboratorio.
- Evaluacion de cuantizaciones: la escalera Q8_0/Q6_K/Q5_K_M/Q4_K_M/Q3_K_M con KLD y coincidencia top-1 permite elegir el equilibrio calidad/tamano antes de desplegar en produccion (Q6_K supera el umbral del 95 % con 2,96 GB).
- Integracion en pipelines de investigacion sobre runtime Loom: util para comparar el rendimiento de Loom frente a llama.cpp ROCm con el mismo GGUF, misma maquina y mismos prompts, como base para decisiones de infraestructura.

## Benchmarks y rendimiento

Calidad de cuantizacion (referencia BF16 convertida, wikitext-2, 16 x 512 tokens, CPU):

| Fichero | Tamano | KLD medio vs BF16 | Top-1 coincidente |
|---|---|---|---|
| BF16 referencia (convertida) | — | 0,0000 | 100,00 % |
| Q8_0 | 3,83 GB | 0,0013 | 98,09 ± 0,21 % |
| Q6_K | 2,96 GB | 0,0101 | 95,37 ± 0,33 % |
| Q5_K_M | 2,56 GB | 0,0175 | 93,26 ± 0,39 % |
| Q4_K_M (empaquetado) | 2,19 GB | 0,0481 | 89,85 ± 0,47 % |
| Q3_K_M local | 1,79 GB | 0,1187 | 84,39 ± 0,57 % |

Rendimiento Loom vs llama.cpp ROCm (mismo GGUF, misma maquina, mediana de 1 sesion):

| Metrica | llama.cpp | Loom | Margen | Roofline | % roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 87,4 | 93,5 | +7 % | 109,5 | 85 % |
| Decode tok/s, contexto 2k | 75,4 | 79,7 | +6 % | 106,1 | 75 % |
| Prefill tok/s, documento 1k | 1765,5 | 3071,5 | +74 % | 6516,5 | 47 % |
| Prefill tok/s, documento 2k | 1229,5 | 2725,1 | +122 % | 6271,9 | 43 % |
| Prefill tok/s, documento 8k | 1123,8 | 1961,9 | +75 % | 5119,0 | 38 % |
| Prefill tok/s, documento 16k | 801,8 | 1583,6 | +98 % | 4111,3 | 39 % |
| 4 streams, decode agregado | 259,0 | 330,9 | +28 % | 431,7 | 77 % |
| Decodificacion especulativa | n/a | n/a | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,19 GB para los pesos Q4_K_M empaquetados; 2,96 GB si se usa Q6_K; 3,83 GB para Q8_0. Hay que anadir el overhead del pool de memoria fijo y del encoder de vision.
- Hardware objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" con ROCm (GPU integrada); el paquete se genero y midio en esa plataforma.
- GPU consumer: no se documenta compatibilidad con GPUs NVIDIA ni con otras GPUs AMD; el runtime Loom es especifico de ROCm/HRX.
- Opciones de despliegue: `loom-serve` via `hrx-loom[hf]==0.3.0` (flujo documentado); llama.cpp ROCm como alternativa medida en la comparativa.
- Latencia y throughput: 93,5 tok/s de decode en prompt corto y 3071,5 tok/s de prefill en documento de 1k con Loom (espera activa de completions, pool fijo); 330,9 tok/s agregados con 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4-gguf (OpenBMB) | no disponible | no disponible | referencia BF16 PPL 10,7436 en wikitext-2 | Apache 2.0 | Hugging Face (GGUF oficial) |
| Este paquete Loom (Q4_K_M) | no disponible | no disponible | 89,85 % top-1 vs BF16; 93,5 tok/s decode en Strix Halo | Apache 2.0 | Hugging Face (formato Loom) |
| Q6_K del mismo repo | no disponible | no disponible | 95,37 % top-1 vs BF16; 2,96 GB | Apache 2.0 | Hugging Face (GGUF) |

No se dispone de datos de otros modelos de la misma categoria (vision-lenguaje de tamano comparable) en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad por debajo del umbral del proyecto: la cuantizacion Q4_K_M empaquetada mide 89,85 % de coincidencia top-1 frente a BF16, por debajo del 95 % que el autor exige para una cuantizacion publicitada. Para calidad, usar Q6_K (95,37 %) o el checkpoint a precision completa.
- La reconstruccion del paquete sobre Q6_K esta en cola (#3723); la tarjeta cambiara cuando se publique.
- Las metricas de calidad cubren solo el tower de texto; el encoder de vision no forma parte de la evaluacion.
- Plataforma muy especifica: el paquete esta orientado a AMD Strix Halo con ROCm/HRX; no hay evidencia de funcionamiento en CUDA ni en otras GPUs.
- Rendimiento medido con una sola sesion y sin barrido de ajustes; los margenes frente a llama.cpp pueden variar con otra configuracion.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de idioma en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del checkpoint base y del runtime Loom por separado.
- El contexto maximo efectivo no esta documentado; los benchmarks del paquete llegan a 16k y 32k figura como no disponible.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/minicpm-v-4-loom
- Checkpoint base GGUF: https://huggingface.co/OpenBMB/MiniCPM-V-4-gguf
- Checkpoint original: https://huggingface.co/openbmb/MiniCPM-V-4
- Runtime Loom (ROCm/HRX): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
