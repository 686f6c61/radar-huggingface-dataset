# IteraCompute/Qwen3.6-35B-A3B-NVFP4

## Resumen

IteraCompute/Qwen3.6-35B-A3B-NVFP4 es una cuantizacion en NVFP4 del modelo Qwen/Qwen3.6-35B-A3B, desarrollado por IteraCompute sobre el checkpoint base de Alibaba Qwen. Se trata de un modelo MoE multimodal de tipo image-text-to-text que combina una arquitectura hibrida con 40 capas (30 Gated DeltaNet y 10 de atencion completa), 256 expertos enrutados con 3B de parametros activos y un codificador de vision. El objetivo de esta version es reducir el peso del checkpoint de 66,97 GiB en BF16 a 23,84 GiB (-64,4%) para permitir su despliegue en una unica GPU de 32 GB (RTX 5090) o 48 GB (L40S).

La relevancia de esta ficha radica en que la cuantizacion no es homogenea: solo se cuantizan las 20.480 proyecciones FusedMoE a NVFP4 E2M1 con group_size=16, mientras que se preservan en BF16 nativo las capas de atencion y DeltaNet, los routers MoE, los expertos compartidos, el codificador de vision, los tensores de decodificacion especulativa mtp y los embeddings. El resultado es un checkpoint de 23,84 GiB con una fidelidad media de 20,459 dB de SQNR, disenado especificamente para hardware NVIDIA Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal hibrida con atencion DeltaNet y atencion completa (Qwen3_5MoeForConditionalGeneration) |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1, group_size=16) en proyecciones FusedMoE; BF16 nativo en modulos sensibles |
| Idiomas soportados | ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, 6 shards, 1.205 tensores) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura hibrida con 40 capas, de las cuales 30 son Gated DeltaNet y 10 son de atencion completa. Incluye 256 expertos enrutados en formato FusedMoE 3D con 3B de parametros activos, 164 tensores de expertos compartidos y gates, 40 routers MoE, 333 tensores del codificador de vision (model.visual.*) y 19 tensores de decodificacion especulativa (mtp.*). Esta combinacion de DeltaNet y atencion completa esta pensada para razonamiento de contexto largo y decodificacion eficiente.

