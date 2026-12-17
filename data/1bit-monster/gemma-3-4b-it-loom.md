# 1bit-MONSTER/gemma-3-4b-it-loom

## Resumen

`1bit-MONSTER/gemma-3-4b-it-loom` es un paquete de despliegue para el motor Loom (ecosistema HRX/ROCm) que empaqueta el checkpoint GGUF `gemma-3-4b-it-Q4_K_M.gguf` del repositorio `ggml-org/gemma-3-4b-it-GGUF`, es decir, la variante instruct de 4.000 millones de parametros de la familia Gemma 3 de Google. No es un modelo nuevo ni un fine-tuning: es una distribucion en formato Loom (programas `.loom` y una tarjeta `model.json`) generada con el flujo `loom-skills` sobre un AMD Ryzen AI Max+ 395 "Strix Halo", orientada a servir el modelo en GPUs AMD mediante `loom-serve` con una API compatible con OpenAI.

Su relevancia es acotada y experimental: el propio autor advierte en la model card que el paquete **no supera sus propias puertas de correccion** (fallan las pruebas `compare` y `sampling`), que la cuantizacion Q4_K_M usada queda por debajo del umbral de calidad declarado (87,0 % de coincidencia top-1 frente al 95 % exigido) y que no debe usarse en produccion hasta que se cierre el issue `#3755`. La rebuild sobre `Q8_0` (98,4 % de coincidencia top-1) esta en cola.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), con atencion local/global y RoPE scaling lineal en capas globales (factor 8.0) |
| Parametros totales | 4.000 millones (aproximado, segun la denominacion "4b" del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.000 tokens (se miden rendimientos de prefill hasta 32k; la model card no declara el limite explicito) |
| Tipos de cuantizacion | Q4_K_M (paquete publicado), Q8_0 (recomendado, en cola de rebuild), Q3_K_M (vecino inferior de referencia), F16 (referencia) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Gemma (licencia de Google para la familia Gemma) |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 4B Instruct de Google, un transformer decoder-only con atencion por ventanas alternando capas locales y globales, y escalado RoPE lineal en las capas globales con factor 8.0. El paquete Loom no modifica los pesos: expone el mismo checkpoint GGUF a traves de un runtime propio (`hrx-loom` 0.3.0) que implementa el forward pass en GPUs AMD.

No se dispone de datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la informacion proporcionada. Lo que si documenta la model card es el proceso de empaquetado: generacion con `loom-skills` en un Ryzen AI Max+ 395, y una evaluacion de fidelidad numerica frente a la referencia F16 mediante `llama-perplexity --kl-divergence` (16 ventanas de 512 tokens de wikitext-2, CPU, `-ngl 0`). El defecto conocido mas relevante es que el runtime ignoraba el escalado RoPE lineal de Gemma 3 en capas globales (corregido en `loom-skills#3`), con un error residual aun en biseccion por capas.

## Capacidades

- Generacion de texto conversacional en modo instruct (chat), con API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y comprension de lenguaje natural heredados del modelo base Gemma 3 4B Instruct.
- Generacion de codigo y matematicas basicas (capacidades del modelo base; no verificadas en este paquete por los fallos de `compare` y `sampling`).
- Capacidades multilingues del modelo base: no documentadas en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada; la variante `4b-it` de Gemma 3 se distribuye habitualmente como multimodal, pero este paquete GGUF no declara soporte de vision.
- Servicio concurrente: la model card reporta 4 streams con 271,3 tok/s agregados en decode.

## Casos de uso

- Evaluacion experimental de runtimes AMD: el paquete sirve para medir el rendimiento de `loom-serve` frente a `llama.cpp` en Strix Halo (decode +33 % a 2k, +27 % a 32k), aunque los numeros no son una comparacion justa mientras el defecto de RoPE siga abierto.
- Pruebas de integracion de API compatible con OpenAI en local: `loom-serve` expone `/v1/chat/completions`, lo que permite apuntar clientes existentes a `http://127.0.0.1:8080` sin reescribir codigo.
- Desarrollo de pipelines de cuantizacion y validacion: el paquete documenta un metodo reproducible de evaluacion de fidelidad (KLD y coincidencia top-1 frente a F16) que puede reutilizarse para validar otras cuantizaciones.
- Chat local de baja latencia en hardware AMD integrado: con 74,7 tok/s en decode con prompt corto y 60,0 tok/s a 32k de contexto, es viable para asistentes conversacionales en un equipo Strix Halo.
- Prototipado de servidores multi-stream: los 4 streams concurrentes a 271,3 tok/s agregados permiten probar arquitecturas de batching antes de pasar a GPU de datacenter.
- Banco de pruebas de regresion numerica: las pruebas `consistency`, `golden`, `compare` y `sampling` del proyecto sirven como suite de verificacion para cambios en el runtime.
- No recomendado para: atencion al cliente en produccion, generacion de codigo en CI/CD ni cualquier flujo con requisitos de calidad, dado que el paquete no pasa sus propias puertas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se documentan metricas de fidelidad numerica y de rendimiento del runtime:

| Metrica | Valor |
|---|---|
| Mean KLD vs F16 (Q4_K_M, paquete publicado) | 0,1277 |
| Same top-1 vs F16 (Q4_K_M) | 86,96 ± 0,53 % (por debajo del umbral del 95 %) |
| Mean KLD vs F16 (Q8_0, recomendado) | 0,0031 |
| Same top-1 vs F16 (Q8_0) | 98,38 ± 0,20 % (supera el umbral) |
| Same top-1 vs F16 (Q3_K_M, vecino inferior) | 80,15 ± 0,62 % |
| PPL de la referencia F16 en wikitext-2 | 19,2522 ± 1,18110 |
| Prueba `compare` | falla: 9 de 24 prompts fuera de la regla de casi-empate, gap maximo 3,8 nats |
| Prueba `sampling` | falla: variacion total del primer token 0,698 frente a un limite de 0,2 |

Rendimiento frente a llama.cpp (Strix Halo, `completion_spin_ns=4294967295`, `--pool_backing=fixed`):

| Metrica | llama.cpp | Loom | Margen | % de roofline |
|---|---|---|---|---|
| Decode tok/s, prompt corto | 71,7 | 74,7 | +4 % | 81 % |
| Decode tok/s, contexto 2k | 52,8 | 70,0 | +33 % | 81 % |
| Decode tok/s, contexto 32k | 47,2 | 60,0 | +27 % | 86 % |
| Prefill tok/s, documento 1k | 1910,1 | 2124,1 | +11 % | 32 % |
| Prefill tok/s, documento 2k | 1786,0 | 2096,5 | +17 % | 32 % |
| Prefill tok/s, documento 8k | 1784,1 | 1723,7 | -3 % | 27 % |
| Prefill tok/s, documento 16k | 1693,7 | 1418,9 | -16 % | 23 % |
| Prefill tok/s, documento 32k | 1632,4 | 1001,2 | -39 % | 17 % |
| 4 streams, decode agregado tok/s | 196,0 | 271,3 | +38 % | 78 % |

## Requisitos de hardware

- VRAM estimada: 2,49 GB para Q4_K_M (peso del archivo), 4,13 GB para Q8_0, 7,77 GB para F16; a anadir KV cache y buffers de runtime.
- Hardware de referencia: AMD Ryzen AI Max+ 395 "Strix Halo" con memoria unificada y dispositivo `amdgpu://`.
- GPU recomendadas: el paquete esta construido para la ruta AMD (ROCm/HRX); no hay datos de compatibilidad con A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, en GPUs con al menos 4 GB de VRAM para Q4_K_M; no se especifican modelos concretos.
- Opciones de despliegue: `loom-serve` (ruta Loom, experimental); la model card recomienda explicitamente usar `llama.cpp` con el GGUF original mientras el issue `#3755` siga abierto.
- Latencia y throughput: 74,7 tok/s en decode con prompt corto, 60,0 tok/s a 32k de contexto, 2124,1 tok/s en prefill de 1k y 1001,2 tok/s en prefill de 32k; 271,3 tok/s agregados con 4 streams.
- Nota de despliegue: el paquete requiere `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` con `--materialize=copy` y `loom-serve` con `--pool_backing=fixed` y `completion_spin_ns=4294967295` para reproducir las mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1bit-MONSTER/gemma-3-4b-it-loom` (Q4_K_M) | 4B | 32k | No supera puertas propias (87,0 % top-1) | Gemma | Paquete Loom, 129 descargas |
| `ggml-org/gemma-3-4b-it-GGUF` (referencia F16) | 4B | 32k | Referencia, 100 % top-1 (contra si misma) | Gemma | GGUF publico, ruta llama.cpp |
| `ggml-org/gemma-3-4b-it-GGUF` (Q8_0) | 4B | 32k | 98,38 % top-1, supera el umbral del 95 % | Gemma | GGUF publico |
| `ggml-org/gemma-3-4b-it-GGUF` (Q4_K_M) | 4B | 32k | 86,96 % top-1, por debajo del umbral | Gemma | GGUF publico |

La comparativa relevante es entre cuantizaciones y rutas de ejecucion del mismo modelo base, no entre arquitecturas distintas. No hay datos de otros modelos de 4B en la informacion proporcionada.

## Limitaciones y advertencias

- **No apto para produccion**: la model card lo declara explicitamente hasta que se cierre el issue `#3755`; las pruebas `compare` y `sampling` fallan.
- **Divergencia numerica**: la salida greedy diverge de la referencia de llama.cpp tras unos pocos tokens; 8 de 13 sondas de lectura de logits se desvian entre 3 y 7 nats desde el primer token generado.
- **Defecto de RoPE**: el escalado RoPE lineal de Gemma 3 en capas globales (factor 8.0) se ignoraba; corregido en `loom-skills#3`, pero persiste un error residual en biseccion por capas.
- **Cuantizacion por debajo del umbral**: Q4_K_M da 86,96 % de coincidencia top-1 frente al 95 % exigido por el propio autor; se recomienda Q8_0 o F16.
- **Prefill degradado en contextos largos**: -3 % a 8k, -16 % a 16k y -39 % a 32k frente a llama.cpp, atribuido al mismo defecto.
- **Pruebas sin evidencia**: `logits` y `kernel_tests` no tienen evidencia en esta build.
- **Licencia Gemma**: sujeta a los terminos de uso de Google para la familia Gemma; revisar restricciones de uso comercial antes de desplegar.
- **Idiomas**: no documentados en la informacion disponible.
- **Sesgos y alucinacion**: no hay evaluacion especifica en la informacion proporcionada; aplican los riesgos habituales de un modelo de 4B cuantizado a Q4.
- **Tamano del repo**: 0,0 GB reportado, lo que sugiere que los pesos se materializan al vuelo mediante `loom-fetch` y no estan incluidos en el repositorio.

## Enlaces

- [Hugging Face: 1bit-MONSTER/gemma-3-4b-it-loom](https://huggingface.co/1bit-MONSTER/gemma-3-4b-it-loom)
- [Modelo base GGUF: ggml-org/gemma-3-4b-it-GGUF](https://huggingface.co/ggml-org/gemma-3-4b-it-GGUF)
- [Issue de seguimiento #3755](https://github.com/1bit-MONSTER/engine/issues/3755)
- [Issue de rebuild sobre Q8_0 #3723](https://github.com/1bit-MONSTER/engine/issues/3723)
- [Repositorio Loom (ROCm/hrx-system)](https://github.com/ROCm/hrx-system)
- [Flujo loom-skills](https://github.com/loom-fun/loom-skills)
- [Sitio del ecosistema Loom](https://loom-fun.github.io/loom-dev/)
