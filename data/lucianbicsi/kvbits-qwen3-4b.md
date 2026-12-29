# lucianbicsi/kvbits-qwen3-4b

## Resumen

KVBits Qwen3-4B es un códec de caché KV preentrenado y autocontenido que comprime la caché de atención de Qwen/Qwen3-4B a 2.048 bytes por token en `int4` (frente a los 147.456 bytes por token en `bf16`), lo que supone una compresión bruta de 72x y una reducción de huella total de 56x con 32k de contexto. Lo desarrolla Lucian Bicsi (organización hashgrid-labs) y se publica como modelo independiente de 0,5 GB en el Hub, con el artículo "The 2KB Token: Attending Directly to a Shared Cross-Layer KV Cache" (arXiv:2612.40502).

El problema que resuelve es el cuello de botella de memoria de la caché KV en inferencia de contexto largo: en lugar de recomprimir o descartar tokens, el códec almacena una única representación compartida entre las 36 capas y la atención lee directamente esos códigos `int4` sin materializarlos de vuelta a `bf16`. Es relevante porque mantiene el 99,30% del rendimiento medio de LongBench en 8 tareas respecto a `bf16` exacto, con un 100% en NIAH a 32k, y permite servir lotes de 169 peticiones a 32k en una sola GPU L4 de 24 GB que con `bf16` se queda sin memoria a partir de lote 3.

Los pesos del modelo base permanecen 100% congelados: solo se entrena el códec, en unas 4-6 horas sobre una NVIDIA L4 de 24 GB mediante destilación propia con reparación KL en 3.600 pasos. No es un modelo nuevo, sino un componente de inferencia que se enchufa en `transformers` sin parchear el modelo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Códec de caché KV `int4` plegado entre capas sobre Transformer decoder Qwen3-4B (36 capas); códec compartido global + sector cíclico en anillo |
| Parametros totales | 4B en el modelo base Qwen/Qwen3-4B (pesos congelados); el códec suma un checkpoint de 453,8 MB |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens soportados en el ejemplo de referencia; compresión 56x de huella a 32k |
| Tipos de cuantizacion | `int4` de 16 niveles impares ({-15, ..., 15}) con ancho de código `r = 4096`; 2.048 bytes/token; compatible con SnapKV al 50% (1.024 bytes/token) |
| Idiomas soportados | No disponible |
| Licencia | MIT + NO CLAUDE (MITNC-1.0), etiquetada como `other` en el Hub |
| Formato de pesos | Checkpoint `.pt` (`kvbits_qwen3-4b_sector1536_r4096_folded.pt`, 453,8 MB); el modelo base en safetensors en Qwen/Qwen3-4B |

Geometría del códec: `r = 4096` coordenadas `int4` totales; cada una de las 36 capas lee solo `r_layer = 1536` (`g = 256` globales compartidas + 1.280 de sector local cíclico). Ventana exacta: `sinks = 4`, `window = 128`, `block = 16`.

## Arquitectura y entrenamiento

KVBits sustituye la caché KV convencional por un códec `int4` compartido entre capas con estructura de sector cíclico tipo anillo. La atención decodifica en Triton directamente sobre los códigos `int4` de 2 KB por token sin descomprimir claves ni valores a `bf16` ("zero-materialization"), y el reparto global + sector cíclico reduce el tráfico HBM por capa 2,67x respecto a `bf16`. El mecanismo exacto mantiene `sinks = 4` tokens y una ventana local de 128 tokens en precisión exacta, con bloques de 16.

El entrenamiento es offline y solo afecta al códec: los pesos de Qwen3-4B están congelados al 100%. El proceso consiste en 3.600 pasos de destilación propia con reparación KL ("self-distilled KL healing") durante unas 4-6 horas en una única GPU NVIDIA L4 de 24 GB. La model card no detalla la composición del dataset de calibración ni el número de tokens usados, por lo que esos datos se consideran no disponibles.

Integración: la librería `kvbits` expone `kvbits.register_attention()`, `kvbits.Codec.from_pretrained()` y `kvbits.KVBitsCache(codec, max_len=32768)`, que se pasan como `past_key_values` a `model.generate()` de `transformers` con `attn_implementation="kvbits"`. También hay una CLI `kvbits generate --model ... --codec ...`.

## Capacidades

