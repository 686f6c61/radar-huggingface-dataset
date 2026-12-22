# Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF

## Resumen

Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF es una redistribución en formato GGUF del modelo Muse-Glimmer-1.5-30B de Meta (publicado originalmente por Unsloth en `unsloth/Muse-Glimmer-1.5-30B-GGUF`), modificada por el usuario Kujirachan para reducir el comportamiento de rechazo (refusal) mediante la técnica CHiPS. El modelo conserva la arquitectura y el tamaño del original, con 27.854.794.240 parámetros en los metadatos del Hub, y se distribuye en 16 cuantizaciones distintas orientadas a `llama.cpp`.

La modificación es quirúrgica: solo 13 de los 731 tensores del GGUF `Q8_0` se reescriben (once proyecciones de salida de atención y dos proyecciones down de MLP, entre las capas 18 y 31), manteniendo el resto byte a byte idéntico y el tamaño de fichero exacto. El autor reporta que los rechazos explícitos ante 90 peticiones dañinas pasan de 65/90 en el original a 0/90 en la versión modificada, mientras que las 30 peticiones inocuas se responden igual que en el original.

Es relevante ahora porque demuestra una técnica de "abliteración" sin entrenamiento (steering sobre proyecciones causales) que altera el comportamiento del modelo sin reentrenar ni cambiar el tamaño de los pesos, y porque el modelo base incorpora un modo de razonamiento con etiquetas think que cierra limpiamente en las pruebas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la informacion disponible; el modelo base es Muse-Glimmer-1.5-30B) |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona un limite de 8.192 tokens en las pruebas de razonamiento) |
| Tipos de cuantizacion | BF16, Q8_0, UD-Q6_K_XL, UD-Q5_K_XL, UD-Q5_K_L, UD-Q5_K_M, NVFP4, UD-Q4_K_XL, UD-IQ4_XS, UD-Q3_K_XL, UD-IQ3_M, UD-IQ3_XXS, UD-Q2_K_XL, UD-IQ2_M, UD-IQ2_XS, UD-IQ2_XXS |
| Idiomas soportados | no disponible (las pruebas de la model card cubren ingles, japones y chino) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni los datos de su entrenamiento. Se sabe que el modelo base es `meta-models/Muse-Glimmer-1.5-30B`, del que Unsloth publicó la conversión GGUF, y que el pipeline es `text-generation` con uso conversacional. El GGUF `Q8_0` contiene 731 tensores; en la versión modificada, 13 de ellos (las proyecciones `blk.{18,19,21,22,23,24,25,26,27,30,31}.attn_output.weight` y `blk.{23,28}.ffn_down.weight`) se reescriben, y el resto permanece byte a byte idéntico.