El checkpoint cuantizado se construyo a partir del commit fijado 345d467b117d1fd5eda9b879a5988de9ae5f47a7 mediante cuantizacion en streaming. Solo las 20.480 proyecciones FusedMoE (16,88 GiB del checkpoint) se cuantizaron a NVFP4 E2M1 con group_size=16, escalas por bloque FP8-E4M3 y weight_global_scale en FP32. Los 6,96 GiB restantes corresponden a modulos preservados en BF16 nativo: capas DeltaNet y de atencion, routers, expertos compartidos, vision, mtp, embed_tokens y lm_head. El resultado es un SQNR medio de 20,459 dB (minimo 20,40 dB) y un RMSE de aproximadamente 9,48%. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal con entrada de imagen y texto (pipeline image-text-to-text).
- Razonamiento de multiples pasos y modo de pensamiento (etiquetas think en el modelo base, segun los tags del repositorio).
- Generacion de codigo, segun los tags reasoning y coding del modelo base.
- Soporte multilingue con enfasis en ingles y chino.
- Decodificacion especulativa mediante los tensores mtp preservados en BF16.
- Capacidades de vision a traves del codificador model.visual.* intacto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones con imagenes adjuntas (capturas, documentos, fotos de producto) gracias al codificador de vision preservado en BF16 y a la arquitectura MoE con 3B de parametros activos, que reduce el coste por token en despliegues con muchas peticiones concurrentes.
- Generacion de codigo asistida en IDE: los tags reasoning y coding del modelo base, junto con la decodificacion especulativa mtp, permiten integraciones de autocompletado y refactorizacion con latencia reducida en una unica RTX 5090.
- Analisis de documentos tecnicos con imagenes: la combinacion de contexto hibrido DeltaNet (30 capas) y atencion completa (10 capas) esta orientada a razonamiento de contexto largo, adecuada para extraer informacion de planos, diagramas o tablas escaneadas.
- Despliegue en edge o estacion de trabajo: al ocupar 23,84 GiB en safetensors, el checkpoint cabe en una RTX 5090 de 32 GB o una L40S de 48 GB, lo que permite ejecutar un MoE de 35B en hardware de gama profesional sin cluster.
- Investigacion en cuantizacion: el checkpoint incluye SHA256SUMS, quantization-run.json y scripts/validate_artifact.py, lo que facilita reproducir y auditar el proceso de cuantizacion NVFP4 para estudios comparativos frente a MXFP4.
- Prototipado de agentes multimodales con vLLM: al estar empaquetado para la libreria vllm con compressed-tensors, se puede levantar un servidor OpenAI-compatible y conectar herramientas externas en entornos de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento proporcionados son metricas de fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| Mean Linear SQNR | 20,459 dB |
| Min Linear SQNR | 20,40 dB |
| RMSE aproximado | 9,48% |
| Reduccion de peso vs BF16 | -64,4% (66,97 GiB a 23,84 GiB) |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 23,84 GiB en safetensors; con overhead de activaciones y cache KV, se recomienda una GPU de 32 GB o superior.
- GPU recomendadas: 1x RTX 5090 (32 GB) o 1x L40S (48 GB) segun la model card. El formato NVFP4 esta orientado a NVIDIA Blackwell (RTX 5090, PRO 6000, B200).
- Cabe en GPU consumer: si, en RTX 5090 de 32 GB. No se indica compatibilidad con GPUs consumer de generaciones anteriores.
- Opciones de despliegue: vLLM (libreria declarada en el repositorio), con soporte de compressed-tensors. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Alternativa para GPUs no Blackwell: el checkpoint hermano IteraCompute/Qwen3.6-35B-A3B-MXFP4 (22,90 GiB) soporta Blackwell, Hopper/Ampere con Marlin y AMD ROCm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peso en disco | SQNR | Licencia | Hardware objetivo |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.6-35B-A3B (BF16) | 35B totales, 3B activos | no disponible | 66,97 GiB | referencia | Apache-2.0 | 1x 80 GB A100/H100 o 2x 48 GB |
| IteraCompute/Qwen3.6-35B-A3B-NVFP4 | 35B totales, 3B activos | no disponible | 23,84 GiB | 20,459 dB | Apache-2.0 | 1x RTX 5090 32 GB / L40S 48 GB |
| IteraCompute/Qwen3.6-35B-A3B-MXFP4 | 35B totales, 3B activos | no disponible | 22,90 GiB | 18,996 dB | Apache-2.0 | RTX 5090, Marlin, AMD ROCm |

La diferencia clave entre NVFP4 y MXFP4 es la fidelidad frente a la portabilidad: NVFP4 usa group_size=16 con escalas FP8-E4M3 y logra mayor SQNR, mientras que MXFP4 usa group_size=32 con escalas E8M0 y ofrece compatibilidad con mas fabricantes de GPU.

## Limitaciones y advertencias

- La cuantizacion NVFP4 E2M1 introduce un RMSE aproximado del 9,48% en las proyecciones MoE; aunque los modulos sensibles se preservan en BF16, puede haber degradacion en tareas que dependan de precision numerica fina en los expertos.
- El formato NVFP4 esta disenado para NVIDIA Blackwell; en GPUs Hopper o Ampere no se garantiza el rendimiento ni el soporte nativo, y se recomienda el checkpoint MXFP4 hermano.
- No se han publicado resultados de benchmarks del modelo base ni del cuantizado en la informacion disponible, por lo que no se puede cuantificar la perdida de calidad en tareas concretas.
- La longitud de contexto no esta documentada en la informacion proporcionada.
- El soporte de tool calling y de agentes no esta confirmado en la model card.
- El modelo base esta orientado principalmente a ingles y chino; el rendimiento en otros idiomas, incluido el espanol, no esta documentado.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen3.6-35B-A3B.
- El recuento de descargas (45) y likes (0) indica un checkpoint reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen3.6-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Checkpoint hermano MXFP4: https://huggingface.co/IteraCompute/Qwen3.6-35B-A3B-MXFP4
- Coleccion de modelos FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