- Generación de texto autoregresiva con contexto largo (hasta 32k tokens en el ejemplo documentado) heredando las capacidades de Qwen/Qwen3-4B.
- Compresión de caché KV a 2.048 bytes/token con 72x de compresión bruta y 56x de huella total a 32k.
- Decodificación en Triton sin materialización de claves y valores a `bf16`, con soporte de CUDA Graph en el benchmark de throughput.
- Reducción de tráfico HBM por capa 2,67x por debajo de `bf16` gracias al reparto global + sector cíclico de 1.536 coordenadas `int4` por capa.
- Combinación con SnapKV al 50% para llegar a 1.024 bytes/token (144x de compresión) con 99,37% de la media `bf16` en LongBench.
- Integración directa con `transformers` mediante `attn_implementation="kvbits"` y `KVBitsCache` como `past_key_values`.
- Uso con procesamiento de lotes grandes: hasta lote 169 a 32k en una L4 de 24 GB (5,41M tokens en caché).
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento propias distintas de las del modelo base; no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada sobre documentos largos: con 32.768 tokens de ventana y 2 KB por token, un único servidor L4 puede mantener cientos de conversaciones multi-turno abiertas simultáneamente (lote 169 medido a 32k) donde `bf16` se queda sin memoria a partir de lote 3.
- Analítica sobre repositorios y contratos extensos: ingestión de 32k tokens por petición con solo 56 MB de caché KV por secuencia, apto para resumen y extracción sobre corpus legales o técnicos con memoria limitada a 24 GB.
- Servicio de inferencia de alto rendimiento con vLLM o backend propio: con CUDA Graph y codificación incluida, KVBits pasa de 18,6 a 20,8 tok/s en lote 1 y de 33,0 a 43,7 tok/s en lote 3, lo que permite cumplir SLA por petición con una sola tarjeta.
- Evaluación de modelos de contexto largo: el códec permite reproducir configuraciones de 32k en hardware consumer, con 85,0% en RULER y 100% en NIAH, útil para validar prompts largos sin clústeres A100/H100.
- Prototipado de sistemas RAG con ventanas amplias: al mantener el 99,30% del rendimiento LongBench de `bf16`, se puede experimentar con chunks de mayor tamaño y más documentos recuperados sin caer en la degradación típica de StreamingLLM (70,1%).
- Despliegue en demanda de Qwen3-4B a 32k: la compresión 72x reduce la memoria de la caché de 147 KB/token a 2 KB/token, permitiendo 1.024 peticiones simultáneas a 32k con 34,05M tokens en caché a 583 tok/s sobre una tarjeta de 96 GiB Blackwell, según la model card.
- Combinación con SnapKV al 50% para entornos aún más restringidos: el resultado de 1.024 bytes/token (144x de compresión) mantiene 56,95 en la media de 8 tareas de LongBench (99,37% de `bf16`), adecuado para despliegues de bajo presupuesto de VRAM.

## Benchmarks y rendimiento

Long-context (Qwen/Qwen3-4B, única NVIDIA L4 de 24 GB):

| Método | Caché / token | Media LongBench 8 tareas (% `bf16`) | RULER 32k |
| :--- | :---: | :---: | :---: |
| `bf16` exacto | 147.456 B (1x) | 57,31 (100%) | 87,5% |
| StreamingLLM (4+444) | 2.064 B (71x) | 40,19 (70,1%) | — |
| SnapKV (448 tok, ortogonal) | 2.064 B (71x) | 54,87 (95,7%) | — |
| KIVI-2 (`g=32, W=128`) | 27.648 B (5,3x) | 56,62 (98,8%) | — |
| **KVBits (2 KB/tok)** | **2.048 B (72x)** | **56,91 (99,30%)** | **85,0% (100% NIAH)** |
| **KVBits + SnapKV (50%)** | **1.024 B (144x)** | **56,95 (99,37%)** | — |

Throughput en servicio por lotes a 32k (CUDA Graph, incluyendo codificación, L4 de 24 GB):

| Batch | `bf16` exacto FlashDecoding | KVBits (2 KB/tok) |
| :---: | :--- | :--- |
| B = 1 | 18,6 tok/s | 20,8 tok/s (1,12x) |
| B = 3 | 33,0 tok/s (22,31 GB, máximo antes de OOM) | 43,7 tok/s (1,32x) |
| B = 96 | OOM | 97,9 tok/s (16,83 GB, 2,96x de pico) |
| B = 169 | OOM | 95,9 tok/s (23,02 GB, 5,41M tokens en caché, 56,3x de lote) |

Sobre 96 GiB de memoria Blackwell se reporta B = 1.064 con 34,05M tokens de caché a 583,0 tok/s.

## Requisitos de hardware

