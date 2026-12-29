# 1bit-MONSTER/Flint-v1.1-GGUF-loom

## Resumen

Flint-v1.1-GGUF-loom es un paquete de inferencia para AMD Loom (extensión `.loom` más un `model.json`) que encapsula el checkpoint GGUF `flint-v1.1-UD-Q4_K_XL.gguf` del repositorio `unsloth/flint-v1.1-GGUF`, sin modificar los pesos. Lo publica el usuario 1bit-MONSTER y está orientado a ejecutar el modelo Flint v1.1 en hardware AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151) mediante el servidor `loom-serve`, que expone una API compatible con OpenAI en `/v1/chat/completions`.

El paquete no aporta un modelo nuevo: es una capa de despliegue y validación de correctitud sobre un GGUF cuantizado en UD-Q4_K_XL (25,11 GB). Su relevancia ahora radica en que documenta de forma transparente una medición de degradación de cuantización: frente al GGUF BF16 de referencia (PPL 96,9237 ± 8,17503), este cuantizado obtiene 82,4 % de coincidencia en top-1 (KLD media 0,3943), por debajo del umbral de calidad del 95 % que el propio autor del paquete exige. Ningún fichero del repositorio base supera ese umbral; el mejor, Q8_0 (42,35 GB), alcanza el 88,11 %.

