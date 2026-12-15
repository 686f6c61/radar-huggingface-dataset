# goldnode/Llama-3.1-8B-Instruct-DraftTable-GGUF

## Resumen

Repositorio de cuantizaciones GGUF de **Llama-3.1-8B-Instruct** (Meta) publicadas por el usuario `goldnode`, acompañadas de una *draft table* propietaria (`draft-table.tdt`, 59 MB) que acelera la decodificación en el runtime `tensrun` mediante propuestas de tokens verificadas en una sola pasada del modelo. El modelo base es el Llama 3.1 8B Instruct de Meta, un transformer denso de 8.030.261.312 parámetros con ventana de contexto de 128.000 tokens y licencia Llama 3.1.

El valor diferencial del repositorio no está en los pesos (idénticos a los del modelo original salvo por la cuantización), sino en el mecanismo de *speculative decoding* basado en tabla: sin segundo modelo, sin VRAM adicional y sin modificar los pesos, se consigue entre 1,24x y 1,26x más velocidad de generación en preguntas sueltas y hasta 1,10x en tareas ancladas a texto previo. Se ofrecen cuatro cuantizaciones estándar de llama.cpp (IQ4_XS, Q4_K_M, Q6_K, Q8_0) con métricas de calidad medidas frente al BF16 original.

El repositorio tiene un uso muy limitado (6 descargas, 0 likes) y está orientado a usuarios del runtime `tensrun`; el resto de programas (llama.cpp, Ollama, LM Studio) cargan los GGUF pero ignoran la tabla.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1, decoder-only) |
| Parámetros totales | 8.030.261.312 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3.1 soporta 128.000 tokens) |
| Tipos de cuantización | IQ4_XS, Q4_K_M, Q6_K, Q8_0 (GGUF); IQ4_XS y Q4_K_M con importance matrix |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Tamaño del repo | 49,4 GB |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct (commit `0e9e39f249a16976918f6564b8830bc894c89659`) |
| Runtime con soporte de draft table | tensrun (llama.cpp en commit `a9d9b7e286`) |

## Arquitectura y entrenamiento

Los pesos son los de **meta-llama/Llama-3.1-8B-Instruct** convertidos a BF16 con `convert_hf_to_gguf.py` de llama.cpp y cuantizados con `llama-quantize`. No hay reentrenamiento ni ajuste fino: el repositorio solo aplica cuantización estándar de llama.cpp. Para IQ4_XS y Q4_K_M se generó una importance matrix con `llama-imatrix` sobre 200 fragmentos de 512 tokens de WikiText-103 (primeros 600 KB de `wikitext-103-raw-v1`, sha256 `3d71e859...c26ac`); Q6_K y Q8_0 se cuantizaron sin matriz. La matriz decide el redondeo de cada peso según su uso en ese texto, sin ajustar ningún peso al corpus.

La innovación técnica es la **draft table** (`draft-table.tdt`, 59 MB): una tabla que, para secuencias de 2 a 8 tokens, guarda el token que el modelo escribió con más frecuencia a continuación, aprendida de sus propias respuestas greedy (máximo 256 tokens) a 2.752 peticiones variadas (explicaciones, tutoriales, código, comparativas, consejos, redacción). Durante la generación, `tensrun` propone los siguientes tokens desde la tabla y el modelo los verifica en una sola pasada; solo se conservan los que el modelo acepta, de modo que la salida sigue siendo la del modelo. La tabla contiene números de token y conteos, no pesos, y es independiente de la cuantización (sirve para los cuatro ficheros). Se incluye también un directorio `with-draft-table/` con la tabla embebida en la clave de metadatos `tens.draft_table.data`. La calidad se midió con `llama-perplexity` sobre 100 fragmentos de 512 tokens de WikiText-2 test (`wikitext-2-raw-v1`, sha256 `bbf94c53...64574a`).

## Capacidades

- Generación de texto conversacional en inglés (el modelo base Llama 3.1 está orientado a asistente y multilingüe, aunque la model card de este repo no detalla idiomas).
- Razonamiento, matemáticas y generación de código heredados del modelo base Llama-3.1-8B-Instruct.
- Soporte de tool calling / function calling y uso como agente multi-paso (capacidades del modelo base; no documentadas explícitamente en esta model card).
- Aceleración de decodificación mediante draft table en `tensrun`: 1,24x–1,26x en preguntas sueltas y 1,01x–1,19x en tareas ancladas a texto previo.
- Aprendizaje opcional de una tabla propia a partir de los chats del usuario (`--learn`), solo si se activa explícitamente.
- Compatibilidad con cualquier runtime GGUF (llama.cpp, Ollama, LM Studio), que simplemente ignora la tabla.

## Casos de uso

- **Inferencia local acelerada con tensrun**: cargar `goldnode/Llama-3.1-8B-Instruct-DraftTable-GGUF:IQ4_XS` con `tensrun pull` y obtener 120,3 tokens/s en una RTX 50 de 16 GB frente a 95,3 tokens/s sin tabla, sin coste adicional de VRAM.
- **Asistentes de código y respuestas paso a paso**: la ganancia de la tabla es máxima en patrones familiares del modelo (código, explicaciones estructuradas), por lo que es adecuado para autocompletado y generación de snippets en local.
- **Despliegue en GPU de consumo**: las variantes IQ4_XS (4,45 GB) y Q4_K_M (4,92 GB) caben en GPUs de 8–12 GB con llama.cpp u Ollama, con calidad cercana al BF16 (perplejidad 7,698 y 7,696 frente a 7,500).
- **Chat multi-turno con contexto largo**: el modelo base Llama 3.1 soporta 128.000 tokens de contexto, útil para resumir documentos o mantener conversaciones largas; en estas tareas la ganancia de la tabla baja a 1,01x–1,08x.
- **Prototipado de pipelines de agentes**: al ser un GGUF compatible con la API de llama.cpp y con `endpoints_compatible`, se puede servir con vLLM/llama.cpp y conectar a herramientas externas mediante function calling del modelo base.
- **Evaluación de técnicas de decodificación especulativa**: el repositorio sirve como banco de pruebas reproducible para comparar draft table frente a decodificación especulativa clásica, con métricas de KLD y perplejidad publicadas.
- **Uso offline en estación de trabajo**: Q6_K (6,60 GB) y Q8_0 (8,54 GB) permiten calidad casi idéntica al BF16 (KLD 0,0035 y 0,0006) en equipos con 12–16 GB de VRAM.

