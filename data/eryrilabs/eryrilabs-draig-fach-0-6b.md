# EryriLabs/EryriLabs-Draig-Fach-0.6B

## Resumen
EryriLabs-Draig-Fach-0.6B ("Pequeño Dragón") es un modelo de lenguaje conversacional de 596 millones de parámetros (440 millones no pertenecientes a embeddings) desarrollado por EryriLabs (asiant.ai) y orientado específicamente al galés (Cymraeg) y al inglés. Se construye sobre Qwen/Qwen3-0.6B-Base y se publica bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones añadidas.

El modelo busca resolver un problema concreto: disponer de un LLM que genere galés natural y cotidiano en hardware muy modesto (CPU, móviles, Raspberry Pi, WebGPU), con respuestas directas de estilo ChatML sin tokens de razonamiento intermedio. Con cuantización Q4_K_M ocupa 379 MiB (397 MB), lo que lo hace viable en entornos de borde donde modelos de 12B o 30B son inviables.

Es relevante ahora porque las lenguas minoritarias suelen quedar mal cubiertas en los LLM generalistas, y este modelo publica una evaluación propia y detallada (CymraegBench v0.1, 26 conjuntos, 33.657 casos), además de métricas de mutación gramatical galesa y calidad conversacional. La versión v1.2 (Stage 6) alcanza 36,16 de puntuación global en dicha evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (Qwen3ForCausalLM), derivado de Qwen/Qwen3-0.6B-Base |
| Parametros totales | 596.049.920 (440M no-embedding) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | BF16 (safetensors), GGUF F16, GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | Galés (cy) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

Detalle de ficheros incluidos en el repositorio (v1.2):

| Fichero | Formato / cuantización | Tamano | Uso previsto |
|---|---|---:|---|
| `model.safetensors` | HF BF16 (`Qwen3ForCausalLM`) | 1.192 MB | PyTorch / vLLM / fine-tuning |
| `EryriLabs-Draig-Fach-0.6B-F16.gguf` | GGUF F16 | 1.198 MB | Referencia `llama.cpp` en precisión completa |
| `EryriLabs-Draig-Fach-0.6B-Q8_0.gguf` | GGUF Q8_0 | 639 MB | Portátiles y CPU de escritorio, casi sin pérdida |
| `EryriLabs-Draig-Fach-0.6B-Q4_K_M.gguf` | GGUF Q4_K_M | 397 MB (379 MiB) | Móviles, Raspberry Pi, WebGPU |

El tamaño total del repositorio en el Hub es de 10,3 GB, muy superior a la suma de los cuatro ficheros listados.

## Arquitectura y entrenamiento
Arquitectura de transformer decoder-only causal del tipo `Qwen3ForCausalLM`, ajustado a partir de la base `Qwen/Qwen3-0.6B-Base`. El modelo está diseñado para responder en formato ChatML sin tokens de razonamiento previos ("direct, zero-thinking-token ChatML responses"), de modo que la salida sea conversacional e inmediata en lugar de pasar por una fase de pensamiento intermedio.

El entrenamiento se organizó en etapas sucesivas documentadas por el autor. El Stage 4 (base solo conversacional) obtiene 6,72 de puntuación global; el Stage 5 (tareas galesas conjuntas más chat) sube a 31,00; y el Stage 6 (v1.2, versión final) alcanza 36,16, con 33,78 en Cymraeg práctico y 13,48 BLEU en traducción legislativa. Antes del destilado y del muestreo paralelo para traducción, los 33.657 casos de los 26 conjuntos de CymraegBench v0.1 se indexaron en una lista de exclusión estricta (cadenas normalizadas de longitud mayor o igual a 3 y prefijos de 40 caracteres), lo que según el autor garantiza un 0 % de contaminación de benchmarks. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

