# ciruai/Qwen4-35B-A3B-Ciru-CROWN

## Resumen

Ciru CROWN (denominado internamente Sovereign-78) es una cuantizacion de clase Q8 del modelo multimodal Qwen4-35B-A3B, publicada por Ciru Labs bajo licencia Apache 2.0. Se trata de una release orientada especificamente al hardware AMD Strix Halo (gfx1151, 128 GB de memoria unificada) ejecutada sobre el runtime HRX / Loom 0.3.0. El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) con capacidades de texto y vision (pipeline image-text-to-text), y esta cuantizacion preserva tanto la torre de vision como el decodificador de lenguaje.

La propuesta de valor de esta release no es el modelo en si, sino la estrategia de cuantizacion mixta: combina una espina dorsal en Q8_0 para capas densas, atencion e hiperconexiones con un gate y up del MoE en formato G7U_Fscale de 7,25 bits, un down del MoE en Q8_0 puro de 16K y una cabeza LM en G6U_Fscale de 6,25 bits. El resultado son 31,55 GiB de pesos principales, unos 6,15 GiB menos que la cuantizacion UD-Q8_K_XL de Unsloth, manteniendo una fidelidad cercana a BF16 medida en KLD y Top-1.

El autor reporta 154,67 sobre 164 en HumanEval (94,31%) sin fences incompletos, 3.474 tok/s de prefill no cacheado a 16K y entre 114,5 y 151,7 tok/s de decodificacion en un solo flujo gracias a un drafter DFlash2 con paridad bit-exacta respecto a la decodificacion autorregresiva. La relevancia actual reside en demostrar que es posible servir un MoE de 35B con vision en hardware de consumo de memoria unificada sin degradar de forma apreciable la calidad respecto a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B), multimodal texto+vision |
| Parametros totales | 35B (heredados del modelo base) |
| Parametros activos | 3B (heredados del modelo base, segun nomenclatura A3B) |
| Longitud de contexto | Verificado hasta 32K en pruebas de needle; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Mixta: Q8_0 (denso/atencion/hiperconexiones), G7U_Fscale 7,25 bits (gate+up MoE), Q8_0 16K (down MoE), G6U_Fscale 6,25 bits (LM head); formato GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion para Loom/HRX) |
| Tamano de pesos principales | 31,55 GiB |
| Hardware objetivo | AMD Strix Halo (gfx1151, 128 GB memoria unificada) |
| Runtime | HRX / Loom 0.3.0 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con aproximadamente 35B de parametros totales y 3B activos por token, con capacidad multimodal de entrada imagen-texto. Esta release no reentrena el modelo: es una cuantizacion post-entrenamiento (PTQ) del checkpoint original. La innovacion tecnica esta en el esquema de cuantizacion diferenciado por componente: el gate y el up del MoE se cuantizan con G7U_Fscale de 7,25 bits mediante un proceso de Col-GPTQ por cono enrutado por experto (80K muestras) combinado con descenso de coordenadas basado en Hessiano; el down del MoE se mantiene en Q8_0 puro con bloque de 16K; y la cabeza LM usa G6U_Fscale de 6,25 bits para reducir el trafico de memoria en 142 MB por token respecto a Q8_0.

Ademas, la release incorpora un kernel de prefill QSA con mascara exacta y union completa (B_q = 4, hasta 2.048 bloques) que elimina el limite de truncacion de 640 bloques presente en builds anteriores de Loom, lo que recupera la fidelidad en prompts largos sin penalizacion de velocidad. Tambien incluye un drafter DFlash2 hibrido Q4_K con paridad bit-exacta (0-ULP) frente a la decodificacion autorregresiva, y soporte de decodificacion especulativa MTP-3. No se dispone de informacion sobre los datos de entrenamiento originales, el numero de tokens ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta entradas de imagen y texto (pipeline image-text-to-text).
- Generacion de codigo: validada en HumanEval con 154,67/164 y cero fences incompletos en 492 tareas.
- Razonamiento matematico: el autor documenta pruebas de derivacion (por ejemplo, regresion Ridge) en el conjunto de generacion.
- Recuperacion de contexto largo: 100% de acierto en recuperacion de passkey a 32K tokens con profundidad del 50%.
- Decodificacion especulativa: soporta DFlash2 y MTP-3 con paridad bit-exacta respecto a la decodificacion autorregresiva.
- Prefill de alta velocidad: 3.474 tok/s a 16K y 3.393 tok/s a 32K en hardware Strix Halo.
- Capacidades multilingues: no disponible (los idiomas no estan documentados en la informacion proporcionada).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: la suite de generacion se midio con thinking activado (max_tokens = 256), lo que indica soporte de modo de razonamiento extendido.

