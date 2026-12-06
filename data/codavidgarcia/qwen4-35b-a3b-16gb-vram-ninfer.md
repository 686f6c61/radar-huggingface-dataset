# codavidgarcia/Qwen4-35B-A3B-16GB-VRAM-NInfer

## Resumen

Qwen4-35B-A3B-16GB-VRAM-NInfer es un empaquetado cuantizado del modelo Qwen4-35B-A3B de Qwen (Alibaba), preparado por el usuario codavidgarcia para el motor de inferencia NInfer. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades multimodales (image-text-to-text) que ha sido comprimido hasta 11,9 GB mediante la cuantización UD-IQ1_M de Unsloth, con el objetivo de que el modelo completo, incluida la torre de visión, quepa en una única GPU de 16 GB de VRAM.

La propuesta central del autor es el rendimiento: según sus mediciones en una RTX 4080, el modelo alcanza entre 218 y 252 tokens por segundo en decodificación con 96K de contexto y caché KV de 4 bits, frente a los 74-93 tok/s de las builds de 4 bits que deben mantener los expertos en RAM del sistema. El truco consiste en mantener los expertos en la GPU (a ~1,75-2 bits) y leer la tabla de embeddings n-gram de 20B desde disco en lugar de cargarla en VRAM.

El modelo base Qwen4-35B-A3B es de licencia Apache 2.0 y soporta tool calling, razonamiento multi-paso y visión, lo que lo hace relevante para despliegues de agentes en hardware de consumo. Este empaquetado concreto está pensado exclusivamente para NInfer; para llama.cpp, LM Studio u Ollama el autor remite al GGUF equivalente de Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con torre de vision y bloque MTP (multi-token prediction) |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | 96K (98.304 tokens) con cache KV de 4 bits; 64K con KV INT8 en las pruebas |
| Tipos de cuantizacion | UD-IQ1_M (expertos a ~1,75-2 bits; atencion, expertos compartidos, router y cabecera MTP a 4-8 bits); cache KV rk4v4-e8 (4 bits) o INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .ninfer (formato propietario del motor NInfer); GGUF disponible en el repo de Unsloth |
| Tamano del repo | 11,9 GB |
| Libreria / motor | NInfer >= 2026-12-04.4 |
| Modalidad | image-text-to-text (vision incluida) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B parametros totales y 3B activos por token, lo que permite un coste computacional por token comparable a un modelo denso de 3B. El empaquetado incluye la torre de vision, el bloque MTP (multi-token prediction) y una cabecera de propuesta, que NInfer aprovecha para decodificacion especulativa (drafting) por defecto. Los pesos provienen de la cuantizacion UD-IQ1_M de Unsloth, en la que los expertos se comprimen a ~1,75-2 bits mientras que las capas de atencion, los expertos compartidos, el router y la cabecera MTP se mantienen a 4-8 bits para preservar calidad.

