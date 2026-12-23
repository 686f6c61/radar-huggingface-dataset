# BigBearKing/Qwen4-35B-A3B-NovelX

## Resumen

Qwen4-35B-A3B-NovelX es una cuantización GGUF de un solo archivo, en formato `UD-PLUS-Q4_K_XL`, derivada de `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3`, que a su vez parte del modelo base `Qwen/Qwen4-35B-A3B`. La publica el usuario BigBearKing y está orientada a la generación de texto en chino (ficción, narrativa de alta densidad, anatomía y fisiología del ejercicio) y al razonamiento lógico multi-paso. Se distribuye bajo licencia Apache 2.0, con 2.374 descargas y 4 likes en el momento de la consulta.

El interés de esta variante reside en dos decisiones técnicas concretas: elevar a `Q8_0` la capa de embeddings (`token_embd.weight`) y la cabeza de salida (`output.weight`), que en el `UD-Q4_K_XL` original estaban en `IQ4_NL` y `Q6_K`, y recalibrar la cuantización con una matriz de importancia (`imatrix`) propia de 250 bloques y 632 entradas de tensor, construida con corpus en chino simplificado. El resultado es un archivo de unos 34,06 GiB (5,1876 bits por peso) que, según el autor, cabe en una configuración de 12 GB de VRAM más 32 GB de RAM sin desbordamiento a SSD.

