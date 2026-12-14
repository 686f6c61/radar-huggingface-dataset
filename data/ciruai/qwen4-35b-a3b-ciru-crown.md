# ciruai/Qwen4-35B-A3B-Ciru-CROWN

## Resumen

Ciru CROWN (nombre interno `Sovereign-78`) es una cuantización de alta fidelidad del modelo multimodal `Qwen4-35B-A3B` de Alibaba Qwen, publicada por Ciru Labs (usuario `ciruai` en Hugging Face). No es un modelo nuevo entrenado desde cero, sino una reconstrucción de pesos de tipo Q8 con esquemas de cuantización mixtos y kernels específicos para el hardware AMD Strix Halo (arquitectura `gfx1151` con 128 GB de memoria unificada), ejecutada sobre el runtime propietario HRX / Loom 0.3.0.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35B parámetros totales y aproximadamente 3B activos por token (indicado por el sufijo A3B), con capacidades de texto y visión (pipeline `image-text-to-text`). Ciru CROWN reduce el peso del núcleo a 31,55 GiB, un 6,15 GiB menos que la cuantización de referencia de Unsloth `UD-Q8_K_XL`, manteniendo una divergencia KL frente a BF16 baja (0,0168 en WikiText-2 4K) y un rendimiento de generación de código de 94,31% en HumanEval de tres pasadas.

La relevancia actual reside en su enfoque: demuestra que es posible ejecutar un modelo MoE multimodal de 35B en hardware de consumo de gama alta (AMD Ryzen AI Max+ 395 con GPU integrada Radeon 8060S) con velocidades de prefill superiores a 3.300 tok/s y decodificación de 114–151 tok/s, mediante kernels personalizados de atención y decodificación especulativa bit-exacta. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + visión), base Qwen4-35B-A3B |
| Parametros totales | 35B (aproximado por el nombre; recuento de pesos en metadatos del Hub: 395.158.784 tensores de pesos completos) |
| Parametros activos | Aproximadamente 3B (sufijo A3B del modelo base) |
| Longitud de contexto | Hasta 32K verificado en pruebas de recuperación (needle a 32K); contexto máximo del modelo base no disponible |
| Tipos de cuantizacion | Mixta: Q8_0 en columna densa/atención/hiperconexión, 7,25 bits Wave32-SoA `G7U_Fscale` en gate+up del MoE, Q8_0 puro de 16K en down del MoE, 6,25 bits `G6U_Fscale` en LM head, `Q4_K` en drafter DFlash2 |
| Idiomas soportados | No disponible en la informacion proporcionada (la model card menciona pruebas multilingües en el holdout, sin listar idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion propia compatible con runtime Loom/HRX) |

## Arquitectura y entrenamiento

El modelo base `Qwen4-35B-A3B` es un transformer de mezcla de expertos con capacidades multimodales (entrada de imagen y texto), del que esta ficha no dispone de detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada. Ciru CROWN no reentrena el modelo: aplica una cuantización post-entrenamiento con esquemas diferenciados por componente. La columna densa, la atención y las hiperconexiones se mantienen en `Q8_0`; las proyecciones gate y up del MoE se cuantizan a 7,25 bits con `G7U_Fscale` mediante GPTQ por columna por experto (80K) y descenso de coordenadas con Hessiano; la proyección down del MoE se mantiene en `Q8_0` puro de 16K para preservar la fidelidad en código; y el LM head se reduce a 6,25 bits con `G6U_Fscale`, ahorrando 142 MB por token de tráfico de memoria.

La innovación técnica destacable es el kernel de prefill QSA con máscara exacta y unión completa (`B_q = 4`, hasta 2.048 bloques), que elimina el límite de truncamiento de 640 bloques presente en versiones anteriores de Loom y recupera la fidelidad de prefill en el rango 2K–4K. Además, incorpora un drafter DFlash2 híbrido `B=8 -> B=16` con `Q4_K` bit-exacto (0 ULP) para decodificación especulativa, y soporte de MTP (multi-token prediction). El resultado es un conjunto de pesos de 31,55 GiB con fidelidad cercana a Q8 en prompts cortos y largos.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto largo (hasta 32K verificado).
- Generación de código de alta fidelidad: 94,31% en HumanEval de tres pasadas con 0/492 fences incompletos.
- Capacidades matemáticas y de razonamiento evaluadas en el holdout de 384 secuencias (código, matemáticas, JSON, sistemas, SQL, multilingüe y prosa).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), heredado del modelo base multimodal.
- Soporte de decodificación especulativa con drafter DFlash2 integrado.
- Soporte de MTP (multi-token prediction) para acelerar la decodificación.
- Tool calling y function calling: no confirmado explícitamente en la información proporcionada; se heredaría del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmado explícitamente en la información proporcionada.
- Capacidades multilingües: evaluadas parcialmente en el holdout, sin lista de idiomas disponible.