## Casos de uso

- Servicio local de un MoE de 35B en hardware de consumo: gracias a los 31,55 GiB de pesos y a los 128 GB de memoria unificada de Strix Halo, permite ejecutar un modelo de clase 35B con vision en una unica maquina sin GPU dedicada de datacenter, usando el runtime Loom.
- Generacion de codigo en produccion: la validacion en HumanEval con cero fences incompletos y la paridad bit-exacta del drafter DFlash2 lo hacen adecuado para pipelines que requieren salidas deterministas y reproducibles con temperature = 0.
- Analisis de documentos largos con imagenes: la combinacion de contexto verificado a 32K y capacidad image-text-to-text permite procesar informes, capturas o diagramas junto con texto extenso en una sola pasada.
- Asistencia tecnica con contexto largo: la recuperacion exacta de passkey a 32K y el prefill de 3.393 tok/s permiten mantener conversaciones multi-turno con historiales extensos sin degradacion apreciable de latencia.
- Prototipado de agentes con razonamiento extendido: el modo thinking y la decodificacion especulativa acelerada (hasta 2,61x frente a AR en matematicas) reducen el coste de cadenas de razonamiento largas en entornos de desarrollo.
- Evaluacion de cuantizaciones y reproducibilidad: la publicacion incluye recibos de cualificacion en JSON y checksums SHA-256, lo que facilita auditar la fidelidad de la cuantizacion frente a BF16 en entornos de investigacion.
- Despliegue en estaciones de trabajo AMD: para equipos con Ryzen AI Max+ 395 y Radeon 8060S, esta release ofrece una alternativa optimizada frente a cuantizaciones Q8_0 genericas con menor huella de memoria.

## Benchmarks y rendimiento

Fidelidad frente a BF16 (WikiText-2 4K y Holdout-384):

| Build | Pesos principales | Wiki-4K KLD | Wiki-4K Top-1 | Holdout-384 KLD | Holdout-384 Top-1 | HumanEval 3-Pass |
|---|---:|---:|---:|---:|---:|---:|
| Unsloth UD-Q8_K_XL | 37,7 GiB | 0,0142 | 94,72% | 0,0157 | 96,09% (369/384) | no disponible |
| Ciru CROWN (esta release) | 31,55 GiB | 0,0168 (full) / 0,0155 (prefill) | 94,24% (full) / 94,12% (prefill) | 0,0182 | 96,61% (371/384) | 154,67/164 (94,31%) |
| CiruHaloUltra (Q8_0 RTN) | 35,4 GiB | 0,0171 | 94,36% | 0,0182 | 95,83% (368/384) | no disponible |
| AtomicChat Q8_0 | 35,0 GiB | 0,0262 | 91,70% | 0,0197 | 96,09% (369/384) | no disponible |
| Unsloth UD-Q4_K_XL | 23,0 GiB | 0,0321 | 91,96% | 0,0331 | 95,05% (365/384) | no disponible |
| Ciru MASTERCLASS v6.0 (G4) | 17,59 GiB | 0,0759 | 87,32% | 0,0484 | 93,49% (359/384) | 154,33/164 (94,11%) |

Rendimiento en AMD Strix Halo (gfx1151, 128 GB unificados, Loom 0.3.0):

| Contexto | Tokens de prompt | TTFT | Velocidad de prefill |
|---|---:|---:|---:|
| 4K | 4.094 | 1,22 s | 3.359 tok/s |
| 16K | 16.387 | 4,72 s | 3.474 tok/s |
| 32K (needle) | 31.996 | 9,43 s | 3.393 tok/s |

Generacion (temperature = 0, max_tokens = 256):

