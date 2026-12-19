# aktor-lab/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw

## Resumen

Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw es una cuantizacion en formato ExLlamaV3 (EXL3) a 5 bits por peso (5.0 bpw) del modelo Muse-Glimmer-1.5-30B-assistant, publicado por aktor-lab. No se trata de un modelo generativo completo, sino de un drafter de decodificacion especulativa (DFlash-2) calibrado que se acopla a un modelo objetivo de la misma familia para acelerar la inferencia. El checkpoint ocupa 2.031 GB (1.892 GiB), un 63,4 % menos que el maestro en BF16 (5.544 GB).

El modelo base pertenece a la familia Qwen3 (segun las etiquetas del repositorio) y se distribuye bajo licencia Apache 2.0. La cuantizacion emplea un esquema de enteros uniforme de 5 bits con codebook trellis `mul1`, calibrado con Hessians de activaciones capturadas en el modelo objetivo. Segun la model card, el drafter alcanza una aceptacion media `tau=2.8209` y 138,18 tokens/s, ligeramente por encima del maestro BF16 en aceptacion y con mayor rendimiento que el maestro (119,93 tokens/s).

Su relevancia radica en que ofrece una alternativa de cuantizacion uniforme en enteros para despliegues que prefieren layouts EXL3 puramente enteros, con aceleracion de decodificacion especulativa verificada y sin perdida de paridad greedy frente al drafter BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2 drafter (modelo auxiliar de decodificacion especulativa) sobre familia Qwen3; `block_size=16`, `target_layer_ids=[1, 13, 25, 37, 49]`, `mask_token_id=201818` |
| Parametros totales | 1.015.599.360 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 5.0 bpw, enteros uniformes de 5 bits, codebook trellis `mul1` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), libreria exllamav3 |

## Arquitectura y entrenamiento

El checkpoint es un drafter DFlash-2 (`DFlash2DraftModel`) disenado para decodificacion especulativa junto a un modelo objetivo de la familia Muse-Glimmer-1.5-30B. Opera con bloques de 16 tokens y toma activaciones de cinco capas del objetivo (`target_layer_ids=[1, 13, 25, 37, 49]`), lo que permite predecir varios tokens por paso y validarlos contra el modelo principal. No es un modelo de lenguaje autonomo: su funcion es proponer borradores que el objetivo acepta o rechaza.

La cuantizacion se realizo con ExLlamaV3 v1.7.4 y codebook `mul1`, sobre Hessians de activaciones de 7,70 GB (float64 a fp32 empaquetado) capturadas en 260 filas coherentes de 4K (967.313 tokens de contexto y 4.160 bloques de borrador). Se separaron las entradas solo-bloque de `q_proj` de las entradas contexto+bloque de `k/v_proj`. Se preservaron las 10 `kernel_projections` de convolucion con `-rcp` y se restauro BF16 byte-exacto tras la compilacion. La integridad se verifico en 36/36 lineales EXL3 y 45/45 tensores BF16 (convolucion, selector y normas) con SHA-256, sin NaN ni Inf.

## Capacidades

- Decodificacion especulativa: genera borradores de hasta 16 tokens por bloque para validacion por el modelo objetivo.
- Aceleracion de inferencia: 138,18 tokens/s frente a 84,81 tokens/s del objetivo en batch 1 (1,63x).
- Aceptacion verificada: `tau=2.8209`, con `delta_tau=+0.0085` respecto al maestro BF16.
- Paridad greedy: 26/32 coincidencias identicas con el objetivo en batch 1 sobre 7.481 tokens.
- Integracion con ExLlamaV3 y despliegue orientado a GPU Blackwell y DGX Spark (segun etiquetas).
- No dispone de capacidades generativas propias de chat, razonamiento o codigo: hereda la calidad del modelo objetivo al que acompana.

## Casos de uso

- Servicio de inferencia de baja latencia: acoplar el drafter a Muse-Glimmer-1.5-30B-EXL3-4.0bpw para elevar el throughput de 84,81 a 138,18 tokens/s en batch 1, reduciendo el coste por token en produccion.
- Despliegue en GPU de gama alta con memoria limitada: el checkpoint de 2,031 GB libera VRAM frente al maestro BF16 (5,544 GB) permitiendo cargar el objetivo cuantizado y el drafter en la misma GPU.
- Entornos Blackwell y DGX Spark: la cuantizacion EXL3 con codebook `mul1` esta orientada a estos aceleradores, donde se obtienen los mayores beneficios de throughput.
- Pipelines de generacion de codigo y prosa: la puerta de aceptacion se evaluo con 11 prompts de codigo, 10 de prosa y 11 agenticos, por lo que el drafter es adecuado para cargas mixtas de esos dominios.
- Investigacion en decodificacion especulativa: sirve como referencia reproducible para comparar recetas de cuantizacion de drafters (BF16 frente a 4.0, 5.0 y 6.0 bpw) con metricas de `tau` y tokens/s.
- Despliegues que exigen layouts EXL3 puramente enteros: al ser uniforme en 5 bits, encaja en infraestructuras que no admiten mezclas de bitwidth como la variante 4.0 bpw mixed.