Una innovacion destacable del empaquetado es la gestion de la tabla de embeddings n-gram de 20B parametros: se lee desde disco en lugar de cargarse en VRAM, lo que libera espacio para mantener los expertos en la GPU. El autor reporta una divergencia KL frente al Q8_0 oficial de 0,266 en prosa y 0,131 en codigo (79% y 92% de acuerdo top-1), ligeramente mejor que la build UD-IQ1_S de WaveCut (0,328 y 0,157). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable (reasoning effort: xhigh, high por defecto, low u off).
- Generacion de codigo, con rendimiento medido en prompts de codigo de 15K y 24K tokens.
- Razonamiento matematico: el autor reporta 31/60 en AIME 2025+2026 y 7/8 en AIME 2024/25 con topes de thinking de 6K-8K tokens.
- Vision: pipeline image-text-to-text con torre de vision cargada; lectura correcta de titulo y tipos de enemigos en una captura de pantalla de juego en 0,2 s.
- Tool calling y function calling: probado en turnos de agente con herramientas y thinking a 24K tokens (218 tok/s).
- Razonamiento multi-paso y agentes: soportado via modo thinking y contexto de 96K.
- Decodificacion especulativa mediante bloque MTP y cabecera de propuesta incluidos.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes autonomos con tool calling en hardware de consumo: el modelo mantiene 96K de contexto y 218 tok/s en turnos de agente con thinking, lo que permite ciclos de razonamiento multi-paso con herramientas sin esperas de PCIe por expertos en RAM.
- Asistencia de codigo en local: con 252 tok/s en prompts de codigo de 15K tokens y 3,2 s hasta el primer token, es viable como autocompletado y refactorizacion en un IDE sobre una unica RTX 4080.
- Analisis de capturas y documentos con vision: la torre de vision residente permite responder preguntas sobre imagenes (interfaces, graficos, capturas de pantalla) en ~0,2 s por consulta.
- Razonamiento matematico asistido: el modo thinking con effort alto o xhigh y topes de 6K-8K tokens permite resolver problemas de competicion (AIME) en local, util para investigacion y docencia.
- Procesamiento de transcripts largos: los 96K de contexto con cache KV de 4 bits permiten analizar conversaciones, logs o documentacion extensa en una sola pasada sin truncar.
- Despliegue de servidor OpenAI-compatible en estaciones de trabajo: `ninfer-serve` expone la API en el puerto 8080 con concurrencia 1, adecuado para prototipos y entornos de desarrollo internos.
- Evaluacion de cuantizaciones extremas: sirve como referencia para estudiar el impacto de IQ1_M en calidad (divergencia KL) frente a builds de 4 bits.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 4080 16 GB, Windows 11, NInfer 2026-12-04.4, contexto 96K con cache KV de 4 bits, torre de vision cargada y drafting MTP por defecto (500 tokens generados, dos semillas):

| Caso | Decode | Time to first token |
|---|---:|---:|
| Codigo, prompt de 15K tokens | 252 tok/s | 3,2 s |
| Codigo, prompt de 24K tokens | 239 tok/s | 4,7 s |
| Turno de agente con herramientas y thinking, 24K | 218 tok/s | 4,8 s |
| A 64K con KV INT8 (mismos casos) | 235 / 239 / 225 tok/s | no disponible |

Comparativa de builds en la misma RTX 4080 con prompt de agente de 24K tokens:

| Build | Ubicacion de expertos | Decode | Time to first token |
|---|---|---:|---:|
| UD-IQ4_XS, llama.cpp | RAM, cache GPU | 74 tok/s | 12-16 s |
| UD-IQ3_XXS, llama.cpp | RAM, cache GPU | 93 tok/s | ~11 s |
| UD-IQ4_XS, NInfer | RAM fijada + disco | 74 tok/s | 13,5 s |
| Este archivo, NInfer | GPU | 218 tok/s | 4,8 s |

Comprobaciones de calidad:

| Metrica | Resultado |
|---|---|
| AIME 2025 + 2026, 60 problemas, tope thinking 8K, una muestra (64K, KV INT8) | 31/60 |
| AIME 2024/25, 8 problemas, tope thinking 6K | 7/8 en 56 s, 15.077 tokens de thinking |
| Divergencia KL vs Q8_0 oficial (40 x 1.024 tokens) | 0,266 prosa, 0,131 codigo; 79% / 92% acuerdo top-1 |
| Misma metrica, Unsloth UD-IQ1_S (siguiente tamano inferior) | 0,328 prosa, 0,157 codigo |
| Pregunta sobre captura de pantalla de juego | Titulo y ambos tipos de enemigos correctos, 0,2 s |

Con DFlash2 drafting (no incluido por falta de licencia del drafter) el autor reporta ~280-300 tok/s en codigo y una perdida de ~5% en turnos de agente con thinking.

## Requisitos de hardware

