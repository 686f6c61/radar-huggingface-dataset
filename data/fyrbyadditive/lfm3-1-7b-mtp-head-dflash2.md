# FyrbyAdditive/LFM3-1.7B-MTP-head-dflash2

## Resumen

LFM3-1.7B-MTP-head-dflash2 es una versión reentrenada del modelo borrador (*drafter*) que Liquid AI publica para su modelo LFM3-1.7B, concretamente una copia modificada de `LiquidAI/LFM3-1.7B-DFlash2` distribuida por el usuario FyrbyAdditive bajo la LFM Open License v1.0. No es un modelo generativo completo: es un cabezal de predicción de múltiples tokens (*MTP*) pensado para decodificación especulativa en llama.cpp con la opción `--spec-type draft-dflash2`, que adivina los siguientes tokens para que el modelo principal los verifique en una sola pasada. El resultado final es el texto greedy del modelo principal; solo cambia el número de pasadas necesarias para producirlo.

El interés de esta versión radica en que se ha entrenado específicamente para el formato de verificación en cadena de llama.cpp y para mejorar el rendimiento fuera del inglés. Según las mediciones del autor con llama.cpp en el commit `3ea58b1` sobre 94 prompts en trece idiomas (código y matemáticas incluidos), pasa de 2,64 a 3,20 tokens por pasada con una longitud de borrador de 7, y mejora entre un 5 % y un 30 % en todos los casos comparados frente al archivo de Liquid AI.

El modelo tiene 338.797.824 parámetros según los metadatos del Hub (los embeddings y la capa de salida no se incluyen, los toma llama.cpp del modelo principal) y no declara una longitud de contexto propia, ya que hereda la del modelo que acelera, `LiquidAI/LFM3-1.7B`. El repositorio ocupa 2,0 GB e incluye pesos en GGUF (Q4_0, Q8_0 y BF16) y en safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo borrador (*drafter*) de decodificación especulativa tipo DFlash2 con cabezal MTP; layout de Liquid AI sin cambios (81 tensores) |
| Parámetros totales | 338.797.824 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo principal LFM3-1.7B) |
| Tipos de cuantización | Q4_0 (con dos tablas del selector en Q8_0), Q8_0, BF16; también safetensors en BF16 |
| Idiomas soportados | en, sv, de, fr, es, pl, ru, zh, ja, ko, ar, hi, tr |
| Licencia | LFM Open License v1.0 (`lfm1.0`, licencia "other") |
| Formato de pesos | GGUF, safetensors |

## Arquitectura y entrenamiento

El modelo es un *drafter* DFlash2 para LFM3-1.7B: mantiene intacto el diseño, el layout de archivos y el tamaño de los pesos que publica Liquid AI, y solo cambian los valores numéricos de los 81 tensores. El autor lo entrenó durante una pasada adicional sobre texto distinto y midió el rendimiento en llama.cpp (en sus runtimes propios no se ha evaluado). El entrenamiento se hizo a través del redondeo a 4 bits del propio llama.cpp, de modo que el archivo Q4_0 es el que corresponde a los pesos ajustados y no pierde precisión (3,202 tokens por pasada frente a 3,203 del BF16). Los pesos de Liquid AI que sirvieron de partida correspondían a la "epoch 13" de su propio entrenamiento.

Los datos de la pasada adicional son 179.461 conversaciones con 86,4 millones de posiciones en trece idiomas, además de código y matemáticas. Cada respuesta es la respuesta greedy del propio LFM3-1.7B ante un prompt de un conjunto público. Las cinco corrientes que lee el borrador se grabaron en cada posición a partir del modelo cuantizado a 4 bits. El autor no indica si hubo fases de RLHF o DPO, ni el número total de tokens del entrenamiento original.

## Capacidades

- Predicción de múltiples tokens (*MTP*) para decodificación especulativa con verificación en cadena en llama.cpp.
- Compatible con `llama-server` y con el ejemplo `speculative-simple` mediante `-md` y `--spec-type draft-dflash2`.
- Aprendizaje pocas veces usual: cubre inglés, sueco, alemán, francés, español, polaco, ruso, chino, japonés, coreano, árabe, hindi y turco, además de código y matemáticas.
- Mejora especialmente los dominios no ingleses: en la GPU del Apple M5 Max, el archivo de Liquid AI pierde rendimiento en árabe, sueco, japonés y coreano, mientras que este gana en los quince casos analizados, con un rango de +12 % (sueco) a +147 % (matemáticas).
- No genera texto propio: no es un modelo conversacional ni resuelve tareas por sí mismo; su única función es proponer candidatos para el modelo principal.
- No tiene soporte de tool calling, agentes, visión ni audio, porque esos comportamientos corresponden al modelo principal.