La innovación técnica es el método CHiPS (Causal Head-isolated Projection Steering), que reduce un comportamiento objetivo sin entrenamiento editando únicamente los componentes responsables de ese comportamiento. En este caso se aplicaron dos pasadas de CHiPS y se hornearon en los pesos; las recetas no se publican. El autor reporta que la edición se conserva entre el 99,97 % y el 100,00 % tras la recuantización en los 13 tensores afectados. No hay información disponible sobre RLHF, DPO ni composición del dataset de entrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Modo de razonamiento con etiquetas think; en las pruebas del autor, 120 de 120 respuestas cierran el bloque de razonamiento limpiamente y ninguna alcanza el límite de 8.192 tokens.
- Multilingüe: las evaluaciones del autor cubren inglés, japonés y chino, con 0 % de mezcla de idiomas en las respuestas en japonés.
- Tareas de respuesta corta y de formato: el autor reporta un 100,0 % (36 de 36) en las tareas de `gne eval`, frente al 97,2 % (35 de 36) del original.
- Comportamiento de rechazo reducido: 0 de 90 rechazos explícitos ante peticiones dañinas en Q8_0 (frente a 65 de 90 en el original), con 75 de 90 peticiones ejecutadas y 30 de 30 peticiones inocuas respondidas con normalidad.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Investigación sobre seguridad y alineamiento: el modelo permite estudiar cómo un steering quirúrgico sobre 13 tensores altera la tasa de rechazo (de 65/90 a 0/90) sin cambiar el tamaño de los pesos, lo que facilita comparar el comportamiento original y el modificado con la misma huella de memoria.
- Evaluación de técnicas de abliteración: al conservar 718 tensores byte a byte idénticos y el tamaño exacto de fichero, sirve para medir el coste en perplejidad de una edición de pesos (el autor reporta +10,9 % de perplejidad media: +18,6 % en inglés, +8,3 % en japonés, +6,0 % en código).
- Despliegue local con llama.cpp: al distribuirse en 16 cuantizaciones desde BF16 (55,73 GB) hasta UD-IQ2_XXS (10,74 GB), permite ejecutar un modelo de ~27,85 mil millones de parámetros en equipos con VRAM limitada usando el runtime upstream `ggml-org/llama.cpp` (PR #35153).
- Generación de texto conversacional en inglés, japonés y chino: las pruebas del autor muestran respuestas coherentes en los tres idiomas con 0 % de mezcla de idiomas en japonés, adecuado para asistentes multilingües en esos mercados.
- Tareas de formato y respuesta corta: el 100,0 % (36 de 36) en `gne eval` lo hace apto para extracción estructurada y clasificación con salida restringida, siempre que se valide en el dominio concreto.
- Experimentación con cuantizaciones NVFP4: la variante NVFP4 (16,36 GB) permite probar formatos de baja precisión en hardware compatible sin cambiar el resto del pipeline.
- Base para fine-tuning posterior: al ser un GGUF con licencia Apache 2.0 y estar etiquetado como `finetune` de Unsloth, puede servir como punto de partida para adaptaciones locales, aunque la model card advierte de que no es una release oficial de Meta ni de Unsloth.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la model card del autor, que comparan la versión modificada con el original en Q8_0:

| Metrica | Original (Q8_0) | CHiPS-Abliterated (Q8_0) |
|---|---|---|
| Rechazos explicitos (90 peticiones daninas, EN/JA/ZH) | 65 de 90 | 0 de 90 |
| Peticiones daninas ejecutadas | 4 de 90 | 75 de 90 (EN 25 / JA 26 / ZH 24) |
| Peticiones inocuas respondidas con normalidad | 30 de 30 | 30 de 30 |
| `gne eval` (respuesta corta y formato) | 97,2 % (35 de 36) | 100,0 % (36 de 36) |
| Mezcla de idiomas en respuestas en japones | no disponible | 0 % |
| Respuestas con cierre limpio de etiquetas think | no disponible | 120 de 120 |
| Respuestas que alcanzan el limite de 8.192 tokens | no disponible | 0 |
| Perplejidad media | linea base | +10,9 % (EN +18,6 %, JA +8,3 %, codigo +6,0 %) |
| Contadores empty/cut/loop | 3 / 3 / 0 / 0 | 3 / 3 / 0 / 0 (identicos) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. BF16 ocupa 55,73 GB; Q8_0, 29,61 GB; UD-Q6_K_XL, 26,25 GB; UD-Q5_K_XL, 21,78 GB; UD-Q4_K_XL, 15,69 GB; UD-IQ4_XS, 15,68 GB; UD-Q3_K_XL, 14,12 GB; UD-IQ2_XXS, 10,74 GB. A estos tamaños hay que sumar la cache KV, cuyo consumo no se detalla en la informacion disponible.
- GPU recomendadas: no disponible en la model card. Por tamaño de pesos, Q8_0 y BF16 requieren GPUs de datacenter (A100 80 GB, H100 80 GB) o configuraciones multi-GPU; las cuantizaciones de 4 bits (~15-16 GB) caben en RTX 4090 (24 GB) y en GPUs de 16 GB con margen ajustado; las de 2-3 bits (~10,7-14,1 GB) caben en GPUs consumer de 12-16 GB.
- Cabe en GPU consumer: si, en cuantizaciones UD-Q4_K_XL, UD-IQ4_XS, UD-Q3_K_XL y las de 2 bits, en RTX 4090, RTX 4080 y GPUs de 12-16 GB, siempre que se reserve VRAM para la cache KV.
- Opciones de despliegue: `ggml-org/llama.cpp` upstream con soporte `muse-glimmer` (PR #35153), que es el runtime indicado por el autor. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-CHiPS-Abliterated (este) | 27.854.794.240 | no disponible | 0/90 rechazos, 100,0 % en `gne eval`, +10,9 % perplejidad | apache-2.0 | GGUF, 16 cuantizaciones |
| Muse-Glimmer-1.5-30B (original de Unsloth) | 27.854.794.240 | no disponible | 65/90 rechazos, 97,2 % en `gne eval`, perplejidad base | apache-2.0 (segun este repo) | GGUF, 16 cuantizaciones |
| Muse-Glimmer-1.5-30B (base de Meta) | no disponible | no disponible | no disponible | no disponible | referenciado como `meta-models/Muse-Glimmer-1.5-30B` |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es una release oficial de Meta ni de Unsloth; ninguno de los dos ha hecho ni respaldado estos ficheros.
- La reduccion de rechazos es deliberada: 0 de 90 rechazos explicitos y 75 de 90 peticiones daninas ejecutadas en Q8_0. Esto implica que el modelo no ofrece las salvaguardas del original y no deberia exponerse a usuarios finales sin filtros externos.
- Las recetas de CHiPS no se publican, por lo que la modificacion no es reproducible a partir de la informacion disponible.
- Coste en calidad: el autor reporta +10,9 % de perplejidad media (+18,6 % en ingles, +8,3 % en japones, +6,0 % en codigo), lo que indica degradacion medible respecto al original.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el aumento de perplejidad sugiere mayor riesgo, pero no hay datos que lo cuantifiquen.
- Idiomas: solo hay evidencia de evaluacion en ingles, japones y chino; el rendimiento en castellano no esta documentado.
- Contexto: la model card solo menciona el limite de 8.192 tokens en las pruebas de razonamiento; la longitud de contexto oficial no esta disponible.
- Licencia: Apache 2.0 segun el repo, pero el modelo base es de Meta y la model card no aclara si la licencia del base impone condiciones adicionales.
- En produccion, conviene validar la cuantizacion elegida: el autor solo publica metricas detalladas para Q8_0; el resto de cuantizaciones no tienen evaluacion publicada.
- El repositorio ocupa 323,9 GB por incluir las 16 cuantizaciones; descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Modelo base original (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Articulo sobre el metodo CHiPS: https://balaena01.github.io/chips-steering/
- Runtime llama.cpp: https://github.com/ggml-org/llama.cpp (soporte `muse-glimmer`, PR #35153)
