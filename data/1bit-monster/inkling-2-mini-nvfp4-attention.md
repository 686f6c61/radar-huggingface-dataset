# 1bit-MONSTER/Inkling-2-Mini-NVFP4-attention

## Resumen

Inkling-2-Mini-NVFP4-attention es un fichero de datos publicado por el usuario 1bit-MONSTER que contiene una recuantización a NVFP4 de las proyecciones de atención y de la cabeza de salida del modelo thinkingmachines/Inkling-2-Mini. No se trata de un modelo independiente ni de un release autónomo: es una pieza auxiliar (un "input to a Loom card", en palabras del autor) pensada para alimentar una variante opcional de velocidad del motor de inferencia de 1bit-MONSTER. El modelo base es un MoE con bucles (looped MoE) de 26 000 millones de parámetros, publicado por Thinking Machines bajo licencia Apache-2.0.

El fichero recuantiza 145 tensores BF16 del checkpoint original (las proyecciones de atención `wq_du`, `wk_dv`, `wv_dv`, `wr_du`, `gate_attn` y `wo_ud` de las 24 capas, más la cabeza de salida `unembed`) a formato NVFP4. Su relevancia es acotada: sirve para medir y habilitar un compromiso explícito entre precisión y velocidad de decodificación sobre GPU AMD (Strix Halo, gfx1151) con el motor propio del autor. El propio autor lo clasifica como `declined` en su puerta de publicación y advierte de que no se carga ni se sirve por sí solo.