## Casos de uso

- Inferencia local acelerada en GPU con llama.cpp: junto con `LFM3-1.7B-QAD-Q4_0.gguf` y `--spec-draft-n-max 7`, reduce el número de pasadas por token emitido (de 2,64 a 3,20 tokens por pasada) y en GPUs compatibles con CUDA o Metal duplica con creces la ganancia frente a no usar borrador (de +67,3 % a +103,7 % en una NVIDIA GB10, de +17,1 % a +41,0 % en un Apple M5 Max).
- Aplicaciones multilingües en producción: al mejorar todos los idiomas del conjunto (por ejemplo, sueco o árabe, donde el drafter original no aportaba) es adecuado para servicios en los que el tráfico no es solo inglés.
- Generación de código y asistencia de autocompletado local: en el conjunto de código el número de tokens por pasada sube de 3,55 a 4,42 con borrador de 7, con lo que resulta útil en editores o asistentes con llama.cpp por debajo del modelo principal.
- Explicación de problemas matemáticos y resolución paso a paso: el bloque de matemáticas alcanza 5,61 tokens por pasada (frente a 4,83 del original), lo que reduce de forma notable el tiempo hasta completar cadenas largas de derivación.
- Evaluaciones y experimentos de investigación sobre decodificación especulativa: el repositorio incluye los informes de `eval/`, el script de entrenamiento en `source/`, el `NOTICE` y las sumas SHA-256, de modo que sirve de base reproducible para comparar estrategias de borrador.
- Despliegue con vLLM u otros motores: el repositorio incluye `model.safetensors` con el layout de Liquid AI, pero el autor solo midió llama.cpp y recomienda la verificación en cadena, por lo que cualquier uso fuera de llama.cpp debe validarse antes de producción.

## Benchmarks y rendimiento

Las cifras provienen de las mediciones del autor con llama.cpp en el commit `3ea58b1`, configuración greedy, el modelo `LFM3-1.7B-QAD-Q4_0.gguf` y ambos borradores en 4 bits, sobre 94 prompts no usados en entrenamiento (trece idiomas, código y matemáticas).

| Métrica (borrador de 7, salvo indicación) | Archivo de Liquid AI | Este archivo |
|---|---:|---:|
| Tokens por pasada | 2,64 | 3,20 (+21 %) |
| Apple M5 Max, GPU Metal: mejora frente a sin borrador | +17,1 % | +41,0 % |
| NVIDIA GB10, GPU CUDA: mejora frente a sin borrador | +67,3 % | +103,7 % |
| Apple M5 Max, cuatro hilos CPU, borrador de 3 | -15,8 % | -0,8 % |
| De 15 lenguas y tipos, con peor rendimiento que sin borrador en M5 Max GPU | 4 | 0 |
| Inglés, tokens por pasada (borrador de 7) | 3,37 | 4,29 |
| Código, tokens por pasada (borrador de 7) | 3,55 | 4,42 |
| Matemáticas, tokens por pasada (borrador de 7) | 4,83 | 5,61 |

Comparaciones por longitud de borrador en el archivo de tamaño Q4_0 frente al de Liquid AI del mismo tipo:

| tremarchivo | Borrador 7, tokens/pasada |
|---|---:|
| Q4_0 | 3,20 (Liquid: 2,64) |
| Q8_0 | 3,21 (Liquid: 2,73) |
| BF16 | 3,20 (Liquid: 2,73) |

Otros datos reportados: el archivo de este proyecto gana en 60 de 60 comparaciones a longitudes de borrador de 3, 5, 7 y 15, con incrementos del 5 % al 30 %. No se han publicado resultados de benchmarks de calidad del modelo principal en la información disponible.

## Requisitos de hardware

