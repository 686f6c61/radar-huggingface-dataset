# marinarosa/pasqualina-1.2-GGUF

## Resumen

Pasqualina 1.2 GGUF es la exportación cuantizada en formato GGUF del modelo `marinarosa/pasqualina-1.2`, un modelo de 1.080.632.832 parámetros (1,08B) con arquitectura `LlamaForCausalLM` derivado de `openbmb/MiniCPM5-1B-Base`. Lo desarrolla Marina Rosa (cuenta `marinarosa` en Hugging Face) y está publicado con licencia Apache-2.0. Su propósito es la corrección gramatical (GEC) en inglés americano con edición mínima, orientada a escritores brasileños de portugués que redactan en inglés.

La característica diferencial es el enfoque de "minimal-edit": el modelo reescribe una frase o un párrafo corto (2 a 5 frases) introduciendo el menor número posible de cambios, de modo que si el texto ya es correcto lo devuelve literalmente. Esto lo hace adecuado para integrarse en editores, pipelines de documentación o asistentes de escritura sin que el modelo reescriba el estilo del autor. El repo GGUF lo distribuye en cuatro cuantizaciones (Q8_0, Q5_K_M, Q4_K_M y F16) verificadas frente a la referencia F16 en un conjunto de evaluación congelado de 2.005 elementos.