El modelo subyacente se distribuye bajo licencia Apache 2.0 y declara una ventana de contexto de 262.144 tokens por petición, soporte de tool calling y modo razonamiento siempre activo. Los parámetros totales, la arquitectura interna y los idiomas del modelo base no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Flint v1.1; el paquete es una capa Loom sobre GGUF) |
| Parametros totales | No disponible (el fichero cuantizado UD-Q4_K_XL pesa 25,11 GB; el BF16, 79,63 GB en 3 shards) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens por petición (según la tabla de características del paquete) |
| Tipos de cuantizacion | GGUF: BF16, Q8_0, UD-Q6_K_XL, UD-Q5_K_XL, UD-Q4_K_XL (este paquete), UD-Q3_K_XL |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (contenido en un paquete `.loom` con `model.json`; fichero base `flint-v1.1-UD-Q4_K_XL.gguf`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Flint v1.1 ni su procedimiento de entrenamiento: no se documentan número de capas, tipo de atención, tokens de entrenamiento, composición del dataset ni si hubo etapas de RLHF o DPO. Lo que sí se documenta es el proceso de empaquetado: el paquete se generó en un AMD Ryzen AI Max+ 395 «Strix Halo» con el flujo `loom-skills` de Loom, y contiene programas `.loom` precompilados más un `model.json` que enlaza el GGUF `flint-v1.1-UD-Q4_K_XL.gguf` de `unsloth/flint-v1.1-GGUF` en una revisión concreta.

La innovación técnica destacable del paquete reside en sus puertas de correctitud frente a la referencia de llama.cpp: 65/65 tests unitarios de kernels superados, coincidencia de tokens greedy y top-5 log-probs en documentos de 1k a 32k, verificación de consistencia en concurrencia (4 peticiones simultáneas), comprobación del bucle multi-turno de tool calling y validación de parámetros de muestreo (temperature, top_k, seed). La puerta de lectura de logits en host (`llm.logits`) aparece marcada como «sin evidencia», y las de visión, decodificación especulativa y «thinking off» no son aplicables.

El paquete también publica una escalera de medición (16 ventanas × 512 tokens de wikitext-2, CPU, `llama-perplexity --kl-divergence` de un fork de llama.cpp en el commit 345dbad3c): BF16 (79,63 GB) 100 % top-1; Q8_0 (42,35 GB) 88,11 ± 0,51 %; UD-Q6_K_XL (36,37 GB) 87,35 ± 0,52 %; UD-Q5_K_XL (29,97 GB) 85,91 ± 0,55 %; UD-Q4_K_XL (25,11 GB) 82,40 ± 0,60 %; UD-Q3_K_XL (18,54 GB) 73,55 ± 0,69 %.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Tool calling en formato OpenAI (`tools` y `tool_calls`), con verificación de relleno exacto del prompt y reutilización de historial en bucles agénticos multi-turno.
- Modo razonamiento (etiquetas think) siempre activo; no hay control de esfuerzo de razonamiento.
- Muestreo configurable: `temperature`, `top_p`, `top_k` y `seed`.
- Ventana de contexto de 262.144 tokens por petición.
- Concurrencia de hasta 4 peticiones simultáneas.
- Límite de salida de 4.096 tokens por petición (preset `max_tokens`).
- Visión, audio y decodificación especulativa: no soportados («no aplicable»).
- Capacidades multilingües: no disponibles en la información.

## Casos de uso

- Despliegue local en hardware Strix Halo: el paquete está generado y validado para AMD Ryzen AI Max+ 395 (gfx1151) con `loom-serve` y backend `amdgpu://`; resulta adecuado para laboratorios o desarrolladores que quieren servir un modelo de contexto largo en una APU sin GPU dedicada.
- Procesamiento de documentos extensos: con 262.144 tokens de contexto por petición, permite ingestas de contratos, informes o bases de código en una sola llamada, siempre que se acepte la degradación del cuantizado Q4.
- Asistentes conversacionales con herramientas: el soporte de tool calling en formato OpenAI y la puerta `agent` superada habilitan integración directa en clientes que ya hablan la API de OpenAI, con hasta 4 peticiones concurrentes.
- Evaluación reproducible de cuantizaciones: la escalera KLD/top-1 publicada y los scripts de puertas de correctitud sirven como banco de pruebas para medir cuánto pierde cada cuantización GGUF respecto al BF16 sobre wikitext-2.
- Sustitución piloto de llama.cpp en pipelines existentes: la verificación «greedy output vs llama.cpp token a token» con divergencias solo en casi-empates permite migrar un endpoint llama.cpp a `loom-serve` manteniendo la salida esperada en tareas deterministas.
- Informe de calidad previo a producción: el aviso explícito «below our quality bar» con cifras (82,4 % top-1) es útil para comités técnicos que deciden si un cuantizado de 25,11 GB es aceptable para su caso de uso o si deben subir a Q8_0 (42,35 GB) o al BF16.
- Prototipado con cargas concurrentes: la puerta `consistency` acredita que 4 peticiones simultáneas producen las mismas salidas que peticiones aisladas, lo que permite probar servidores de desarrollo multiusuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos numéricos son las métricas de fidelidad de cuantización del paquete frente al GGUF BF16 de referencia (`unsloth/flint-v1.1-GGUF`, revisión `3a53d35c`, PPL 96,9237 ± 8,17503, 16 ventanas × 512 tokens de wikitext-2-raw, CPU, fork de llama.cpp en 345dbad3c):

| Fichero | Tamaño | KLD media vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| `flint-v1.1-BF16-00001-of-00003.gguf` (referencia) | 79,63 GB (3 shards) | 0,0000 | 100,00 % |
| `flint-v1.1-Q8_0.gguf` | 42,35 GB | 0,2520 | 88,11 ± 0,51 % |
| `flint-v1.1-UD-Q6_K_XL.gguf` | 36,37 GB | 0,2562 | 87,35 ± 0,52 % |
| `flint-v1.1-UD-Q5_K_XL.gguf` | 29,97 GB | 0,2963 | 85,91 ± 0,55 % |
| `flint-v1.1-UD-Q4_K_XL.gguf` (este paquete) | 25,11 GB | 0,3943 | 82,40 ± 0,60 % |
| `flint-v1.1-UD-Q3_K_XL.gguf` | 18,54 GB | 0,5749 | 73,55 ± 0,69 % |

El umbral de calidad declarado por el autor del paquete es del 95 % de coincidencia top-1; ningún fichero de la escalera lo supera. No hay mediciones de throughput ni latencia en Strix Halo: la model card indica explícitamente que no se ha medido rendimiento en ese dispositivo.

## Requisitos de hardware

- VRAM/memoria: el fichero del paquete (UD-Q4_K_XL) ocupa 25,11 GB, de modo que el modelo completo debe residir en memoria de GPU o memoria unificada; la referencia BF16 requiere 79,63 GB y Q8_0, 42,35 GB.
- Objetivo principal: AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151), dispositivo donde se generó el paquete; el backend de ejecución es `amdgpu://` con `loom-serve`.
- GPU NVIDIA o consumer discretas: no disponible; la información no documenta soporte ni pruebas en A100, H100 u RTX 4090.
- Opciones de despliegue: `hrx-loom[hf]==0.3.0` (instalable con pipx), `loom-fetch` para descargar el paquete y `loom-serve --model=flint-v1.1 --device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`; el GGUF subyacente es compatible con llama.cpp según las puertas de correctitud, y existe el repositorio sin empaquetar `unsloth/flint-v1.1-GGUF`.
- Concurrencia: 4 peticiones simultáneas; salida máxima de 4.096 tokens por petición.
- Latencia y throughput: no disponibles; la model card indica que no se han medido métricas de rendimiento en Strix Halo.