Como innovación destacable en su nicho, el autor reporta una prueba de estrés específica de mutación galesa (`Welsh Mutation Stress Test`) con 40/40 (100,0 %), además de una auditoría lingüística de 17 dimensiones (`Archwiliad Iaith CCC`) que se informa por separado y no entra en la puntuación global de CymraegBench.

## Capacidades
- Generación de texto conversacional en galés (registro cotidiano y de calle) y en inglés.
- Razonamiento en galés evaluado en 9 conjuntos de CymraegBench, con 38,55 de puntuación en esa categoría.
- Comprensión y práctica lingüística: gramática galesa (46,00), registros (44,00), léxico galés (75,00), terminología (43,75) y priod-ddull expresiones idiomáticas (31,25).
- Tareas de inferencia y comprensión: COPA-cy 54,00, wnli-cy 54,93, xnli-brit-cy 51,00, piqa-welsh 49,00, truthfulqa-welsh-mc1 50,00.
- Traducción de legislación galesa: BLEU de 13,48 en el conjunto `welsh-legislation-translation`.
- Consistencia gramatical en mutaciones del galés: 100,0 % (40/40) en la prueba de estrés de mutación del autor.
- Calidad ortográfica conversacional: 98,0 % de respuestas sin errores de ortografía y 98,0 % sin errores de mutación en galés conversacional fuera de entrenamiento (`conv100`).
- Ajuste de tratamiento formal/informal: 100,0 % de coincidencia `ti`/`chi`, sin bucles y sin filtraciones de inglés según el autor.
- Soporte de la etiqueta `endpoints_compatible` en el Hub y publicación de pesos GGUF para `llama.cpp`.
- Tool calling, function calling, capacidades de agente, visión, audio y razonamiento multi-paso no están documentados en la información disponible.

## Casos de uso
- Atención al cliente en galés: el modelo genera respuestas directas estilo ChatML sin tokens de pensamiento intermedios y mantiene el registro formal o informal (`chi`/`ti`) con un 100 % de coincidencia reportado, lo que encaja en chatbots de servicio público o comercio local en Gales.
- Despliegue en recursos de borde: con Q4_K_M en 379 MiB cabe en Raspberry Pi, móviles y entornos WebGPU; se usaría para asistentes locales sin conexión dentro de regiones con mala cobertura.
- Corrección ortográfica y de mutaciones galesas: utilizaría las tasas de 98,0 % sin errores de ortografía y 98,0 % sin errores de mutación sobre conversación real, aplicado como revisor previo de textos breves de usuarios.
- Traducción de documentos legales breves: con 13,48 BLEU en el conjunto de legislación galesa, es adecuado como primera pasada de traducción en flujos que después revisa un traductor humano, dado el carácter sensible del dominio.
- Educación y práctica de galés: con 46,00 en gramática (`welsh-grammar`) y 26,00 en `welsh-cefr`, serviría para ejercicios de nivel CEFR y explicaciones de gramática en aplicaciones de aprendizaje.
- Clasificación y comprensión textual en galés: evaluado en COPA-cy, wnli-cy, xnli-brit-cy y piqa-welsh, se usaría para tareas de inferencia, entailment y pregunta-respuesta de opción múltiple sobre contenido en galés.
- Generación de contenido con terminología: con 43,75 en `ccc-termau` y 44,00 en registros, resultaría útil para borradores de textos administrativos o divulgativos donde el vocabulario técnico en galés importa.

## Benchmarks y rendimiento
Resultados publicados por el autor en `CymraegBench v0.1` con `F16.gguf`, 26 conjuntos, `--max-cases 100 --seed 1`:

| Etapa | Global (`Sgôr cyffredinol`) | Razonamiento galés (9 sets) | Galés práctico (9 sets) | BLEU traducción legislativa | Rechazos | Inválidos | Cobertura |
|---|---:|---:|---:|---:|---:|---:|---:|
| Stage 4 (base solo conversacional) | 6,72 | 8,33 | 5,11 | 3,76 | 0,00 % | 0,15 % | 100,0 % |
| Stage 5 (tareas conjuntas + chat) | 31,00 | 40,10 | 21,89 | 8,95 | 0,00 % | 0,05 % | 100,0 % |
| Stage 6 (v1.2, versión final) | 36,16 | 38,55 | 33,78 | 13,48 | 0,00 % | 0,05 % | 100,0 % |

