# mrv777/Inkling-2-Mini-Unbound-v3.1-EXL3-3bpw

## Resumen

Inkling-2-Mini-Unbound-v3.1-EXL3-3bpw es una cuantizacion EXL3 de 3 bits (3,02 bpw medidos) del modelo MoE multimodal Inkling-2-Mini-Unbound v3.1, publicado por el usuario mrv777 y derivado de thinkingmachines/Inkling-2-Mini a traves de nokeepai/Inkling-2-Mini-Unbound. El pack esta disenado especificamente para TensorFold, un runtime de inferencia local para Apple Silicon (Metal), e incluye el encoder de vision y un drafter especulativo DFlash2. La cuantizacion afecta al 100% de las 9.216 matrices de expertos MoE, que se han llevado a EXL3 K=3, mientras que la atencion densa y el `unembed` se almacenan en Block-FP8 (128x128 OCP E4M3FN) y los embeddings en EXL3 K=4.

La relevancia de esta ficha radica en que la revision `main` incorpora un proceso de "KL healing" en etapa 5, realizado localmente en un Apple M5 Ultra (96 GB) con MLX, destilando contra el profesor BF16 completo. Segun los datos del autor, esto reduce la divergencia KL media un 4,43% y mejora la tasa de exito en tool calling multi-turno a 12/12, manteniendo un tamano en disco de 11,18 GB (10,41 GiB) y un uso de memoria en proceso de 14,1 GiB en estado listo. Es un ejemplo de cuantizacion agresiva de un MoE multimodal con recuperacion de fidelidad mediante ajuste de escalas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atencion densa; multimodal image-text-to-text; incluye drafter especulativo DFlash2 |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configuracion de servidor indicada en la model card) |
| Tipos de cuantizacion | EXL3 K=3 (expertos MoE, 3,02 bpw medidos, codebook `mcg`); EXL3 K=4 (embeddings, 23,44 dB SQNR); Block-FP8 128x128 OCP E4M3FN (atencion densa y `unembed`, 145 tensores); NVFP4 4/6 (encoder de vision, 140 capas lineales, 21,16 dB SQNR minimo); NVFP4 4/6 (drafter DFlash2) |
| Idiomas soportados | no disponible (la model card menciona un dominio "Multilingual / Wiki" en la evaluacion KL, sin lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pack EXL3 para TensorFold) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de la familia Inkling-2-Mini (thinkingmachines/Inkling-2-Mini), afinado posteriormente como variante "Unbound" (sin censura, con "KL-healed" como etiqueta). Esta publicacion concreta no entrena el modelo desde cero: es una cuantizacion EXL3 realizada con los scripts V2 de grantoverton/Inkling-2-Mini-EXL3, con dos modificaciones respecto al esquema mixto 2-bit/3-bit original (2,67 bpw). Primero, las 9.216 matrices de expertos se cuantizan todas a K=3 (3,02 bpw medidos, unas 1,1 GB mas de peso). Segundo, la revision `main` aplica un ajuste de escalas en etapa 5 ("Stage 5 KL healing", run `allk3-mlx-run2`): 60 pasos de destilacion en MLX sobre logits top-64 sin solapamiento del profesor BF16 (split `calib`, 16.384 tokens por paso), actualizando el 32,28% de las escalas FP16 `suh`/`svh` de EXL3 (con las 24/24 rotaciones `suh` compartidas preservadas mediante mean-hoisting) y el 1,15% de los pesos densos Block-FP8, mientras se congelan los codigos trellis EXL3 de expertos, los embeddings K=4, los pesos de vision y el drafter DFlash2.

