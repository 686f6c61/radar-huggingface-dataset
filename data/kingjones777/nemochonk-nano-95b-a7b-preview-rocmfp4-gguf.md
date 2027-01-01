# kingjones777/NemoChonk-Nano-95B-A7B-Preview-ROCmFP4-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-ROCmFP4-GGUF es una cuantización GGUF de pesos FP4 optimizada para aceleradores AMD (ROCm/HIP y el runtime experimental HRX) del modelo base Mistral NemoChonk Nano 95B A7B Preview, desarrollado por Mistral AI en colaboración con NVIDIA. El modelo emplea una arquitectura Mixture of Experts (MoE) con 98.492 millones de parámetros totales y aproximadamente 6,7 mil millones activos por token, lo que permite ejecutar una calidad de modelo de 95B en una única GPU de consumo o en un SoC como el Ryzen AI Max+ 395 (Strix Halo, gfx1151).

La relevancia de esta ficha radica en que es una cuantización de precisión reducida extremadamente agresiva (FP4/ROCmFP4/ROCmFP5) combinada con decodificación especulativa mediante el bloque de predicción multi-token del propio modelo, empaquetada en tres variantes (LEAN, FAST y COHERENT) con el objetivo de equilibrar velocidad y fidelidad respecto al modelo en precisión completa. El autor reporta que la variante COHERENT reproduce el 96,8 % de las predicciones top-1 del modelo original, con velocidades de prompt processing de hasta 2.799 tok/s y generación de hasta 89 tok/s en Ryzen AI Max+ 395.

El repositorio ocupa 217,4 GB y contiene los archivos GGUF divididos en dos partes, con un "recipe" JSON por variante que documenta los parámetros de medición. La publicación se orienta a inferencia local y de borde sobre hardware AMD con memoria unificada, y expone una API compatible con endpoints OpenAI a través del servidor Super Roc.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformador; arquitectura exacta no disponible en detalle |
| Parametros totales | 98.492.739.727 (98,5 B) |
| Parametros activos | ~6,7 B (A7B) |
| Longitud de contexto | 131.072 tokens (según ejemplo de `--context 131072`; no se especifica máximo teórico) |
| Tipos de cuantizacion | GGUF ROCmFP4 (w3) y ROCmFP5 (w3); FP4/ROCmFP4/ROCmFP5 con formato MXFP4 referenciado en tags |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (dividido en 2 shards por variante) + recipe.json |

## Arquitectura y entrenamiento

El modelo base es una arquitectura Mixture of Experts con 98,5 mil millones de parámetros totales y aproximadamente 6,7 mil millones activos por token, entrenado por Mistral AI junto con NVIDIA según indica el autor. El modelo incluye un bloque de predicción multi-token nativo que actúa como drafter para decodificación especulativa sin necesidad de un modelo borrador externo. No se ha detallado en la información proporcionada la composición del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

La cuantización realizada por el autor, kingjones777, comprime los pesos del modelo base a FP4 (variantes LEAN y FAST) y FP5 (variante COHERENT), con un bloque de processor de 3 bits (w3) y un esquema que omite parcialmente "expertos ligeros" según la receta configurada. Los archivos se generan en dos partes por shard y cada variante incluye su propio `.recipe.json` con los ajustes exactos usados en las mediciones de rendimiento. Las mediciones se realizaron sobre Ryzen AI Max+ 395 (gfx1151, 128 GB, perfil de energía "performance", ~140 W bajo carga), con motor Super Roc 0.27.3 y posteriores, y runtime HRX experimental (Super Roc 0.28.2+).

## Capacidades

- Generación de texto conversacional y completado predictivo en el rango de 3.200 a 46.000 tokens de contexto (según prompts de prueba publicados por Strix Benchmarks).
- Modo de reducción de esfuerzo configurable (parámetro de "effort"; se ha probado en nivel `low`).
- Decodificación especulativa integrada mediante el bloque de predicción multi-token del propio modelo, sin drafter externo.
- Compatibilidad con prompt cache y reutilización de contexto (las mediciones descuentan caché frío salvo indicación contraria).
- API compatible con endpoints OpenAI a través de `superroc serve` (tag `endpoints_compatible`).
- Preview de visión en GPU para Strix Halo disponible como add-on: projector BF16 de 3,34 GB y ejecutable Super Roc parcheado; los archivos GGUF del modelo se reutilizan.
- Variantes optimizadas por objetivo: LEAN (menor y más rápida), FAST (intermedia) y COHERENT (mayor fidelidad al modelo original).
- Multilingüismo: no disponible en la información.

