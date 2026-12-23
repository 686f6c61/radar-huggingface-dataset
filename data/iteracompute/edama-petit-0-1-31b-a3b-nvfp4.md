# IteraCompute/edama-petit-0.1-31b-a3b-NVFP4

## Resumen

`edama-petit-0.1-31b-a3b-NVFP4` es una cuantizacion NVFP4 (formato `compressed-tensors`, perfil W4A16) del modelo base `third-intelligence/edama-petit-0.1-31b-a3b`, publicada por IteraCompute. El modelo original es un transformer hibrido de tipo `NemotronHForCausalLM` (`nemotron_h`) que intercala bloques Mamba-2, bloques MoE dispersos y bloques de atencion GQA, con 31B parametros totales y 3B activos por token (denominacion A3B).

El problema que resuelve esta variante es de despliegue: el checkpoint en BF16 ocupa 58,16 GiB (62,45 GB, 12 shards) y requiere una GPU de 80 GB (H100 o A100), mientras que la version NVFP4 reduce el artefacto a 17,46 GiB (18,74 GB, 4 shards, un 70,0% menos) y cabe en una unica GPU de 24 GB (RTX 4090 o L4) o de 32 GB (RTX 5090 / Blackwell).

Es relevante porque demuestra que un modelo hibrido Mamba-2 + MoE de 31B con contexto maximo de 262.144 tokens puede servirse en hardware consumer manteniendo en precision nativa los routers MoE, los expertos compartidos, el estado recurrente de Mamba-2, los LayerNorms, los embeddings y el `lm_head`. La licencia es Apache 2.0 y los idiomas declarados son japones e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida `nemotron_h` (`NemotronHForCausalLM`): 23 bloques Mamba-2, 23 bloques MoE dispersos y 6 bloques de atencion GQA, 52 capas en total |
| Parametros totales | 31B (denominacion 31b; recuento no verificado por el autor de la ficha) |
| Parametros activos | 3B (denominacion a3b; top-6 de 128 expertos enrutados mas 1 experto compartido) |
| Longitud de contexto | 262.144 tokens maximos en el modelo base; el ejemplo de despliegue con vLLM usa `--max-model-len 65536` |
| Tipos de cuantizacion | NVFP4 (`E2M1`, grupo 16, escala de bloque FP8 `E4M3` y escala global FP32), perfil W4A16; existe tambien una edicion MXFP4 |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (`nvfp4-pack-quantized`), 4 shards, 18,74 GB de repositorio |

Datos adicionales de la cuantizacion: 5.958 matrices lineales cuantizadas (15,93 GiB empaquetados) frente a 6.243 tensores en el modelo original; 1,52 GiB de pesos protegidos en precision nativa (23 routers `mixer.gate` con `e_score_correction_bias` en F32, 23 pares `shared_experts.{up,down}_proj`, parametros de Mamba-2 `A_log`/`D`/`conv1d`/`dt_bias`, `backbone.embeddings`, `lm_head` y 76 LayerNorms). SQNR medio de reconstruccion de pesos medido: 20,443 dB (minimo 20,42 dB, RMSE equivalente del 9,50%) sobre 18.159 tensores de salida.

## Arquitectura y entrenamiento

El modelo base es un hibrido de tres tipos de bloque intercalados a lo largo de 52 capas: 23 bloques Mamba-2 (modelo de espacio de estados con estado recurrente), 23 bloques de mezcla de expertos dispersos con 128 expertos enrutados, seleccion top-6 y un experto compartido, y 6 bloques de atencion con consultas agrupadas (32 cabezas Q y 2 cabezas KV). La dimension oculta es 2688, el vocabulario de 65.280 tokens y la longitud de contexto maxima de 262.144 tokens.

La cuantizacion se ha disenado de forma consciente de la arquitectura: los routers MoE y los expertos compartidos permanecen sin cuantizar para no introducir deriva en las decisiones de enrutamiento, el estado recurrente de Mamba-2 (`A_log`, `D`, `dt_bias`, `conv1d`, `mixer.norm`) se mantiene en BF16 nativo, y las proyecciones 2D grandes (`in_proj`/`out_proj` de 2688/4096 y las 5.888 proyecciones de expertos) se dividen de forma exacta por 16 y 32 para encajar en el grupo de cuantizacion. Los embeddings y el `lm_head` quedan tambien en `bfloat16`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y modo de razonamiento (etiquetas think en el modelo base, segun los tags `reasoning` y `conversational`).
- Razonamiento multi-paso y resolucion de tareas complejas gracias a la combinacion de estado recurrente Mamba-2 y expertos dispersos.
- Capacidad multilingue limitada a japones e ingles.
- Contexto largo de hasta 262.144 tokens en el modelo base, adecuado para documentos extensos y conversaciones multi-turno largas.
- Inferencia eficiente por token al activar solo 3B de parametros de los 31B totales.
- Compatibilidad con `vLLM` (version 0.8.5 o superior) y con `transformers` (4.51.0 o superior) mas `compressed-tensors`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Atencion al cliente automatizada en japones e ingles: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 262.144 tokens, manteniendo el historial completo sin truncar y con un coste de inferencia bajo al activar solo 3B parametros.
- Procesamiento de documentos extensos: analisis y resumen de contratos, informes o expedientes de decenas de miles de tokens en una sola pasada, aprovechando el contexto largo del modelo hibrido.
- Despliegue en infraestructura de gama media: servir el modelo en una unica RTX 4090 (24 GB) o L4 (24 GB) con vLLM, lo que permite ofrecer un modelo de 31B en entornos con presupuesto de GPU reducido.
- Asistentes de codigo y generacion tecnica en ingles: el modelo base esta etiquetado como orientado a razonamiento y conversacion, por lo que puede integrarse en asistentes de desarrollo para explicar codigo o generar fragmentos en ingles.
- Razonamiento multi-paso en pipelines de agentes: la combinacion de modo de razonamiento y contexto largo permite encadenar pasos intermedios en tareas de planificacion o analisis, siempre que se valide el soporte de tool calling en el modelo base.
- Experimentacion e investigacion en modelos hibridos Mamba-2 + MoE: la version NVFP4 facilita reproducir y evaluar el comportamiento de un modelo de 31B con solo 3B activos en una GPU consumer, algo inviable con el checkpoint BF16 de 58 GiB.
- Servicio de chat bilingue japones-ingles en produccion: la licencia Apache 2.0 permite uso comercial sin restricciones de atribucion mas alla de las habituales, y el formato NVFP4 reduce el coste de memoria por instancia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card declara una entrada para `edama-petit-0.1-31b-a3b-NVFP4` con la lista de resultados vacia.

