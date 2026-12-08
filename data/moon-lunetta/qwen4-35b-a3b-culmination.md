# moon-lunetta/Qwen4-35B-A3B-Culmination

## Resumen

Qwen4-35B-A3B-Culmination es una release de inferencia comprimida del modelo Qwen4-35B-A3B-FP8 de Qwen, publicada por el usuario moon-lunetta en Hugging Face. Su objetivo es ejecutar un modelo de arquitectura mixture-of-experts (MoE) de gran tamano en GPUs de clase 16 GB, combinando ejecucion de pesos MoE comprimidos, lookup de positional embeddings comprimido, atencion dispersa con estado TurboQuant, un indexer comprimido en INT8 y volcado de paginas ShadowKV a memoria host. El resultado es un modelo capaz de mantener contextos logicos de hasta 1.048.576 tokens con un pico de VRAM de aproximadamente 14,3 GB en una Tesla T4.

El modelo se distribuye con codigo propio (`custom_code`) y requiere `trust_remote_code=True` para cargarse. Segun los safetensors, el checkpoint contiene 15.393.425.911 parametros, aunque el nombre comercial hace referencia a 35B totales y 3B activos por token, lo que sugiere que los pesos almacenados corresponden a una representacion comprimida o parcial del modelo original. La licencia es Apache 2.0 y los idiomas declarados son ingles y japones.

Es relevante ahora porque demuestra una via practica para servir modelos MoE de gran contexto en hardware consumer y de gama media, con mediciones verificadas de throughput, VRAM y RAM. No obstante, el autor advierte explicitamente de que la release esta en desarrollo activo y de que la generacion de razonamiento largo (4.096+ tokens con `reasoning_effort` en `high` o `xhigh`) puede no emitir EOS y entrar en bucles repetitivos, por lo que no debe considerarse lista para produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer con atencion dispersa comprimida; codigo propio (`qwen4_culmination`) |
| Parametros totales | 15.393.425.911 segun safetensors; el nombre indica 35B totales / 3B activos |
| Parametros activos | 3B (segun denominacion A3B; no verificado en la informacion disponible) |
| Longitud de contexto | Hasta 1.048.576 tokens logicos validados; presupuestos de 262.144 tokens de thinking y 131.072 de respuesta |
| Tipos de cuantizacion | Pesos comprimidos, positional embeddings comprimidos, indexer INT8, atencion `k4v3_hadamard` (4-bit keys, 3-bit values) por defecto y `k3qjl_v3` (3-bit, alta recall) opcional; tag 8-bit |
| Idiomas soportados | Ingles y japones |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con codigo Python propio; tamano del repo 37,8 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con varias capas de compresion orientadas a reducir el coste de memoria en inferencia. Los pesos MoE se ejecutan comprimidos, el lookup de positional embeddings se realiza desde CPU (con opcion de memory mapping), y el estado de atencion usa TurboQuant: por defecto `k4v3_hadamard` (claves a 4 bits, valores a 3 bits con rotacion Hadamard) y, como alternativa de alta recall, `k3qjl_v3` (3 bits con QJL). El indexer de atencion dispersa opera en INT8 y las paginas frias de la cache KV se vuelcan a memoria host mediante ShadowKV, manteniendo un pool residente en GPU de 131.072 tokens.