## Casos de uso

- **Asistente conversacional local en escritorio/workstation AMD**: el modelo puede atender conversaciones multi-turno de hasta 131.072 tokens usando memoria unificada de un Ryzen AI Max+ 395 (128 GB) con generación >80 tok/s, evitando depender de la nube o de GPUs NVIDIA.
- **Autocompletado y generación de código en IDE**: la variante FAST alcanza ~86 tok/s de generación y el autor reporta que el código es "usualmente más rápido que la prosa"; encaja en asistentes de programación locales en Strix Halo con latencia percibida aceptable.
- **Procesamiento de documentos largos**: los 131.072 tokens de contexto permiten resumir o consultar informes extensos, transcripciones largas o dumps de logs en una sola pasada, con prompt processing del orden de 2.500–2.800 tok/s en el SoC mencionado.
- **Inferencia de borde con restricciones energéticas**: el modelo se ajusta a un perfil de ~140 W por chip, lo que lo hace apto para despliegues en mini-PCs, estaciones de trabajo portátiles y dispositivos Ryzen AI Max sin GPU dedicada.
- **Prototipado con API compatible OpenAI**: mediante `superroc serve` se expone un endpoint HTTP compatible con clientes OpenAI, lo que facilita migrar aplicaciones existentes de LLM sin reescribir el cliente.
- **Evaluación de cuantizaciones FP4/FP5 en AMD**: el repositorio expone métricas de fidelidad ("same next word") frente al modelo full-precision (93,8 % LEAN, 94,6 % FAST, 96,8 % COHERENT) y recipes reproducibles, útil para ingeniería de despliegue y comparación de trade-offs calidad/velocidad.
- **Preview multimodual con el add-on de visión**: si se descarga el projector BF16 de 3,34 GB y se sigue `vision/VISION.md`, se habilita entrada visual sobre los mismos pesos GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta, no obstante, métricas propias de fidelidad y throughput:

**Fidelidad frente al modelo en precisión completa (same next word):**

| Variante | Tamaño | Prompt processing (máx.) | Generación (máx.) | Same next word |
|---|---:|---:|---:|---:|
| LEAN | 53,4 GB | 2.770 tok/s | 89,0 tok/s | 93,8 % |
| FAST | 53,4 GB | 2.799 tok/s | 86,0 tok/s | 94,6 % |
| COHERENT | 53,8 GB | 2.625 tok/s | 81,0 tok/s | 96,8 % |

**Un recorrido completo sobre cuatro textos (Ryzen AI Max+ 395, gfx1151, 128 GB, effort low, temp 0, 1 petición, caché vacía, 128 tokens generados):**

| Variante | prose 4K (pp/gen) | code 4K (pp/gen) | prose 32K (pp/gen) | code 32K (pp/gen) |
|---|---|---|---|---|
| LEAN | 2.481 / 73,8 | 2.196 / 83,8 | 2.770 / 76,5 | 2.706 / 84,2 |
| FAST | 2.505 / 74,3 | 2.208 / 78,2 | 2.799 / 71,1 | 2.722 / 75,0 |
| COHERENT | 2.279 / 73,3 | 2.470 / 72,9 | 2.625 / 68,4 | 2.555 / 70,5 |

Cifras en tok/s (prompt processing / generación). Prompts públicos de 3.200 a 46.000 tokens (Strix Benchmarks).

**Comparativa de runtimes (Strix Halo, media de 16 respuestas, variante FAST):** HRX 90,6 tok/s de generación y 2.802 tok/s de parámetro frente a HIP con 86,1 tok/s y 2.714 tok/s.

## Requisitos de hardware

