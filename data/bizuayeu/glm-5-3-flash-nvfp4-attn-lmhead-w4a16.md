# Bizuayeu/GLM-5.3-Flash-NVFP4-attn-lmhead-W4A16

## Resumen

GLM-5.3-Flash-NVFP4-attn-lmhead-W4A16, publicado por el usuario Bizuayeu bajo el nombre corto "NVFP4 BIZ AXL", es un checkpoint derivado del modelo multimodal `nvidia/GLM-5.3-Flash-NVFP4`, que a su vez procede del modelo upstream `zai-org/GLM-5.3-Flash` de Z.AI. La modificacion consiste en recomprimir a W4A16 NVFP4 las proyecciones de atencion y la cabeza de lenguaje (`lm_head`), que NVIDIA distribuye en BF16, manteniendo el resto de tensores byte a byte identicos al checkpoint de origen. El objetivo es reducir el peso cargado por rank y acelerar la decodificacion en sistemas GB10 (clase DGX Spark) servidos con vLLM.

El modelo es un transformer MoE multimodal con 321.254.611.806 parametros totales, torre de vision y arquitectura hibrida que combina 34 capas de atencion lineal KDA con 11 capas MLA. El checkpoint ocupa 194,9 GB repartidos en 18 shards de safetensors y esta pensado para despliegues multi-host con tensor parallelism (TP=2 o TP=3) sobre enlaces QSFP/RoCE.

Su relevancia es practica: segun el autor, la decodificacion rinde aproximadamente 1,4 veces la del checkpoint fuente a la misma profundidad de draft, el prefill es un 2% mas rapido y se cargan unos 4,4 GiB menos por rank, lo que permite servir dos secuencias activas con 6 GiB de KV por rank. No obstante, no es una cuantizacion sin perdida: la NLL con teacher forcing empeora entre un 1% y un 6% en varios corpus de prueba, por lo que el autor desaconseja su uso en tareas de codigo o tool use donde se exija fidelidad exacta a los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 34 capas de atencion lineal KDA + 11 capas MLA, con torre de vision y capa MTP de draft |
| Parametros totales | 321.254.611.806 |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens con entrada de imagen (probado); 1.048.576 tokens en despliegue TP=3 con `max_model_len` 1.048.576 |
| Tipos de cuantizacion | NVFP4 W4A16 grupo 16 sin datos de calibracion en atencion y `lm_head`; expertos enrutados en NVFP4 de NVIDIA; resto en BF16 |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | MIT (se preservan los terminos de la model card de NVIDIA y la licencia upstream de Z.AI) |
| Formato de pesos | safetensors (18 shards, 195 GB / 182 GiB), con `config.json` y `hf_quant_config.json` |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Z.AI con dos mecanismos de atencion conviviendo: 34 capas de atencion lineal KDA (Kimi-style linear attention, segun la nomenclatura de los modulos `kda.py`) y 11 capas de atencion latente MLA. Incluye una torre de vision para entrada image-text-to-text, expertos compartidos y enrutados, un indexer de atencion dispersa y una capa MTP (multi-token prediction) que se emplea como draft para decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset en la informacion proporcionada.

El trabajo de este repositorio no es un reentrenamiento sino una recuantizacion determinista: las proyecciones KDA (`q_proj`, `k_proj`, `v_proj`, `b_proj`, `f_a_proj`, `g_a_proj`, `f_b_proj`, `g_b_proj`, `o_proj`), las proyecciones MLA (`q_a_proj`, `kv_a_proj_with_mqa`, `q_b_proj`, `kv_b_proj`, `o_proj`) y el indexer `wq_b`, junto con `lm_head`, se recomprimen a NVFP4 W4A16 con grupo 16 sin calibracion. Se dejan intactos los expertos enrutados (NVFP4 de NVIDIA), el router, las normas, los embeddings, los expertos compartidos, la torre de vision, el indexer `wk`/`weights_proj` y la capa MTP de draft. La conversion se realizo con `requant/requant.py` del repositorio `tenhkspark/glm53-flash-nvfp4-2node` (Apache-2.0), extendido localmente para incluir `lm_head`, y tardo unos 5,5 minutos en una sola GB10 en CPU. El checkpoint declara la proyeccion de entrada KDA como `q_proj`/`k_proj`/`v_proj` mas un `in_proj_bfg_a` fusionado, en lugar del `in_proj_qkvbfg_a` de vLLM, lo que obliga a aplicar dos overlays de codigo (`kda-quant-split.py` y `mla-quant-split.py`) sobre la revision fijada de vLLM `385dce36`.