El unico dato cuantitativo de calidad publicado es la fidelidad de la cuantizacion: SQNR medio de reconstruccion de pesos de 20,443 dB (minimo 20,42 dB, RMSE equivalente del 9,50%) medido sobre 18.159 tensores de salida frente al modelo base en `third-intelligence/edama-petit-0.1-31b-a3b@acb8d1a0`, con verificacion offline de integridad (SHA256SUMS y ausencia de NaN/Inf).

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto cuantizado ocupa 17,46 GiB (18,74 GB), por lo que el modelo cabe en una GPU de 24 GB con margen para la cache KV y el overhead del runtime. El checkpoint BF16 original requiere 58,16 GiB y una GPU de 80 GB.
- GPU recomendadas: RTX 4090 (24 GB) o L4 (24 GB) como minimo; RTX 5090 (32 GB) o GPU Blackwell para mayor margen y kernels nativos NVFP4. El modelo base en BF16 requiere H100 o A100 de 80 GB.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y RTX 5090 (32 GB). Los kernels Marlin de `compressed-tensors` dan soporte en Ampere, Ada, Hopper y Blackwell.
- Opciones de despliegue: `vLLM` (0.8.5 o superior) con `--dtype bfloat16`, `--max-model-len 65536` y `--gpu-memory-utilization 0.92`; `transformers` (4.51.0 o superior) con `compressed-tensors` para inferencia en Python. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El modelo activa 3B parametros por token, lo que reduce el coste computacional por token frente a un modelo denso de 31B, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y VRAM minima | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `IteraCompute/edama-petit-0.1-31b-a3b-NVFP4` | 31B totales, 3B activos | 262.144 tokens (modelo base) | NVFP4 W4A16, 17,46 GiB, 1x 24 GB | Apache 2.0 | Hugging Face, vLLM, transformers |
| `third-intelligence/edama-petit-0.1-31b-a3b` (BF16) | 31B totales, 3B activos | 262.144 tokens | BF16, 58,16 GiB, 1x 80 GB | Apache 2.0 | Hugging Face |
| `IteraCompute/edama-petit-0.1-31b-a3b-MXFP4` | 31B totales, 3B activos | 262.144 tokens (modelo base) | MXFP4, no disponible el tamano exacto | Apache 2.0 | Hugging Face |
| Otros modelos de 31B-A3B hibridos Mamba-2 + MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de modelos de terceros con arquitectura y tamano comparables. Frente al checkpoint BF16, la version NVFP4 reduce el espacio en disco un 70,0% y baja el requisito de GPU de 80 GB a 24 GB, a cambio de una perdida de fidelidad de pesos cuantificada en 20,44 dB de SQNR.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce error numerico en los pesos: el SQNR de reconstruccion de 20,44 dB (RMSE equivalente del 9,50%) implica que la calidad de generacion puede degradarse respecto al modelo base en tareas sensibles a la precision numerica. No se han publicado evaluaciones de calidad de salida tras la cuantizacion.
- El modelo solo declara soporte para japones e ingles; el rendimiento en castellano u otros idiomas no esta verificado y puede ser deficiente.
- El recuento de parametros de 31B no esta verificado por el autor de la ficha; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No hay resultados de benchmarks publicados, por lo que no es posible comparar su rendimiento con modelos alternativos ni validar las afirmaciones de capacidad de razonamiento.
- La cuantizacion esta pensada para kernels Marlin y Blackwell de `compressed-tensors`; el soporte en otros runtimes (llama.cpp, Ollama, TGI) no esta documentado y puede requerir conversion adicional.
- Riesgo de alucinacion: no hay datos especificos del modelo base en la informacion disponible; como en cualquier modelo generativo, debe validarse la salida en aplicaciones de produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios; no se identifican restricciones adicionales en la informacion disponible.
- El modelo es una cuantizacion de un modelo base de terceros; los cambios en el modelo base (`third-intelligence/edama-petit-0.1-31b-a3b`) no se reflejan automaticamente en esta variante.
- El ejemplo de despliegue con vLLM limita el contexto a 65.536 tokens, muy por debajo del maximo de 262.144 del modelo base; usar la ventana completa puede requerir mas VRAM de la estimada para el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/edama-petit-0.1-31b-a3b-NVFP4
- Modelo base: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- Edicion MXFP4: https://huggingface.co/IteraCompute/edama-petit-0.1-31b-a3b-MXFP4
- Coleccion de cuantizaciones NVFP4 y MXFP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Repositorio `compressed-tensors`: https://github.com/vllm-project/compressed-tensors
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/36_colab_edama_petit_0_1_31b_a3b_nvfp4_mxfp4.ipynb
