# ciruai/Qwen4-35B-A3B-Ciru-CROWN

## Resumen

Ciru CROWN (`Sovereign-78`) es una cuantizacion Q8-class del modelo multimodal Qwen4-35B-A3B, desarrollada por Ciru Labs y publicada en Hugging Face bajo el identificador `ciruai/Qwen4-35B-A3B-Ciru-CROWN`. Se trata de una build GGUF especializada para AMD Strix Halo (`gfx1151`, 128 GB de memoria unificada) que se ejecuta sobre el runtime HRX / Loom 0.3.0. El modelo base es Qwen/Qwen4-35B-A3B, una arquitectura Mixture-of-Experts con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, segun la nomenclatura A3B.

El problema que resuelve es la perdida de fidelidad asociada a la cuantizacion uniforme `Q8_0` con redondeo RTN en modelos MoE grandes sobre hardware de memoria unificada. Ciru CROWN combina una espina densa/atencion/hiperconexion en `Q8_0` con cuantizacion mixta por componente: gate y up del MoE en 7,25 bits (`G7U_Fscale`), down del MoE en `Q8_0` puro de 16K, y LM head en 6,25 bits (`G6U_Fscale`), logrando 31,55 GiB de pesos principales frente a los 37,7 GiB de Unsloth `UD-Q8_K_XL` o los 35,4 GiB de `CiruHaloUltra`.