- El borrador Q4_0 ocupa 232 MB, el Q8_0 369 MB y el BF16 686 MB; el modelo principal `LFM3-1.7B-QAD-Q4_0.gguf` se añade aparte (metadatos del Hub: 338.797.824 parámetros en el borrador, sin embedding).
- Por tamaño, cabe en cualquier GPU de consumo con más de 2 GB de VRAM disponible junto al modelo principal cuantizado a Q4_0.
- GPU recomendadas para aprovechar el borrador: NVIDIA con CUDA (medido en una GB10 con ganancia del +103,7 %) y Apple con Metal (medido en un M5 Max con +41,0 %).
- En CPU (cuatro hilos en M5 Max) el borrador no resulta rentable con textos largos: con longitud 3 está prácticamente a la par del modelo sin borrador (-0,8 %) y con 5 o 7 pierde mucho; la recomendación del autor es usar 3 o prescindir de él.
- Longitud de borrador óptima: 7 entre 3, 5, 7 y 15 en ambas GPUs; llama.cpp usa 3 por defecto y la tarjeta de Liquid AI muestra 15, que resultó más lento que 7.
- Opciones de despliegue: llama.cpp (medido en el commit `3ea58b1`, que debe conocer `draft-dflash2`), con `llama-server` o el ejemplo `speculative-simple`; la compatibilidad con vLLM, Ollama, TGI u otros motores no está documentada.
- Latencia y throughput: no hay cifras absolutas de tokens por segundo; solo se publican mejoras relativas (hasta +103,7 % en CUDA y +41,0 % en Metal frente a no usar borrador).
- Comando de referencia del autor:

```bash
llama-server -m LFM3-1.7B-QAD-Q4_0.gguf \
  -md LFM3-1.7B-MTP-head-dflash2-Q4_0.gguf \
  --spec-type draft-dflash2 --spec-draft-n-max 7 \
  -fa on --jinja
```

## Comparativa con modelos similares

| Modelo | Rol | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| FyrbyAdditive/LFM3-1.7B-MTP-head-dflash2 | Borrador DFlash2 para LFM3-1.7B | 338.797.824 | No disponible | 3,20 tokens/pasada; +103,7 % (CUDA GB10) | LFM 1.0 | GGUF y safetensors en Hugging Face |
| LiquidAI/LFM3-1.7B-DFlash2 | Borrador DFlash2 original | No disponible en la información | No disponible | 2,64 tokens/pasada; +67,3 % (CUDA GB10) | LFM 1.0 | Hugging Face, formato de Liquid AI |
| LiquidAI/LFM3-1.7B-GGUF (`QAD-Q4_0`) | Modelo principal que verifica | No disponible en la información | No disponible | Referencia de calidad, sin borrador | LFM 1.0 | GGUF en Hugging Face |

No hay en la información disponible más alternativas comparables dentro de la familia LFM3 ni datos de borradores de otras arquitecturas.

## Limitaciones y advertencias

- Estado experimental a 26 de diciembre de 2026: las cifras corresponden a una sola medición en llama.cpp en el commit `3ea58b1` y no han sido reproducidas por terceros.
- No es un modelo de texto: no debe usarse como generador ni evaluarse con benchmarks de calidad; no altera el contenido de las respuestas del modelo principal, solo el número de pasadas.
- Entrenado y medido para la verificación en cadena de llama.cpp; el comportamiento en los runtimes propios de Liquid AI, que verifican un árbol, no se ha medido.
- La longitud de borrador óptima (7) difiere del valor por defecto de llama.cpp (3) y del que muestra la tarjeta de Liquid AI (15); usarla con 15 resultó más lento.
- En CPU no compensa: con borrador de 5 o 7 pierde claramente frente a no usar borrador, y con 3 queda en empate (-0,8 % en cuatro hilos de M5 Max).
- Los embeddings y la capa de salida no están incluidos; llama.cpp los toma del modelo principal, de modo que es imprescindible usar `LiquidAI/LFM3-1.7B-GGUF` y, preferiblemente, la variante `QAD-Q4_0`, la única medida.
- Licencia LFM Open License v1.0 con cláusulas propias (archivo `LICENSE` del repositorio) y aviso de cambios en `NOTICE`: conviene revisar las condiciones de uso comercial antes de desplegarlo en producción.
- No es un archivo de Liquid AI ni está respaldado por Liquid AI; es una modificación de terceros.
- No se han proporcionado datos de sesgos, tasas de alucinación ni longitud máxima de contexto para el borrador.

## Enlaces

- Repositorio principal: https://huggingface.co/FyrbyAdditive/LFM3-1.7B-MTP-head-dflash2
- Modelo base y borrador original: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
- Modelo principal en GGUF: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia LFM 1.0: archivo `LICENSE` dentro del repositorio de Hugging Face