## Casos de uso

- Asistencia de código en local sobre hardware AMD Strix Halo: el modelo mantiene Q8 en la proyección down del MoE y logra 94,31% en HumanEval, por lo que es adecuado para autocompletado y generación de funciones en entornos de desarrollo sin GPU dedicada, aprovechando los 31,55 GiB de pesos que caben en 128 GB de memoria unificada.
- Análisis de documentos largos con entrada de imagen: al soportar image-text-to-text y contexto de 32K, puede procesar capturas, diagramas o PDFs renderizados junto con texto extenso en una sola pasada, con prefill de 3.393 tok/s a 32K.
- Procesamiento por lotes de prompts largos en servidor único: el modo prefill de 8K libera unos 11 GB de memoria de trabajo y reduce a la mitad las pausas de otros flujos durante la lectura de prompts largos, útil para pipelines que alternan peticiones cortas y largas.
- Recuperación aumentada (RAG) con contexto extenso: la ventana de 32K verificada con 100% de recuperación exacta de passkey a 50% de profundidad permite inyectar varios fragmentos documentales sin degradación significativa.
- Evaluación de fidelidad de cuantizaciones: el repositorio incluye recibos de calibración (KLD, Top-1, PPL frente a BF16) y checksums SHA-256, lo que lo convierte en referencia para investigadores que comparan esquemas de cuantización mixta.
- Despliegue en estaciones de trabajo con memoria unificada: al estar optimizado para `gfx1151` y el runtime Loom, encaja en equipos AMD Ryzen AI Max+ 395 para inferencia local de un MoE de 35B con decodificación de 114–151 tok/s.
- Generación de JSON y SQL estructurado: el holdout incluye pruebas específicas de JSON y SQL con Top-1 del 96,61%, adecuado para extracción de datos y consultas generadas.

## Benchmarks y rendimiento

Fidelidad frente a BF16 (WikiText-2 4K y holdout de 384 secuencias):

| Build | Pesos principales | KLD Wiki-4K | Top-1 Wiki-4K | KLD Holdout-384 | Top-1 Holdout-384 | HumanEval 3 pasadas |
|---|---:|---:|---:|---:|---:|---:|
| Unsloth `UD-Q8_K_XL` | 37,7 GiB | 0,0142 | 94,72% | 0,0157 | 96,09% (369/384) | — |
| Ciru CROWN (este) | 31,55 GiB | 0,0168 (4K completo) / 0,0155 (prefill 2K–4K) | 94,24% / 94,12% (prefill) | 0,0182 | 96,61% (371/384) | 154,67/164 (94,31%, 0/492 fences) |
| CiruHaloUltra (`Q8_0` RTN) | 35,4 GiB | 0,0171 | 94,36% | 0,0182 | 95,83% (368/384) | — |
| AtomicChat `Q8_0` | 35,0 GiB | 0,0262 | 91,70% | 0,0197 | 96,09% (369/384) | — |
| Unsloth `UD-Q4_K_XL` | 23,0 GiB | 0,0321 | 91,96% | 0,0331 | 95,05% (365/384) | — |
| Ciru MASTERCLASS v6.0 (`G4`) | 17,59 GiB | 0,0759 | 87,32% | 0,0484 | 93,49% (359/384) | 154,33/164 (94,11%, 0/492 fences) |

Verificación de prefill en prompts largos (WikiText-2, 510 posiciones por corte):

| Corte de prefill | KLD medio | Top-1 | PPL (ref. BF16) |
|---|---:|---:|---:|
| 2048 | 0,0209 | 93,33% (476/510) | 9,31 (BF16 9,04) |
| 3072 | 0,0142 | 94,12% (480/510) | 6,11 (BF16 6,05) |
| 3840 | 0,0113 | 94,90% | 8,66 (BF16 8,65) |
| Pool de 6 cortes (1.530 posiciones) | 0,0155 | 94,12% (1.440/1.530) | 7,90 (BF16 7,79) |

Rendimiento en AMD Strix Halo (`gfx1151`, 128 GB unificada, Loom 0.3.0):

