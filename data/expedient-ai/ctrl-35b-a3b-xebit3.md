# expedient-ai/CTRL-35B-A3B-XeBit3

## Resumen

CTRL-35B-A3B-XeBit3 es una cuantización de 3 bits del modelo CTRL-35B-A3B, un mixture of experts (MoE) de 35 mil millones de parámetros totales y 3 mil millones activos por token, con una ventana de contexto de 1 millón de tokens. CTRL-35B-A3B parte de Qwen4-35B-A3B y ha sido post-entrenado por Expedient para responder preguntas sobre historia documentada a partir de registros fechados. Esta build concreta está empaquetada en el formato propietario XeBit de Sergio Barrientos, diseñado específicamente para las GPU Intel Arc Pro de arquitectura Xe2 (B50, B60, B65 y B70) y ejecutable mediante el motor xe-serve.

El interés de esta ficha radica en que es una de las pocas distribuciones de un modelo de 35B pensada para hardware Intel Arc, un ecosistema con soporte de software mucho más limitado que el de NVIDIA o AMD. El formato XeBit3 usa pesos rotados con Hadamard, escalas de grupo 16 y empaquetado específico para las unidades matriciales Xe2, con una densidad efectiva de unos 3,3 bits por peso. El repo ocupa 38,2 GB, de los cuales 20,8 GB corresponden a la tabla n-gram PLE en INT8 y 17,4 GB al decodificador, la cabeza MTP y la cabeza draft.

Es importante señalar que el autor declara que esta build todavía no se ha ejecutado en hardware Intel real: velocidad y calidad en Arc están pendientes de validación. Además, los safetensors declaran 5.343.028.387 parámetros, un dato que no cuadra con los 35B nominales del modelo base y que probablemente refleja solo un subconjunto de tensores empaquetados o un recuento parcial; conviene tratarlo con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal y atención completa, hiper-conexiones y cabeza MTP; cuantización XeBit (Hadamard rotado, grupo 16) |
| Parametros totales | 35B nominales (MoE); los safetensors declaran 5.343.028.387 en el subconjunto empaquetado |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | XeBit3 (3 bits, ~3,3 bits por peso); variantes XeBit4 y XeBit3.6m disponibles por separado |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (XeBit empaquetado) + tabla n-gram PLE en INT8 (`ngram_int8_row128.bin`) |

## Arquitectura y entrenamiento

CTRL-35B-A3B es un MoE derivado de Qwen4-35B-A3B con 35B parámetros totales y 3B activos por token. La arquitectura combina capas de atención lineal (30 capas) y atención completa (10 capas), hiper-conexiones y una cabeza MTP (multi-token prediction) que habilita decodificación especulativa nativa. Incluye además una tabla n-gram PLE en INT8 de 20,8 GB que actúa como memoria de recuperación léxica y que esta build hereda intacta del modelo base.

El post-entrenamiento de CTRL consistió en un merge de adaptador en la época 1 aplicado a fuerza 0,75× sobre el checkpoint de release, orientado a respuestas sobre historia documentada. La cuantización XeBit3 parte del checkpoint XeBit3 publicado por Sergio Barrientos para Qwen4-35B-A3B y re-cuantiza 250 proyecciones densas (in_proj_qkv, in_proj_z y out_proj de atención lineal en 30 capas; q/k/v/o_proj de atención completa en 10 capas; gate/up/down_proj del experto compartido en 40 capas). El resto de tensores (expertos enrutados, router, hiper-conexiones, cabeza MTP, cabeza draft y tabla n-gram) se copian byte a byte. Las comprobaciones de integridad reportadas incluyen coseno 0,996 frente a los pesos Qwen4 base y reproducción de los hashes del manifiesto.

Una diferencia relevante: las 250 proyecciones re-cuantizadas usan la búsqueda de escalas propia del formato sin calibración, mientras que el archivo original de Sergio las resolvió con GPTQ sobre texto de calibración. El autor no ha medido todavía el coste de esta diferencia.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas sobre historia documentada a partir de registros fechados.
- Razonamiento multi-paso y consultas de contexto largo gracias a la ventana de 1M tokens.
- Decodificación especulativa nativa mediante la cabeza MTP (flag `--mtp-k` en xe-serve).
- Recuperación léxica asistida por tabla n-gram PLE en INT8.
- Capacidad multimodal de visión heredada del modelo base (la model card describe CTRL-35B-A3B como vision-language), aunque esta build XeBit3 no detalla el soporte de visión en el runtime.
- Soporte de servidor compatible con la API de OpenAI en xe-serve (`serve`), con concurrencia configurable.
- Soporte de tensor parallelism a 2 GPU (`--tp 2`).
- Tool calling y function calling: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente histórico documental: responder preguntas sobre eventos fechados (por ejemplo, la apertura del Muro de Berlín) citando el registro, aprovechando el post-entrenamiento específico de CTRL sobre historia documentada.
- Despliegue en infraestructura Intel Arc: servir un modelo de 35B en GPU Arc Pro B50/B60/B65/B70 cuando el parque de hardware es Intel y no hay acceso a NVIDIA, usando xe-serve con `--tp 2`.
- Servicio conversacional con API compatible OpenAI: montar un endpoint en el puerto 8000 con `--max-concurrent 8` para integrarlo en aplicaciones existentes que ya hablan el protocolo de OpenAI.
- Procesamiento de documentos largos: analizar contratos, informes o expedientes de hasta 1M tokens en una sola pasada sin trocear el contexto.
- Investigación sobre cuantización extrema: evaluar el impacto de 3 bits por peso (~3,3 bits) con rotación Hadamard y grupo 16 frente a BF16 en tareas de generación, usando la divergencia KL como métrica de referencia.
- Hosts con RAM limitada: desplegar en máquinas de 8-16 GB de RAM usando `--ngram-residency auto` para hacer streaming de la tabla n-gram desde NVMe, manteniendo el decodificador en VRAM.
- Prototipado de decodificación especulativa: comparar throughput con y sin `--mtp-k 1` en hardware Xe2 para medir la ganancia real de la cabeza MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para CTRL-35B-A3B-XeBit3 en la información disponible. Los únicos datos numéricos reportados son de reconstrucción y velocidad, medidos por Sergio Barrientos sobre el modelo base Qwen4-35B-A3B en el mismo motor y configuración:

| Metrica | Valor | Contexto |
|---|---|---|
| Divergencia KL WikiText-2 vs BF16 | 0,1525 | Modelo base, tier XeBit3, xe-serve |
| Throughput | 182,8 tok/s | 2× Arc Pro B70, MTP-1, xe-serve v0.1.0 |
| Coseno de reconstrucción | 0,996 | Pesos empaquetados vs Qwen4 base |
| Bits por peso | ~3,3 | Formato XeBit3 |

El autor advierte que estos valores corresponden al modelo base y que la velocidad y calidad de esta build CTRL en Arc están pendientes de medición.

## Requisitos de hardware

- VRAM estimada: el decodificador, la cabeza MTP y la cabeza draft ocupan 17,4 GB; con dos GPU Arc Pro B70 (32 GB cada una) y `--tp 2` hay margen suficiente para pesos y caché KV.
- GPU soportadas: Intel Arc Pro B50, B60, B65 y B70 (arquitectura Xe2). No hay soporte declarado para NVIDIA, AMD ni otras GPU Intel.
- Consumer GPU: no aplica; el formato XeBit está empaquetado para las unidades matriciales Xe2 y requiere el motor xe-serve.
- RAM del host: 8-16 GB son suficientes si se hace streaming de la tabla n-gram desde NVMe (`--ngram-residency auto`, valor por defecto). La tabla completa en INT8 son 20,8 GB; existe una versión de 4 bits de 9,5 GB (SergiioB/Qwen4-35B-A3B-PLE-Table) compatible vía `--ngram-path`.
- Opciones de despliegue: xe-serve v0.3.1 o superior (CLI y servidor compatible OpenAI). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 182,8 tok/s en 2× Arc Pro B70 con MTP-1 según la medición del modelo base; no hay medición propia de esta build.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| CTRL-35B-A3B-XeBit3 | 35B MoE (3B activos) | 1M | XeBit3 (~3,3 bits) | Intel Arc Xe2 | Apache-2.0 |
| CTRL-35B-A3B (BF16) | 35B MoE (3B activos) | 1M | Safetensors BF16 | GPU genéricas | Apache-2.0 |
| CTRL-35B-A3B-GGUF | 35B MoE (3B activos) | 1M | GGUF | CPU/GPU vía llama.cpp | Apache-2.0 |
| CTRL-35B-A3B-MLX (4-bit) | 35B MoE (3B activos) | 1M | MLX 4-bit | Apple Silicon | Apache-2.0 |

La comparativa relevante es entre formatos del mismo modelo: XeBit3 es la única variante dirigida a Intel Arc, mientras que GGUF cubre CPU y GPU convencionales y MLX cubre Apple Silicon. No se dispone de datos de calidad comparativos entre estas builds en la información proporcionada.

## Limitaciones y advertencias

- Esta build no se ha ejecutado en hardware Intel real según el autor; velocidad y calidad en Arc están sin validar.
- Las 250 proyecciones re-cuantizadas carecen de calibración GPTQ (a diferencia del archivo original de Sergio); el coste en calidad no está medido.
- El recuento de parámetros de los safetensors (5.343.028.387) no coincide con los 35B nominales del modelo base; conviene verificar antes de dimensionar despliegues.
- Dependencia de un motor y formato propietarios (xe-serve, XeBit): no hay portabilidad a vLLM, llama.cpp ni Ollama.
- El modelo está post-entrenado para historia documentada; su comportamiento fuera de ese dominio puede degradarse y no está caracterizado.
- Riesgo de alucinación en fechas, nombres y detalles históricos, especialmente con cuantización de 3 bits.
- Idiomas soportados no declarados; el comportamiento multilingüe es incierto.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el formato XeBit y el motor xe-serve son obra de un tercero (Sergio Barrientos) y su licencia debe verificarse por separado.
- El tamaño del repo (38,2 GB) y la tabla n-gram de 20,8 GB exigen planificación de almacenamiento y, en hosts pequeños, streaming desde NVMe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3
- Modelo base (BF16): https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Model card del base: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Variante GGUF: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF
- Variante MLX 4-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX
- Variante MLX 8-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit
- Variante NPU Q4_0: https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU
- Variante XeBit4: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit4
- Variante XeBit3.6m: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3.6m
- Banner del modelo: https://huggingface.co/expedient-ai/CTRL-35B-A3B-Preview/resolve/main/assets/ctrl-banner.webp
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint XeBit3 original de Sergio Barrientos: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3
- Tabla PLE 4-bit de Sergio Barrientos: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE-Table
- Motor xe-serve: https://github.com/SergiioB/xe-serve
- Código de empaquetado vllm-hf-int4-g16-xpu: https://github.com/SergiioB/vllm-hf-int4-g16-xpu