El dato de parámetros que reporta Hugging Face para este repo (622 835 776) corresponde al tamaño del fichero de pesos recuantizados, no al modelo completo; el modelo base tiene 26 000 millones de parámetros según la model card. El tamaño del repo es de 0,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucles (looped MoE) en el modelo base; este repo es un fichero de tensores recuantizados (atención y cabeza de salida) |
| Parametros totales | 26 000 millones (modelo base Inkling-2-Mini); 622 835 776 en este repo (tamaño del fichero de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (bloques de 64 valores en 36 bytes: cuatro escalas UE4M3 y 32 bytes de códigos E2M1), con escala global f32 por tensor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (sujeta además a la Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF (`Inkling-2-Mini-nvfp4-attention.gguf`, 622 844 480 bytes), un blob int8 por tensor con nombre `nvfp4.<tensor>` |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es, según la model card del autor de la recuantización, un MoE con bucles de 26 000 millones de parámetros publicado por Thinking Machines. No se dispone de más detalle sobre el número de expertos, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO, ya que esa información no aparece en los datos proporcionados.

Este repositorio concreto no entrena nada: es un proceso de cuantización post-entrenamiento. Se parte del checkpoint `thinkingmachines/Inkling-2-Mini` en la revisión `b85c3cfa615fc413cc9af3379f491b963f3b586a` (`model-00001-of-00001.safetensors`, sha256 `65e60f51…`) y se convierten 145 tensores BF16 a NVFP4. Cada tensor se empaqueta con una cabecera de 64 bytes (escala global f32, filas u32, columnas u32, magic `VPF4`) seguida de las filas en el layout `block_nvfp4` de ggml: 64 valores por cada 36 bytes. Un valor se decodifica como `2·E2M1[code] · UE4M3(scale)·0.5 · global`, con escala global `amax/(6·448)` y cada escala de 16 valores elegida como la mejor de tres representables UE4M3 por error cuadrático. Se incluye un `provenance.jsonl` con el tensor origen (nombre, dtype, forma y sha256) y el sha256 del blob convertido para cada uno de los 145 tensores.

## Capacidades

- El fichero en sí no expone capacidades de generación: es un conjunto de tensores cuantizados que debe cargarse dentro del motor de 1bit-MONSTER (variante de velocidad de la Loom card), no un modelo servible de forma autónoma.
- Las capacidades efectivas son las del modelo base Inkling-2-Mini, que no se detallan en la información disponible (no se especifican generación de código, matemáticas, visión ni tool calling).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidad especial: variante "speed-first" que prioriza velocidad de decodificación a costa de precisión, con métricas de divergencia medidas frente a una referencia BF16 de Hugging Face.

## Casos de uso

- Evaluación de compromiso precisión/velocidad en decodificación: cargar esta variante en el motor de 1bit-MONSTER sobre GPU AMD Strix Halo para medir el impacto real de cuantizar atención y cabeza de salida a NVFP4, usando las métricas de KLD y coincidencia top-1 publicadas como referencia.
- Despliegue de baja latencia en hardware de consumo AMD: la variante de velocidad sube de 57,2 a 65,8 tok/s a 0,7k de contexto y de 52,5 a 63,1 tok/s a 5,6k, lo que la hace adecuada para aplicaciones interactivas donde la latencia percibida importa más que una fidelidad estricta al modelo original.
- Investigación en cuantización de precisión ultra-baja: el layout NVFP4 documentado (escalas UE4M3 por bloque de 16 valores, códigos E2M1) y el `provenance.jsonl` permiten reproducir y auditar el proceso de conversión tensor a tensor.
- Servicio de chat en entornos con memoria limitada: al reducir el peso de atención y cabeza de salida, encaja en configuraciones donde el presupuesto de VRAM o memoria unificada es ajustado, siempre dentro del motor propietario del autor.
- Benchmarking de kernels nativos: sirve como entrada para comparar el rendimiento de kernels NVFP4 nativos frente a rutas de mayor precisión (Q8_0, MXFP8) en la misma arquitectura de GPU.
- Pruebas de regresión de calidad: con una divergencia media de KLD de 0,018259 y un 95,07 % de coincidencia top-1, es útil como caso de prueba para validar que un pipeline tolera la pérdida de precisión antes de adoptar la variante rápida en producción.

## Benchmarks y rendimiento

Mediciones del autor sobre AMD Ryzen AI Max+ 395 (gfx1151), comparando la Loom card por defecto con la variante de velocidad que usa este fichero:

| Metrica | Card por defecto | Variante de velocidad (este fichero) |
|---|---|---|
| KLD media vs referencia BF16 de HF (4 080 posiciones) | 0,004583 | 0,018259 (4x) |
| Coincidencia top-1 | 97,99 % | 95,07 % |
| Ratio de perplejidad | 0,999 | 1,011 |
| Decodificacion (tok/s) a 0,7k de contexto | 57,2 | 65,8 (+14 %) |
| Decodificacion (tok/s) a 5,6k de contexto | 52,5 | 63,1 (+20 %) |
| Prefill (tok/s) con prompt de 5,6k | 2 067 | 1 998 (−3,9 %) |

Datos adicionales de la card por defecto (no de este fichero): 52-60 tok/s de decodificación con el drafter DSpark (mediana 53,5 en tres respuestas greedy de 256 tokens; unos 91 tok/s en respuestas cortas) y 2 085-2 094 tok/s de prefill a 16k tokens. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el fichero de pesos ocupa 0,6 GB y el modelo base completo son 26 000 millones de parámetros, por lo que el requisito real depende de la cuantización del resto de tensores en la Loom card.
- GPU recomendadas: el autor mide sobre AMD Ryzen AI Max+ 395 (gfx1151, Strix Halo) con memoria unificada; no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: el hardware de referencia es un APU de consumo profesional (Strix Halo), no una GPU discreta; no hay datos para RTX 4090 u otras consumer GPU.
- Despliegue: exclusivamente a través del motor de 1bit-MONSTER (Loom card, variante de velocidad). No se carga en llama.cpp, vLLM, TGI ni Ollama de forma autónoma; el autor indica que la colocación para esta arquitectura en HRX aún no está completa (engine#3491).
- Latencia y throughput: 65,8 tok/s de decodificación a 0,7k de contexto y 63,1 tok/s a 5,6k; 1 998 tok/s de prefill con prompt de 5,6k, según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision de atencion/salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-NVFP4-attention (este repo) | 26 B (base); 622,8 M en el fichero | no disponible | NVFP4 (KLD 0,018259; top-1 95,07 %) | Apache-2.0 | Solo como entrada del motor 1bit-MONSTER |
| Inkling-2-Mini-NVFP4-MXFP8-loom | 26 B (base) | no disponible | NVFP4 y MXFP8 nativos (KLD 0,004583; top-1 97,99 %) | Apache-2.0 | Loom card por defecto del motor |
| Inkling-2-Mini-loom | 26 B (base) | no disponible | Capas 20-23 en Q8_0 (KLD 0,004571) | Apache-2.0 | Loom card sin kernels nativos |
| Inkling-2-Mini-GGUF-quants | 26 B (base) | no disponible | Q8_0, Q5_K, Q4_K_M y asignación mixta | Apache-2.0 | GGUF para llama.cpp |

La comparación relevante es interna a la familia de 1bit-MONSTER: este fichero es la opción de mayor velocidad y menor fidelidad, mientras que la Loom card por defecto y la variante MXFP8 mantienen una KLD cuatro veces menor. No se dispone de datos para comparar con modelos de otros autores de tamaño similar.

## Limitaciones y advertencias

- No es un modelo autónomo: no se carga ni se sirve por sí solo; requiere el motor de 1bit-MONSTER y la Loom card correspondiente.
- Clasificado como `declined` en la puerta de publicación del autor (engine#3723); su rama es "speed-first" y el artefacto recomendado para ejecutar es la card, no este fichero.
- Pérdida de precisión medible: la KLD media se multiplica por cuatro (0,018259 frente a 0,004583) y la coincidencia top-1 baja del 97,99 % al 95,07 %; la perplejidad sube un 1,1 %.
- El prefill también se degrada ligeramente (−3,9 % a 5,6k de prompt), por lo que la ganancia se concentra en decodificación.
- Las mediciones provienen de un único hardware (AMD Ryzen AI Max+ 395, gfx1151) y no hay datos para otras GPU.
- Sesgos conocidos, riesgo de alucinación e idiomas soportados: no disponibles en la información proporcionada.
- Restricciones de uso: aunque la licencia es Apache-2.0, el uso del modelo está sujeto a la Model Acceptable Use Policy de Thinking Machines, que puede imponer condiciones adicionales para uso comercial.
- Solo se recuantizan atención y cabeza de salida; el resto de tensores proviene de la Loom card, de modo que el comportamiento final depende de la combinación completa y no de este fichero aislado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-attention
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Colección Inkling 2: https://huggingface.co/collections/thinkingmachines/inkling-2
- Loom card por defecto (NVFP4-MXFP8): https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-MXFP8-loom
- Loom card sin kernels nativos: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-loom
- GGUF quants: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-GGUF-quants
- Expertos MXFP8: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-MXFP8-experts
- Familia 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada de la familia: https://huggingface.co/1bit-MONSTER#start-here
- Issue de medición de esta variante: https://github.com/1bit-MONSTER/engine/issues/3333
- Issue de la puerta de calidad (card por defecto): https://github.com/1bit-MONSTER/engine/issues/3158#issuecomment-7216723223
- Issue de colocación en HRX: https://github.com/1bit-MONSTER/engine/issues/3491
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