## Comparativa con modelos similares

| Aspecto | Flint-v1.1-GGUF-loom (UD-Q4_K_XL) | unsloth/flint-v1.1-GGUF (Q8_0) | unsloth/flint-v1.1-GGUF (BF16) |
|---|---|---|---|
| Tipo | Paquete Loom sobre GGUF | GGUF cuantizado con llama.cpp | GGUF de referencia en precisión completa |
| Tamaño | 25,11 GB | 42,35 GB | 79,63 GB (3 shards) |
| Coincidencia top-1 vs BF16 | 82,40 ± 0,60 % | 88,11 ± 0,51 % | 100,00 % (referencia) |
| KLD media | 0,3943 | 0,2520 | 0,0000 |
| Licencia | Apache 2.0 | Apache 2.0 (heredada) | Apache 2.0 (heredada) |
| Motor | `loom-serve` (AMD Loom) | llama.cpp o cualquier runtime GGUF | llama.cpp o cualquier runtime GGUF |
| Estado de calidad declarado | Por debajo del umbral del 95 % | Por debajo del umbral del 95 % | Referencia de calidad |

No se dispone de comparativas con modelos de otros autores de la misma categoría (mismo tamaño o misma tarea) en la información proporcionada.

## Limitaciones y advertencias

- Degradación de cuantización notable: el UD-Q4_K_XL elegido para este paquete pierde 17,6 puntos porcentuales de coincidencia top-1 frente al BF16 (82,40 % frente a 100 %) y triplica la KLD respecto a Q8_0. El propio autor lo marca como «por debajo de nuestra barra de calidad» y recomienda usar el GGUF de precisión completa si importa la calidad.
- Ningún fichero del repositorio base cumple el umbral del 95 %; el mejor, Q8_0, llega al 88,11 %. Si se requiere máxima fidelidad, hay que ir al BF16 (79,63 GB).
- Sin mediciones de rendimiento en Strix Halo: no hay datos de latencia ni throughput, por lo que no puede dimensionarse un despliegue en producción solo con esta información.
- La puerta de lectura de logits en host (`llm.logits`) no tiene evidencia; funciones que dependan de logits en host no están verificadas.
- Modo razonamiento siempre activo y sin control de esfuerzo: no puede desactivarse el «thinking», lo que consume tokens de salida y puede afectar a la latencia y al límite de 4.096 tokens por petición.
- Límite de concurrencia de 4 peticiones y de 4.096 tokens de salida: puede ser insuficiente para servicios de alto tráfico o generaciones largas.
- Idiomas soportados, sesgos conocidos y riesgo de alucinación: no documentados en la información disponible; al ser un cuantizado de un modelo sin estos datos de model card en el paquete, debe asumirse el comportamiento del modelo base Flint v1.1.
- Licencia Apache 2.0 declarada en el paquete y etiqueta heredada del modelo base; el fichero `model.json` no documenta restricciones adicionales, pero conviene verificar la licencia del repositorio `unsloth/flint-v1.1-GGUF` antes de uso comercial.
- Dependencia de un ecosistema incipiente: requiere el cliente `hrx-loom` 0.3.0 y el backend AMD Loom; la disponibilidad y madurez fuera de Strix Halo no está documentada.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/Flint-v1.1-GGUF-loom
- Modelo base: https://huggingface.co/unsloth/flint-v1.1-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
