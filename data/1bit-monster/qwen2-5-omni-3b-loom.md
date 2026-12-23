# 1bit-MONSTER/qwen2.5-omni-3b-loom

## Resumen

`1bit-MONSTER/qwen2.5-omni-3b-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) construido sobre el checkpoint GGUF `Qwen2.5-Omni-3B-Q8_0.gguf` de `ggml-org/Qwen2.5-Omni-3B-GGUF`. No es un modelo entrenado desde cero ni un fine-tuning: el autor, 1bit-MONSTER, empaqueta el GGUF sin modificar para el runtime Loom, orientado a GPUs AMD (en concreto, Ryzen AI Max+ 395 "Strix Halo" con Radeon 8060S). El modelo subyacente es Qwen2.5-Omni-3B, un modelo multimodal de 3.000 millones de parámetros de la familia Qwen2.5-Omni de Alibaba, que procesa texto, imagen y audio.

La relevancia de esta ficha es de infraestructura más que de modelado: documenta una selección de cuantización basada en una métrica objetiva (divergencia KL frente al F16 de referencia y porcentaje de coincidencia en el token top-1) y publica mediciones de rendimiento de Loom frente a llama.cpp ROCm sobre el mismo hardware. El autor descarta Q4_K_M (82,89 % de coincidencia top-1) y elige Q8_0 (97,21 %) como el menor cuantizado que supera su umbral del 95 %.

El paquete tiene 142 descargas y 0 likes en el momento de la consulta, con licencia `qwen-research` (etiquetada como `other` en los metadatos de Hugging Face).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen2.5-Omni-3B; no se detalla en la informacion proporcionada) |
| Parametros totales | 3B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las mediciones de rendimiento cubren hasta 32k tokens de contexto) |
| Tipos de cuantizacion | Q8_0 (paquete servido); en la escalera medida tambien F16, Q4_K_M y Q3_K_M |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (metadatos: `other`) |
| Formato de pesos | GGUF (Q8_0, 3,62 GB) empaquetado como Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion del modelo base en la informacion disponible. El checkpoint base es `ggml-org/Qwen2.5-Omni-3B-GGUF`, del que este paquete toma el fichero `Qwen2.5-Omni-3B-Q8_0.gguf` sin modificar.

La innovacion tecnica documentada pertenece al empaquetado y a la evaluacion, no al modelo: el autor aplica una regla de seleccion de cuantizacion ("sweet spot") que exige superar el 95 % de coincidencia en el token top-1 frente a los logits de referencia del F16, medido con `llama-perplexity --kl-divergence` sobre 16 ventanas de 512 tokens de wikitext-2-raw, en CPU (`-ngl 0 -t 4`). La referencia F16 tiene una perplejidad de 11,6837 ± 0,50608. Los resultados de la escalera son:

| Fichero | Tamano | KLD media vs F16 | Coincidencia top-1 |
|---|---|---|---|
| `Qwen2.5-Omni-3B-f16.gguf` (referencia) | 6,80 GB | 0,0000 | 100,00 % |
| `Qwen2.5-Omni-3B-Q8_0.gguf` (paquete de esta ficha) | 3,62 GB | 0,0020 | 97,21 ± 0,26 % |
| `Qwen2.5-Omni-3B-Q4_K_M.gguf` (ficha anterior) | 2,10 GB | 0,2074 | 82,89 ± 0,59 % |
| `Qwen2.5-Omni-3B-local-Q3_K_M.gguf` (sin imatrix) | 1,72 GB | 0,4290 | 71,15 ± 0,71 % |

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Capacidades multimodales heredadas del modelo base Qwen2.5-Omni-3B (texto, imagen y audio), aunque el paquete Loom documenta solo el flujo de chat de texto.
- Servicio HTTP local con `loom-serve`, con pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`).
- Procesamiento paralelo: se han medido 4 streams concurrentes con un rendimiento agregado de 355,7 tok/s en decodificacion.
- Ventanas de contexto largas: se han medido prestaciones de prefill y decodificacion hasta 32k tokens.
- No se documenta soporte de tool calling, function calling, modo thinking ni agentes en la informacion disponible.

## Casos de uso