| Contexto | Tokens de prompt | TTFT | Velocidad de prefill | Notas |
|---|---:|---:|---:|---|
| 4K | 4.094 | 1,22 s | 3.359 tok/s | QSA con máscara exacta |
| 16K | 16.387 | 4,72 s | 3.474 tok/s | Media de 2 ejecuciones sin caché |
| 32K needle | 31.996 | 9,43 s | 3.393 tok/s | 100% recuperación de passkey a 50% de profundidad, 90,5 tok/s TG |

Modo prefill 8K (comparativa de velocidad): 3.257 frente a 3.353 tok/s en 17,5K tokens; 3.229 frente a 3.316 tok/s en 35,8K; 3.168 frente a 3.262 tok/s en 67,8K. Decodificación de un solo flujo con DFlash2: 114,5–151,7 tok/s.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 31,55 GiB de pesos principales más overhead de trabajo; en modo prefill de 8K se liberan unos 11 GB de memoria de trabajo.
- GPU recomendadas: AMD Strix Halo `gfx1151` (Ryzen AI Max+ 395, Radeon 8060S, 128 GB LPDDR5X) es el objetivo principal y verificado. Otras GPU no están validadas en la información proporcionada.
- Cabe en GPU de consumo: sí, en equipos con memoria unificada de 128 GB como Strix Halo; no se dispone de datos para GPU discretas de consumo (RTX 4090 de 24 GB no podría alojar los 31,55 GiB completos).
- Opciones de despliegue: runtime HRX / Loom 0.3.0 con `--pool_backing=elastic`; variantes de perfil `vision-dflash-1m-c8` y `vision-dflash-1m-c8-prefill8k`. Soporte de vLLM, llama.cpp, Ollama o TGI no confirmado en la información proporcionada.
- Latencia y throughput: TTFT de 1,22 s a 4K, 4,72 s a 16K y 9,43 s a 32K; prefill de 3.359–3.474 tok/s; decodificación de 114,5–151,7 tok/s en un solo flujo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KLD Wiki-4K | Top-1 Holdout | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Ciru CROWN (este) | 35B MoE (~3B activos) | 32K verificado | 0,0168 | 96,61% | Apache 2.0 | Hugging Face (GGUF, runtime Loom) |
| Unsloth `UD-Q8_K_XL` | 35B MoE (~3B activos) | No disponible | 0,0142 | 96,09% | Apache 2.0 (base) | Hugging Face |
| CiruHaloUltra (`Q8_0` RTN) | 35B MoE (~3B activos) | No disponible | 0,0171 | 95,83% | Apache 2.0 (base) | Hugging Face |
| Ciru MASTERCLASS v6.0 (`G4`) | 35B MoE (~3B activos) | No disponible | 0,0759 | 93,49% | Apache 2.0 (base) | Hugging Face |

## Limitaciones y advertencias

- La cuantización introduce divergencia respecto a BF16: KLD de 0,0168 en WikiText-2 4K y 0,0182 en el holdout, con Top-1 ligeramente inferior al de Unsloth en Wiki-4K (94,24% frente a 94,72%).
- El rendimiento está validado exclusivamente en AMD Strix Halo (`gfx1151`) con el runtime Loom 0.3.0; no hay datos de funcionamiento en otras GPU o runtimes, y el formato GGUF propio puede no ser portable a llama.cpp u otros motores estándar.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información proporcionada.
- Sesgos conocidos del modelo base no documentados en la información proporcionada.
- Idiomas soportados no listados; el holdout incluye pruebas multilingües pero sin especificar cobertura.
- El límite de contexto máximo del modelo base no está confirmado; las pruebas verifican hasta 32K.
- La licencia Apache 2.0 permite uso comercial, pero el runtime Loom/HRX es software propietario de Ciru Labs y puede tener sus propias restricciones no detalladas aquí.
- El repositorio ocupa 57,9 GB, lo que requiere espacio de almacenamiento considerable y memoria unificada de 128 GB para el perfil completo.
- Los benchmarks de velocidad son de un único equipo (Sozo) y pueden no reproducirse en configuraciones distintas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ciruai/Qwen4-35B-A3B-Ciru-CROWN
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano de 4 bits (Ciru MASTERCLASS v6.0): https://huggingface.co/ciruai/Qwen4-35B-A3B-Ciru-MASTERCLASS
- Recibo de calibración Sozo: benchmarks/sovereign78-sozo-qualification.json (dentro del repositorio)
- Checksums SHA-256: SHA256SUMS (dentro del repositorio)
- Créditos y licencias: NOTICE.md (dentro del repositorio)