El modelo base es Qwen4-35B-A3B-FP8. La model card describe un proceso de calibracion de pesos y una destilacion con router congelado: el KL medio frente al FP8 oficial paso de 0,0150998 a 0,0036498 tras la calibracion, y de 0,0046405 a 0,0048827 en la destilacion (pequeno retroceso divulgado explicitamente). La tasa de exito en instrucciones restringidas subio de 0,71875 a 1,0 sobre el conjunto de prompts de destilacion. No se detalla el volumen ni la composicion del dataset de entrenamiento original de Qwen4, ni si hubo RLHF o DPO en esta release.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables: `off`, `low`, `high` y `xhigh`.
- Modo thinking con presupuesto independiente del de respuesta: hasta 262.144 tokens de razonamiento y 131.072 de respuesta.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), segun el campo pipeline del repositorio.
- Contexto largo: recuperacion tipo needle-in-a-haystack validada a 64K tokens y prueba de memoria completada a 1.048.576 tokens.
- Multilinguee limitado a ingles y japones declarados.
- Presets de muestreo `auto` y `phase_aware` (temperatura 0,9 en fase think y 0,6 en fase answer, top-p 0,95, top-k 20).
- Retencion opcional del razonamiento previo en conversaciones multi-turno (`preserve_thinking`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad verificada; el razonamiento largo presenta fallos conocidos.

## Casos de uso

- Analisis de documentos extensos: el modelo puede ingerir hasta 1.048.576 tokens logicos con un pico de VRAM de 14,3 GB, lo que permite resumir o consultar corpus de cientos de miles de palabras en una sola GPU de 16 GB.
- Recuperacion sobre repositorios de codigo o bases documentales: la atencion dispersa con indexer INT8 y las paginas ShadowKV en host permiten mantener cache KV de gran volumen sin agotar la VRAM.
- Procesamiento de imagenes con texto asociado: al declarar pipeline `image-text-to-text`, puede emplearse para descripcion de imagenes o respuesta a preguntas visuales en entornos con GPU modesta.
- Atencion al cliente en japones e ingles: los idiomas declarados y el control de presupuesto de respuesta permiten conversaciones multi-turno con contexto largo, aunque la validacion de calidad solo cubre respuestas cortas.
- Despliegue en estaciones de trabajo con Tesla T4 o L40S: las mediciones publicadas (11 tok/s en T4 y 20,5 tok/s en L40S en decodificacion corta) permiten planificar capacidad para prototipos y demos internas.
- Investigacion sobre cuantizacion y atencion dispersa: la release expone esquemas `k4v3_hadamard` y `k3qjl_v3`, util para experimentar con compromisos entre recall y velocidad en contextos largos.
- Evaluacion de tecnicas de volcado a host: ShadowKV y el memory mapping de positional embeddings (10,6 GB residentes) sirven como banco de pruebas para servir modelos grandes con RAM limitada.

## Benchmarks y rendimiento

Rendimiento de inferencia verificado por el autor:

| GPU | Decode corto 64 tok | Decode corto 128 tok | Prefill 4K | Decode 64K | VRAM pico 64K | RAM 64K |
|---|---:|---:|---:|---:|---:|---:|
| Tesla T4 16 GB (sm_75) | 11,00 tok/s | 11,01 tok/s | 128,08 tok/s | 8,93 tok/s | 14,85 GB | 17,18 GB |
| NVIDIA L40S 16 GB cap (sm_89) | 20,51 tok/s | 20,04 tok/s | 1138,58 tok/s | 7,11 tok/s | 14,22 GB | 12,44 GB |

Validacion de memoria a contexto millon:

| GPU | Contexto logico | Pool residente GPU | Posicion de scan | VRAM pico | RAM host | Gather PCIe |
|---|---:|---:|---:|---:|---:|---:|
| Tesla T4 16 GB | 262.144 tokens | 131.072 tokens | 262.143 | 14,03 GB | 18,65 GB | 4,49 ms |
| Tesla T4 16 GB | 1.048.576 tokens | 131.072 tokens | 1.048.575 | 14,30 GB | 24,35 GB | 4,33 ms |
| L40S 16 GB cap | 262.144 tokens | 131.072 tokens | 262.143 | 14,03 GB | 18,58 GB | 2,71 ms |
| L40S 16 GB cap | 1.048.576 tokens | 131.072 tokens | 1.048.575 | 14,30 GB | 24,29 GB | 2,97 ms |

Otras metricas publicadas: needle-in-a-haystack a 64K con `k3qjl_v3` 3/3 y `k4v3_hadamard` 3/3 (decode medio de 10,06 y 8,75 tok/s respectivamente); monotonicidad media de tokens de thinking sobre cuatro prompts dificiles de 0,0 (off), 171,5 (low), 1206,5 (high) y 1784,8 (xhigh); tasa de bucles por n-gramas repetidos del 0,0% en la suite corta (<= 768 tokens). No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 14,0-14,9 GB para contexto de 64K a 1M tokens, segun las mediciones del autor.
- RAM host: entre 12,4 GB y 24,4 GB segun GPU y contexto; con `ple_mode="mmap"` el footprint residente verificado es de 10,6 GB.
- GPU validadas: Tesla T4 16 GB (sm_75) y NVIDIA L40S con limite de 16 GB (sm_89).
- Cabe en GPU consumer de 16 GB (por ejemplo, RTX 4060 Ti 16 GB, RTX 4070 Ti Super 16 GB) siempre que el soporte de sm_89 sea equivalente; no se han publicado pruebas en estas tarjetas.
- Despliegue: la model card solo documenta carga via `transformers` con `trust_remote_code=True` y el motor propio `inference_engine.generate_chat_fast`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 11 tok/s en T4 y 20,5 tok/s en L40S en decodificacion corta; 8,93 y 7,11 tok/s en decodificacion a 64K; prefill de 128,08 tok/s (T4) y 1138,58 tok/s (L40S) a 4K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Culmination | 15,39B en safetensors (35B/3B activos nominales) | Hasta 1.048.576 tokens | Apache 2.0 | Hugging Face, codigo propio |
| Qwen4-35B-A3B-FP8 (modelo base) | 35B totales / 3B activos | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |
| Alternativas de clase 16 GB | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Release en desarrollo activo: el propio autor la marca como no finalizada.
- Razonamiento largo defectuoso: con `reasoning_effort` en `high` o `xhigh` y 4.096+ tokens, especialmente en japones y STEM, puede no emitir EOS, entrar en bucles repetitivos en las fases de thinking y answer, y degradar la calidad de texto y formulas. La tasa de bucles del 0,0% solo aplica a prompts cortos (<= 768 tokens).
- Decodificacion greedy: puede ser mas repetitiva que el muestreo oficial.
- Idiomas: solo ingles y japones declarados; el rendimiento en castellano no esta validado.
- Alucinacion: no se han publicado evaluaciones de factualidad; el riesgo no esta cuantificado.
- Sesgos: no se documentan evaluaciones de sesgo en la model card.
- Licencia Apache 2.0 permite uso comercial, pero el codigo propio y los esquemas de compresion deben auditarse antes de integrarlos en produccion.
- Dependencia de `trust_remote_code=True`: ejecuta codigo Python del autor, lo que implica un riesgo de seguridad que debe revisarse.
- Soporte de tooling limitado: solo se documenta el motor propio; no hay integracion verificada con vLLM, TGI u otros servidores.
- Diferencia entre parametros nominales (35B/3B) y parametros en safetensors (15,39B): conviene verificar la equivalencia funcional antes de asumir el comportamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/moon-lunetta/Qwen4-35B-A3B-Culmination
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
