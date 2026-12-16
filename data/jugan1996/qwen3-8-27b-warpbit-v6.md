# Jugan1996/Qwen3.8-27B-WarpBit-v6

## Resumen

Qwen3.8-27B-WarpBit-v6 es una cuantizacion weight-only de 2,50 bits por peso del modelo denso Qwen/Qwen3.8-27B (~54 GiB en BF16), publicada por el usuario Jugan1996 sobre el runtime WarpBit v0.6 de Lishu Technologies. El objetivo es reducir la huella del modelo a 8,14 GiB de pesos en GPU, lo que permite ejecutar un modelo de 27.000 millones de parametros en una unica GPU de consumo como la RTX 3060 de 12 GB, manteniendo un perplexity de WikiText-2 de 8,1289 y tasas de decodificacion de 20,85-22,42 tok/s.

La propuesta tecnica se apoya en una cuantizacion sin calibracion ni destilacion (100% data-free), con pre-rotacion ortogonal F2-Chirp y un kernel dual-pipeline de 256 estados De Bruijn que cabe en 32 KB de memoria compartida. El autor reporta 13,945 dB de SQNR ponderado y 225,8 GB/s de ancho de banda sostenido en el kernel. Es relevante ahora porque demuestra que un modelo de 27B puede desplegarse en hardware de gama media sin recurrir a GPTQ/LDLQ con calibracion ni a residuales de bajo rango.

La model card anuncia ademas WarpInf-F2, un mecanismo de contexto "infinito" con 240K tokens residentes en GPU y 1M-10M+ en NVMe mediante `os.pread`, asi como un bloqueo criptografico de pesos con clave de 384 bytes. Conviene tratar estas cifras con cautela: no hay evaluacion independiente publicada y el repo tiene 135 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.8-27B) con cuantizacion WarpBit v0.6 |
| Parametros totales | No disponible (el modelo base se describe como "27B dense") |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; se anuncia WarpInf-F2 con 240K tokens en GPU y 1M-10M+ en NVMe |
| Tipos de cuantizacion | 2,50 bits/peso (2,64 bits/peso efectivos) con 256 estados De Bruijn; `lm_head` en H4-Chirp; `embed_tokens` en RAM fijada zero-copy |
| Idiomas soportados | Ingles y chino (segun la model card) |
| Licencia | Apache-2.0 en Hugging Face; la model card enlaza ademas una licencia AGPL 3.0 / comercial de Lishu Technologies |
| Formato de pesos | No disponible (el repo ocupa 16,4 GB; se menciona ejecucion en vLLM 0.34+) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso Qwen/Qwen3.8-27B en BF16 (~54,0 GiB). Sobre el se aplica una compresion weight-only sin entrenamiento ni datos de calibracion: la model card insiste en "zero calibration, zero distillation". La cuantizacion combina una pre-rotacion ortogonal F2-Chirp con un esquema de 256 estados De Bruijn implementado en el kernel `csrc/f2_256s_dualpipe.cu`. Ese kernel usa 32 KB de memoria compartida y reparte el trabajo entre un 62,5% de LSU de SMEM y un 37,5% de ALU INT32 en paralelo, con 4 hilos por grupo de 128 pesos mediante `__shfl_up_sync`.

El autor reporta 13,945 dB de SQNR ponderado (92,7% del limite de Shannon) y 225,8 GB/s de ancho de banda sostenido en los 64 capas sobre una RTX 3060. Adicionalmente se describe un bloqueo criptografico de pesos con una clave nativa de 384 bytes ("384-Byte Native64 Vault"), que segun la model card produce una similitud coseno de ~0,013 con una clave incorrecta. No se detalla en la informacion disponible la composicion del dataset de entrenamiento original del modelo base, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con plantilla de chat oficial de Qwen.
- Razonamiento y respuesta a preguntas de opcion multiple (ARC-Challenge y ARC-Easy reportados al 98%).
- Razonamiento matematico de varios pasos (GSM8K reportado al 80%).
- Generacion de codigo Python con verificacion de ejecucion real (pass@1 del 100% en 10 casos).
- Ejecucion en vLLM 0.34+ con CUDA Graphs.
- Contexto extendido mediante WarpInf-F2: 240K tokens residentes en GPU y desbordamiento a NVMe con `os.pread` a VRAM constante O(1).
- No se mencionan tool calling ni function calling en la model card.
- No se mencionan capacidades de vision ni audio, ni un modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistente conversacional en estaciones de trabajo con una sola GPU de consumo: el modelo cabe en 8,14 GiB de VRAM, por lo que una RTX 3060 de 12 GB puede servir turnos multi-turno sin cuantizacion adicional en tiempo de ejecucion.
- Generacion de codigo en pipelines locales de CI/CD: el autor reporta 10/10 en una suite de tests Python ejecutados, lo que lo hace apto para autocompletado y generacion de funciones en entornos sin acceso a GPU de datacenter.
- Razonamiento matematico asistido en entornos educativos o de prototipado: con un 80% en GSM8K sobre 25 casos, puede emplearse para resolver problemas aritmeticos de varios pasos con verificacion humana.
- Analisis de documentos largos con WarpInf-F2: el desbordamiento a NVMe permitiria procesar contextos de mas de 240K tokens en hardware con poca VRAM, util para resumenes de corpus extensos.
- Despliegue en edge o en portatiles con GPU: el runtime WarpBit y la etiqueta edge-deployment apuntan a escenarios sin conectividad o con requisitos de privacidad, donde el modelo se ejecuta localmente.
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores pueden reproducir las metricas de WikiText-2, ARC y GSM8K del autor frente al modelo base en BF16.
- Prototipado de asistentes bilingues ingles-chino: la model card declara soporte para ambos idiomas, adecuado para demos internas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Protocolo |
|---|---|---|
| WikiText-2 Test PPL | 8,1289 | Split oficial `wikitext-2-raw-v1`, 32 x 512 = 16.352 tokens |
| ARC-Challenge | 98,0% (49/50) | Split de test oficial, n = 50 |
| ARC-Easy | 98,0% (49/50) | Split de test oficial, n = 50 |
| BoolQ | 92,0% (46/50) | Split de validacion oficial, n = 50 |
| GSM8K | 80,0% (20/25) | Split de test principal oficial, n = 25 |
| Python pass@1 | 100,0% (10/10) | Suite de tests con `exec()` real |