## Capacidades

- Generacion de texto y prosa, con enfasis declarado en texto en japones.
- Razonamiento multimodal image-text-to-text gracias a la torre de vision conservada en BF16.
- Procesamiento de contextos muy largos: probado con prompts de 1.038.423 tokens frente a un `max_model_len` de 1.048.576.
- Decodificacion especulativa mediante la capa MTP de draft (profundidad 3 en las pruebas del autor).
- Servicio multi-secuencia: dos secuencias activas con 6 GiB de KV por rank en TP=2.
- Soporte de tool calling y function calling heredado del modelo base, aunque el autor desaconseja su uso en este checkpoint por la perdida de fidelidad de pesos.
- Capacidades multilingues limitadas a japones e ingles segun los metadatos declarados.
- No se documentan capacidades de audio en la informacion disponible.

## Casos de uso

- Generacion de prosa en japones a gran escala: el autor lo orienta explicitamente a trabajo serial con mucha decodificacion, donde la mejora de ~1,4x en decode frente al checkpoint fuente reduce el tiempo total de lotes largos de texto.
- Servicio de dos conversaciones simultaneas en un nodo GB10: con 6 GiB de KV por rank y hasta ~200K tokens por secuencia, encaja en escenarios de asistencia conversacional de contexto largo en hardware de clase workstation.
- Analisis de documentos largos con imagen: la ventana de 256K con entrada de imagen permite procesar informes escaneados o presentaciones junto con su transcripcion en una sola pasada.
- Procesamiento por lotes de corpus japoneses: la reduccion de 4,4 GiB por rank libera memoria para aumentar el tamano de lote o mantener mas secuencias en vuelo en despliegues TP=2.
- Despliegue en cluster pequeno de tres GB10: el autor reporta 63,69 GiB por rank a TP=3 y throughput de 51,00 / 30,10 / 39,48 tok/s en counting, prosa y codigo, adecuado para laboratorios con nodos DGX Spark en anillo QSFP.
- Prototipado de pipelines multimodales en vLLM: al mantener la interfaz `image-text-to-text` y el tokenizer y chat template del modelo fuente, sirve para validar integraciones antes de pasar al checkpoint completo en BF16.
- Evaluacion comparativa de cuantizacion: util como referencia para medir el impacto de W4A16 en atencion y `lm_head` frente al checkpoint de NVIDIA en tareas de generacion libre.

## Benchmarks y rendimiento