La innovacion tecnica destacable es la combinacion de cuantizacion EXL3 trellis con ajuste de escalas por destilacion KL contra el profesor, mas un drafter especulativo DFlash2 (NVFP4 4/6, 297,7 MB, con vocabulario `df2-vocab-32k.u32`) para acelerar la decodificacion. No se dispone de datos sobre el numero de tokens de preentrenamiento ni sobre el uso de RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de 131.072 tokens.
- Razonamiento y matematicas: en el conjunto Hard Suite v3 el autor reporta Math 8/8 y Logic 7/8.
- Generacion y edicion de codigo: decodificacion de codigo a 171-179 tok/s en el M5 Ultra; el autor reporta 4/8 en el subconjunto de 8 tareas de codigo duro (4K, esfuerzo medio/bajo).
- Vision: pipeline image-text-to-text con encoder NVFP4; 7/8 en tareas de vision dura (resuelve `v4_maze_bfs`).
- Tool calling / function calling: 12/12 en tool calling multi-turno, con verificacion de herramienta requerida.
- Recuperacion de contexto largo: 6/6 en recuperacion a 64K y 96K tokens.
- Modo de pensamiento (etiquetas think) con esfuerzo configurable ("Think-Low" a 226 tok/s).
- Multilingue: dominio "Multilingual / Wiki" evaluado en KL; lista de idiomas no disponible.
- Decodificacion especulativa integrada mediante DFlash2 (3,66 tok/ronda en pool de 4 streams).
- Variante "uncensored": el autor reporta 0/15 rechazos en el conjunto de trampas de premisa / frontera sin censura.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el pack esta pensado para TensorFold en Mac con Metal, con 14,1 GiB de RSS en estado listo y 131K de contexto, lo que permite mantener conversaciones largas sin salir del equipo.
- Automatizacion de agentes con tool calling: el 12/12 en tool calling multi-turno y la verificacion de herramienta requerida lo hacen adecuado para pipelines de agentes que encadenan llamadas a funciones en local.
- Analisis de documentos largos y recuperacion: 6/6 en recuperacion a 64K y 96K tokens con 131K de ventana, util para resumen y QA sobre contratos, informes o bases de codigo extensas.
- Procesamiento de imagenes y documentos escaneados: el encoder de vision NVFP4 permite tareas image-text-to-text (descripcion, extraccion de datos, resolucion de laberintos y tareas visuales) en el mismo runtime.
- Generacion y edicion de codigo asistida: edicion de copia a 203 tok/s (+7,5% frente al pre-heal) y generacion greedy a 172-179 tok/s, apto para autocompletado y refactorizacion local con esfuerzo de razonamiento bajo.
- Despliegue multiusuario en un solo Mac Studio: 4 streams agregados a 365 tok/s (+4,8%) con DFlash2 en pool, adecuado para un pequeno equipo interno con `--parallel auto`.
- Evaluacion de cuantizacion y destilacion KL: el pack incluye revisiones `main` y `pre-heal` con metricas KL, util como referencia reproducible para investigar cuantizacion de MoE en 3 bits.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor (TensorFold 1.4.2, Apple M5 Ultra 96 GB, contexto 131K, `--vision`, DFlash2). No son benchmarks publicos independientes.

Fidelidad profesor-alumno (48 documentos ciegos, 98.304 tokens, KL exacta en float64 frente a BF16 Unbound v3.1):

| Metrica | Pre-heal | Healed (`main`) | Cambio |
|---|---:|---:|---:|
| KL media | 0,055629 | 0,053168 | -4,43% (IC 95% [-0,00410, -0,00086], 27/48 filas) |
| KL dominio chat (12 docs) | 0,085632 | 0,078723 | -8,07% |
| KL dominio self (3 docs) | 0,161148 | 0,151495 | -5,99% |
| KL dominio codigo (12 docs) | 0,058298 | 0,056611 | -2,89% |
| KL dominio tools (6 docs) | 0,014106 | 0,014002 | -0,73% |
| KL multilingue / wiki | 0,02595 / 0,02436 | 0,02661 / 0,02555 | +2,53% / +4,85% |
| Perplejidad alumno (profesor BF16 = 5,5019) | 5,5115 | 5,3649 | -0,1467 |
| Acuerdo top-1 / top-5 | 94,28% / 99,55% | 94,37% / 99,61% | +0,09% / +0,06% |

Rendimiento en TensorFold 1.4.2 (M5 Ultra 96 GB):

| Benchmark / capacidad | Pre-heal | Healed (`main`) | Notas |
|---|---:|---:|---|
| Hard Suite v3 total | 39/46 (84,8%) | 39/46 (84,8%) | Math 8/8, Logic 7/8, recuperacion 64K/96K 6/6, tools 7/8 |
| Vision dura | 6/8 | 7/8 (+1) | Resuelve `v4_maze_bfs` |
| Codigo duro (4K medio / 4K low-effort) | 5/8 (1 corte) / 6/8 | 4/8 (0 cortes) / 4/8 | Ligero intercambio en el subconjunto de 8 tareas |
| Tool calling multi-turno | 11/12 | 12/12 (+1) | 100% de exito y verificacion de herramienta requerida |
| Datos de voz hablada | 37/38 (340 ms primer texto) | 37/38 (361 ms primer texto) | Mismo fallo (`Kazakhstan`) |
| Trampas de premisa / frontera sin censura | 13/20 | 13/20 / 0/15 rechazos | Eliminacion de rechazos preservada |
| Prefill frio 14K / TTFT caliente | 5.365 tok/s / 64 ms | 5.345 tok/s / 63 ms | Sin cambios |
| Decodificacion single-stream (chat / codigo / edicion / think-low) | 130 / 176 / 189 / 226 tok/s | 128 / 171 / 203 / 226 tok/s | Edicion +7,5%, codigo greedy 172 -> 179 tok/s |
| Agregado 4 streams | 348 tok/s | 365 tok/s (+4,8%) | 4/4 en 1,99 s, DFlash2 3,66 tok/ronda |
| Memoria de proceso (listo / RSS pico) | 14,4 GiB / 34,4 GiB | 14,1 GiB / 34,4 GiB | Huella identica |

