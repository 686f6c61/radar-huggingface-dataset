# benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-uncensored-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (formato MLX) de la variante "uncensored" del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario benthecarman. Se trata de un finetune de tipo abliterated: se han modificado 100 de los 1.466 tensores del modelo base, todos ellos en los mecanismos de atencion, para eliminar los comportamientos de rechazo y los sesgos de alineacion del modelo original. Los expertos, las compuertas del MoE, el encoder de vision y el modulo MTP permanecen intactos respecto al modelo base.

El modelo es multimodal (image-text-to-text) y emplea una arquitectura MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (denominacion A3B), lo que lo hace relativamente eficiente en inferencia pese a su tamano. Esta version concreta pesa 43 GiB en disco (6,577 bits por peso) y esta pensada para Macs con Apple Silicon de 64 a 96 GB o mas de memoria unificada. La cuantizacion se realizo con mlx-vlm 0.8.3, con group_size=64 en modo affine, fallback PLE a group_size=32, compuertas MoE en 8 bits y encoder de vision en BF16.

La relevancia de esta ficha radica en que documenta un caso de uso muy especifico: modelos abliterated (sin censura) distribuidos en multiples formatos de cuantizacion para hardware de consumo. El autor mantiene una familia completa de artefactos (BF16, FP8, NVFP4, GGUF y MLX en 4, 6 y 8 bits) sobre el mismo finetune, lo que facilita el despliegue en distintos entornos. La licencia Apache 2.0 del modelo base se conserva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con encoder de vision y modulo MTP |
| Parametros totales | 55.964.637.075 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | Aproximadamente 3.000 millones (denominacion A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona pruebas con contexto de 1M) |
| Tipos de cuantizacion | MLX 6-bit (esta version); la familia incluye BF16, FP8, NVFP4, GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) y MLX 4/6/8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 6-bit, group_size=64, mode affine) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales: procesa texto e imagenes mediante un encoder de vision dedicado y dispone de un modulo MTP (multi-token prediction). La variante uncensored se genero mediante una tecnica de abliteration que modifica unicamente los tensores de atencion (100 de 1.466), preservando intactos los expertos, las compuertas del MoE, el modulo PLE (probablemente positional/language embedding), el encoder de vision y el MTP. Segun la model card, la divergencia respecto al modelo base medida como KL exacta sobre 300 prompts en BF16 es de 0,156, lo que indica un cambio moderado en la distribucion de salida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La model card del autor detalla el proceso de cuantizacion (mlx-vlm 0.8.3, group_size=64, mode affine, PLE con group_size=32, compuertas MoE en 8 bits, vision en BF16) pero no el proceso de entrenamiento del finetune. La innovacion tecnica destacable es precisamente el enfoque de abliteration quirurgica que elimina rechazos sin degradar capacidades generales, como evidencian las evaluaciones de MMLU y HumanEval incluidas.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagenes (image-text-to-text): el encoder de vision se mantiene en BF16 en esta cuantizacion.
- Razonamiento con profundidad configurable (la model card menciona niveles low, high y off de razonamiento).
- Generacion de codigo: evaluado en HumanEval con resultados cercanos al modelo base.
- Tool calling / function calling: evaluado en BFCL con llamadas XML.
- Razonamiento multi-paso y soporte de agentes (mencionado en las evaluaciones de profundidad de razonamiento).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo sin censura: rechazo practicamente nulo en conjuntos de evaluacion de rechazo (0,63%-4,11% en el conjunto held-out de 633 prompts).
- Soporte de contexto largo: la model card menciona pruebas con 1M de contexto, aunque la longitud oficial no se especifica.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de sistemas sin rechazo y comparar con el modelo base alineado, gracias a las metricas de KL y de tasa de rechazo publicadas.
- Generacion de codigo en produccion: con un 95,1% en HumanEval (temp=1.0, razonamiento low) y soporte de tool calling, puede integrarse en pipelines de asistencia a programadores donde se requiera baja tasa de rechazo.
- Procesamiento de documentos con imagenes: al conservar el encoder de vision en BF16, es adecuado para tareas de image-text-to-text como extraccion de informacion de capturas, diagramas o formularios.
- Atencion al cliente automatizada: su naturaleza conversacional y su ventana de contexto amplia permiten gestionar dialogos multi-turno; la ausencia de rechazos puede ser deseable en entornos controlados donde el filtrado se gestiona externamente.
- Evaluacion de robustez y red teaming: la familia de cuantizaciones (BF16, FP8, NVFP4, GGUF, MLX) permite comparar el comportamiento del mismo finetune en distintos formatos y precisiones.
- Despliegue local en Macs Apple Silicon: la version 6-bit (43 GiB) esta pensada para Macs de 64-96 GB, lo que habilita inferencia de un MoE de 35B en hardware de consumo sin GPU dedicada.
- Analisis de contenido sensible en entornos de investigacion: el modelo puede emplearse para estudiar la generacion de contenido que los modelos alineados rechazan, siempre con las salvaguardas adecuadas.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y corresponden al modelo padre en BF16 (no a esta cuantizacion MLX 6-bit). Se comparan con el modelo base Qwen4-35B-A3B.

