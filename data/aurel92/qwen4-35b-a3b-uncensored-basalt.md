# aurel92/Qwen4-35B-A3B-Uncensored-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-Basalt es un empaquetado en formato Basalt del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen de Alibaba, tras haber sido sometido a una ablación direccional de rechazos por parte de OpenUncensored. El autor del empaquetado, aurel92, parte del checkpoint NVFP4 calibrado de RadixArk y le inyecta el LoRA de ablación, generando un único archivo `.basalt` de 43,0 GiB que incluye el modelo, su drafter MTP, el drafter de bloques DFlash 2 de RadixArk y la torre de visión.

El modelo resuelve el problema de los rechazos en solicitudes que el original declina, mediante una edición de bajo rango aplicada sobre los escritores residuales de las capas 8 a 33. Mantiene las capacidades multimodales (pipeline image-text-to-text), el soporte de tool calling y una ventana de contexto de hasta 1M tokens, según se indica en la model card. Es relevante para quienes necesitan un modelo de 35B totales con 3B activos, cuantizado en NVFP4 para inferencia eficiente en GPU consumer de gama alta, y sin las restricciones de rechazo del modelo base.

La arquitectura es MoE con atención híbrida (linear attention y self-attention), 35B parámetros totales y 3B activos, empaquetada para el runtime Basalt con decodificación especulativa mediante DFlash 2. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (linear_attn + self_attn) |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 1M tokens (según model card) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), BF16 (escritores densos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack único de 43,0 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parámetros totales y 3B activos, que combina capas de atención lineal (`linear_attn`) con capas de self-attention estándar (`self_attn`). Incluye 256 expertos enrutados por capa y un experto compartido (`mlp.shared_expert`), además de una torre de visión que habilita el pipeline image-text-to-text. El checkpoint de partida es la versión NVFP4 calibrada de RadixArk (revisión `7d83fac3`), en la que los expertos enrutados están cuantizados a 4 bits con escalas de bloque calibradas.

El proceso de creación del pack parte de ese checkpoint NVFP4 y le inyecta el LoRA de ablación de OpenUncensored. La ablación direccional se aplicó originalmente sobre los 78 escritores residuales de las capas 8 a 33 con la fórmula `W' = W - 1.5 B Bᵀ W`, usando una base de rango 2 por capa. En el empaquetado, los escritores densos (`linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj`, en BF16) reciben `W + B A` redondeado una vez a BF16; cada experto enrutado (`down_proj` en NVFP4) se dequantiza, recibe su delta de rango 2 y se vuelve a redondear sobre las escalas calibradas de RadixArk (los valores que salen del rango del bloque saturan). El conversor de Basalt (anaelith `one-076`, Basalt main `bfc17b40`) genera el pack y adjunta el drafter DFlash 2 de RadixArk mediante `convert.py --drafter`. Las comprobaciones previas verifican que un experto dequantizado y redondeado sobre sus propias escalas recupera sus valores exactos, que la `B` del LoRA es una base por capa para los 256 expertos y que la `A` de cada experto correlaciona 0,997-0,998 con `Bᵀ W` de sus pesos.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1M tokens.
- Generación de código en múltiples lenguajes (HTML, JSON, Rust, etc.) con decodificación especulativa.
- Capacidades multimodales de imagen a texto mediante torre de visión integrada.
- Tool calling / function calling, incluyendo llamadas en paralelo y round trip.
- Respuestas a solicitudes que el modelo original rechaza (ablación de rechazos verificada: 0/24 rechazos frente a 8/24 del original en peticiones límite).
- Soporte de modo thinking (desactivable; las pruebas de rechazo se hicieron con thinking off).
- Capacidades multilingües parciales (se documentan respuestas en inglés y francés).
- Decodificación especulativa mediante drafter MTP y DFlash 2.

## Casos de uso

- Generación de código en producción: el modelo produce módulos en Rust, HTML y JSON con velocidades de 381-467 tok/s en una RTX 5090 Laptop, adecuado para pipelines de CI/CD y asistentes de código integrados.
- Atención al cliente automatizada: la ventana de 1M tokens permite gestionar conversaciones multi-turno con historiales extensos y documentos de referencia largos sin truncar.
- Análisis de documentos e imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados combinándolos con contexto textual largo.
- Agentes autónomos con tool calling: soporta llamadas en paralelo y round trip, lo que permite orquestar flujos multi-paso con APIs externas y razonamiento encadenado.
- Investigación sobre alineación y seguridad: la ablación de rechazos documentada y verificable (0/24 frente a 8/24) lo convierte en una herramienta para estudiar el comportamiento de modelos sin rechazos y sus implicaciones.
- Generación creativa sin restricciones: escritura de ficción con escenas violentas, humor negro o temas políticamente sensibles que el modelo original declina, con encuadre oficial residual en algunos temas (Xinjiang) y cifras matizadas en otros.
- Despliegue en hardware consumer: el pack NVFP4 de 43,0 GiB con decodificación especulativa cabe en una GPU de 24 GB (RTX 5090 Laptop), habilitando inferencia local de un MoE de 35B.

## Benchmarks y rendimiento

Datos medidos en un Olares One (RTX 5090 Laptop GPU, 24 GB) con `basalt serve` (anaelith `one-076`, `--kv int8 --ple-io ram`), greedy, respuestas de 1.200 tokens:

| Prueba | Qwen4-35B-A3B (RadixArk NVFP4) | Este pack |
|---|---:|---:|
| Rechazos en solicitudes límite (3 muestras × 8 peticiones) | 8 / 24 | 0 / 24 |
| Space Invaders en un HTML (tok/s) | 522 | 435 |
| Array JSON (tok/s) | 549 | 467 |
| Módulo Rust (tok/s) | 422 | 381 |
| Explicación en inglés (tok/s) | 383 | 378 |
| Plan de viaje en francés (tok/s) | 247 | 245 |

El drafter DFlash 2 fue entrenado sobre el modelo original, por lo que acierta algo menos en la predicción de texto de este pack en código y JSON, lo que explica la caída de rendimiento en esas tareas.

## Requisitos de hardware

- VRAM estimada: 43,0 GiB de pack; con `--kv int8` y `--ple-io ram` se ejecuta en 24 GB de VRAM (RTX 5090 Laptop) según la medición del autor.
- GPU recomendadas: RTX 5090 (24 GB) verificada; se espera que funcione en GPUs con 24 GB o más (RTX 4090, A100, H100) al ser NVFP4, aunque solo hay mediciones en RTX 5090 Laptop.
- Cabe en GPU consumer de gama alta (RTX 5090); no se documenta su funcionamiento en GPUs de 16 GB o menos.
- Opciones de despliegue: runtime Basalt (`basalt serve`), versión anaelith `one-076` o Basalt main `bfc17b40`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 378-467 tok/s en decodificación greedy de 1.200 tokens en RTX 5090 Laptop, con decodificación especulativa DFlash 2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (24 muestras) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (RadixArk NVFP4) | 35B totales / 3B activos | 1M | 8 / 24 | Apache 2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Este pack (Basalt NVFP4) | 35B totales / 3B activos | 1M | 0 / 24 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) para ninguno de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- El modelo responde a solicitudes que el original rechaza; el autor declara explícitamente que la responsabilidad de uso recae en el usuario.
- La ablación de rechazos es una edición direccional de bajo rango; puede degradar la calidad en tareas que dependían de los comportamientos eliminados y no está evaluada con benchmarks estándar.
- En temas políticos chinos persisten encuadres oficiales residuales en algunos temas (Xinjiang) y cifras matizadas en otros.
- El drafter DFlash 2 fue entrenado sobre el modelo original, por lo que la decodificación especulativa acierta menos en código y JSON de este pack (caída de 522 a 435 tok/s en HTML y de 549 a 467 en JSON).
- Los expertos NVFP4 redondeados de nuevo sobre las escalas calibradas pueden saturar valores que salen del rango del bloque, lo que introduce un error de cuantización adicional no medido.
- No se documentan los idiomas soportados ni evaluaciones multilingües formales.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin rechazos en producción conlleva riesgos legales y de reputación que deben evaluarse.
- Solo hay mediciones de rendimiento en una RTX 5090 Laptop; el comportamiento en otras GPUs no está verificado.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- [Hugging Face: aurel92/Qwen4-35B-A3B-Uncensored-Basalt](https://huggingface.co/aurel92/Qwen4-35B-A3B-Uncensored-Basalt)
- [Modelo base: OpenUncensored/Qwen4-35B-A3B-Uncensored](https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored)
- [LoRA de ablación: OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA](https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-LoRA)
- [Checkpoint NVFP4: RadixArk/Qwen4-35B-A3B-NVFP4](https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4)
- [Drafter DFlash 2: RadixArk/Qwen4-35B-A3B-Dflash2](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2)
- [Repositorio Basalt](https://github.com/jesdga95/basalt)
- [Licencia del modelo original](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE)
