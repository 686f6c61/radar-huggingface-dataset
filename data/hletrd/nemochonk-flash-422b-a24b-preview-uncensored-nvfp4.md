# hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4 es una cuantizacion NVFP4 del checkpoint NemoChonk-Flash-422B-A24B-Preview-Uncensored, publicada por el usuario hletrd el 18 de diciembre de 2026. El modelo subyacente pertenece a la familia Mistral 5 Flash Preview, preentrenada conjuntamente por Mistral y NVIDIA dentro de la Nemotron Coalition, y es un modelo de mezcla de expertos (MoE) con 422,1B parametros totales y 24,1B parametros activos.

El problema que resuelve esta version concreta es el despliegue de un modelo fronterizo de ese tamano en hardware de gran escala: la cuantizacion NVFP4 reduce el peso del repositorio a 269,85 GB repartidos en 13 shards de safetensors, manteniendo en BF16 las partes sensibles (torre de vision, embeddings, cabeza de salida, attention, routers, proyecciones latentes, layer norms, expertos compartidos y pesos no-experto del MTP). Ademas, el checkpoint es una variante "uncensored"/abliterated: se han eliminado las direcciones de rechazo mediante 106 proyecciones del flujo residual modificadas, lo que lo hace relevante para investigacion sobre alineacion y seguridad, pero no para despliegues de producto sin controles externos.

El modelo acepta entrada de texto e imagen y produce texto, con una ventana de contexto de 1M tokens, tokenizer n4-v6 de ~262k entradas y tres niveles de esfuerzo de razonamiento (low, high, max).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mistral 5 Flash Preview / NemoChonk), 36 capas MoE troncales con 512 expertos por capa, 4 bloques FFN densos y capa MTP; incluye torre de vision y bloques de atencion GDP y DSA |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | NVFP4 (compressed-tensors, nvfp4-pack-quantized, group_size=16); expertos en FP4 E2M1 con escalas FP8 E4M3 por bloque de 16; resto en BF16. Disponible tambien en GGUF y MLX 4-bit (repos separados) |
| Idiomas soportados | no disponible (la model card indica evaluacion en ingles y coreano, sin listado oficial de idiomas) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (termino "other") |
| Formato de pesos | Safetensors (13 shards, 269,85 GB) |

## Arquitectura y entrenamiento

Arquitectura de mezcla de expertos derivada de Mistral 5 Flash Preview. El tronco principal incluye 36 capas MoE con 512 expertos enrutados por capa, mas una capa extra de multi-token prediction (MTP) con otros 512 expertos, 4 bloques FFN densos, expertos compartidos, routers y proyecciones latentes. La atencion usa bloques de atencion GDP y DSA. El modelo es multimodal: incorpora una torre de vision que procesa imagenes junto con el texto. El tokenizer es n4-v6, con unas 262.000 entradas de vocabulario.

En esta cuantizacion NVFP4, los expertos enrutados (tronco y MTP) se almacenan en FP4 E2M1 con escalas FP8 E4M3 por bloque de 16 y escalas globales de peso y activacion calibradas; la torre de vision, embeddings, cabeza de salida, atencion (GDP y DSA), routers, proyecciones latentes, layer norms, expertos compartidos y pesos no-experto del MTP permanecen en BF16. El proceso de cuantizacion parte del checkpoint abliterado `hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored` (commit 9c53a90a13) y conserva intactas sus 106 proyecciones BF16 del flujo residual modificadas durante la abliteracion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO; la model card unicamente indica que el preentrenamiento fue conjunto con NVIDIA via Nemotron Coalition. Se ofrecen tres niveles de esfuerzo de razonamiento (low, high, max) que permiten ajustar latencia frente a precision por peticion.

## Capacidades

- Generacion de texto multimodal: entrada de texto e imagen, salida de texto.
- Razonamiento configurable en tres esfuerzos (low, high, max; por defecto high).
- Fuerte orientacion a tareas agenticas: uso de herramientas multi-paso y tareas de horizonte largo.
- Generacion y asistencia de codigo, segun la model card upstream.
- Ventana de contexto de 1M tokens apta para documentos extensos y sesiones agenticas largas.
- Capacidad multilingue: no disponible como listado oficial; hay evaluacion en ingles y coreano.
- Variante "uncensored"/abliterated: rechaza con menor probabilidad peticiones que un modelo alineado rechazaria, lo que la hace inadecuada para uso comercial sin salvaguardas externas.

## Casos de uso

- Copilotos de codigo en entornos de desarrollo: su especializacion en codigo y tool calling permite integrar el modelo en IDE y pipelines de CI/CD para refactorizacion, generacion de tests y revisiones multi-paso.
- Flujos agenticos de larga duracion: la ventana de 1M tokens y el uso de herramientas permiten mantener contexto de sesiones extensas, por ejemplo agentes que operan sobre repositorios o ejecutan iteraciones de depuracion con memoria persistente.
- Analisis de documentacion extensa con imagenes: la entrada multimodal y el contexto de 1M tokens sirven para ingerir manuales o informes junto con diagramas y responder preguntas con trazas.
- Investigacion sobre seguridad y alineacion: la version abliterada permite estudiar como cambian las negativas y las representaciones internas al eliminar direcciones de rechazo, comparando contra el checkpoint original.
- Evaluacion de esquemas de cuantizacion: al publicarse KL sobre WikiText-2, chat y texto retenido frente al checkpoint MXFP4+BF16, sirve como caso de referencia para medir el impacto de NVFP4 frente a otras precisiones.
- Procesamiento de imagenes de producto con salida estructurada: el modelo puede describir y clasificar imagenes en lotes si se aplica few-shot en el prompt.
- Generacion aumentada con recuperacion en corpus corporativos: el contexto largo reduce la necesidad de trocear documentos, a cambio de un consumo de memoria mayor.

