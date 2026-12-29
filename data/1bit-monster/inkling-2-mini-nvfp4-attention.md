# 1bit-MONSTER/Inkling-2-Mini-NVFP4-attention

## Resumen

Inkling-2-Mini-NVFP4-attention es un fichero de datos cuantizado publicado por 1bit-MONSTER, no un modelo independiente. Contiene el re-cuantizado a NVFP4 de 145 tensores BF16 del modelo base thinkingmachines/Inkling-2-Mini (Apache-2.0), concretamente las proyecciones de atención de las 24 capas (`wq_du`, `wk_dv`, `wv_dv`, `wr_du`, `gate_attn`, `wo_ud`) y la cabeza de salida (`unembed`). El resultado es un GGUF de 622 MB que actúa como entrada opcional de la tarjeta Loom del motor 1bit-MONSTER.

La relevancia de este artefacto es acotada: es la variante "speed-first" de Inkling-2-Mini en el motor 1bit, pensada para ganar velocidad de decodificación a costa de precisión. Según las mediciones del autor en un AMD Ryzen AI Max+ 395 (gfx1151), la decodificación pasa de 57,2/52,5 tok/s (contexto 0,7k/5,6k) a 65,8/63,1 tok/s, un incremento del 14-20 %, pero la KLD media frente a una referencia bf16 se multiplica por cuatro (0,018259 frente a 0,004583) y el top-1 coincidente cae del 97,99 % al 95,07 %.