- VRAM del modelo base: Qwen3-4B en `bf16` ocupa aproximadamente 8 GB de pesos; el códec añade un checkpoint de 453,8 MB, por lo que cabe en una GPU consumer de 24 GB (RTX 4090, RTX 5090) y en tarjetas profesionales como L4 de 24 GB, A10G de 24 GB, A100 o H100.
- Caché KV: 2.048 bytes por token. Para 32k tokens son unos 67 MB por secuencia, frente a unos 4,8 GB de `bf16`; con SnapKV al 50% baja a unos 34 MB por secuencia.
- GPU recomendadas: el benchmark principal se ha ejecutado en una sola NVIDIA L4 de 24 GB; sobre 96 GiB Blackwell se reporta lote 1.064 a 32k con 583 tok/s. No se proporcionan medidas específicas para RTX 4090, A100 ni H100.
- Cabe en GPU consumer: sí, con los pesos de Qwen3-4B en `bf16` (unos 8 GB) más la caché comprimida; no se documentan pruebas concretas en hardware consumer.
- Opciones de despliegue: librería `kvbits` instalable desde `pip install git+https://github.com/hashgrid-labs/kvbits.git`, integración con `transformers` mediante `attn_implementation="kvbits"` y `kvbits.KVBitsCache`, y CLI `kvbits generate`. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: en L4 de 24 GB a 32k con CUDA Graph, 20,8 tok/s en lote 1, 43,7 tok/s en lote 3 y 97,9 tok/s en lote 96 con 16,83 GB de pico; el modelo requirió una sola GPU L4 de 24 GB para entrenar 3.600 pasos en 4-6 horas. No hay datos de latencia por token más allá del throughput agregado.

## Comparativa con modelos similares

| Método | Tipo | Caché / token | LongBench (% `bf16`) | RULER 32k | Licencia | Disponibilidad |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| KVBits (este códec) | Códec `int4` compartido entre capas, decodificación directa en Triton | 2.048 B (72x) | 56,91 (99,30%) | 85,0% | MITNC-1.0 | Hub de Hugging Face (`lucianbicsi/kvbits-qwen3-4b`) y GitHub `hashgrid-labs/kvbits` |
| StreamingLLM (4+444) | Desalojo con tokens sink + ventana local | 2.064 B (71x) | 40,19 (70,1%) | — | No disponible | No disponible como modelo en esta información |
| SnapKV (448 tok, ortogonal) | Selección de tokens por atención | 2.064 B (71x) | 54,87 (95,7%) | — | No disponible | No disponible como modelo en esta información |
| KIVI-2 (`g=32, W=128`) | Cuantización KV asimétrica por grupos (`k` en `int2`, `v` en `int4`) | 27.648 B (5,3x) | 56,62 (98,8%) | — | No disponible | No disponible como modelo en esta información |

El punto clave de la comparativa es la relación compresión/calidad: KVBits vence a KIVI-2 en compresión (72x frente a 5,3x) y también en calidad media de LongBench (56,91 frente a 56,62), a costa de implementar un códec entrenado específicamente para la geometría de Qwen3-4B. Frente a StreamingLLM y SnapKV, con caché del mismo orden (unos 2 KB/token), la ganancia en precisión es de 16,7 y 2,0 puntos absolutos respectivamente.

## Limitaciones y advertencias

- El códec está acoplado a Qwen/Qwen3-4B (`sector1536_r4096_folded`); la model card no documenta compatibilidad con otros modelos ni con otras longitudes de contexto distintas de las 32k citadas.
- La evaluación pública se limita a 8 tareas de LongBench y a RULER 32k (NIAH al 100%); el comportamiento de generación libre en contextos cortos no se reporta con métricas detalladas.
- La licencia MITNC-1.0 incluye la cláusula "NO CLAUDE", que añade una restricción específica al uso permitido distinta del MIT estándar; hay que revisar `LICENSE` antes de adoptarla en producción comercial. La licencia del modelo base Qwen3-4B debe cumplirse adicionalmente.
- Riesgo de alucinación: el códec mantiene el 99,30% de `bf16`, por lo que las pérdidas de calidad son pequeñas, pero cualquier degradación se suma a las limitaciones del modelo base Qwen3-4B en tareas de hecho y razonamiento.
- Idiomas soportados: no declarados en la model card; la calidad multilingüe depende de la del Qwen3-4B subyacente y no se ha evaluado por separado.
- Sesgos: no se documenta ningún análisis de sesgos ni de datos de calibración del códec; se desconocen los sesgos específicos derivados del proceso de destilación.
- Requiere instalación de la librería `kvbits` (instalación desde git, no desde PyPI en el momento de publicar) y de Triton; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Los benchmarks numéricos se han medido en una GPU NVIDIA L4 de 24 GB y, para lotes grandes, en memoria de 96 GiB Blackwell; las cifras de throughput pueden variar significativamente en otro hardware.
- El repositorio tiene un tamaño de 0,5 GB, con descargas y "likes" muy bajos; el ecosistema de herramientas (CLI, librería) está en fase temprana y su mantenimiento es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucianbicsi/kvbits-qwen3-4b
- Artículo en arXiv: https://arxiv.org/abs/2612.40502
- Página del artículo en Hugging Face Papers: https://huggingface.co/papers/2612.40502
- Repositorio de código: https://github.com/hashgrid-labs/kvbits
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