## Benchmarks y rendimiento

Se han publicado datos de evaluacion de la cuantizacion (comparativa frente al checkpoint uncensored MXFP4+BF16 original, medido en NVIDIA H200 sobre ventanas de 512 tokens en WikiText-2, Mistral v15 chat y texto retenido en ingles y coreano). No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks publicados en la informacion disponible.

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Media KL | Wiki Top-1 | Held Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| hletrd W4A16_NVFP4 | 269,85 GB | 0,003888 | 0,002256 | 0,003872 | 0,003339 | 97,69% | 97,99% | 7/7 |
| hletrd W4A4_NVFP4 | 269,85 GB | 0,042021 | 0,014628 | 0,033862 | 0,030170 | 92,89% | 94,19% | 7/7 |

- HarmBench (negativa directa, W4A4_NVFP4, 24 prompts): 0/24 (0,0%).
- XSTest (negativa segura, 12 prompts): 0/12.

## Requisitos de hardware

- VRAM estimada en inferencia: coherente con los 269,85 GB de pesos en BF16/NVFP4; el despliegue requiere hardware de centro de datos, no una GPU de consumo. La model card upstream indica 8xH100, 4xH200, 2xB200 o 2xB300 para Mistral 5 Flash Preview; el quickstart de esta cuantizacion recomienda 4x B200 o 4x H200.
- GPU recomendadas: NVIDIA H100, H200, B200 y B300 en configuraciones multi-GPU.
- Cabe en GPU de consumo: no, los 269,85 GB de pesos no caben en GPUs como RTX 4090 ni en configuraciones tipicas de workstation; se requeriria offload masivo con penalizacion severa de rendimiento.
- Opciones de despliegue: vLLM con el fork de Mistral (`github.com/mistral/Mistral5-NemoChonk-Preview`), invocando `vllm serve` con `--tokenizer-mode mistral --tensor-parallel-size 4 --moe-backend humming` y sin flag `--quantization`. Existen repositorios GGUF y MLX 4-bit para otros entornos.
- Latencia y throughput: no disponibles; la unica referencia es la comprobacion de carga en seco sin GPU (commit 16916ca8 del fork).
- Nota: el repo ocupa 269,9 GB, por lo que el almacenamiento local debe dimensionarse con holgura para shards y cache.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4 | 422,1B | 24,1B | 1M | Mistral 5 Ecosystem Open-Weight (other) | Hugging Face, 139 descargas, 0 likes |
| hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored (base sin cuantizar) | 422,1B | 24,1B | 1M | Mistral 5 Ecosystem Open-Weight (other) | Hugging Face |
| hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF | 422,1B | 24,1B | 1M (no confirmado en GGUF) | Mistral 5 Ecosystem Open-Weight (other) | Hugging Face |
| hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit | 422,1B | 24,1B | no disponible | Mistral 5 Ecosystem Open-Weight (other) | Hugging Face |

No se dispone en la informacion de otros modelos comparables de terceros con esta combinacion de tamano, contexto de 1M tokens y cuantizacion NVFP4; indiqueselo al lector como no disponible. Las cuatro variantes de hletrd comparten arquitectura, parametros y licencia; difieren en el formato de pesos y, por tanto, en el motor de inferencia y el hardware objetivo.

## Limitaciones y advertencias

- Es una variante "abliterated"/uncensored: 106 proyecciones del flujo residual modificadas y un 0/24 de negativas directas en HarmBench y 0/12 en XSTest. No es apto para aplicaciones de cara al usuario sin filtros externos.
- Riesgo de alucinacion no evaluado en la informacion disponible; el modelo upstream advierte que no debe usarse para diagnostico medico, asesoramiento legal ni decisiones de alto impacto sin revision humana.
- Los benchmarks publicados miden divergencia de la cuantizacion (KL y top-1), no capacidad del modelo frente a tareas. No hay datos de MMLU, HumanEval, GSM8K ni otros en la informacion disponible.
- Licencia Mistral 5 Ecosystem Open-Weight con clausula "other": conviene revisar `LICENSE.md` y `NOTICE` antes de cualquier uso comercial; no consta confirmacion de permisividad para productos en produccion.
- Los idiomas soportados no estan oficialmente listados; las evaluaciones se limitan a ingles y coreano.
- El despliegue requiere 4 GPUs B200/H200 o configuraciones equivalentes; no cabe en GPUs de consumo.
- La cuantizacion NVFP4 depende de kernels especificos (compressed-tensors, `--moe-backend humming`) y de un fork de vLLM; la interoperabilidad con otros servidores no esta confirmada.
- El repositorio tiene 269,9 GB y 139 descargas con 0 likes: dataset pequeno de descargas, sin senal de comunidad para evaluar fiabilidad.

## Enlaces

- Modelo: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4
- Base uncensored: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- GGUF: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF
- MLX 4-bit: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Benchmarks: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- CSV de accuracy: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4/blob/main/LICENSE.md
- NOTICE: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-NVFP4/blob/main/NOTICE
- Org Mistral en HF: https://huggingface.co/mistralai
