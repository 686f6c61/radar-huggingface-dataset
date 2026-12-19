# 1bit-MONSTER/qwen3.5-4b-loom

## Resumen

`1bit-MONSTER/qwen3.5-4b-loom` es un paquete de despliegue para Loom (el runtime de ROCm/hrX) construido sobre el checkpoint GGUF sin modificar `Qwen3.5-4B-Q6_K.gguf` de `unsloth/Qwen3.5-4B-GGUF`, un modelo multimodal de 4 mil millones de parametros de la familia Qwen 3.5. No es un modelo nuevo ni un fine-tuning: el autor empaqueta los pesos originales en formato Loom (programas `.loom` y un `model.json`) junto con una configuracion de decodificacion especulativa (DFlash, profundidad 3) optimizada para AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

La relevancia del paquete es de infraestructura: el autor publica una escalera de cuantizaciones medida con divergencia KL frente a BF16 y elige Q6_K (3,53 GB) como el punto de equilibrio, al superar su umbral del 95 % de coincidencia en el token top-1 (96,814 ± 0,275 %), mientras que Q4_K_XL (93,21 %) queda por debajo. Sobre esa base documenta cifras de rendimiento frente a llama.cpp ROCm en la misma maquina, con mejoras del 27 % al 69 % segun la metrica.

El modelo subyacente es de tipo image-text-to-text (vision + texto), con licencia Apache 2.0 y pensado para ejecucion local en hardware AMD con memoria unificada. El paquete tiene 240 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 4B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los benchmarks miden prompts de hasta 32k tokens |
| Tipos de cuantizacion | Q6_K (paquete actual, 3,53 GB), Q8_0 (4,48 GB), UD-Q4_K_XL (2,91 GB), BF16 de referencia (8,42 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (checkpoint base) empaquetado como paquete Loom (`.loom` + `model.json`) |
| Modelo base | unsloth/Qwen3.5-4B-GGUF (revision `e87f1764`) |
| Decodificacion especulativa | DFlash, profundidad 3 (drafter derivado del mismo checkpoint base) |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no hay datos sobre numero de tokens, composicion del dataset, RLHF, DPO ni innovaciones de atencion. Lo que si documenta es la arquitectura del *paquete de inferencia*: un preset de Loom para `loom-serve` con decodificacion especulativa DFlash a profundidad 3, usando como drafter el mismo checkpoint base (tag `base_model:drafter:unsloth/Qwen3.5-4B-GGUF`), y dos opciones de ejecucion relevantes: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico).

El trabajo tecnico medible del autor es la seleccion de cuantizacion. Con `llama-perplexity --kl-divergence` de un fork propio de llama.cpp (commit `345dbad3c`), en CPU (`-ngl 0 -t 4`), sobre 16 ventanas de 512 tokens de wikitext-2-raw, compara cada cuantizacion contra los logits de `Qwen3.5-4B-BF16.gguf` (PPL 10,9758 ± 0,48056):

| Fichero | Tamano | KLD media vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| BF16 (referencia) | 8,42 GB | 0,0000 | 100,00 % |
| Q6_K (paquete actual) | 3,53 GB | 0,004362 | 96,814 ± 0,275 % |
| Q8_0 | 4,48 GB | 0,0011 | 98,43 ± 0,20 % |
| UD-Q4_K_XL | 2,91 GB | 0,0168 | 93,21 ± 0,39 % (por debajo del umbral) |