- VRAM/memoria estimada: ~53,4 GB para LEAN y FAST; ~53,8 GB para COHERENT (añadir overhead de KV cache y servidor; el autor recomienda ajustar `--context` para reducir consumo).
- GPU objetivo: Ryzen AI Max+ 395 (gfx1151) con 128 GB de memoria unificada; ninguna otra GPU se ha validado en la información disponible.
- Caben en GPU de consumo: sí, en SoCs con memoria unificada de 128 GB; no se especifican requisitos para RTX 4090, A100, H100 u otras, y el diseño está orientado a ROCm/HIP/HRX en AMD.
- Opciones de despliegue: Super Roc 0.27.3+ (`superroc serve`, backend HIP por defecto) y Super Roc 0.28.2+ con `--runtime hrx`. También medido dentro de Lemonade. Requiere `hf download` para obtener los shards y el `recipe.json`. No se menciona soporte en llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: prompt processing de hasta 2.799 tok/s (FAST), generación de hasta 89 tok/s (LEAN) con el bloque de predicción multi-token; prosa ligeramente más lenta que código. HRX añade ~5 % de mejora en generación frente a HIP (90,6 vs 86,1 tok/s).
- Vision add-on opcional: projector BF16 de 3,34 GB adicional (no incluido en los shards GGUF).
- Consumo: ~140 W para todo el chip bajo carga en perfil "performance"; perfiles de energía inferiores reducen velocidad.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Los únicos puntos de referencia son las tres variantes cuantizadas entre sí:

| Variante | Tamaño | Prompt (máx.) | Generación (máx.) | Same next word |
|---|---:|---:|---:|---:|
| LEAN | 53,4 GB | 2.770 tok/s | 89,0 tok/s | 93,8 % |
| FAST | 53,4 GB | 2.799 tok/s | 86,0 tok/s | 94,6 % |
| COHERENT | 53,8 GB | 2.625 tok/s | 81,0 tok/s | 96,8 % |

No se han publicado comparativas con otros modelos de la misma categoría (MoE ~95B A7B) en el material revisado.

## Limitaciones y advertencias

- Los pesos están cuantizados a FP4/FP5: la variante LEAN reproduce el 93,8 % de las predicciones top-1 del modelo original, lo que implica divergencias en el 6,2 % de tokens respecto a la versión en precisión completa; la variante COHERENT reduce la pérdida al 3,2 %, con menor velocidad.
- La arquitectura se ha validado exclusivamente en Ryzen AI Max+ 395 (gfx1151); funcionamiento en otras GPUs AMD u otras plataformas no está verificado en la información.
- El runtime HRX está catalogado por AMD como experimental; el backend HIP es el estable recomendado.
- La licencia es `mistral-5-ecosystem-open-weight-license`, que impone condiciones de uso comercial y de redistribución no detalladas en la información; revisar el `LICENSE.md` antes de desplegar en producción.
- No se ha documentado el soporte multilingüe ni la cobertura idiomática; no asumir capacidades multi-idioma sin validar.
- El modelo puede generar contenido incorrecto; no hay datos de evaluación con benchmarks públicos que permitan cuantificar alucinación y sesgos.
- Cada variante requiere cargar dos shards GGUF y su `recipe.json` asociado; sin la receta, el rendimiento y la fidelidad pueden degradarse respecto a las cifras publicadas.
- El add-on de visión es un preview y solo está disponible para Strix Halo; los usos exclusivamente de texto pueden omitir ese directorio.
- El tamaño total del repo (217,4 GB) refleja todas las variantes; cada despliegue concreto solo necesita ~53,4–53,8 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/NemoChonk-Nano-95B-A7B-Preview-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Super Roc 0.27.3: https://github.com/kingjones30/superroc/releases/tag/v0.27.3
- Super Roc 0.28.2 (runtime HRX): https://github.com/kingjones30/superroc/releases/tag/v0.28.2
- Strix Benchmarks: https://github.com/JohannesBertens/strix-benchmarks
- Perfil de Mistral AI en Hugging Face: https://huggingface.co/mistralai
- Licencia: archivo `LICENSE.md` en el repositorio del modelo