- VRAM estimada: 11,9 GB de pesos + cache KV de 4 bits para 96K de contexto + torre de vision; el autor reporta ~560 MB libres a 96K con vision junto a un escritorio de Windows en una RTX 4080 de 16 GB.
- GPU recomendadas: RTX 4080 16 GB (medida por el autor); cualquier GPU con >= 16 GB de VRAM deberia poder alojarlo, aunque no se han publicado mediciones en otras tarjetas.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB (RTX 4080, RTX 4090, RTX 5070 Ti y similares con 16 GB o mas).
- Tabla n-gram: requiere descargar aparte `Qwen4-35B-A3B-ngram-table-IQ4_NL-ninfer-v3.ninfer` (10,7 GB) y se lee desde disco.
- Opciones de despliegue: NInfer >= 2026-12-04.4 mediante `ninfer-serve` (API compatible con OpenAI en el puerto 8080). Para llama.cpp, LM Studio u Ollama el autor remite al GGUF de Unsloth del mismo tamano.
- Ajuste de contexto: si NInfer avisa de spill a memoria compartida, reducir `--max-context` o eliminar `--vision`. La build UD-IQ1_S de WaveCut deja ~1,4 GB libres a costa de algo de calidad.
- Latencia y throughput: 218-252 tok/s de decodificacion y 3,2-4,8 s hasta el primer token en RTX 4080 (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este empaquetado (Qwen4-35B-A3B IQ1_M, NInfer) | 35B totales / 3B activos | 96K | 218-252 tok/s en RTX 4080; AIME 31/60 | Apache 2.0 | Hugging Face (repo del autor) |
| Qwen4-35B-A3B UD-IQ1_S (WaveCut, NInfer v3) | 35B totales / 3B activos | no disponible | ~1,4 GB libres a 16K; KL 0,328 prosa / 0,157 codigo | Apache 2.0 | Hugging Face (WaveCut) |
| Qwen4-35B-A3B GGUF UD-IQ1_M (Unsloth) | 35B totales / 3B activos | no disponible | 74-93 tok/s con expertos en RAM en llama.cpp | Apache 2.0 | Hugging Face (Unsloth) |
| Qwen4-35B-A3B original (Qwen) | 35B totales / 3B activos | no disponible | Referencia Q8_0 para divergencia KL | Apache 2.0 | Hugging Face (Qwen) |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion extrema: los expertos a ~1,75-2 bits introducen divergencia frente al Q8_0 oficial (KL 0,266 en prosa, 0,131 en codigo); no es adecuado para tareas que exijan maxima fidelidad.
- Dependencia de motor: el formato .ninfer solo funciona con NInfer; no es portable a llama.cpp, vLLM, TGI, Ollama ni LM Studio.
- Requiere artefacto adicional: sin la tabla n-gram de 10,7 GB el modelo no funciona segun lo descrito; ademas, la tabla se lee desde disco, por lo que la latencia dependera del almacenamiento.
- Concurrencia limitada: el ejemplo de despliegue usa `--max-concurrency 1`; el rendimiento con multiples peticiones simultaneas no esta documentado.
- Riesgo de spill a memoria compartida en GPUs de 16 GB con escritorio activo; hay que ajustar contexto o desactivar vision.
- DFlash2 drafting no incluido por falta de licencia del drafter (RadixArk); anadirlo requiere seguir la guia de NInfer y puede degradar ~5% los turnos de agente.
- Idiomas soportados no documentados en esta ficha; el modelo base Qwen4 es multilingue pero no se detalla cobertura.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones especificas para este empaquetado; aplican los del modelo base.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de la cuantizacion de Unsloth.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/codavidgarcia/Qwen4-35B-A3B-16GB-VRAM-NInfer
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor NInfer (repositorio): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer: https://github.com/iamwavecut/ninfer-all/releases
- Guia de Qwen4 en NInfer: https://github.com/iamwavecut/ninfer-all/blob/main/docs/qwen4-35b-a3b.md
- Tabla n-gram NInfer v3: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3
- Build UD-IQ1_S de WaveCut: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3