Desglose de la versión v1.2 en los conjuntos principales:

| Conjunto | Metrica | Puntuacion | Casos | Invalidos |
|---|---|---:|---:|---:|
| `arc-welsh-challenge` | accuracy_pct | 24,00 | 100 | 0 |
| `arc-welsh-easy` | accuracy_pct | 33,00 | 100 | 0 |
| `ccc-crynhoi-dyfynnu` | accuracy_pct | 23,75 | 24 | 0 |
| `ccc-cyfarwyddyd-cymraeg` | accuracy_pct | 20,00 | 24 | 0 |
| `ccc-cyfarwyddyd-saesneg` | accuracy_pct | 9,17 | 24 | 0 |
| `ccc-cyfeiriadau` | accuracy_pct | 25,94 | 32 | 0 |
| `ccc-cywiro-esbonio` | accuracy_pct | 4,84 | 64 | 0 |
| `ccc-priod-ddull` | accuracy_pct | 31,25 | 32 | 0 |
| `ccc-termau` | accuracy_pct | 43,75 | 32 | 0 |
| `copa-cy` | accuracy_pct | 54,00 | 100 | 0 |
| `mgsm-cy` | accuracy_pct | 5,00 | 100 | 0 |
| `piqa-welsh` | accuracy_pct | 49,00 | 100 | 0 |
| `truthfulqa-welsh-mc1` | accuracy_pct | 50,00 | 100 | 0 |
| `welsh-arc-easy-mini-cy` | accuracy_pct | 30,00 | 50 | 0 |
| `welsh-bilingual-placenames` | accuracy_pct | 4,00 | 100 | 0 |
| `welsh-cefr` | accuracy_pct | 26,00 | 100 | 0 |
| `welsh-grammar` | accuracy_pct | 46,00 | 100 | 0 |
| `welsh-legislation-translation` | BLEU | 13,48 | 100 | 1 |
| `welsh-lexicon` | accuracy_pct | 75,00 | 100 | 0 |
| `welsh-mmlu-lite` | accuracy_pct | 26,00 | 100 | 0 |
| `welsh-obscenities` | accuracy_pct | 16,00 | 100 | 0 |
| `welsh-registers` | accuracy_pct | 44,00 | 100 | 0 |
| `welsh-toxigen` | accuracy_pct | 38,00 | 100 | 0 |
| `welsh-yes-no` | accuracy_pct | 25,00 | 100 | 0 |
| `wnli-cy` | accuracy_pct | 54,93 | 71 | 0 |
| `xnli-brit-cy` | accuracy_pct | 51,00 | 100 | 0 |

Resultados de evaluación conversacional (`DraigFachBench`, v1.2):

| Gate | Resultado |
|---|---|
| Puntuación compuesta `DraigFachBench` | 9,513 (máximo en las 6 etapas) |
| `conv100` sin errores ortográficos (`cymraeg-mcp`) | 98,0 % (3,0 errores por 1.000 palabras) |
| `conv100` sin errores de mutación (`cymraeg-mcp`) | 98,0 % |
| `conv100` respuestas listas para uso cotidiano | 96,0 % (100,0 % coincidencia `ti`/`chi`, 0 bucles, 0 filtraciones de inglés) |

