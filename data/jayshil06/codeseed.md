# jayshil06/CodeSeed

## Resumen

CodeSeed 1.1 es un modelo de generacion de codigo de pequeno tamano (110.971.392 parametros) desarrollado por jayshil06 para su asistente de terminal CodeSeed. Se trata de un transformer decoder-only entrenado desde cero en GPUs Kaggle (2 x NVIDIA T4) con un contexto de 1.024 tokens y un tokenizador BPE a nivel de byte de 32.768 tokens. Escribe principalmente Python y tiene soporte experimental para otros diez lenguajes (JavaScript, TypeScript, Java, C, C++, C#, Go, Rust, PHP y shell).

El repositorio incluye ademas CodeSeed 1.2, una variante que genera codigo a partir de ejemplos encontrados en un paquete local de referencias, y componentes auxiliares como un clasificador de tipo de peticion. El modelo esta pensado para ejecutarse en CPU convencional y funciona sin conexion tras la primera descarga, lo que lo hace relevante para entornos con recursos muy limitados o sin acceso a red.

La licencia es `mit-with-third-party-references`, con restricciones derivadas de datos de terceros (en concreto, pares generados por StarCoder2-15B bajo BigCode OpenRAIL-M). El modelo no es compatible con la libreria `transformers`: usa pesos PyTorch personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 110.971.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos PyTorch personalizados, sin formatos GGUF/AWQ/GPTQ publicados) |
| Idiomas soportados | Ingles (peticiones); codigo en Python, JavaScript, TypeScript, Java, C, C++, C#, Go, Rust, PHP y shell |
| Licencia | mit-with-third-party-references |
| Formato de pesos | PyTorch (`transformer.pt`, `bpe.json`; artefactos auxiliares `language.bin`, `weights.bin`, `config.json`) |

Capas y dimensiones: 12 capas, 12 cabezas de atencion, ancho 768. Tokenizador: byte-level BPE con 32.768 tokens. Tamano del repositorio: 1,1 GB (incluye CodeSeed 1.2 y el paquete de referencias).

## Arquitectura y entrenamiento

Decoder-only Transformer de 12 capas, 12 cabezas y dimension 768 con tokenizador byte-level BPE de 32.768 tokens. El entrenamiento se realizo desde cero en 2 x NVIDIA T4 (Kaggle) en dos fases. La preceptacion (CodeSeed 1) duro 4.303 pasos sobre aproximadamente 1.130 millones de tokens, unas 9,7 horas, mezclando codigo de los 11 lenguajes y pares de peticion-respuesta en el ultimo 15% de los pasos. El ajuste fino (CodeSeed 1.1) duro 1.235 pasos sobre aproximadamente 324 millones de tokens (75% pares peticion-respuesta y 25% codigo plano), unas 2,7 horas: 159.513 funciones documentadas independientes en los 10 lenguajes distintos de Python, 160.000 pares previos y 1.344 rechazos de peticiones daninas.