## Benchmarks y rendimiento

Calidad de las cuantizaciones frente al BF16 original (perplejidad 7,500 en WikiText-2 test):

| Fichero | Tamaño | Bits/peso | Mean KLD | Same top token | Perplejidad |
|---|---:|---:|---:|---:|---:|
| IQ4_XS | 4,45 GB | 4,43 | 0,0250 | 92,3% | 7,698 |
| Q4_K_M | 4,92 GB | 4,90 | 0,0196 | 93,4% | 7,696 |
| Q6_K | 6,60 GB | 6,57 | 0,0035 | 97,1% | 7,535 |
| Q8_0 | 8,54 GB | 8,50 | 0,0006 | 98,6% | 7,506 |

Velocidad con tensrun en RTX 50 de 16 GB, 84 preguntas sueltas no usadas para construir la tabla:

| Cuantización | Sin tabla (tok/s) | Con tabla (tok/s) | Ganancia |
|---|---:|---:|---:|
| IQ4_XS | 95,3 | 120,3 | 1,26x |
| Q4_K_M | 86,5 | 107,0 | 1,24x |
| Q6_K | 66,2 | 82,9 | 1,25x |
| Q8_0 | 52,0 | 64,4 | 1,24x |

En 120 peticiones ancladas a texto previo (system prompt + pregunta, seguimiento, reescritura, documento), la ganancia cae a 1,10x en IQ4_XS: 1,19x con system prompt, 1,08x en seguimiento, 1,07x en reescritura y 1,01x en documento.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: IQ4_XS ~4,5 GB de pesos; Q4_K_M ~5 GB; Q6_K ~6,6 GB; Q8_0 ~8,5 GB. Añadir 1–2 GB para KV cache según longitud de contexto.
- **GPU recomendadas**: RTX 50 de 16 GB (medición oficial); cualquier GPU con ≥8 GB para IQ4_XS/Q4_K_M, ≥12 GB para Q6_K y ≥16 GB para Q8_0.
- **Consumer GPU**: sí, cabe en RTX 3060 12 GB, RTX 4070, RTX 4090, RTX 50 de 16 GB con las cuantizaciones bajas y medias.
- **Despliegue**: llama.cpp, Ollama, LM Studio (ignoran la tabla); `tensrun` es el único runtime que aprovecha la draft table.
- **Throughput medido**: 52–120 tok/s según cuantización en RTX 50 de 16 GB con tensrun.
- **Latencia**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este repo (Llama-3.1-8B-Instruct GGUF + draft table) | 8,03B | No disponible (base: 128k) | llama3.1 | Hugging Face, 6 descargas | Aceleración 1,24x–1,26x solo en tensrun |
| meta-llama/Llama-3.1-8B-Instruct (original) | 8,03B | 128k | llama3.1 | Hugging Face oficial | Pesos BF16/safetensors; sin draft table |
| Llama-3.1-8B-Instruct GGUF de terceros (p. ej. bartowski, lmstudio-community) | 8,03B | 128k | llama3.1 | Hugging Face | Mismas cuantizaciones estándar, sin tabla; mayor adopción |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32k | Apache 2.0 | Hugging Face | Alternativa de menor tamaño y licencia permisiva |

## Limitaciones y advertencias

- La draft table solo funciona en `tensrun`; en llama.cpp, Ollama o LM Studio no aporta ninguna mejora.
- La ganancia de velocidad se reduce drásticamente (hasta 1,01x) cuando la respuesta está anclada a texto previo, como resúmenes o reescrituras.
- Es una cuantización: IQ4_XS y Q4_K_M introducen degradación medible (KLD 0,0250 y 0,0196; perplejidad 7,698 y 7,696 frente a 7,500).
- La licencia Llama 3.1 impone restricciones de uso comercial (política de uso aceptable y umbral de 700 millones de usuarios mensuales para licencia separada).
- El modelo base puede alucinar y presenta sesgos; no hay evaluación de seguridad específica en esta model card.
- La model card no detalla idiomas soportados ni benchmarks estándar; no se debe asumir rendimiento en castellano sin evaluarlo.
- El aprendizaje de tablas propias (`--learn`) puede almacenar información de los chats del usuario en disco si se activa.
- Repositorio con adopción mínima (6 descargas, 0 likes) y sin mantenimiento verificado; el commit de llama.cpp usado (`a9d9b7e286`) puede no ser compatible con versiones futuras.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/Llama-3.1-8B-Instruct-DraftTable-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Runtime tensrun: https://github.com/goldnode/tensrun
- Ficheros GGUF: `Llama-3.1-8B-Instruct-IQ4_XS.gguf`, `Llama-3.1-8B-Instruct-Q4_K_M.gguf`, `Llama-3.1-8B-Instruct-Q6_K.gguf`, `Llama-3.1-8B-Instruct-Q8_0.gguf`, `draft-table.tdt` (dentro del repo)
- Directorio con tabla embebida: `with-draft-table/` (dentro del repo)
