# 1bit-MONSTER/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF es la conversion a formato GGUF del checkpoint Uni-Merge-Qwen3.5-9B-DomainMix-16in1 publicado por inclusionAI, un modelo denso de 9.197 millones de parametros construido sobre Qwen3.5-9B mediante el merge de dieciséis checkpoints comunitarios con la tecnica CalibFlow (lambda_gen=1.0, dos pasadas). La conversion y cuantizacion la realiza el usuario 1bit-MONSTER a partir de los safetensors en BF16 del autor original, fijados en la revision `b60667cfb38744b29d26aa1cb9ae0e505cb9bfad`.

El modelo emplea una arquitectura hibrida de atencion: delta-net lineal con compuertas combinada con atencion completa, con 32 capas, 4096 de dimension oculta, 16 cabezas de atencion y 4 cabezas KV, y una ventana de contexto de 262.144 tokens. Se distribuye unicamente en variantes de texto (el tower de vision multimodal queda excluido) y con el bloque MTP del modelo base presente en el GGUF.

Su relevancia practica radica en la disponibilidad de dos cuantizaciones verificadas con metricas de fidelidad frente a BF16: Q8_0 (98,284 % same top-1, considerada la cuantizacion pico recomendada) y Q4_K_M (91,667 % same top-1, por debajo del umbral de calidad del 95 % fijado por el cuantizador y ofrecida con aviso explicito). Todo ello bajo licencia Apache-2.0, con atribucion a las licencias upstream de los checkpoints fusionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: delta-net lineal con compuertas (32 cabezas de valor de atencion lineal) + atencion completa; `Qwen3_5ForConditionalGeneration` (qwen35), 32 capas, hidden 4096, 16 cabezas de atencion, 4 cabezas KV |
| Parametros totales | 9.197.093.888 (aprox. 9,2 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0 y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (sujeta a las licencias upstream de los checkpoints fusionados) |
| Formato de pesos | GGUF (transformers, con tag gguf en el Hub) |
| Vocabulario | 248.320 tokens |
| Tamano del repo | 15,6 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El checkpoint base emplea la arquitectura Qwen3.5 de tipo hibrido: combina capas de atencion lineal basadas en delta-net con compuertas (32 cabezas de valor de atencion lineal) y capas de atencion completa, con 32 capas, 4096 de dimension oculta, 16 cabezas de atencion y 4 cabezas KV, un vocabulario de 248.320 tokens y una longitud de contexto de 262.144 tokens. El tokenizador y la plantilla son identicos a los del modelo Qwen3.5 base en la revision de origen. El modelo incluye la capacidad MTP (multi-token prediction) del base, que se conserva en el GGUF sin archivo MTP separado.

El entrenamiento o, en este caso, la construccion del checkpoint procede de una fusion de dieciséis checkpoints comunitarios abiertos mediante CalibFlow con lambda_gen=1.0 en dos pasadas. Entre los checkpoints fusionados figuran `ornith-ai/Ornith-1.5-9B` (MIT), `microsoft/Sico-GUI-9B` (MIT), `McGill-NLP/AfriqueQwen3.5-9B-50Langs-Instruct-v1` (CC-BY-4.0, con requisito de atribucion), `inclusionAI/ZoomGain-9B` (sin tag de licencia explicito) y `ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200` (sin tag de licencia explicito). No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO en el modelo base. La conversion a GGUF se realizo con `convert_hf_to_gguf.py` de llama.cpp (commit `ba8cc9a5a2155a051af9c2b2cec977bc6ffd44df`) en salida BF16 y posterior cuantizacion con `llama-quantize`.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento de dominio tras la fusion de dieciséis checkpoints especializados (dominios diversos, no detallados en la informacion disponible).
- Soporte de etiquetas think procedente del checkpoint base `Qwen3.5-9B-GRPO-ifeval-v0-think-step200`; la model card indica que las pruebas de fidelidad se realizaron con el modo thinking desactivado.
- Capacidad de GUI derivada de la fusion con `microsoft/Sico-GUI-9B`.
- Capacidad multilingue procedente de `AfriqueQwen3.5-9B-50Langs-Instruct-v1` (50 idiomas segun el nombre del checkpoint), aunque la model card no provee la lista de idiomas soportados.
- Multi-token prediction (MTP) presente en el GGUF, sin archivo separado.
- No incluye capacidades de vision: la conversion es solo texto y el tower multimodal queda excluido.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con una ventana de 262.144 tokens, adecuado para sesiones que requieren mantener contexto muy largo en memoria.
- Ejecucion en GPU de consumo: la cuantizacion Q4_K_M ocupa 5,56 GiB y la Q8_0 9,33 GiB, lo que permite desplegarlo en tarjetas consumer con 8-12 GB de VRAM (Q4_K_M) o 12-16 GB (Q8_0) mediante llama.cpp o llama-server.
- Inferencia en CPU: la model card documenta las pruebas de fidelidad ejecutadas en CPU con 4 hilos, lo que confirma viabilidad de despliegue sin GPU para prototipado y pruebas de fidelidad.
- Investigacion sobre fusion de modelos: el checkpoint sirve como estudio de caso de fusion de dieciséis checkpoints mediante CalibFlow y permite reproducir la evaluacion de fidelidad frente a BF16 con `llama-perplexity --kl-divergence`.
- Despliegue en hardware AMD Strix Halo: el autor proporciona guia especifica para Ryzen AI MAX+ 395 (Radeon 8060S y NPU XDNA 2) usando el motor 1bit, con la ruta llama.cpp HRX verificada (99,24 % same top-1 en posicion por posicion, 393/396).
- Evaluacion de calidad de cuantizaciones: el repositorio publica las metricas same top-1 de Q8_0 y Q4_K_M frente a BF16, util para decidir que cuantizacion desplegar segun la tolerancia de calidad aceptable.
- Fine-tuning y experimentacion en Python: al estar etiquetado como transformers y basado en `Qwen3_5ForConditionalGeneration`, puede cargarse en el ecosistema transformers cuando se disponga de los pesos en safetensors del autor original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos publicados son metricas de fidelidad de cuantizacion frente a una conversion BF16 de referencia, medidas con `llama-perplexity --kl-divergence` (CPU, 4 hilos, corpus wikitext-2, 8 × 512 tokens = 2.040 tokens evaluados):

| Archivo | Tamano (B) | Same top-1 vs BF16 | Peor de 8 chunks | Veredicto |
|---|---:|---|---:|---|
| `Uni-Merge-Qwen3.5-9B-DomainMix-16in1-Q8_0.gguf` | 9.786.062.176 | 98,284 ± 0,288 % | 98,039 % | PASS, cuantizacion pico recomendada |
| `Uni-Merge-Qwen3.5-9B-DomainMix-16in1-Q4_K_M.gguf` | 5.831.996.768 | 91,667 ± 0,612 % | 91,667 % | FAIL, por debajo del umbral del 95 % |

## Requisitos de hardware

- VRAM estimada para inferencia: Q8_0 ocupa 9.332,72 MiB (9,33 GiB) en disco; Q4_K_M ocupa 5.561,83 MiB (5,56 GiB). A ello hay que sumar la memoria del contexto KV y overhead del motor; la longitud de contexto completa de 262.144 tokens no es viable en hardware de consumo.
- GPU recomendadas: no se especifican modelos concretos en la model card. Los tamanos de archivo implican viabilidad en GPU consumer de 12-16 GB para Q8_0 y de 8-12 GB para Q4_K_M. Para contexto completo o procesamiento de alto throughput se requieren GPU de clase servidor (A100, H100), aunque el autor no publica pruebas en estos aceleradores.
- Cabe en GPU consumer: si, en funcion de la cuantizacion y de la longitud de contexto configurada.
- Opciones de despliegue: motor 1bit (`1bit serve -m ... --device hrx`) y cualquier cargador de llama.cpp (`llama-server -m ... -c 4096`). La model card tambien documenta la ruta HRX de llama.cpp en AMD Strix Halo.
- Latencia y throughput estimados: no disponible. Solo se documenta la ejecucion en CPU con 4 hilos para las pruebas de fidelidad, sin cifras de latencia ni throughput.
- Hardware verificado: Ryzen AI MAX+ 395 de AMD (Radeon 8060S y NPU XDNA 2) con el motor 1bit, segun la guia del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF | 9,2 B | 262.144 | Apache-2.0 | GGUF Q8_0 y Q4_K_M | Fidelidad frente a BF16: 98,28 % (Q8_0) y 91,67 % (Q4_K_M) |
| Qwen3.5-9B base | 9 B aprox. | 262.144 | no disponible en la informacion proporcionada | Pesos originales en transformers | No disponible |
| 1bit-MONSTER/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF (este) vs `inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1` | 9,2 B | 262.144 | Apache-2.0 | Safetensors BF16 en 5 shards | No disponible en la informacion proporcionada |
| `ornith-ai/Ornith-1.5-9B` | 9 B aprox. | no disponible | MIT | Pesos upstream | no disponible |
| `microsoft/Sico-GUI-9B` | 9 B aprox. | no disponible | MIT | Pesos upstream | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento en tareas estandar de los modelos comparables que permitan contrastar calidad mas alla de la fidelidad de cuantizacion.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M no alcanza el umbral de calidad del 95 % fijado por el cuantizador (91,667 % same top-1 frente a BF16) y se ofrece con aviso explicito; la cuantizacion recomendada es Q8_0.
- La conversion es solo texto: no incluye el tower de vision multimodal, por lo que no puede procesar imagenes.
- El modelo es el resultado de fusionar dieciséis checkpoints comunitarios cuyas licencias upstream varian (MIT, CC-BY-4.0, sin tag explicito). La redistribucion debe preservar las atribuciones y terminos de esas licencias; en particular, `AfriqueQwen3.5-9B-50Langs-Instruct-v1` exige atribucion bajo CC-BY-4.0.
- Dos checkpoints fusionados (`inclusionAI/ZoomGain-9B` y `ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200`) no declaran tag de licencia explicito upstream, lo que introduce incertidumbre juridica para uso comercial.
- La lista de idiomas soportados no se publica en la model card.
- No se han publicado evaluaciones de sesgo ni de alucinacion para este checkpoint fusionado.
- Las metricas de fidelidad se midieron sobre 2.040 tokens de wikitext-2 en CPU, una muestra pequena que no garantiza el comportamiento en tareas fuera de dominio.
- La ventana de contexto de 262.144 tokens no es practica en hardware consumer; su uso requerira configuraciones de memoria muy superiores.
- No se dispone de informacion sobre soporte de tool calling, function calling o comportamiento agente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Perfil del autor inclusionAI: https://huggingface.co/inclusionAI
- Perfil del cuantizador 1bit-MONSTER: https://huggingface.co/1bit-MONSTER
- `ornith-ai/Ornith-1.5-9B`: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- `microsoft/Sico-GUI-9B`: https://huggingface.co/microsoft/Sico-GUI-9B
- `McGill-NLP/AfriqueQwen3.5-9B-50Langs-Instruct-v1`: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-9B-50Langs-Instruct-v1
- Guia Strix Halo del cuantizador: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas de laboratorio semanales: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Codigo del motor 1bit: https://github.com/1bit-MONSTER/engine