Su relevancia radica en que combina un tamaño de 1,08B parámetros con cuantizaciones de 688 MB a 1,15 GB, lo que permite inferencia local en CPU con `llama.cpp` y `llama-cpp-python`, manteniendo métricas de paridad documentadas frente al modelo sin cuantizar.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (derivada de openbmb/MiniCPM5-1B-Base) |
| Parametros totales | 1.080.632.832 (1,08B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en metadatos; el ejemplo de la model card usa `n_ctx=1024` |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | inglés (en) y portugués, variante brasileña (pt-BR) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, compatible con llama.cpp y llama-cpp-python |

Tamaños de los artefactos publicados: `pasqualina-1.2-f16.gguf` (2.166,5 MB), `pasqualina-1.2-q8_0.gguf` (1.153,5 MB), `pasqualina-1.2-q5_k_m.gguf` (786,9 MB) y `pasqualina-1.2-q4_k_m.gguf` (688,1 MB). El repositorio ocupa 4,8 GB en el Hub.

## Arquitectura y entrenamiento

El modelo base es un `LlamaForCausalLM` de 1,08B parámetros derivado de `openbmb/MiniCPM5-1B-Base`. La exportación GGUF se generó con `llama.cpp` en la revisión `b13729`, usando `convert_hf_to_gguf.py` y `llama-quantize`. La model card indica que el entrenamiento de Pasqualina 1.2 combina cuatro técnicas: Hard Frontier mining, Pedagogical RL, Surprisal-Gated SFT y Off-Policy Weight Grafting. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset. Tampoco se detalla si hubo fases adicionales de RLHF o DPO más allá de la mencionada Pedagogical RL.

El comportamiento se controla mediante un system prompt que instruye a editar con el menor número de cambios posible y a devolver el texto literal si ya es correcto. En producción, la model card recomienda envolver la llamada con la función `guard_edit_v2` del repositorio (`src/pasqualina/guards.py`) cuando la entrada contenga código inline, URLs, correos, `@handles` o encabezados en mayúsculas, para evitar ediciones no deseadas sobre ese contenido.

## Capacidades

- Corrección gramatical en inglés americano con edición mínima sobre frases y párrafos de 2 a 5 frases.
- Preservación del texto cuando no hay errores que corregir (comportamiento observed: 98,39% de preservación de frases limpias en el slice PT-BR Paragraphs para Q8_0).
- Edición de portugués brasileño (pt-BR) en dos slices de evaluación: sentencia y párrafo.
- Generación de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Inferencia local en CPU y GPU vía `llama.cpp` y `llama-cpp-python`.
- Compatible con endpoints (`endpoints_compatible` en los metadatos del Hub).
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo pensamiento.
- No se documenta soporte de agentes.

## Casos de uso

- Asistente de escritura para desarrolladores brasileños que redactan documentación técnica en inglés: el modelo corrige gramática e idiomaticidad en frases y párrafos cortos manteniendo el estilo del autor, gracias a la edición mínima. Integrable como hook en editores y en pre-commit sobre strings y comentarios.
- Revisión de mensajes de commit, descripciones de pull request y changelogs: el input típico es texto corto en inglés; con cuantización Q8_0 de 1,15 GB puede correr en un runner de CI o en una máquina local con 4 vCPU sin GPU.
- Normalización lingüística en soporte técnico por chat y correo: el modelo reescribe mensajes del usuario o del agente en inglés estándar antes de pasarlos a un modelo mayor o a un ticket, con latencias del orden de segundos en CPU.
- Pipeline de post-procesado en un CMS o plataforma de documentación: aplicar `guard_edit_v2` y llamar al modelo con `temperature=0.0` y `repeat_penalty=1.0` para corregir párrafos de blog o release notes sin reescritura estilística.
- Herramienta de enseñanza de inglés para hablantes de portugués brasileño: la naturaleza de edición mínima permite mostrar la corrección exacta de una frase sin reescrituras completas, útil en ejercicios de gramática.
- Evaluación comparativa de cuantizaciones para investigadores: el repo incluye una auditoría de paridad sobre 2.005 ítems frente a F16, con slices específicos (CoEdit Val, PT-BR Sent, PT-BR Para, Hard-Neg, Paired Twins), por lo que sirve de banco de pruebas de degradación por cuantización en modelos de 1B.

## Benchmarks y rendimiento

La model card publica una auditoría de paridad frente a la referencia F16 sobre 2.005 ítems de Eval Suite v2 (1.805 ítems en 8 slices) más Paired Minimal-Pair Twins v2.1 (100 pares dirty/clean = 200 ítems), con `temperature=0.0`, `repeat_penalty=1.0` y `guard_edit_v2`.

| Cuantizacion | Tamaño | Paridad F16 total (2.005) | Paridad no-CoEdit (1.520) | CoEdit Val F0.5 | PT-BR Sent F0.5 | PT-BR Para F0.5 (preservación de sentencias limpias) | Hard-Neg Sent/Para FPR | Standalone Clean Sent FPR | Paired Twins |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| F16 (referencia) | 2.166,5 MB | 100,00% | 100,00% | 41,18 | 84,83 | 89,89 (98,39%) | 1,43% / 0,00% | 15,40% | 73,0% |
| Q8_0 | 1.153,5 MB | 96,56% | 99,34% | 41,03 | 84,90 | 89,66 (98,39%) | 1,43% / 0,00% | 15,20% | 73,0% |
| Q5_K_M | 786,9 MB | 89,13% | 96,38% | 40,70 | 84,26 | 89,31 (97,58%) | 4,29% / 0,00% | 17,60% | 74,0% |
| Q4_K_M | 688,1 MB | 84,29% | 95,26% | 40,70 | 84,82 | 87,96 (97,58%) | 4,29% / 0,00% | 16,00% | 72,0% |

Mejoras declaradas respecto a `pasqualina-1.1-GGUF`: Q8_0 supera a v1.1 Q8_0 en PT-BR Paragraphs (89,66 frente a 88,85), CoEdit (41,03 frente a 40,56) y Hard-Neg Sent FPR (1,43% = 1/70 frente a 2,86%), manteniendo 0,00% en Hard-Neg Para FPR y 98,39% de preservación de frases limpias. Q5_K_M alcanza 74,0% en Paired Minimal-Pair Twins (+5,0 puntos frente al 69,0% de v1.1 FP16). Q4_K_M pasa de 37,52 a 40,70 de F0.5 en CoEdit. No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks generalistas en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento para inferencia según cuantización: F16 2.166,5 MB, Q8_0 1.153,5 MB, Q5_K_M 786,9 MB, Q4_K_M 688,1 MB. El overhead de contexto y KV cache con `n_ctx=1024` es modesto dado el tamaño de 1,08B, aunque no se especifica cifra exacta.
- GPU recomendadas: no se indican modelos concretos. Por tamaño, la Q8_0 ocupa ~1,2 GB de memoria de modelo y puede ejecutarse en GPU consumer con 4 GB o más (por ejemplo RTX 3050, RTX 3060) o en GPUs de datacenter (A100, H100) con `n_gpu_layers=-1`. La Q4_K_M (~0,7 GB) entra con holgura en cualquier GPU consumer reciente.
- Cabe en GPU consumer: sí, todas las cuantizaciones son aptas para GPUs de 4 GB o más.
- Despliegue: `llama.cpp`, `llama-cpp-python`, y otros runtimes compatibles con GGUF como Ollama o LM Studio (no confirmados explícitamente en la model card; solo `llama.cpp` y `llama-cpp-python` están documentados). Compatible con endpoints del Hub según los metadatos.
- Latencia y throughput: en una VM de Colab con 2 vCPU, Prompt Lookup Decoding (`--spec-type ngram-simple`) dio 1365 ms frente a 1370 ms en frases cortas (1,00x) y 4530 ms frente a 4161 ms en párrafos cortos (0,92x). La model card concluye que la decodificación greedy estándar es igual de rápida en CPU de pocos núcleos. La votación por mayoría (k=5, temp=0,35) fue 5 veces más lenta con resultados iguales o peores (73,0% frente a 72,0% en Paired Twins).

## Comparativa con modelos similares

| Aspecto | Pasqualina 1.2 GGUF | MiniCPM5-1B-Base | Modelos GEC de 1B-3B tipo M2/Rule-based | no disponible |
|---|---:|---:|---:|---:|
| Parametros | 1,08B | 1B (arquitectura de origen) | no disponible en la información | no disponible |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| Enfoque | GEC minimal-edit EN/PT-BR | modelo base general | GEC general | no disponible |
| Licencia | Apache-2.0 | no disponible | no disponible | no disponible |
| Cuantizaciones publicadas | F16, Q8_0, Q5_K_M, Q4_K_M | no disponible | no disponible | no disponible |

No hay comparativas cuantitativas publicadas frente a modelos externos en la información disponible. La única referencia comparativa es frente a versiones anteriores de la propia familia (`pasqualina-1.1` y `pasqualina-1.0`, además de `b2`), cuyos valores se citan en la sección de benchmarks.

## Limitaciones y advertencias

- No se documentan sesgos específicos del modelo en la información disponible. Al estar entrenado para inglés americano y pt-BR, cualquier variante de inglés británico, australiano u otras lenguas puede quedar fuera de su comportamiento esperado.
- Riesgo de reescritura innecesaria si se usa con los valores por defecto de `llama.cpp`: la model card exige `repeat_penalty=1.0` y `temperature=0.0`. Con `repeat_penalty` en 1,1 (valor por defecto) el modelo reescribe texto que ya era correcto.
- Falsos positivos: el FPR sobre frases limpias aisladas (Standalone Clean Sent FPR) es del 15,20% en Q8_0 y 17,60% en Q5_K_M, por lo que textos ya correctos pueden ser editados en un porcentaje apreciable si no se aplican guardas o revisión humana.
- Restricción de alcance de entrada: el modelo está entrenado para frases y párrafos de 2 a 5 frases; no se documenta comportamiento para documentos largos, listas numeradas, código, URLs, correos, `@handles` ni encabezados en mayúsculas. La model card recomienda envolver la llamada con `guard_edit_v2` para entradas de producción con esos elementos.
- Degradación por cuantización: Q4_K_M cae al 84,29% de paridad F16 en el conjunto completo; Q5_K_M al 89,13%. Para máxima fidelidad, usar Q8_0 (96,56%) o F16.
- Contexto: no se especifica longitud de contexto; el ejemplo usa 1024 tokens, valor adecuado para párrafos cortos pero no para documentos extensos.
- Sin benchmark generalista publicado: no hay resultados de MMLU, HumanEval, GSM8K y similares, por lo que el modelo no debe evaluarse con expectativas de razonamiento o generación abierta.
- Actividad del repositorio: 0 descargas y 0 likes en el momento de la consulta; es un modelo reciente creado el 28 de diciembre de 2026.
- Licencia: Apache-2.0, permite uso comercial con obligación de incluir el aviso de licencia y attributions (el repo cita `ATTRIBUTIONS.md` y `NOTICE`).

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/marinarosa/pasqualina-1.2-GGUF
- Modelo base: https://huggingface.co/marinarosa/pasqualina-1.2
- Repositorio de código y evaluación: https://github.com/amphetamarina/pasqualina-1
- Guardas de edición (`guard_edit_v2`): https://github.com/amphetamarina/pasqualina-1/blob/main/src/pasqualina/guards.py
- Attributions del proyecto: https://github.com/amphetamarina/pasqualina-1/blob/main/ATTRIBUTIONS.md
- Notice: https://github.com/amphetamarina/pasqualina-1/blob/main/NOTICE