Es relevante ahora porque demuestra que es posible mantener fidelidad cercana a BF16 en un modelo MoE de 35B con vision sobre una APU de consumo profesional (Ryzen AI Max+ 395 con 128 GB LPDDR5X), con velocidades de prefill de 3.400-3.500 tok/s y decodificacion de 114-152 tok/s en un solo stream, algo que hasta hace poco requeria GPUs de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, base Qwen4-35B-A3B |
| Parametros totales | ~35B (395.158.784 segun metadatos de pesos del Hub, probablemente parciales o de un shard) |
| Parametros activos | ~3B (denominacion A3B del modelo base) |
| Longitud de contexto | Hasta 32K verificado en pruebas de needle; contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | GGUF: `Q8_0` (espina densa/atencion), `G7U_Fscale` 7,25 bits (MoE gate+up), `Q8_0` 16K (MoE down), `G6U_Fscale` 6,25 bits (LM head), `Q4_K` hybrid (DFlash2 drafter) |
| Idiomas soportados | No disponible (la model card menciona pruebas multilingues en holdout pero no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano de pesos principales | 31,55 GiB |
| Tamano del repositorio | 57,9 GB |
| Pipeline | image-text-to-text (texto y vision) |
| Runtime objetivo | HRX / Loom 0.3.0 sobre AMD Strix Halo (`gfx1151`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture-of-Experts con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. Ciru CROWN no reentrena el modelo: es una cuantizacion post-entrenamiento (PTQ) que aplica tecnicas avanzadas de compresion por componente en lugar del redondeo uniforme `Q8_0` RTN. En concreto, la espina densa, atencion e hiperconexiones se mantienen en `Q8_0`; el gate y up del MoE se cuantizan a 7,25 bits usando `G7U_Fscale` con Col-GPTQ por cono enrutado por experto (80K) y descenso de coordenadas con Hessiano; el down del MoE se mantiene en `Q8_0` puro de 16K; y el LM head se comprime a 6,25 bits con `G6U_Fscale`, lo que reduce el trafico de memoria en 142 MB por token frente a `Q8_0`.

La innovacion tecnica mas destacable es el kernel de prefill QSA con mascara exacta y union completa `B_q = 4`, que elimina el limite de truncamiento de 640 bloques presente en builds anteriores de Loom y recupera la fidelidad de prefill en el rango 2K-4K sin penalizacion de velocidad. Ademas, incorpora un drafter DFlash2 hybrido `Q4_K` con decodificacion especulativa bit-exacta de 0 ULP (`B=8 -> B=16`), y soporte de MTP (multi-token prediction). La cuantizacion se ha calibrado y validado contra logits BF16 exactos en WikiText-2 4K (4.094 posiciones puntuadas) y un holdout de 12 secuencias de 384 tokens (codigo, matematicas, JSON, sistemas, SQL, multilingue y prosa).

## Capacidades

- Generacion de texto multimodal: el pipeline es image-text-to-text, por lo que acepta imagenes y texto como entrada.
- Razonamiento y generacion de codigo: validado con HumanEval en 3 pasadas sobre 492 tareas, con 154,67/164 (94,31%) y 0/492 fences incompletos.
- Matematicas y tareas estructuradas: el holdout incluye math, JSON y SQL, con 96,61% Top-1 frente a BF16.
- Soporte de tool calling y function calling: la model card referencia un recibo de "Strict tools & composable context", lo que indica soporte verificado de herramientas estrictas y contexto composable.
- Capacidades agenticas y razonamiento multi-paso: existe un recibo de cualificacion "Agentic & Italian" que sugiere evaluacion en escenarios agenticos y en italiano.
- Recuperacion de aguja en contexto largo: 100% de acierto exacto en passkey retrieval a 32K de contexto y 50% de profundidad.
- Decodificacion especulativa con DFlash2 y multi-token prediction (MTP) para acelerar la generacion.
- Cache de prefijo en NVMe: la model card referencia un recibo de "NVMe prefix cache", util para reutilizar prefijos largos entre peticiones.
- Capacidades multilingues: parcialmente evidenciadas por el holdout multilingue y el recibo en italiano, aunque no se detalla la lista de idiomas.

## Casos de uso

- Asistencia de codigo en local sobre estacion de trabajo: con 94,31% en HumanEval y soporte de tool calling, el modelo puede integrarse en un IDE o pipeline de CI/CD para autocompletado, generacion de tests y revision de codigo, ejecutandose integramente en una APU Strix Halo sin depender de la nube.
- Atencion al cliente multimodal: al aceptar imagen y texto, puede gestionar conversaciones multi-turno donde el usuario adjunta capturas o documentos, con ventana de hasta 32K tokens verificada para mantener historial largo.
- Analisis de documentos largos con cache de prefijo: el soporte de cache de prefijo en NVMe permite reutilizar el contexto de manuales o contratos entre consultas, reduciendo el coste de prefill en flujos de preguntas y respuestas sobre el mismo documento.
- Agentes autonomos con herramientas: el soporte verificado de tool calling estricto y contexto composable lo hace adecuado para agentes que encadenan llamadas a APIs, consultas SQL y operaciones de fichero en varios pasos.
- Procesamiento de datos estructurados: su rendimiento en JSON y SQL del holdout (96,61% Top-1) lo hace util para extraccion de campos, generacion de consultas y validacion de esquemas en pipelines ETL.
- Despliegue soberano en hardware de consumo profesional: para organizaciones que requieren inferencia local por privacidad o cumplimiento, el modelo cabe en 128 GB de memoria unificada de una APU Ryzen AI Max+ 395 con velocidades de 3.400-3.500 tok/s en prefill y 114-152 tok/s en decodificacion.
- Razonamiento sobre imagenes tecnicas: diagramas, capturas de error o tablas escaneadas pueden procesarse junto con instrucciones de texto para diagnostico o documentacion.

## Benchmarks y rendimiento

Fidelidad frente a BF16 en WikiText-2 4K (4.094 posiciones) y Holdout-384 (384 posiciones finales):

| Build | Pesos principales | Wiki-4K KLD ↓ | Wiki-4K Top-1 ↑ | Holdout-384 KLD ↓ | Holdout-384 Top-1 ↑ | HumanEval 3-Pass |
|---|---:|---:|---:|---:|---:|---:|
| Unsloth `UD-Q8_K_XL` | 37,7 GiB | 0,0142 | 94,72% | 0,0157 | 96,09% (369/384) | — |
| Ciru CROWN (esta release) | 31,55 GiB | 0,0168 (full 4K) / 0,0155 (prefill 2K-4K) | 94,24% / 94,12% | 0,0182 | 96,61% (371/384) | 154,67/164 (94,31%, 0/492 fences) |
| `CiruHaloUltra` (`Q8_0` RTN) | 35,4 GiB | 0,0171 | 94,36% | 0,0182 | 95,83% (368/384) | — |
| AtomicChat `Q8_0` | 35,0 GiB | 0,0262 | 91,70% | 0,0197 | 96,09% (369/384) | — |
| Unsloth `UD-Q4_K_XL` | 23,0 GiB | 0,0321 | 91,96% | 0,0331 | 95,05% (365/384) | — |
| `Ciru MASTERCLASS v6.0` (`G4`) | 17,59 GiB | 0,0759 | 87,32% | 0,0484 | 93,49% (359/384) | 154,33/164 (94,11%, 0/492 fences) |

Verificacion de prefill en contexto largo (WikiText-2, 255 posiciones x 2 chunks = 510 posiciones por corte):

| Corte de prefill | KLD medio ↓ | Top-1 ↑ | PPL (ref BF16) |
|---|---:|---:|---:|
| Cut 2048 | 0,0209 | 93,33% (476/510) | 9,31 (BF16 9,04) |
| Cut 3072 | 0,0142 | 94,12% (480/510) | 6,11 (BF16 6,05) |
| Cut 3840 | 0,0113 | 94,90% | 8,66 (BF16 8,65) |
| Pool 6 cortes (1.530 posiciones) | 0,0155 (mediana 0,0066, p95 0,0598) | 94,12% (1.440/1.530) | 7,90 (BF16 7,79) |

Rendimiento en AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, 128 GB LPDDR5X, Loom 0.3.0, `--pool_backing=elastic`):

| Contexto | Tokens de prompt | TTFT | Velocidad de prefill | Notas |
|---|---:|---:|---:|---|
| 4K | 4.094 | 1,22 s (1,21 s warm) | 3.359 tok/s (3.381 warm) | Prefill QSA con mascara exacta |
| 16K | 16.387 | 4,72 s (4,70 s best) | 3.474 tok/s (3.484 best) | Media de 2 ejecuciones sin cache |
| 32K Needle | 31.996 | 9,43 s | 3.393 tok/s | 100% passkey exacto a 50% de profundidad (90,5 tok/s TG) |

Opcion de prefill en bloques de 8K (`vision-dflash-1m-c8-prefill8k`): libera unos 11 GB de memoria de trabajo y reduce a la mitad la pausa de otros streams durante la lectura de un prompt largo (2,8 s frente a 5,4 s en un prefill de 100K tokens), con un coste aproximado del 3% en velocidad de prefill masivo.

## Requisitos de hardware

- VRAM/memoria estimada: 31,55 GiB de pesos principales, mas overhead de runtime y cache KV; el repo completo ocupa 57,9 GB en disco. El hardware de referencia dispone de 128 GB de memoria unificada.
- GPU objetivo principal: AMD Strix Halo (`gfx1151`), es decir, APU Ryzen AI Max+ 395 con Radeon 8060S y 128 GB LPDDR5X.
- GPU de centro de datos: no es el objetivo de esta build, que esta cuantizada y optimizada para el runtime HRX / Loom 0.3.0 sobre `gfx1151`; no se han publicado resultados en A100, H100 u otras GPU.
- GPU de consumo: no cabe en tarjetas consumer convencionales de 24 GB (RTX 4090) por el tamano de pesos de 31,55 GiB; si cabe en configuraciones con 48 GB o mas de memoria, o en el hardware Strix Halo de 128 GB.
- Opciones de despliegue: HRX / Loom 0.3.0 (runtime objetivo declarado). El formato es GGUF, por lo que en teoria podria cargarse en otros runtimes compatibles con GGUF, pero no se ha validado su rendimiento fuera de Loom.
- Latencia y throughput: TTFT de 1,22 s para 4K, 4,72 s para 16K y 9,43 s para 32K; prefill de 3.359-3.474 tok/s; decodificacion de 114,5-151,7 tok/s en un solo stream con DFlash2 de 0 ULP; 90,5 tok/s en la prueba de 32K.
- Cache de prefijo en NVMe disponible para reutilizar prefijos largos entre peticiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad Wiki-4K Top-1 | Pesos principales | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ciru CROWN (esta release) | ~35B MoE (~3B activos) | 32K verificado | 94,24% | 31,55 GiB | Apache 2.0 | Hugging Face (GGUF, Loom) |
| Unsloth `UD-Q8_K_XL` | ~35B MoE | No disponible | 94,72% | 37,7 GiB | Apache 2.0 (heredada del base) | Hugging Face |
| `CiruHaloUltra` (`Q8_0` RTN) | ~35B MoE | No disponible | 94,36% | 35,4 GiB | Apache 2.0 | Hugging Face |
| AtomicChat `Q8_0` | ~35B MoE | No disponible | 91,70% | 35,0 GiB | Apache 2.0 | Hugging Face |
| `Ciru MASTERCLASS v6.0` (`G4`) | ~35B MoE | No disponible | 87,32% | 17,59 GiB | Apache 2.0 | Hugging Face |

La ventaja diferencial de Ciru CROWN es el equilibrio entre tamano y fidelidad: 31,55 GiB con 94,24% Top-1, frente a 37,7 GiB con 94,72% en Unsloth `UD-Q8_K_XL` (6,15 GiB mas) y 35,4 GiB con 94,36% en `CiruHaloUltra`. Frente a la build de 4 bits `Ciru MASTERCLASS v6.0` (17,59 GiB, 87,32% Top-1), CROWN sacrifica 14 GiB adicionales a cambio de unos 7 puntos de Top-1 y una KLD de 0,0168 frente a 0,0759.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida de fidelidad medible: KLD de 0,0168 en WikiText-2 4K frente a BF16, con p95 de 0,0626 en posiciones individuales; en el holdout de codigo, matematicas y SQL la KLD es de 0,0182. No es equivalente a BF16 en tareas sensibles a logits finos.
- El modelo esta optimizado y validado exclusivamente para AMD Strix Halo (`gfx1151`) sobre HRX / Loom 0.3.0; el rendimiento en otras GPU o runtimes GGUF no esta documentado y puede degradarse.
- Riesgo de alucinacion inherente a modelos de lenguaje de 35B con 3B activos; no se han publicado tasas de alucinacion especificas.
- La lista de idiomas soportados no esta disponible; aunque hay evidencia de evaluacion en italiano y en un holdout multilingue, no se garantiza cobertura de idiomas concretos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero NOTICE.md del repositorio por creditos y licencias de terceros (kernel QSA, DFlash2, runtime Loom).
- El contexto nativo del modelo base Qwen4-35B-A3B no se detalla en la informacion; las pruebas de 32K son verificaciones de recuperacion, no necesariamente el limite maximo.
- El repositorio ocupa 57,9 GB en disco, por encima de los 31,55 GiB de pesos principales, por la inclusion de ficheros auxiliares, drafter y artefactos de benchmarks.
- La decodificacion especulativa DFlash2 y el MTP requieren el runtime Loom; en otros motores de inferencia estas aceleraciones no estaran disponibles.
- El modelo es multimodal (image-text-to-text), pero no se detallan resoluciones de imagen soportadas ni capacidades de vision especificas (OCR, grounding, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/ciruai/Qwen4-35B-A3B-Ciru-CROWN
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano de 4 bits (Ciru MASTERCLASS v6.0): https://huggingface.co/ciruai/Qwen4-35B-A3B-Ciru-MASTERCLASS
- Recibo de cualificacion Sozo: benchmarks/sovereign78-sozo-qualification.json (relativo al repositorio)
- Recibo agentico e italiano: benchmarks/subproject1-crown-sozo-qualification.json
- Recibo de cache de prefijo NVMe: benchmarks/subproject2-nvme-prefix-cache-sozo-qualification.json
- Recibo de herramientas estrictas y contexto composable: benchmarks/subproject3-strict-tools-composable-context-sozo-qualification.json
- Checksums SHA-256: SHA256SUMS (relativo al repositorio)
- Creditos y licencias: NOTICE.md (relativo al repositorio)