| Metrica de sistema | Valor |
|---|---|
| Velocidad de decodificacion (B=1) | 20,85-22,42 tok/s |
| VRAM de pesos | 8,14 GiB |
| Reduccion frente a BF16 | 6,63x |
| Ancho de banda sostenido del kernel | 225,8 GB/s |
| SQNR ponderado | 13,945 dB (92,7% del limite de Shannon) |
| Tokens KV libres en 12 GB | 5.802 |

Todas las cifras proceden de la model card del autor y no consta evaluacion independiente. Los tamanos de muestra (n = 25 a 50) son muy reducidos, por lo que la incertidumbre estadistica es alta.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,14 GiB de pesos en GPU; con 12 GB totales el autor indica 5.802 tokens KV disponibles.
- GPU verificada: NVIDIA RTX 3060 de 12 GB (360 GB/s teoricos, ~290 GB/s practicos).
- GPU recomendadas: no disponibles en la informacion proporcionada; por huella de memoria, cualquier GPU con 10-12 GB o mas deberia poder alojar los pesos.
- Cabe en GPU de consumo: si, verificado en RTX 3060 12 GB.
- Opciones de despliegue: vLLM 0.34+ con CUDA Graphs; el runtime WarpBit de Lishu Technologies es necesario para el kernel dual-pipeline. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 20,85-22,42 tok/s en decodificacion con B=1 sobre RTX 3060.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión / huella | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.8-27B (base) | ~27B denso | No disponible | BF16, ~54,0 GiB | No disponible | Hugging Face |
| Jugan1996/Qwen3.8-27B-WarpBit-v6 | ~27B denso | 240K en GPU (segun autor) | 2,50 b/w, 8,14 GiB | Apache-2.0 / AGPL 3.0 comercial | Hugging Face, ModelScope |
| Alternativas de cuantizacion de 27B (GPTQ, AWQ, GGUF Q4) | ~27B denso | Depende del modelo base | 4-5 b/w tipico | Depende del modelo base | No disponible en la informacion proporcionada |

No se dispone de datos de benchmarks de terceros para comparar directamente con otras cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- Las metricas publicadas provienen unicamente del autor, con muestras muy pequenas (n = 25 a 50) y sin evaluacion independiente; el repo tiene 135 descargas y 0 likes.
- La model card declara licencia Apache-2.0 en los metadatos de Hugging Face, pero el badge y los enlaces apuntan a AGPL 3.0 / comercial de Lishu Technologies; hay que verificar la licencia aplicable antes de uso comercial.
- El modelo depende del runtime WarpBit y de su kernel CUDA especifico; no es un checkpoint estandar cargable en llama.cpp, Ollama o TGI segun la informacion disponible.
- El bloqueo criptografico de pesos con clave de 384 bytes implica una dependencia adicional de gestion de claves en produccion.
- Riesgo de alucinacion no evaluado en la informacion proporcionada; los benchmarks disponibles son de opcion multiple, matematicas y codigo, no de fidelidad factual.
- Soporte de idiomas limitado a ingles y chino segun la model card; el rendimiento en castellano no esta medido.
- Las afirmaciones de contexto "infinito" (240K en GPU, 1M-10M+ en NVMe) no tienen verificacion publicada y dependen de `os.pread`, lo que puede introducir latencia variable.
- No se documentan sesgos conocidos ni resultados de evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jugan1996/Qwen3.8-27B-WarpBit-v6
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio WarpBit en GitHub: https://github.com/Lishu-Technologies/WarpBit
- Documentacion de arquitectura v6: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/ARCHITECTURE_V6.md
- Licencia comercial: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Mirror en ModelScope: https://modelscope.cn/models/jugan96/Qwen3.8-27B-WarpBit-v6