## Benchmarks y rendimiento

Matriz de aceptacion greedy emparejada (32 prompts: 11 codigo, 10 prosa, 11 agenticos; `max_new_tokens=256`), adjunta a Muse-Glimmer-1.5-30B-EXL3-4.0bpw; linea base del objetivo en batch 1: 84,81 tokens/s.

| Drafter | Tamano (GB) | vs BF16 | Receta | `tau` medio | `delta_tau` | Decode t/s | Aceleracion |
|---|---:|---:|---|---:|---:|---:|---:|
| BF16 master | 5,544 | linea base | BF16 sin cuantizar | 2,8124 | 0,0000 | 119,93 | 1,41x |
| 4.0 bpw mixed | 1,708 | -69,2 % | k/v=6, fc+q/o=5, up=4, gate/down=3.5 | 2,8326 | +0,0202 | 139,21 | 1,64x |
| 5.0 bpw (este repo) | 2,031 | -63,4 % | enteros 5 bits EXL3 (`mul1`) | 2,8209 | +0,0085 | 138,18 | 1,63x |
| 6.0 bpw | 2,351 | -57,6 % | enteros 6 bits EXL3 (`mul1`) | 2,8113 | -0,0011 | 134,02 | 1,58x |

La paridad greedy es identica (26/32) entre el maestro BF16 y todos los drafters EXL3 en las mismas seis posiciones de prompt (`first_diff` 41, 60, 103, 162, 197), atribuida a diferencias de redondeo FP16 entre GEMM batch-16 y GEMV batch-1 del objetivo.

## Requisitos de hardware

- VRAM para el drafter: 2,031 GB en disco (1,892 GiB); en memoria de GPU se suma al modelo objetivo.
- VRAM total estimada: el objetivo Muse-Glimmer-1.5-30B en EXL3 4.0 bpw mas el drafter de 5.0 bpw; no se especifica el consumo exacto del objetivo en la informacion disponible.
- GPU recomendadas: RTX PRO 6000 (usada para la calibracion), Blackwell y DGX Spark segun las etiquetas del repositorio.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Despliegue: ExLlamaV3 v1.7.4 (libreria `exllamav3`); no se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Rendimiento: 138,18 tokens/s en decode batch 1 con el objetivo a 4.0 bpw; linea base del objetivo sin drafter 84,81 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (`tau` / t/s) | Licencia | Tamano |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant EXL3 5.0 bpw (este) | 1.015.599.360 | no disponible | 2,8209 / 138,18 | Apache 2.0 | 2,031 GB |
| Muse-Glimmer-1.5-30B-assistant EXL3 4.0 bpw mixed | no disponible | no disponible | 2,8326 / 139,21 | Apache 2.0 | 1,708 GB |
| Muse-Glimmer-1.5-30B-assistant EXL3 6.0 bpw | no disponible | no disponible | 2,8113 / 134,02 | Apache 2.0 | 2,351 GB |
| Muse-Glimmer-1.5-30B-assistant BF16 master | no disponible | no disponible | 2,8124 / 119,93 | Apache 2.0 | 5,544 GB |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un modelo objetivo compatible de la familia Muse-Glimmer-1.5-30B para funcionar; no puede usarse como generador independiente.
- La paridad greedy no es total: 26/32 coincidencias con el objetivo, con diferencias en seis posiciones atribuidas a redondeo FP16 del objetivo.
- No se declaran idiomas soportados ni longitud de contexto en los metadatos; deben consultarse en el modelo base.
- La aceptacion y el throughput se midieron en un entorno concreto (objetivo a 4.0 bpw, batch 1, RTX PRO 6000); el rendimiento puede variar con otro objetivo, lote o hardware.
- El repositorio tiene 12 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es escasa.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base.
- La cuantizacion EXL3 exige ExLlamaV3 v1.7.4 o compatible; no hay pesos GGUF ni safetensors estandar para otros runtimes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Coleccion Muse-Glimmer-1.5-30B EXL3: https://huggingface.co/collections/aktor-lab/muse-glimmer-15-30b-exl3-6b25c3b6fa481a4771dceb0d
- Repositorio GitHub Hyperflare Companion: https://github.com/aktor-lab/Muse-Glimmer-1.5-30B-Hyperflare
- Manifiesto de integridad: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw/blob/main/SHA256SUMS.txt
- Objetivo EXL3 4.0 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-4.0bpw
- Objetivo EXL3 6.0 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-6.0bpw
- Objetivo EXL3 5.0 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-5.0bpw
- Objetivo EXL3 3.5 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-3.5bpw
- Objetivo EXL3 3.0 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-3.0bpw
- Drafter 4.0 bpw mixed: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-assistant-EXL3-4.0bpw-mixed
- Drafter 6.0 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-assistant-EXL3-6.0bpw
- Web de Aktor Lab: https://aktorlab.com