La auditoría de 17 dimensiones `Archwiliad Iaith CCC` se informa aparte y no computa en la puntuación macro. No se han publicado resultados de benchmarks en la información disponible para comparar con modelos similares de otros autores.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 1,2 GB en BF16 o F16; aproximadamente 639 MB en Q8_0; aproximadamente 397 MB (379 MiB) en Q4_K_M, sin contar el espacio para la caché KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas por el autor: el modelo está orientado a CPU, móviles, Raspberry Pi y WebGPU, no a GPUs de centro de datos. Para BF16 en PyTorch o vLLM sería suficiente cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior); no se indican modelos concretos de A100, H100 o RTX 4090.
- Cabe con holgura en GPU consumer: con Q4_K_M en 379 MiB entra en cualquier GPU con 1 GB o más de memoria y, de hecho, está pensado para ejecutarse sin GPU.
- Opciones de despliegue: `llama.cpp` (ficheros GGUF F16, Q8_0 y Q4_K_M), PyTorch y vLLM con `model.safetensors` en BF16, y endpoints compatibles (`endpoints_compatible` en el Hub). No se mencionan Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor solo describe el objetivo de "respuestas rápidas y naturales" sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EryriLabs-Draig-Fach-0.6B | 596M (440M sin embeddings) | No disponible | 36,16 global en CymraegBench v0.1 | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3-0.6B-Base | 0.6B (modelo base del anterior) | No disponible | No disponible en esta ficha | Apache-2.0 (según el modelo base citado) | Hugging Face |
| Alternativas de tamaño similar para galés | No disponible | No disponible | No disponible | No disponible | No disponible |

El único punto de comparación documentado es el propio modelo base Qwen3-0.6B-Base, del que no se ofrecen métricas en la información disponible. No se han encontrado en la información proporcionada otros modelos comparables especializados en galés.

## Limitaciones y advertencias
- Los benchmarks son propios (CymraegBench v0.1, `DraigFachBench`, prueba de mutación de 40 casos) y no existe validación independiente publicada; además, el número de descargas del repositorio es muy bajo (13) y no tiene likes, por lo que la comunidad aún no lo ha contrastado.
- Puntuaciones bajas en varias tareas relevantes: `mgsm-cy` 5,00 (razonamiento matemático en galés), `welsh-bilingual-placenames` 4,00, `ccc-cywiro-esbonio` 4,84 y `ccc-cyfarwyddyd-saesneg` 9,17. No es fiable para aritmética, topónimos bilingües ni corrección con explicación.
- `welsh-obscenities` 16,00 y `welsh-toxigen` 38,00 indican una detección limitada de contenido tóxico u ofensivo; deben añadirse filtros externos si el modelo se expone a usuarios.
- Riesgo de alucinación: es un modelo de 596M parámetros sin citas ni verificación de fuentes; los resultados de la auditoría de 17 dimensiones aparecen listados con 0,00 en todos los campos, sin valores de casos, por lo que no hay evidencia publicada de fiabilidad factual o de manejo de citas.
- Cobertura de idiomas restringida a galés e inglés (cy, en); el resto de idiomas no está soportado de forma declarada.
- La ficha del autor menciona respuestas sin tokens de razonamiento; las etiquetas think de la familia Qwen no se emplean según la documentación del modelo, pero conviene verificar el comportamiento real del plantilla de chat en despliegue.
- Longitud de contexto no documentada: no pueden planificarse casos de conversación multi-turno larga sin medirla previamente.
- No se documentan tool calling, function calling ni capacidades de agente, por lo que son integraciones no soportadas de forma verificada.
- Licencia Apache-2.0: permisiva para uso comercial sin restricciones añadidas, pero el modelo deriva de Qwen3-0.6B-Base, cuya licencia debe revisarse también para el uso final.
- El repositorio ocupa 10,3 GB, desproporcionado frente a la suma de los ficheros indicados, por lo que conviene revisar el contenido antes de descargar.
- Algunas puntuaciones del autor (`conv100`, `DraigFachBench`) dependen de herramientas propias como `cymraeg-mcp` y no son directamente comparables con estándares externos.

## Enlaces
- Hugging Face: https://huggingface.co/EryriLabs/EryriLabs-Draig-Fach-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos del modelo.