No se debe usar de forma autónoma: el propio autor lo clasifica como "declined" bajo su puerta de publicación y lo describe como material de entrada para la tarjeta Loom (Inkling-2-Mini-NVFP4-MXFP8-loom), que es el artefacto que se ejecuta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con bucles (looped MoE) según el modelo base Inkling-2-Mini; este repo solo contiene tensores de atención y cabeza de salida |
| Parámetros totales | 622.835.776 parámetros en los pesos del repo (metadatos del Hub); el modelo base tiene 26 B según el autor |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (bloques `block_nvfp4` de 64 valores en 36 bytes, escalas UE4M3, códigos E2M1) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (sujeto además a la Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF (`Inkling-2-Mini-nvfp4-attention.gguf`, 622.844.480 bytes, sha256 `028ac1cb…604ff7`) |

## Arquitectura y entrenamiento

El fichero deriva del checkpoint thinkingmachines/Inkling-2-Mini en la revisión `b85c3cfa615fc413cc9af3379f491b963f3b586a` (`model-00001-of-00001.safetensors`). El autor extrae 145 tensores BF16 —las proyecciones de atención de las 24 capas y la cabeza de salida no embebida— y los convierte a NVFP4. Cada tensor se almacena en un contenedor GGUF como un blob int8 llamado `nvfp4.<nombre>`: cabecera de 64 bytes (escala global f32, filas u32, columnas u32, mágico `VPF4`) seguida de filas en el layout `block_nvfp4` de ggml, con 64 valores en 36 bytes (cuatro escalas UE4M3 y 32 bytes de códigos E2M1). La decodificación de un valor sigue la fórmula `2·E2M1[code] · UE4M3(scale)·0.5 · global`, con escala global `amax/(6·448)` y escalas de 16 valores elegidas entre tres UE4M3 por error cuadrático.

No es un modelo entrenado ni ajustado: es una re-cuantización determinista con trazabilidad completa. El fichero `provenance.jsonl` registra, para cada uno de los 145 tensores, el tensor de origen (nombre, dtype, forma y sha256 de sus bytes en la revisión citada) y el sha256 del blob convertido. Los expertos enrutados de las capas 20-23, que el modelo original publica en MXFP8, no forman parte de este fichero y se distribuyen en otro repo (Inkling-2-Mini-MXFP8-experts).

## Capacidades

- No es un modelo ejecutable por sí mismo: solo aporta tensores de atención y cabeza de salida cuantizados a NVFP4.
- Hereda, únicamente cuando se usa como variante opcional de la tarjeta Loom, las capacidades del modelo base Inkling-2-Mini (26 B, MoE con bucles), que no se detallan en la información disponible.
- No consta soporte específico de tool calling, agentes, visión o audio en la documentación proporcionada.
- Su única función declarada es habilitar el brazo "speed-first" del motor 1bit en GPU HRX (NVFP4 attention pack, opt-in).

## Casos de uso

- Servicio de Inferencia con la tarjeta Loom en GPU HRX: el fichero se carga junto con el resto de la tarjeta Loom (`Inkling-2-Mini-NVFP4-MXFP8-loom`) para activar la ruta NVFP4 de atención y cabeza de salida. Es su único uso previsto por el autor.
- Ajuste de latencia en inferencia de código o texto largo: en contextos de 0,7k-5,6k tokens la variante eleva la decodificación de 57,2/52,5 a 65,8/63,1 tok/s en Ryzen AI Max+ 395, útil cuando la latencia de generación es el cuello de botella.
- Evaluación de calidad por cuantización: los datos de KLD (0,018259 frente a 0,004583) y top-1 (95,07 % frente a 97,99 %) permiten decidir si la pérdida de precisión es aceptable para una tarea concreta antes de fijar la ruta por defecto.
- Reproducción de mediciones del motor 1bit: el fichero es el insumo exacto de las pruebas documentadas en engine#3333, por lo que sirve para auditar resultados del motor en hardware gfx1151.
- Trazabilidad de artefactos cuantizados: `provenance.jsonl` y los hashes permiten verificar en entornos regulados que cada tensor proviene de la revisión exacta del checkpoint base.
- Integración en pipelines GGUF con llama.cpp: al ser un GGUF con tensores `block_nvfp4`, puede servir como material de referencia para desarrolladores de kernels de cuantización NVFP4, aunque el autor advierte que la colocación de esta arquitectura en HRX para llama.cpp no está completa (engine#3491).

## Benchmarks y rendimiento

| Métrica (AMD Ryzen AI Max+ 395, gfx1151) | Tarjeta por defecto | Variante speed (este fichero) |
|---|---|---|
| KLD media frente a referencia HF bf16 (4.080 posiciones) | 0,004583 | 0,018259 (4×) |
| Top-1 coincidente | 97,99 % | 95,07 % |
| Ratio de perplejidad | 0,999 | 1,011 |
| Decodificación tok/s a 0,7k / 5,6k de contexto | 57,2 / 52,5 | 65,8 / 63,1 (+14 % / +20 %) |
| Prefill tok/s, prompt de 5,6k | 2.067 | 1.998 (−3,9 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Solo carga y sirve dentro del motor 1bit-MONSTER con la tarjeta Loom correspondiente; no hay soporte autónomo documentado.
- Tamaño en disco: 0,6 GB (622.844.480 bytes), exclusivamente los tensores de atención y cabeza de salida en NVFP4.
- Hardware de referencia medido: AMD Ryzen AI Max+ 395 con GPU integrada gfx1151 (Strix Halo, etiqueta `strix-halo`), etiqueta de motor `hrx-loom 0.3.0`.
- VRAM estimada para el conjunto completo: no disponible (depende de la tarjeta Loom y del modelo base de 26 B).
- GPU recomendadas: GPU HRX compatibles con el paquete NVFP4 de atención; no hay lista publicada de otras GPU.
- Opciones de despliegue: motor 1bit-MONSTER (tarjeta Loom); llama.cpp aparece mencionado para los GGUF del mismo autor, pero con la colocación de esta arquitectura incompleta en HRX (engine#3491).
- Latencia y throughput: 65,8 tok/s de decodificación a 0,7k de contexto y 63,1 tok/s a 5,6k; prefill de 1.998 tok/s con prompt de 5,6k (mediciones del autor).

## Comparativa con modelos similares

| Artefacto | Contenido | Calidad (KLD media vs bf16) | Top-1 | Decodificación (0,7k/5,6k) | Uso previsto |
|---|---|---|---|---|---|
| Inkling-2-Mini-NVFP4-MXFP8-loom | Tarjeta Loom compleja; expertos como los publicó Thinking Machines (NVFP4, MXFP8 en capas 20-23) sobre GGUF UD-Q4_K_XL y drafter DSpark | 0,004583 | 97,99 % | 52-60 tok/s con drafter (mediana 53,5) | Ruta por defecto del motor |
| Inkling-2-Mini-NVFP4-attention (este repo) | Atención y cabeza en NVFP4, 145 tensores | 0,018259 | 95,07 % | 65,8 / 63,1 tok/s | Variante opcional de velocidad |
| Inkling-2-Mini-loom | Tarjeta Loom sin kernels nativos; capas 20-23 desde Q8_0 del GGUF | 0,004571 | no disponible | Similar en la fila de gate | Base de la tarjeta nativa |
| Inkling-2-Mini-GGUF-quants | GGUF planos Q8_0, Q5_K, Q4_K_M y mixto | Medida por cuantización | no disponible | no disponible | Uso estilo llama.cpp |

## Limitaciones y advertencias

- No es un modelo independiente: el autor lo declara explícitamente "not a standalone release" y "not used on its own".
- Supone una pérdida de precisión sustancial: la KLD media se multiplica por cuatro y el top-1 cae casi tres puntos, con un ratio de perplejidad de 1,011. El autor recomienda leer las cifras antes de usarlo.
- Clasificado como `declined` bajo la puerta de publicación del motor (engine#3723); su brazo es "speed-first".
- El prefill empeora un 3,9 %, por lo que no es adecuado para cargas dominadas por prompts largos.
- Las mediciones proceden de un único entorno (Ryzen AI Max+ 395, gfx1151); no hay datos de rendimiento en otras GPU.
- Restricciones de licencia: Apache-2.0, pero el uso queda sujeto a la Model Acceptable Use Policy de Thinking Machines.
- Idiomas soportados y sesgos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado para este artefacto; debe evaluarse sobre la tarjeta Loom completa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-attention
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Colección Inkling 2: https://huggingface.co/collections/thinkingmachines/inkling-2
- Tarjeta Loom por defecto: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-MXFP8-loom
- Tarjeta Loom sin kernels nativos: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-loom
- GGUF planos: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-GGUF-quants
- Expertos MXFP8 de capas 20-23: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-MXFP8-experts
- Familia y punto de entrada del autor: https://huggingface.co/1bit-MONSTER#families y https://huggingface.co/1bit-MONSTER#start-here
- Issue de mediciones de esta variante: https://github.com/1bit-MONSTER/engine/issues/3333
- Issue de la medición de la tarjeta por defecto: https://github.com/1bit-MONSTER/engine/issues/3158
- Issue de colocación en HRX: https://github.com/1bit-MONSTER/engine/issues/3491
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