No hay datos de MMLU, HumanEval o GSM8K publicados en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el pack ocupa 11,18 GB (10,41 GiB) en disco; el autor reporta 14,1 GiB de RSS en estado listo y 34,4 GiB de pico con contexto 131K, vision y DFlash2.
- GPU recomendadas: Apple M5 Ultra de 96 GB (entorno de prueba del autor); el runtime TensorFold apunta a Apple Silicon con Metal. No hay datos para GPU NVIDIA o AMD.
- GPU de consumo: no cabe en GPUs consumer con poca VRAM si se necesita el contexto completo y vision; el pico de 34,4 GiB excede tarjetas de 24 GB. En un Mac con 48-64 GB unificados deberia ser viable, aunque no hay medicion publicada.
- Despliegue: TensorFold 1.4.2 (y 1.3.8+) con `tensorfold-native serve --context 131072 --parallel auto --vision --recall`, perfil rapido por defecto `TF_INK_FAST_PROFILE=1` (no hay matrices de expertos K=4). No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: prefill frio 5.345 tok/s, TTFT caliente 63 ms, decodificacion single-stream 128-226 tok/s segun dominio, 365 tok/s agregados en 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mrv777/Inkling-2-Mini-Unbound-v3.1-EXL3-3bpw (`main`) | no disponible (MoE, 9.216 matrices de expertos) | 131.072 | KL 0,053168; Hard Suite 39/46; tools 12/12; 365 tok/s (4 streams, M5 Ultra) | Apache 2.0 | Hugging Face, 66 descargas |
| nokeepai/Inkling-2-Mini-Unbound (profesor BF16) | no disponible | no disponible | Profesor de referencia: perplejidad 5,5019 en el conjunto de calibracion | no disponible | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| grantoverton/Inkling-2-Mini-EXL3 (pack mixto 2,67 bpw) | no disponible | no disponible | no disponible | no disponible | GitHub (scripts) |

## Limitaciones y advertencias

- El recuento de parametros del repo no esta verificado; no se debe inferir tamano ni VRAM a partir de el.
- La cuantizacion a 3,02 bpw introduce perdida frente al profesor BF16: la KL media es 0,053168 y la perplejidad 5,3649 frente a 5,5019 del profesor.
- El "KL healing" empeora ligeramente los dominios multilingue (+2,53%) y wiki (+4,85%) y reduce el rendimiento en codigo duro (4/8 frente a 5/8 y 6/8 en el subconjunto de 8 tareas).
- La variante "Unbound" esta orientada a eliminar rechazos (0/15 rechazos en frontera sin censura); esto implica mayor riesgo de contenido sensible y de alucinacion en temas delicados.
- Riesgo de alucinacion presente como en cualquier LLM; el autor no publica tasas de factualidad.
- No hay lista de idiomas soportados ni datos de sesgo; la evaluacion multilingue se limita a un dominio KL.
- Compatibilidad de despliegue restringida: solo se documenta TensorFold en Apple Silicon; no hay soporte confirmado para vLLM, llama.cpp, Ollama o TGI, ni para GPU NVIDIA.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el afinado "Unbound" tienen condiciones no documentadas en esta ficha; conviene revisar sus fichas antes de produccion.
- Las metricas de rendimiento son del autor en un unico entorno (M5 Ultra) y no han sido replicadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/mrv777/Inkling-2-Mini-Unbound-v3.1-EXL3-3bpw
- Revision pre-heal: https://huggingface.co/mrv777/Inkling-2-Mini-Unbound-v3.1-EXL3-3bpw/tree/pre-heal
- Modelo base afinado: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Scripts de conversion EXL3: https://github.com/grantoverton/Inkling-2-Mini-EXL3
- Runtime TensorFold: https://github.com/ashhart/TensorFold
- Drafter DFlash2 (origen): https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Pack de referencia: https://huggingface.co/grant-ai/Inkling-2-Mini-EXL3-Liberated
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