| Carga | AR plano | MTP-3 | DFlash2 | vs. AR | Paridad |
|---|---:|---:|---:|---:|---|
| Codigo (Dijkstra con heapq) | 55,12 tok/s | 102,79 tok/s | 114,06 tok/s | 2,07x | 0-ULP exacta |
| Matematicas (derivacion Ridge) | 55,66 tok/s | 121,65 tok/s | 145,51 tok/s | 2,61x | 0-ULP exacta |

## Requisitos de hardware

- VRAM/memoria: 31,55 GiB de pesos principales; requiere un pool de memoria unificada o VRAM que acomode los pesos mas el contexto. El autor lo prueba con 128 GB de memoria unificada.
- GPU objetivo: AMD Strix Halo (gfx1151), probado en Ryzen AI Max+ 395 con Radeon 8060S y 128 GB LPDDR5X.
- GPU de consumo: apto para hardware de memoria unificada de gran capacidad; no se documenta soporte para GPUs discretas de consumo como RTX 4090 (24 GB), que no podrian alojar los 31,55 GiB de pesos.
- Opciones de despliegue: runtime HRX / Loom 0.3.0 con `--pool_backing=elastic`; formato GGUF, compatible en principio con motores que lean GGUF, aunque las optimizaciones QSA y DFlash2 son especificas de Loom.
- Latencia: TTFT de 1,22 s a 4K, 4,72 s a 16K y 9,43 s a 32K; decodificacion de 114,5 a 151,7 tok/s en un solo flujo con DFlash2.
- Throughput de prefill: 3.359 tok/s (4K), 3.474 tok/s (16K) y 3.393 tok/s (32K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pesos | KLD Wiki-4K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ciru CROWN (esta release) | 35B totales / 3B activos | Verificado a 32K | 31,55 GiB | 0,0168 | Apache 2.0 | Hugging Face |
| Unsloth UD-Q8_K_XL | 35B totales / 3B activos | No disponible | 37,7 GiB | 0,0142 | Apache 2.0 (heredada) | Hugging Face |
| CiruHaloUltra Q8_0 RTN | 35B totales / 3B activos | No disponible | 35,4 GiB | 0,0171 | Apache 2.0 (heredada) | Hugging Face |
| Ciru MASTERCLASS v6.0 (G4) | 35B totales / 3B activos | No disponible | 17,59 GiB | 0,0759 | Apache 2.0 (heredada) | Hugging Face |

Todas las alternativas son cuantizaciones del mismo modelo base Qwen4-35B-A3B, por lo que comparten arquitectura y capacidades; las diferencias estan en la huella de memoria, la fidelidad frente a BF16 y las optimizaciones de runtime.

## Limitaciones y advertencias

- La release esta optimizada para AMD Strix Halo (gfx1151) y el runtime Loom 0.3.0; las ganancias de velocidad del kernel QSA y del drafter DFlash2 no se trasladan necesariamente a otros backends.
- La fidelidad KLD en Wiki-4K (0,0168) es ligeramente peor que la de Unsloth UD-Q8_K_XL (0,0142), aunque con menor huella de memoria; no es una cuantizacion sin perdida.
- El modelo base puede alucinar; no se documentan evaluaciones de sesgo ni de robustez frente a contenido adversario.
- Los idiomas soportados no estan documentados, lo que impide garantizar calidad multilingue.
- No se documenta soporte de tool calling ni de flujos de agentes multi-paso, por lo que su uso en esos escenarios requiere validacion propia.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el tamano reportado es 0,0 GB; conviene verificar la integridad de los pesos con los checksums SHA-256 publicados antes de desplegar.
- Aunque la licencia es Apache 2.0, el uso comercial debe atenerse tambien a las condiciones del modelo base Qwen4-35B-A3B.
- El rendimiento reportado proviene de un unico equipo de prueba (Sozo) y no ha sido replicado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ciruai/Qwen4-35B-A3B-Ciru-CROWN
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano speed-first de 4 bits (Ciru MASTERCLASS v6.0): https://huggingface.co/ciruai/Qwen4-35B-A3B-Ciru-MASTERCLASS
- Recibo de cualificacion Sozo (JSON): benchmarks/sovereign78-sozo-qualification.json (ruta dentro del repositorio)
- Checksums SHA-256: SHA256SUMS (ruta dentro del repositorio)
- Creditos y licencias: NOTICE.md (ruta dentro del repositorio)
