# mkurman/nemochonk-nano-35b-a7b-hetero-160-text-GGUF

## Resumen

NemoChonk-Nano-35B-A7B-Hetero-160-Text es un modelo de lenguaje de tipo mezcla de expertos (MoE) con unos 34.238 millones de parametros totales y aproximadamente 7.000 millones activos por token, derivado del modelo base `mkurman/nemochonk-nano-35b-a7b-hetero-160-text`. Esta ficha corresponde a su distribucion en formato GGUF para `llama.cpp`, cuantizada y pensada para ejecucion local en GPU de consumo o profesional.

El modelo emplea un tronco heterogeneo de 40 bloques con atencion GDP/DSA y 4.480 expertos en total, mas una 41.ª capa MTP (Multi-Token Prediction) de 160 expertos integrada que permite decodificacion especulativa con el propio modelo como draft. Fue destilado a partir de un teacher `95B-A7B-Preview` de 14.336 expertos mediante Knowledge Distillation con 4,21 millones de tokens (texto, sin vision, a diferencia de la variante `-160-GGUF` con proyector Pixtral).

Es relevante porque ofrece un compromiso poco comun entre tamano total (~34B), activos por token (~7B) y rendimiento: en la evaluacion Knowledge-4 obtiene 60,23% frente al 75,19% del teacher 95B, con una perplejidad held-out de 3,198 y un 85,21% de Top-1 agreement con el teacher. Su licencia (Mistral 5 Ecosystem Open Weight) y el soporte de llama.cpp condicionan el despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE heterogeneo, tronco de 40 bloques GDP/DSA (4.480 expertos) + 41.ª capa MTP integrada (160 expertos) |
| Parametros totales | 34.238.187.695 (~34,2B; la model card indica ~35,9B) |
| Parametros activos | ~7B por token |
| Longitud de contexto | 32.768 tokens (valor usado en los ejemplos de `llama.cpp`, `-c 32768`) |
| Tipos de cuantizacion | MXFP4 para expertos (lossless) + Q8_0 para el tronco; archivo unico `MXFP4-Q8_0` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Mistral 5 Ecosystem Open Weight License (`mistral-5-ecosystem-open-weight-license`) |
| Formato de pesos | GGUF (llama.cpp), 19,501 GiB / 20,94 GB |

## Arquitectura y entrenamiento

Se trata de un modelo MoE con enrutamiento por token sobre un tronco de 40 bloques heterogeneos GDP/DSA, donde el numero de expertos no es constante entre capas: el array `nemochonk.expert_count` tiene 41 elementos con valores como `[0, 0, 0, 176, 144, ..., 184, 120, 0, 0, 160]`, sumando 4.480 expertos en el tronco y 160 en la 41.ª capa MTP. Llama la atencion que las tres primeras capas (y varias finales) tengan 0 expertos: el modelo alterna capas densas con capas MoE, una variante de diseno que reduce parametros activos sin perder capacidad representativa. La model card referenciada en los tags menciona `mistral` y `mtp`, y la capa MTP permite usar el propio modelo como draft en decodificacion especulativa con `llama.cpp`.

El entrenamiento consta de dos etapas documentadas: `stage0-uniform-160` (28 capas × 160 expertos = 4.480 expertos, sin tokens de entrenamiento adicionales) y `stage1-hetero-160` (expertos entre 120 y 256, sumando 4.480, tambien sin entrenamiento adicional), sobre las que se aplica Knowledge Distillation con 4,21M tokens y se anade la capa MTP. No hay datos disponibles sobre composicion del dataset, RLHF, DPO ni tecnicas de atencion lineal o SSM. La cuantizacion del GGUF combina MXFP4 (lossless en expertos) con Q8_0 en el tronco.

## Capacidades

- Generacion de texto y conversacion multi-turno (`conversational`, pipeline `text-generation`).
- Razonamiento y conocimiento general, con rendimiento medido en Knowledge-4 (1.056 preguntas): 60,23%.
- Generacion de codigo (el ejemplo de la model card es un ring buffer lock-free en Rust).
- Decodificacion especulativa integrada mediante la capa MTP: 66,77% de aceptacion Top-1 en draft y longitud media de 1,89 tokens/step con `--spec-type draft-mtp --spec-draft-n-max 1`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: solo ingles (`en`).
- Capacidades especiales: etiquetas think no mencionadas de forma explicita en la model card; no hay vision en esta variante (la version multimodal con proyector Pixtral es `mkurman/nemochonk-nano-35b-a7b-hetero-160-GGUF`).

## Casos de uso

- Generacion de codigo asistida en local: el modelo cabe en una GPU de ~24 GB con cuantizacion MXFP4-Q8_0 y el ejemplo de la model card (ring buffer lock-free en Rust) muestra uso realista para autocompletado y refactorizacion en IDE.
- Chat conversacional en ingles con contexto de 32.768 tokens: adecuado para sesiones largas de soporte tecnico o documentacion donde el prompt completo cabe en una sola ventana sin trocear.
- Servidor de inferencia en `llama-server`: la integracion con llama.cpp y la decodificacion especulativa MTP reducen latencia por token al reutilizar el propio modelo como draft, util para servicios internos con requisitos de throughput moderados.
- Destilacion y evaluacion de modelos MoE: los datos de stage0/stage1/KL frente al teacher 95B permiten usarlo como baseline para experimentos de pruning de expertos y heterogeneidad por capa.
- Fine-tuning o adaptacion en ingles para dominios concretos (soporte, documentacion tecnica, analisis de codigo) partiendo de los pesos base y re-cuantizando despues.
- Investigacion sobre decodificacion especulativa: la capa MTP de 160 expertos y las metricas de aceptacion publicadas (66,77% Top-1, 1,89 tokens/step) sirven para comparar estrategias de draft frente a drafters externos.
- Evaluacion comparativa de cuantizaciones: el archivo MXFP4-Q8_0 permite medir degradacion frente a pesos de mayor precision en Knowledge-4 y perplejidad.