La regla de seleccion declarada es elegir la cuantizacion mas pequena que supere el 95 % de coincidencia top-1 con un margen de al menos 1 error estandar; Q6_K lo cumple con 6,6 SE de margen.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions` en el puerto 8080).
- Modo de razonamiento opcional: la peticion de ejemplo usa `chat_template_kwargs` con `enable_thinking: false`, lo que implica que el modelo base soporta etiquetas think y que el preset las desactiva por defecto en la peticion mostrada.
- Capacidades de vision: el pipeline declarado es `image-text-to-text` y el tag `vision` esta presente; el paquete se distribuye con el preset `chat` de Loom.
- Decodificacion especulativa integrada (DFlash, profundidad 3) para acelerar la generacion en un solo flujo.
- Servicio concurrente: los benchmarks miden 4 flujos en paralelo con agregado de tokens por segundo.
- Procesamiento de prompts largos: se miden prefills de 1k, 2k, 8k, 16k y 32k tokens.
- No se documentan tool calling, function calling ni capacidades de agente en la informacion disponible.

## Casos de uso

- Asistente conversacional local en un equipo Strix Halo: con `loom-serve` y el preset `chat`, el modelo atiende peticiones en `http://127.0.0.1:8080/v1/chat/completions` a unos 80 tok/s de decodificacion con drafting activo, suficiente para uso interactivo de un solo usuario sin depender de la nube.
- Procesamiento de documentos largos con vision: el pipeline image-text-to-text permite pasar imagenes y texto; con prefill medido de 2.144 a 2.845 tok/s en documentos de 1k a 32k tokens, es adecuado para resumir o extraer informacion de capturas, PDFs renderizados o informes extensos en local.
- Analisis de imagenes en flujos de trabajo tecnicos: extraccion de datos de diagramas, capturas de pantalla o fotos de documentacion, usando el mismo endpoint compatible con OpenAI desde scripts o herramientas existentes.
- Inferencia por lotes en un solo nodo con memoria unificada: los 4 flujos concurrentes medidos (216,3 tok/s agregados en Loom) permiten servir a varios usuarios o procesos internos sobre una unica GPU integrada.
- Evaluacion de cuantizaciones y reproducibilidad: el paquete incluye hashes sha256, la receta exacta de medicion de KLD y el fork de llama.cpp usado, lo que lo hace util como referencia para validar cuantizaciones en otros modelos de la misma familia.
- Prototipado de pipelines de IA generativa sin GPU dedicada: al ejecutarse sobre AMD Ryzen AI Max+ 395 con ROCm, permite desarrollar y probar aplicaciones multimodales en un portatil o mini-PC con memoria unificada, antes de migrar a hardware de datacenter.
- Benchmarking de motores de inferencia: las cifras comparadas frente a llama.cpp ROCm (`llamacpp-rocm/b1395`) sirven como caso de estudio reproducible para evaluar el impacto de la decodificacion especulativa y la espera activa de GPU.

## Benchmarks y rendimiento

Rendimiento del paquete Q6_K medido con `loom-benchmark perf.py` en un AMD Ryzen AI Max+ 395 (gfx1151), hrx-loom 0.3.0, preset `chat`:

| Paquete | Modo | Decode tok/s (300 tokens) | Decode tok/s tras prompt ~2k (256) | Prefill tok/s (~1k) | Prefill tok/s (~2k) |
|---|---|---|---|---|---|
| Q6_K (este paquete) | drafted (DFlash, depth 3) | 80,26 | 77,96 | 2800,3 | 2812,6 |
| Q6_K (este paquete) | undrafted (draft_depth 0) | 51,47 | 48,88 | 2810,4 | 2864,1 |
| Q8_0 | drafted (DFlash, depth 3) | 75,50 | 69,48 | 2828,9 | 3009,0 |
| Q8_0 | undrafted (draft_depth 0) | 46,37 | 45,31 | 3063,1 | 3128,9 |

Comparativa Loom frente a llama.cpp ROCm `llamacpp-rocm/b1395`, mismo GGUF, misma maquina y mismas peticiones (Loom con DFlash depth 3 en los flujos de 1 stream; llama.cpp sin drafting; 4 flujos con drafting desactivado en ambos):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % de roofline (Loom) |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 61,1 | 92,8 | +52 % | 78,6 | 118 % |
| Decode tok/s, contexto 2k | 54,6 | 89,2 | +63 % | 76,9 | 116 % |
| Decode tok/s, contexto 32k | 45,2 | 61,9 | +37 % | 57,7 | 107 % |
| Prefill tok/s, documento 1k | 1764,1 | 2750,3 | +56 % | 6078,9 | 45 % |
| Prefill tok/s, documento 2k | 1713,3 | 2845,5 | +66 % | 6024,1 | 47 % |
| Prefill tok/s, documento 8k | 1628,7 | 2751,9 | +69 % | 5715,0 | 48 % |
| Prefill tok/s, documento 16k | 1497,7 | 2516,6 | +68 % | 5349,1 | 47 % |
| Prefill tok/s, documento 32k | 1269,9 | 2144,5 | +69 % | 4741,8 | 45 % |
| 4 flujos, decode agregado tok/s | 170,7 | 216,3 | +27 % | 311,1 | 70 % |