El modelo es de tipo MoE con 35B de parámetros nominales y 3B activos, según la nomenclatura del identificador; los metadatos del Hub informan de 56.376.690.560 parámetros totales en los pesos. La model card menciona además un modo de razonamiento con etiquetas think, ventana de contexto de 256K y soporte de visión en el paquete Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capas de atención/SSM, expertos compartidos y matrices de hiperconexión; detalles exactos no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B nominales según el identificador del modelo |
| Parametros activos | 3B (según el identificador A3B); desglose exacto no disponible |
| Longitud de contexto | 262.144 tokens (256K), según la configuración recomendada por el autor |
| Tipos de cuantizacion | GGUF `UD-PLUS-Q4_K_XL` (5,1876 BPW); mezcla de `Q8_0`, `Q4_K`, `Q5_K`, `Q6_K` e `IQ4_NL` según grupo de tensores |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF de archivo único (34,06 GiB) y paquete Basalt de archivo único (36,01 GiB) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) con 40 capas de expertos enrutados, expertos compartidos (`blk.*.ffn_*_shexp.weight`), capas de atención y componentes SSM (`attn_*`, `ssm_alpha/beta/out`), matrices de hiperconexión (`hc_attn_*`, `hc_ffn_*`, `output_hc_*`) y una tabla grande PLE/Engram (`per_layer_token_embd.weight`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original ni si el modelo base empleó RLHF o DPO; la model card no lo detalla.

La innovación destacable de esta ficha no está en el entrenamiento sino en la cuantización. El autor parte del donante `UD-Q8_K_XL` de la misma línea y recompone los pesos con `llama-quantize --allow-requantize --imatrix novel_x_imatrix.gguf`. La matriz de importancia se calibró con corpus de novela china contemporánea, razonamiento lógico-matemático y científico en chino, anatomía humana y fisiología del ejercicio, y prosa sensorial y emocional; se excluyeron deliberadamente el código y textos multilingües irrelevantes para concentrar la fidelidad de los expertos enrutados en los canales de narrativa y lógica en chino. La distribución de bits es escalonada por profundidad: expertos enrutados de las capas 0-15 en `Q4_K`/`Q5_K`, capas 16-23 en `Q4_K`/`Q6_K` y capas 24-39 en `Q5_K`/`Q6_K`, mientras que embeddings, cabeza de salida, atención/SSM, expertos compartidos e hiperconexión se mantienen en `Q8_0`. La tabla PLE/Engram queda en `IQ4_NL`.

## Capacidades

- Generación de texto en chino e inglés, con especial énfasis en narrativa y ficción en chino simplificado.
- Razonamiento multi-paso, incluyendo cadenas de inferencia espacial, temporal y matemático-científica en chino.
- Modo de razonamiento explícito con etiquetas think, con parámetros de esfuerzo (`reasoning-effort: "high"`) y presupuesto de tokens de razonamiento (8.192 en la configuración recomendada).
- Escritura creativa de largo alcance con coherencia de trama y consistencia de personajes, favorecida por la ventana de 256K tokens.
- Conocimiento de dominio en anatomía humana y fisiología del ejercicio en chino, orientado a descripciones detalladas de movimiento y esfuerzo físico.
- Capacidad de visión en el paquete Basalt (`vision/mmproj` integrado, modo `vision: "dynamic"`); no confirmada en el GGUF plano.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso dentro de un bucle de herramientas: no documentado explícitamente; el modo de razonamiento con presupuesto de tokens es compatible con flujos agénticos.
- Modelo sin mecanismos estándar de rechazo (variante "uncensored"), lo que permite seguir indicaciones sensibles o de escritura creativa cruda.

## Casos de uso

- Escritura de novela china de largo alcance: el modelo mantiene consistencia de trama y personajes a lo largo de capítulos extensos gracias a la ventana de 256K tokens y a una matriz de importancia calibrada específicamente con prosa narrativa en chino simplificado.
- Generación de capítulos con continuidad de "biblia" de historia: se puede inyectar en el contexto el resumen acumulado de la obra y los rasgos de los personajes, y el modelo produce texto coherente con el arco narrativo sin degradación apreciable en pasajes largos.
- Asistente de escritura con modo de razonamiento: con `reasoning-effort: "high"` y un presupuesto de 8.192 tokens, el modelo planifica la estructura de un capítulo o resuelve incoherencias de continuidad antes de redactar.
- Descripción técnica de movimiento y ejercicio: los corpus de anatomía y fisiología del ejercicio permiten generar explicaciones detalladas de biomecánica, activación muscular y progresión de cargas en chino.
- Razonamiento lógico y matemático en chino: útil para problemas de varios pasos con contexto extenso, donde la calibración de imatrix preserva la fidelidad de los expertos enrutados en las capas profundas (24-39 en `Q5_K`/`Q6_K`).
- Despliegue local en estación de trabajo con GPU de gama media: con 12 GB de VRAM y 32 GB de RAM el autor reporta unos 7,9 GiB en VRAM y 12,1 GiB en RAM residentes, sin desbordamiento a SSD, lo que habilita un asistente de escritura privado y sin conexión.
- Role-play y narrativa interactiva: la ausencia de rechazos estándar y el ajuste de muestreo recomendado (temperatura 0,78, top-p 0,95, top-k 20, min-p 0,03, presence-penalty 0,35) están orientados a diálogo natural y a evitar repeticiones en turnos largos.
- Evaluación de cuantizaciones: la matriz `novel_x_imatrix.gguf` publicada aparte permite reproducir el proceso sobre otros niveles (`Q3_K_XL`, `Q5_K_XL`), útil para investigación en cuantización con imatrix por dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado por el autor es de inferencia: aproximadamente 97-115 tokens por segundo en Basalt v0.8.0 sobre una RTX 5070 de 12 GB con 32 GB de RAM, con 7,9 GiB de VRAM y 12,1 GiB de RAM residentes y 0 GiB de desbordamiento a SSD.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta unos 7,9 GiB de VRAM residentes con el paquete Basalt y KV cache en `nvfp4` (`kv-resident: 20480`); el archivo GGUF pesa 34,06 GiB y el paquete Basalt 36,01 GiB, por lo que el resto de pesos se reparte en RAM del sistema.
- RAM del sistema: 32 GB recomendados por el autor; con menos memoria el modelo no cabe sin desbordamiento a SSD.
- GPU recomendadas: RTX 5070 12 GB es la configuración validada por el autor; no hay datos publicados para A100, H100 u otras GPU de datacenter.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más siempre que se acompañen de 32 GB de RAM del sistema.
- Opciones de despliegue: `llama.cpp`, LM Studio, Ollama y Basalt v0.8.0 (este último con soporte de visión y las 16 particiones del paquete `.basalt`).
- Latencia y throughput: 97-115 tok/s en RTX 5070 12 GB + 32 GB RAM con Basalt v0.8.0; no hay mediciones para `llama.cpp` u otros motores.
- Parámetros de ejecución recomendados por el autor: `max-context: 262144`, `prefill: 4096`, `vram-reserve-mib: 192`, `ple-io: "direct"`, `ple-row-cache: 1048576`, `spec: 0`, `fit-max-tokens: true`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| BigBearKing/Qwen4-35B-A3B-NovelX | 56,4B totales (35B nominales, 3B activos) | 262.144 | GGUF y Basalt | Apache 2.0 | Cuantización `UD-PLUS-Q4_K_XL` recalibrada con imatrix de novela y lógica en chino |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 | 35B nominales, 3B activos | no disponible | safetensors y GGUF (`UD-Q8_K_XL` como donante) | no disponible | Modelo base directo de esta ficha; variante sin rechazos estándar |
| Qwen/Qwen4-35B-A3B | 35B nominales, 3B activos | no disponible | safetensors | no disponible | Modelo base original de Qwen |
| mahdisml/Qwen4-35B-A3B-UD-PLUS-GGUF | 35B nominales, 3B activos | no disponible | GGUF | no disponible | Referencia citada por el autor para la estrategia UD-PLUS de embeddings y cabeza en `Q8_0` |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico entre estas variantes.

## Limitaciones y advertencias

- El modelo está construido sobre pesos "uncensored" (`Heretic-v3`) y no incorpora mecanismos estándar de rechazo: puede producir contenido sensible, explícito o inapropiado sin filtros. El uso debe ajustarse a la legislación local.
- Riesgo de alucinación: la cuantización a 4-6 bits en los expertos enrutados introduce errores aritméticos y de detalle en pasajes largos, aunque el autor afirma que la calibración con imatrix y los `Q8_0` en embeddings y cabeza lo reducen respecto al `UD-Q4_K_XL` original. No hay mediciones cuantitativas publicadas de esta mejora.
- Sesgos conocidos: no disponibles. La calibración de imatrix se hizo exclusivamente con corpus en chino simplificado, lo que puede sesgar el comportamiento hacia ese registro y variedad lingüística.
- Limitaciones de idioma: la model card declara solo chino e inglés; el rendimiento en otros idiomas no está evaluado y el sesgo de calibración hacia chino sugiere degradación fuera de ese idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la naturaleza "uncensored" de los pesos base traslada al usuario la responsabilidad sobre el cumplimiento normativo y sobre los términos de la licencia del modelo original de Qwen, no detallados en la información disponible.
- Caveats para producción: el throughput reportado (97-115 tok/s) corresponde a un único entorno (RTX 5070 12 GB + 32 GB RAM, Basalt v0.8.0) y no hay datos para `llama.cpp` ni para servidores de mayor escala. La ventana de 256K exige configuraciones específicas de KV cache (`nvfp4`, `kv-resident: 20480`) y no está claro que sea alcanzable en todos los motores.
- La capacidad de visión solo está confirmada en el paquete Basalt (`.basalt` con `vision/mmproj`); el GGUF plano no la incluye de forma explícita en la documentación.
- El repositorio ocupa 75,6 GB, muy por encima del tamaño de un solo archivo, por lo que conviene descargar únicamente el archivo GGUF o el paquete Basalt necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BigBearKing/Qwen4-35B-A3B-NovelX
- Modelo base intermedio: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia de la estrategia UD-PLUS: https://huggingface.co/mahdisml/Qwen4-35B-A3B-UD-PLUS-GGUF
- Repositorio GGUF del modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