## Benchmarks y rendimiento

Datos publicados en la model card del modelo base `mkurman/nemochonk-nano-35b-a7b-hetero-160-text`:

| Stage | Expertos | Tokens entreno | Knowledge-4 (1.056) | Held-out PPL (↓) | KL vs 95B (↓) | Top-1 vs 95B |
|---|---:|---:|---:|---:|---:|---:|
| 95B-A7B-Preview Teacher | 14.336 | — | 75,19% | 3,259 | 0,0000 | 100,00% |
| stage0-uniform-160 | 4.480 | 0 | 48,48% | 5,009 | 0,5571 | 75,35% |
| stage1-hetero-160 | 4.480 | 0 | 53,79% (+5,31%) | 4,773 | 0,5101 | 76,33% |
| Hetero-160-KD + MTP (este GGUF) | 4.480 (+160 MTP) | 4,21M | 60,23% (+11,75%) | 3,198 | 0,2021 | 85,21% |

Ademas, la model card indica 66,77% de aceptacion Top-1 en draft y 1,89 tokens/step en decodificacion especulativa MTP. No hay datos publicados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM para el archivo MXFP4-Q8_0: 18,92 GiB en decodificacion estandar (sin cargar la 41.ª capa MTP) y 19,50 GiB con `--spec-type draft-mtp`.
- Tamano en disco del repo: 20,9 GB (archivo de 19,501 GiB / 20,94 GB).
- GPU recomendadas: cualquier GPU con 24 GB o mas de VRAM (RTX 4090, RTX 3090, A5000, L40S) para el modelo completo; en A100/H100 de 40/80 GB se puede ampliar el contexto o anadir batch.
- Cabe en GPU de consumo de 24 GB, con margen ajustado (18,92-19,50 GiB de pesos mas KV cache y overhead); en tarjetas de 16 GB habria que recurrir a offloading o re-cuantizacion a precisiones menores (no incluida en el repo).
- Despliegue: `llama-server` y `llama-cli` de llama.cpp con `-ngl 99`; es necesario un build de llama.cpp con soporte de arrays por capa `n_expert_arr` / `n_expert_layer(il)` en `src/llama-model.cpp` y `src/models/nemochonk.cpp`.
- Latencia y throughput: no se han publicado cifras absolutas de tokens/s; solo la mejora relativa de la decodificacion especulativa (66,77% Top-1 de aceptacion, 1,89 tokens/step).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-35B-A7B-Hetero-160-Text GGUF (esta ficha) | ~34,2B / ~7B | 32.768 | Knowledge-4 60,23%; PPL 3,198; KL 0,2021 vs teacher | Mistral 5 Ecosystem Open Weight | Hugging Face, GGUF para llama.cpp |
| NemoChonk-Nano-35B-A7B-Hetero-160-GGUF (multimodal) | ~35,9B / ~7B | no disponible | no disponible | Mistral 5 Ecosystem Open Weight | Hugging Face, GGUF + mmproj Pixtral |
| NemoChonk 95B-A7B-Preview (teacher) | ~95B / ~7B, 14.336 expertos | no disponible | Knowledge-4 75,19%; PPL 3,259 | no disponible | no disponible |
| Otras alternativas MoE de ~30-40B con ~7B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no ofrece comparativas directas con modelos de terceros; los datos de la tabla proceden de la propia documentacion del autor para el modelo base y sus etapas de entrenamiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; el modelo es un derivado destilado con 4,21M tokens de entrenamiento adicional y 85,21% de Top-1 agreement con el teacher, por lo que su comportamiento puede divergir del modelo de referencia.
- Idioma: solo ingles (`en`); no hay soporte declarado de castellano ni de otros idiomas.
- Contexto limitado a 32.768 tokens en los ejemplos de la model card; no hay datos sobre si la arquitectura GDP/DSA permite ventanas mayores.
- Licencia restrictiva: Mistral 5 Ecosystem Open Weight License; es necesario revisar `LICENSE.md` antes de uso comercial.
- Requisito tecnico de compilacion: sin soporte de arrays `n_expert_arr` / `n_expert_layer(il)` en llama.cpp el modelo no cargara; la variante heterogenea de 41 elementos por bloque puede quedar fuera de builds estandar.
- La cuantizacion MXFP4 en expertos esta etiquetada como lossless, pero no hay metricas publicadas de degradacion del archivo GGUF frente a los pesos base.
- No hay soporte de vision en esta variante; para multimodal hay que usar `mkurman/nemochonk-nano-35b-a7b-hetero-160-GGUF`.
- Repo con 0 descargas y 0 likes en el momento de la consulta: uso en produccion poco contrastado por la comunidad.

## Enlaces

- Modelo GGUF: https://huggingface.co/mkurman/nemochonk-nano-35b-a7b-hetero-160-text-GGUF
- Modelo base: https://huggingface.co/mkurman/nemochonk-nano-35b-a7b-hetero-160-text
- Variante multimodal con Pixtral `mmproj`: https://huggingface.co/mkurman/nemochonk-nano-35b-a7b-hetero-160-GGUF
- Licencia: `LICENSE.md` en el repositorio (Mistral 5 Ecosystem Open Weight License)
- Papers, blogs, repos y demos: no disponibles en la informacion proporcionada.