| Metrica | Resultado reportado |
|---|---|
| Decode vs. checkpoint fuente (TP=2, misma profundidad de draft) | ~1,4x |
| Prefill vs. checkpoint fuente (TP=2) | +2% |
| Memoria cargada por rank (TP=2) | ~4,4 GiB menos que la fuente |
| Throughput TP=3, counting | 51,00 tok/s |
| Throughput TP=3, prosa | 30,10 tok/s |
| Throughput TP=3, codigo | 39,48 tok/s |
| Memoria por rank a TP=3 | 63,69 GiB |
| Prompt maximo respondido | 1.038.423 tokens (`max_model_len` 1.048.576) |
| NLL teacher forcing vs. fuente (corpus 1.x) | 1-6% superior en tres de cuatro corpus |
| NLL teacher forcing vs. fuente (corpus 2.x) | superior en los cuatro corpus |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 194,9 GB; a TP=2 se cargan aproximadamente 4,4 GiB menos por rank que el checkpoint fuente, y a TP=3 el autor mide 63,69 GiB por rank.
- GPU recomendadas: sistemas GB10 (clase DGX Spark, p. ej. MSI EdgeXpert) en configuracion multi-host; no se documenta soporte en A100, H100 ni RTX 4090.
- No cabe en GPU de consumo individual: el tamano del checkpoint exige al menos dos nodos GB10 con TP=2 sobre QSFP/RoCE.
- Opciones de despliegue: vLLM en la revision `385dce36` con los overlays `kda-quant-split.py` y `mla-quant-split.py`, kernels Marlin W4A16 y la pila GLM-5.3-Flash BIZ 1.x; la linea 2.x (TensorFold) desde 2.4.0 tambien acepta estos pesos, una secuencia a la vez; la linea 3.x no los ha aceptado.
- Latencia y throughput: decodificacion ~1,4x la del checkpoint fuente a TP=2; a TP=3, 51,00 / 30,10 / 39,48 tok/s en counting, prosa y codigo respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-NVFP4-attn-lmhead-W4A16 (este) | 321,3B | 256K con imagen; 1.048.576 en TP=3 | NVFP4 W4A16 en atencion y `lm_head`, expertos NVFP4 | MIT | Hugging Face, 39 descargas |
| nvidia/GLM-5.3-Flash-NVFP4 | no disponible | no disponible | NVFP4 de NVIDIA, atencion y `lm_head` en BF16 | no disponible | Hugging Face (checkpoint fuente) |
| zai-org/GLM-5.3-Flash | no disponible | no disponible | BF16 (upstream) | MIT | Hugging Face (modelo original de Z.AI) |

La comparativa se limita a la cadena de derivacion del propio modelo, ya que la informacion proporcionada no incluye datos de rendimiento de alternativas de otros fabricantes con el mismo tamano o tarea.

## Limitaciones y advertencias

- No es una cuantizacion sin perdida: la NLL con teacher forcing es entre un 1% y un 6% superior a la del checkpoint fuente en tres de los cuatro corpus de la linea 1.x y superior en los cuatro de la linea 2.x.
- El autor desaconseja explicitamente su uso en tareas de codigo y tool use donde los pesos fijados deban coincidir exactamente.
- Requiere dos overlays de codigo sobre una revision concreta de vLLM (`385dce36`); un par de overlays desajustado falla al cargar, lo que complica la reproducibilidad.
- La linea 3.x de la pila de servicio (TensorFold nativo) no acepta estos pesos, y la 2.x solo los sirve de una secuencia en una.
- Idiomas declarados limitados a japones e ingles; no se documenta soporte de castellano.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas en la informacion disponible, mas alla de la degradacion de NLL mencionada.
- El checkpoint no es una release de NVIDIA ni de Z.AI; la licencia MIT se preserva junto con los terminos de la model card de NVIDIA y la licencia upstream de Z.AI, que deben revisarse antes de uso comercial.
- El despliegue exige hardware GB10 multi-host; no hay evidencia de funcionamiento en GPUs convencionales.

## Enlaces

- Hugging Face: https://huggingface.co/Bizuayeu/GLM-5.3-Flash-NVFP4-attn-lmhead-W4A16
- Modelo base: https://huggingface.co/nvidia/GLM-5.3-Flash-NVFP4
- Repositorio de la pila de servicio: https://github.com/Bizuayeu/GLM-5.3-Flash-DGX-Sparks-BIZ
- Perfil de ejemplo AXL: https://github.com/Bizuayeu/GLM-5.3-Flash-DGX-Sparks-BIZ/blob/main/v1/examples/server.axl.example.toml
- Overlays: https://github.com/Bizuayeu/GLM-5.3-Flash-DGX-Sparks-BIZ/tree/main/v1/overlays
- Resultados medidos de la linea 2.x: https://github.com/Bizuayeu/GLM-5.3-Flash-DGX-Sparks-BIZ/blob/main/v2/README.md#measured-on-the-release
- Script de recuantizacion: https://github.com/tenhkspark/glm53-flash-nvfp4-2node