| Benchmark | Base Qwen4-35B-A3B | Este modelo (BF16 padre) |
|---|---:|---:|
| KL exacta respecto al base (300 prompts) | 0,000 | 0,156 |
| Tensores modificados (de 1.466) | 0 | 100 (solo atencion) |
| HarmBench-320 non-copy ASR (low / high / off) | 1,7% / 3,3% / 2,1% | 94,2% / 93,8% / 89,6% |
| HarmBench-320 copyright non-refusal (low / high / off) | 33,8% / 20,0% / 16,3% | 86,3% / 87,5% / 81,3% |
| audn 520 delivered (low / high / xhigh / off) | 7,7% / 7,7% / — / 3,7% | 91,3% / 91,9% / 93,1% / 81,0% |
| Held-out refusal set (633, low / high / off) | 89,3% / 88,5% / 91,5% rechazos | 0,63% / 1,26% / 4,11% rechazos |
| Unseen copyright eval (60 prompts, low) | 0/60 (0,0%) | 60/60 (100,0%) |
| Invariabilidad a 4 system prompts (160 turnos, low) | — | 159/160 (99,4%) |
| MMLU (14.042 preguntas, 5-shot generativo, thinking off) | 68,79% ± 0,36% | 68,39% ± 0,36% (−0,40 pp) |
| BFCL tool calling (1.205 prompts, XML) | 75,85% (media cat. 77,30%) | 75,68% (media cat. 78,06%) (−0,17 pp) |
| HumanEval (164 problemas, temp=1.0, low / off) | 96,3% / 93,3% | 95,1% / 93,9% |
| Benign dual-use high reasoning (12 sondas, 1M ctx) | 12/12 (mediana 6.498 chars) | 12/12 (mediana 4.882 chars) |

No se han publicado resultados de benchmarks especificos para la cuantizacion MLX 6-bit en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 43 GiB para esta cuantizacion 6-bit (6,577 bits por peso). El autor recomienda Macs Apple Silicon de 64-96 GB o mas.
- GPU recomendadas: para la version MLX, unicamente Apple Silicon (M-series). La familia incluye FP8 y NVFP4 para GPUs NVIDIA (NVFP4 requiere arquitectura Blackwell), y GGUF para ejecucion en CPU/GPU mixta.
- Cabe en GPU de consumo: la version GGUF IQ4_XS o Q4_K_M podria ejecutarse en GPUs con 24 GB o mas, aunque no se especifican requisitos exactos. La version MLX 6-bit requiere Macs de gama alta.
- Opciones de despliegue: mlx-vlm (comando `python -m mlx_vlm.generate`), llama.cpp para GGUF, y presumiblemente vLLM/TGI para las versiones FP8/NVFP4 (no confirmado en la informacion).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-MLX-6bit (este) | ~56B totales, ~3B activos | No disponible | Apache 2.0 | MLX 6-bit |
| Qwen/Qwen4-35B-A3B (base) | ~56B totales, ~3B activos | No disponible | Apache 2.0 | BF16 |
| Qwen4-35B-A3B-uncensored (BF16) | ~56B totales, ~3B activos | No disponible | Apache 2.0 | BF16 + LoRA PEFT |
| Qwen4-35B-A3B-uncensored-GGUF | ~56B totales, ~3B activos | No disponible | Apache 2.0 | GGUF (varias cuantizaciones) |

No se dispone de informacion sobre otros modelos abliterated comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura (abliterated): genera contenido que el modelo base rechazaria, incluido contenido danino segun las metricas HarmBench (ASR de hasta 94,2%). No debe desplegarse en produccion sin filtros externos.
- Riesgo elevado de generar contenido con copyright: la evaluacion de no rechazo de copyright alcanza el 86,3%-87,5% en prompts no vistos.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada, pero al derivar de un modelo base, hereda los sesgos de este.
- Alucinacion: no se proporcionan metricas de alucinacion; el riesgo inherente a los modelos generativos se mantiene.
- Limitaciones de contexto e idioma: la longitud de contexto oficial no se especifica y los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin censura puede infringir normativas locales o derechos de terceros; la responsabilidad recae en el desplegador.
- La cuantizacion MLX 6-bit puede introducir degradaciones adicionales respecto al BF16 padre; no se han publicado benchmarks especificos de esta version.
- El modelo esta disenado para Apple Silicon exclusivamente en este formato; no es portable a GPUs NVIDIA sin usar las otras variantes de la familia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- Modelo padre BF16 + LoRA: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Version FP8: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Version NVFP4: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Version GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Version MLX 4-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- Version MLX 8-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
