# hotdogs/Qwen4-35B-A3B-Multilingual-Fix-IQ4_XS-Abliterated-LowDrift-s1.5-Looped-Basalt

## Resumen

Pack experimental de runtime sobre Qwen4-35B-A3B: un fine-tune abliterado ("LowDrift s1.5") con corrección multilingüe, cuantizado en IQ4_XS, al que se le añade en tiempo de ejecución un adaptador de transformador recursivo ("looped") que repite las capas 12–27 hasta tres veces. Lo publica el usuario `hotdogs` en Hugging Face (0 descargas, 0 likes en el momento de la captura) y deriva del modelo base `Qwen/Qwen4-35B-A3B`, con licencia Apache 2.0.

El modelo es un MoE de 35B parámetros totales y 3B activos (según la nomenclatura A3B del ID), pensado para generar texto y, según los tags, con soporte de visión. Su relevancia es limitada y deliberadamente experimental: el adaptador de bucle no está fusionado en los pesos, se carga desde `loop_adapter/` y requiere una build de Basalt que todavía no está en `main` (depende de los PR #2534 y #2497). El propio autor advierte de que el adaptador se entrenó sobre Qwen4 sin abliterar y que no se ha validado su interacción con la versión abliterada de este pack.

La ficha se redacta a partir de la información pública del repositorio; muchos datos (contexto, benchmarks, requisitos exactos) no están disponibles y se indican como tales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE de tipo transformer (Qwen4) con adaptador recursivo de profundidad en tiempo de ejecución (looped-transformer, repetición de capas 12–27) y componentes GDN/QSA según la model card |
| Parámetros totales | 35B (según el nombre del modelo; no se detalla en la card) |
| Parámetros activos | 3B (según la nomenclatura A3B; no se detalla en la card) |
| Parámetros del adaptador | 12,8M (adapter `Looped-Qwen4-35B-A3B` v2.2, `lora_rank = 0`, 46 tensores bridge) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ4_XS (pesos); KV cache en `int8` en el ejemplo de ejecución; se menciona que existe una variante GSQ-RCO IQ3 en otro repositorio |
| Idiomas soportados | No disponible (el pack incluye una "Multilingual Fix", sin detalle de idiomas) |
| Licencia | Apache 2.0 (pesos); el adaptador es MIT |
| Formato de pesos | `.basalt` (49.710.713.567 bytes, 46,297 GiB) + `loop_adapter/ckpt_best_alesha_v3.safetensors` (48,9 MiB) |
| Librería / runtime | Basalt |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamaño del repositorio | 49,8 GB |

## Arquitectura y entrenamiento

El pack está construido sobre Qwen4-35B-A3B, un modelo MoE (35B totales, 3B activos). Sobre esa base se aplican dos modificaciones de pesos: una corrección multilingüe ("Multilingual Fix") y un ajuste abliterado ("LowDrift s1.5"). El ajuste LowDrift s1.5 es de rango 2 con alpha 2, aplicado a 78 matrices objetivo en las capas 8–33 con fuerza efectiva 1,5. La cuantización resultante es IQ4_XS, obtenida a partir de BF16 conservando el mapa de tipos de alta precisión original; no se utiliza GSQ-RCO en este repositorio.

El componente diferencial es el adaptador de bucle: `sliderforthewin/Looped-Qwen4-35B-A3B` v2.2, con 12,8M parámetros, `lora_rank = 0` y 46 tensores bridge. En lugar de modificar la geometría de los pesos, repite las capas 12–27 con mezcladores de frontera QSA en las capas 15, 19, 23 y 27. Con `T=1` se ejecuta la ruta estándar; con `T=3` se realizan 72 visitas de capa. La recurrencia ocurre en fase de decodificación (el prompt se procesa una sola vez) y añade estados GDN y cachés QSA, por lo que `T=3` consume más memoria y puede ser más lento. El autor reporta una sobrecarga de "decode-ready" de aproximadamente 1,6–1,9× según el contexto, aunque en tareas agénticas estructuradas puede ser un ~9% más rápido en tiempo real gracias a la emisión de menos tokens "think".

El adaptador se entrenó sobre Qwen4 estándar, no sobre la variante abliterada; la card indica explícitamente que esta interacción no se ha validado y que la calidad en este pack es desconocida. No se detalla la composición del dataset, el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en modo conversacional y continuaciones largas.
- Razonamiento y modo de pensamiento, con etiquetas think, según las referencias del autor a tokens "think" y su uso en tareas estructuradas.
- Generación y reparación de código, con el adaptador de bucle especialmente orientado a "structured planning" y "code-repair".
- Matemáticas y programación competitiva (el autor indica que el bucle es más lento en estas áreas).
- Capacidad de visión (etiqueta `vision` y parámetro `--vision dynamic` en el ejemplo de ejecución).
- Decodificación especulativa mediante ventanas de verificación del servidor y "drafter" MTP (`--drafter mtp`) o DFlash2 (`--spec 8`).
- Soporte de agente y razonamiento multiturno, en la medida en que el runtime Basalt expone tareas agénticas estructuradas.
- Capacidades multilingües parciales: existe un "Multilingual Fix" aplicado sobre el modelo base, sin lista de idiomas.

## Casos de uso

- Experimentación en investigación sobre profundidad recurrente: ejecutar el mismo prompt con `--loop-passes 1` y `--loop-passes 3` para comparar calidad, latencia y consumo de memoria, y medir el efecto del bucle sin cambiar los pesos.
- Evaluación de decodificación especulativa en pipelines de generación: usar `--spec 8` frente a `--spec 0` (con una build compatible) para cuantificar ganancias de throughput en tareas de planificación estructurada.
- Reparación de código en flujos de revisión continua: el modelo está orientado, según el autor, a code-repair con menos tokens think, lo que reduce el coste por tarea en pipelines de revisión de pull requests.
- Planificación agéntica de varios pasos: el autor reporta ~9% de mejora en tiempo real en tareas agénticas estructuradas por la reducción de tokens de razonamiento.
- Investigación sobre técnicas de abliteración: comparar este pack LowDrift s1.5 con el repositorio de bucle no abliterado y con la variante GSQ-RCO IQ3 para aislar el efecto de cada modificación.
- Evaluación de visión en runtime experimental: usar `--vision dynamic` en tareas de descripción o extracción de información de imágenes, siempre con la advertencia de que la calidad no está validada.
- No es un caso de uso adecuado para producción: la propia card desaconseja fiarse de la calidad y depende de PRs no fusionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor cita únicamente una comparación interna del adaptador sobre Qwen4 estándar: el modelo con bucle obtiene 82,57% frente a 81,98% de la versión stock-xhigh, con p=0,795 (diferencia estadísticamente no significativa). No hay números de MMLU, HumanEval, GSM8K ni similares para este pack.

Rendimiento medido por el autor (información parcial):
- Sobrecarga de memoria en `T=3`: aproximadamente 1,6–1,9× según el contexto, por estados GDN y cachés QSA adicionales.
- Velocidad en tareas agénticas estructuradas con `T=3`: hasta ~9% más rápido en tiempo real, debido a la emisión de menos tokens de razonamiento.
- Comportamiento más lento en matemáticas y programación competitiva.

## Requisitos de hardware

- GPU: la card exige una GPU Blackwell con driver R580+, CUDA 13, GCC 13+, CMake 3.30+ y Ninja.
- VRAM estimada: no disponible de forma explícita. El tamaño de pesos es 46,297 GiB en IQ4_XS; con KV cache en `int8` y los estados adicionales del bucle (T=3), la huella de memoria sería considerablemente mayor. No cabe en GPU de consumo con 24 GB.
- GPU recomendadas: cualquier Blackwell (por requisito del runtime); no se enumeran modelos concretos como A100, H100 o RTX 4090, y la generación anterior no cumple el requisito de CUDA 13/Blackwell.
- Opciones de despliegue: únicamente el servidor `basalt` (compilación desde el PR #2534). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.basalt` no es GGUF estándar a pesar de la etiqueta `gguf`.
- Latencia y throughput: no disponibles; el autor solo aporta la sobrecarga relativa del bucle indicada arriba.
- Instalación: clonar el repositorio de Basalt, hacer checkout del PR #2534, compilar con `cmake --preset release -DBASALT_MODELS=qwen4exp` y `cmake --build --preset release -j 16`, y ejecutar `bin/basalt doctor`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (hotdogs/Qwen4-35B-A3B-...-Looped-Basalt) | 35B totales / 3B activos + 12,8M adaptador | No disponible | IQ4_XS | Apache 2.0 (adaptador MIT) | Repo HF, runtime Basalt con PRs no fusionados |
| Qwen4-35B-A3B-Multilingual-Fix-Abliterated-LowDrift-s1.5-Basalt | 35B totales / 3B activos | No disponible | IQ4_XS | Apache 2.0 | Repo HF, sin adaptador de bucle |
| Qwen4-35B-A3B-Multilingual-Fix-IQ4_XS-Looped-Basalt | 35B totales / 3B activos + adaptador | No disponible | IQ4_XS | Apache 2.0 | Repo HF, versión no abliterada del bucle |
| Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-Abliterated-LowDrift-s1.5-Basalt | 35B totales / 3B activos | No disponible | GSQ-RCO IQ3 | Apache 2.0 | Repo HF |

No se dispone de datos de benchmarks comparativos entre estas variantes; la única referencia es la comparación interna del adaptador (82,57% frente a 81,98%) sobre Qwen4 estándar.

## Limitaciones y advertencias

- El adaptador de bucle no está fusionado en los pesos ni es un LoRA: se carga en tiempo de ejecución desde `loop_adapter/`. Hay que mantener ambos archivos.
- Requiere una build de Basalt con soporte de bucle que todavía no está en `main` (PR #2534 y PR #2497). El `basalt serve` estándar no funcionará con `--loop-adapter`.
- El adaptador se entrenó sobre Qwen4 estándar y su interacción con la versión abliterada LowDrift no se ha validado; el autor declara explícitamente que la calidad en este pack es desconocida.
- El ajuste de abliteración (rank 2, alpha 2, 78 matrices en capas 8–33) se solapa con el núcleo del bucle (capas 12–27); no hay estudios de interacción de efectos.
- Si el cargador rechaza el formato v2.2 del checkpoint, hay que capturar el error y reportarlo; los PR de Basalt se escribieron contra una revisión anterior.
- Riesgo de alucinación: no cuantificado, pero al tratarse de un modelo abliterado que reduce restricciones de seguridad, puede aumentar la probabilidad de respuestas no deseadas en dominios sensibles.
- Licencia Apache 2.0 compatible con uso comercial, pero el modelo base es Qwen4 y las restricciones del modelo base no están detalladas en la card; el adaptador es MIT.
- El pack está etiquetado como `basalt` y `gguf` a la vez; no se garantiza compatibilidad con herramientas GGUF estándar (llama.cpp, Ollama).
- El autor indica que la variante GSQ-RCO IQ3 se encuentra en otro repositorio; este pack es IQ4_XS estándar sin GSQ-RCO.
- Es un experimento comunitario no afiliado ni respaldado por los autores de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hotdogs/Qwen4-35B-A3B-Multilingual-Fix-IQ4_XS-Abliterated-LowDrift-s1.5-Looped-Basalt
- Repositorio del adaptador: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Repositorio base (sin bucle): https://huggingface.co/hotdogs/Qwen4-35B-A3B-Multilingual-Fix-Abliterated-LowDrift-s1.5-Basalt
- Repositorio con bucle no abliterado: https://huggingface.co/hotdogs/Qwen4-35B-A3B-Multilingual-Fix-IQ4_XS-Looped-Basalt
- Repositorio GSQ-RCO IQ3: https://huggingface.co/hotdogs/Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-Abliterated-LowDrift-s1.5-Basalt
- Soporte de bucle en Basalt: https://github.com/jesdga95/basalt/pull/2534
- Segundo PR de soporte: https://github.com/jesdga95/basalt/pull/2497
- Repositorio del runtime Basalt: https://github.com/jesdga95/basalt
- Licencia del adaptador: LICENSE-Looped
- Guía de instalación: INSTALL.md