Notas de metodologia declaradas por el autor: valores medianos de 1 sesion (4 flujos: mediana de 1); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; argumentos del servidor llama.cpp: `-ngl 99 -cram 0 -c 35024 -kvu -np 4`; los margenes dentro de ±3 % se consideran empate. La fila de "speculative decoding, drafted tokens accepted" aparece sin valores (no medida). Los porcentajes superiores al 100 % de roofline en decode llevan la marca ‡ del autor, que no se explica en el texto disponible.

No hay resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria: el fichero Q6_K ocupa 3,53 GB en disco; el BF16 de referencia ocupa 8,42 GB. Los pesos Q8_0 ocupan 4,48 GB y UD-Q4_K_XL 2,91 GB. No se indica el consumo total de memoria en ejecucion, que incluye KV cache y el pool de Loom.
- GPU recomendada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con ROCm; es la unica plataforma sobre la que el autor publica mediciones.
- Compatibilidad con GPU de consumo: el paquete esta orientado a GPU integradas AMD con memoria unificada; no se documenta soporte para NVIDIA ni para GPUs AMD discretas.
- Opciones de despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve` (`--device=amdgpu://?completion_spin_ns=4294967295`, `--pool_backing=fixed`). El checkpoint base GGUF puede usarse con llama.cpp; la comparativa usa llama.cpp ROCm b1395.
- Latencia y throughput: 80,26 tok/s de decode en prompt corto y 77,96 tok/s tras prompt de ~2k con DFlash depth 3; 51,47 y 48,88 tok/s sin drafting; prefill de 2.800 a 2.865 tok/s en prompts de 1k-2k; 216,3 tok/s agregados con 4 flujos.
- Memoria unificada: al ser Strix Halo una APU, los pesos residen en la memoria del sistema compartida con la CPU; el autor no publica el reparto exacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (Q6_K, este paquete Loom) | 4B | no disponible (medido hasta 32k) | 80,26 tok/s decode, 2.800 tok/s prefill en Strix Halo | Apache 2.0 | Paquete Loom en HF (240 descargas) |
| Qwen3.5-4B (Q8_0, paquete Loom anterior) | 4B | no disponible | 75,50 tok/s decode, 2.829 tok/s prefill; 98,43 % top-1 vs BF16 | Apache 2.0 | Paquete Loom en HF |
| Qwen3.5-4B (Q6_K sobre llama.cpp ROCm) | 4B | no disponible | 61,1 tok/s decode, 1.764 tok/s prefill; sin drafting | Apache 2.0 | GGUF en unsloth/Qwen3.5-4B-GGUF |
| Qwen3.5-4B (UD-Q4_K_XL) | 4B | no disponible | 93,21 % top-1 vs BF16 (por debajo del umbral del autor); sin datos de velocidad | Apache 2.0 | GGUF en unsloth/Qwen3.5-4B-GGUF |

La comparativa relevante es entre cuantizaciones y motores del mismo checkpoint base, no frente a otros modelos de 4B: la model card no incluye comparaciones con modelos de otras familias.

## Limitaciones y advertencias

- El paquete solo esta validado en AMD Ryzen AI Max+ 395 (gfx1151) con ROCm y hrx-loom 0.3.0; no hay datos de funcionamiento en otras GPUs, en CPU ni en entornos sin ROCm.
- La licencia Apache 2.0 del paquete cubre el empaquetado, pero el modelo base Qwen3.5-4B y el checkpoint de unsloth deben verificarse por separado antes de uso comercial.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion del modelo base en esta ficha.
- Las mediciones de rendimiento son medianas de una unica sesion, sin barrido de ajuste; los margenes dentro de ±3 % se consideran empate segun el propio autor.
- La comparativa Loom vs llama.cpp no usa la misma configuracion de drafting en ambos motores (Loom con DFlash depth 3, llama.cpp sin drafting), por lo que la mejora reportada mezcla efecto del motor y efecto de la decodificacion especulativa.
- Los porcentajes superiores al 100 % de roofline en decode estan marcados con ‡ sin explicacion en el texto disponible; conviene tratarlos con cautela.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; en entornos compartidos puede degradar otras cargas.
- La cuantizacion Q6_K pierde un 3,2 % de coincidencia top-1 frente a BF16; para tareas sensibles a la precision puede ser preferible Q8_0 (98,43 %) a costa de 0,95 GB adicionales y menor velocidad.
- No hay informacion sobre tool calling, agentes ni capacidades de razonamiento multi-paso verificadas en este paquete.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.5-4b-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