- Servicio de chat local en hardware AMD Strix Halo: el paquete se instala con `pipx install "hrx-loom[hf]==0.3.0"`, se descarga con `loom-fetch` y se sirve con `loom-serve` en `127.0.0.1:8080`, exponiendo una API compatible con OpenAI para integrarse en aplicaciones existentes sin cambios de cliente.
- Procesamiento de documentos largos en local: con prestaciones de prefill de 3.514 tok/s en documentos de 1k tokens y 1.860 tok/s en documentos de 32k, el modelo es adecuado para resumir o extraer informacion de documentos extensos en una estacion de trabajo con GPU integrada.
- Evaluacion de cuantizaciones en pipelines de investigacion: la metodologia publicada (KLD y coincidencia top-1 frente a F16 con `llama-perplexity --kl-divergence`) sirve como plantilla reproducible para decidir que cuantizacion desplegar en funcion de un umbral de fidelidad.
- Atencion multi-cliente en un solo equipo: los 4 streams concurrentes con 355,7 tok/s agregados permiten atender varias sesiones simultaneas en una maquina de escritorio, util para demos o entornos de desarrollo compartidos.
- Prototipado de aplicaciones multimodales: al estar construido sobre Qwen2.5-Omni-3B, el checkpoint base soporta entrada de imagen y audio, lo que permite prototipar asistentes que combinen modalidades antes de pasar a un despliegue en produccion.
- Benchmarking de runtimes de inferencia: las tablas comparativas Loom frente a llama.cpp ROCm (con margenes de +6 % a +74 % en prefill y -7 % en decodificacion a 32k) sirven para justificar la eleccion de motor en funcion del perfil de carga (prefill intensivo frente a decodificacion larga).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son de inferencia, medidos sobre el paquete anterior Q4_K_M y no re-medidos sobre este Q8_0, en un AMD Ryzen AI Max+ 395 con Radeon 8060S, Puppy 26.04, con carga de caja (load average 2,96 al inicio y 4,23 al final, 32 nucleos):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decodificacion tok/s, prompt corto | 91,4 | 97,3 | +6 % | 118,5 | 82 % |
| Decodificacion tok/s, contexto 2k | 76,6 | 87,5 | +14 % | 114,1 | 77 % |
| Decodificacion tok/s, contexto 32k | 58,4 | 54,5 | -7 % | 73,5 | 74 % |
| Prefill tok/s, documento 1k | 2636,4 | 3514,4 | +33 % | 7688,9 | 46 % |
| Prefill tok/s, documento 2k | 2266,2 | 3726,9 | +64 % | 7494,9 | 50 % |
| Prefill tok/s, documento 8k | 2126,6 | 3421,9 | +61 % | 6509,4 | 53 % |
| Prefill tok/s, documento 16k | 1662,2 | 2886,1 | +74 % | 5538,4 | 52 % |
| Prefill tok/s, documento 32k | 1249,3 | 1860,6 | +49 % | 4265,8 | 44 % |
| 4 streams, decodificacion agregada tok/s | 258,7 | 355,7 | +37 % | 465,8 | 76 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

Metodologia: misma GGUF, misma maquina y sesion, mismos prompts; Loom con espera activa; medianas de 1 sesion; sin barrido de ajuste en ninguno de los dos motores; sin drafting en ninguna de las filas (no hay cabeza MTP en el GGUF ni drafter para este modelo exacto); argumentos del servidor llama.cpp ROCm no registrados; margen calculado como (Loom / max(ROCm, Vulkan) - 1) × 100 %.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ocupa 3,62 GB en disco, por lo que la inferencia requiere aproximadamente esa cantidad de memoria mas el overhead del runtime y la cache KV (no cuantificada en la informacion disponible). La referencia F16 ocupa 6,80 GB.
- GPU recomendadas: el paquete esta orientado a AMD Ryzen AI Max+ 395 con Radeon 8060S ("Strix Halo"), la unica plataforma medida. No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: por tamano (3,62 GB) cabria en GPUs de consumo con 8 GB o mas de VRAM, pero no se ha verificado en la informacion disponible, y el runtime Loom apunta a `amdgpu://`.
- Opciones de despliegue: Loom (`loom-fetch` + `loom-serve` con `hrx-loom[hf]==0.3.0`). El GGUF subyacente puede servirse tambien con llama.cpp, que fue el motor de comparacion.
- Latencia y throughput: en el paquete Q4_K_M medido, 97,3 tok/s de decodificacion con prompt corto y 3.514 tok/s de prefill en 1k; en este paquete Q8_0 no se han re-medido. El margen frente a llama.cpp ROCm es positivo en prefill (+33 % a +74 %) y en decodificacion corta y 2k, y negativo (-7 %) en decodificacion a 32k.

## Comparativa con modelos similares

No se dispone de datos de calidad (benchmarks) que permitan comparar el modelo con alternativas de la misma categoria. La comparativa disponible es entre cuantizaciones del mismo checkpoint y entre motores de inferencia:

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Qwen2.5-Omni-3B-Q8_0.gguf` (este paquete) | 3B | no disponible | 97,21 % top-1 vs F16; 3,62 GB | qwen-research | Hugging Face (1bit-MONSTER) |
| `Qwen2.5-Omni-3B-Q4_K_M.gguf` | 3B | no disponible | 82,89 % top-1 vs F16; 2,10 GB | qwen-research | Hugging Face (ggml-org) |
| `Qwen2.5-Omni-3B-f16.gguf` | 3B | no disponible | referencia, 100 % top-1; 6,80 GB | qwen-research | Hugging Face (ggml-org) |
| `Qwen2.5-Omni-3B-local-Q3_K_M.gguf` | 3B | no disponible | 71,15 % top-1 vs F16; 1,72 GB | qwen-research | generado localmente |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; el modelo base es un modelo de lenguaje de 3B y no se aportan evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; las mediciones llegan a 32k tokens, pero no se confirma la longitud maxima de contexto del modelo.
- Restricciones de licencia: licencia `qwen-research` (metadatos `other`). Es una licencia de investigacion, por lo que el uso comercial requiere revisar los terminos del modelo base antes de desplegar.
- El paquete es un empaquetado de terceros del GGUF de `ggml-org`; la calidad depende integramente del checkpoint base y de la fidelidad de la cuantizacion Q8_0 elegida.
- Las mediciones de rendimiento publicadas corresponden al paquete Q4_K_M anterior y no se han re-medido sobre este Q8_0, por lo que los numeros de throughput no son directamente atribuibles a este paquete.
- Las mediciones se tomaron en una maquina con carga (load average 2,96 a 4,23 en 32 nucleos) y con una sola sesion por metrica, por lo que el autor las califica de suelo y no de cifra en maquina ociosa.
- El runtime Loom es especifico de AMD (`amdgpu://`) y no hay evidencia de funcionamiento en GPUs NVIDIA en la informacion disponible.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran function calling.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/qwen2.5-omni-3b-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen2.5-Omni-3B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