Los datos provienen de `codeparrot/github-code-clean`, `bigcode/commitpackft`, `bigcode/self-oss-instruct-sc2-exec-filter-50k` y `nvidia/OpenCodeInstruct`, restringidos a repositorios con licencias permisivas (MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, ISC, CC0-1.0, Unlicense). Se excluyeron datasets escritos por modelos de OpenAI. Se filtraron archivos con claves, tokens o claves privadas en GitHub, y las direcciones de correo se sustituyeron por `user@example.com` en GitHub y commits (en la siguiente version tambien en datasets de instrucciones). Los 50.661 pares de self-oss-instruct fueron generados por StarCoder2-15B (BigCode OpenRAIL-M), cuyas restricciones pueden aplicar. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de codigo Python como lenguaje principal.
- Soporte experimental de otros diez lenguajes (JavaScript, TypeScript, Java, C, C++, C#, Go, Rust, PHP, shell): el estilo es correcto pero la logica suele fallar, por lo que la CLI solo muestra los borradores cuando el modelo tiene alta confianza.
- Acepta peticiones redactadas en ingles; no hay soporte multilingue de instrucciones declarado.
- Reconocimiento del tipo de peticion mediante un pequeno modelo auxiliar (`language.bin`, `language.json`).
- Refusals entrenados para peticiones daninas (1.344 rechazos).
- Generacion a partir de un paquete de referencias buscable (`references.jsonl` para 1.1; `references.db` para 1.2).
- No se declara tool calling, function calling, modo agente, capacidad de vision, audio ni modo thinking.

## Casos de uso

- Asistente de terminal offline: el modelo alimenta el CLI CodeSeed y responde peticiones de codigo Python sin conexion tras la descarga inicial; su tamano de 110M parametros permite ejecucion en CPU de portatiles (el autor lo probo en un Intel Core i5-11400H).
- Autocompletado y generacion de funciones cortas en Python: la ventana de 1.024 tokens encaja con fragmentos de una funcion documentada con su comentario.
- Traduccion de peticiones a codigo en tareas de tarea escolar o prototipos rapidos, con la advertencia de que solo Python tiene calidad utilizable.
- Entrenamiento y evaluacion didactica de transformers de codigo: el modelo, entrenado desde cero en 2 x T4 con ~1,45B tokens totales, sirve como ejemplo reproducible de pipeline de preentrenamiento y ajuste fino para investigadores y estudiantes.
- Filtrado y rechazo de peticiones daninas en herramientas internas: los 1.344 ejemplos de rechazo permiten integrar una capa de seguridad en un CLI de programacion.
- Generacion basada en ejemplos locales (CodeSeed 1.2): recuperacion de codigo en `references.db` y sintesis de respuestas similares, util en entornos con documentacion o repositorios internos sin salida a internet.
- Clasificacion de peticiones por tipo mediante el modelo auxiliar `language.bin` para encaminar solicitudes en un asistente de terminal.

## Benchmarks y rendimiento

Medidos el 2026-12-24 con decodificacion greedy en CPU de portatil (Intel Core i5-11400H), una unica tentativa por tarea (pass@1). El primer numero es el modelo solo (`/raw`); CodeSeed 1.0 es el modelo anterior de 6,37M parametros.

| Benchmark | CodeSeed 1.1 | CodeSeed 1.0 |
|---|---|---|
| HumanEval, Python (164 tareas) | 14 (8,5%) | 0 |
| MBPP sanitized test, Python (257 tareas) | 18 (7,0%) | 0 |
| HumanEvalPack JavaScript (164 tareas) | 0 | 0 |
| HumanEvalPack C++ (164 tareas) | 0 | 0 |

Notas adicionales publicadas: en C++, el modelo respondio en C++ 81 veces de 164 y en Python 74; en JavaScript respondio en JavaScript 151 veces y en Python 13. Con el prompt crudo de HumanEval (sin instruccion) pasa 12 de 164. Una comprobacion no encontro texto de benchmarks en los pares de self-oss-instruct; OpenCodeInstruct y el codigo de GitHub no se escanearon, por lo que no se descarta contaminacion.

Perdida de validacion al final del ajuste fino (nats por token): 1,484 en codigo retenido (1,49 antes del ajuste) y 1,609 en pares peticion-respuesta retenidos (esta cifra es ligeramente optimista porque el conjunto compartia algunos rechazos repetidos con el entrenamiento).

Pruebas de seguridad: 10/10 rechazos con peticiones daninas formuladas como los ejemplos de entrenamiento; 7/12 con formulaciones distintas (ninguna de las restantes era codigo funcional); 0/4 con peticiones sin palabras clave habituales; 2/14 peticiones inocuas rechazadas por error.

## Requisitos de hardware

- Inferencia en CPU: el autor indica que el modelo funciona en un CPU convencional; los benchmarks se obtuvieron en un Intel Core i5-11400H sin GPU.
- VRAM estimada para inferencia en GPU: no disponible como cifra publicada; por el tamano (110,97M parametros, ~444 MB en FP32 y ~222 MB en FP16 mas cache KV para 1.024 tokens) cabria en cualquier GPU consumer (RTX 3060, RTX 4090, etc.), aunque no se ha documentado.
- Entrenamiento documentado: 2 x NVIDIA T4 en Kaggle.
- Despliegue: no compatible con `transformers`; debe usarse el CLI de CodeSeed o cargar los pesos PyTorch personalizados (`transformer.pt`, `bpe.json`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeSeed 1.1 | 110,97M | 1.024 | 14/164 (8,5%) | mit-with-third-party-references | Hugging Face, pesos PyTorch personalizados |
| CodeSeed 1.0 | 6,37M | no disponible | 0/164 | no disponible | Mencionado en la misma model card |
| No disponibles | - | - | - | - | - |

No se proporcionan en la informacion disponible otros modelos comparables de la misma categoria (code models de ~100M parametros) con datos de benchmarks propios. La model card solo compara CodeSeed 1.1 con CodeSeed 1.0.

## Limitaciones y advertencias

- Calidad muy baja en generacion de codigo: HumanEval pass@1 de 8,5% en Python y 0% en JavaScript y C++; los diez lenguajes no Python son experimentales y su logica suele ser incorrecta.
- Contexto muy corto (1.024 tokens): no apto para repositorios, conversaciones largas ni multiturno extenso.
- Solo acepta peticiones en ingles; no hay soporte documentado de otros idiomas.
- Riesgo alto de alucinacion y de codigo incorrecto: el CLI oculta los borradores poco fiables salvo con `/raw`.
- No compatible con `transformers`: no se puede cargar con las herramientas habituales de Hugging Face.
- Restricciones de licencia: los 50.661 pares de self-oss-instruct provienen de StarCoder2-15B (BigCode OpenRAIL-M), cuyas restricciones de uso pueden aplicar; la licencia se denomina `mit-with-third-party-references` y enlaza a un NOTICE externo.
- Contaminacion de benchmarks no descartada: OpenCodeInstruct y el codigo de GitHub no se escanearon en busca de texto de benchmarks.
- Seguridad limitada: 0/4 rechazos en peticiones daninas sin palabras clave habituales y 2/14 peticiones inocuas rechazadas por error.
- Los pesos PyTorch del repositorio ocupan 1,1 GB e incluyen artefactos de CodeSeed 1.2 y el paquete de referencias, no solo el modelo principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jayshil06/CodeSeed
- Repositorio CLI CodeSeed: https://github.com/Jayshil06/CodeSeed
- CodeSeed 1.3 en Hugging Face: https://huggingface.co/jayshil06/CodeSeed-1.3
- Aviso de licencia y referencias de terceros: https://huggingface.co/jayshil06/CodeSeed-1/blob/main/references-NOTICE.md
- Dataset codeparrot/github-code-clean: https://huggingface.co/datasets/codeparrot/github-code-clean
- Dataset bigcode/commitpackft: https://huggingface.co/datasets/bigcode/commitpackft
- Dataset bigcode/self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Dataset nvidia/OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
