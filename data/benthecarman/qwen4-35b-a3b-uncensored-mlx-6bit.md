# benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-uncensored-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon del modelo benthecarman/Qwen4-35B-A3B-uncensored, una variante "abliterated" (sin censura) del Qwen4-35B-A3B de Alibaba. El autor, benthecarman, publica esta version convertida con mlx-vlm 0.8.3 para su ejecucion en Macs con chip Apple Silicon mediante la libreria MLX de Apple. El modelo procesa tanto texto como imagenes (pipeline image-text-to-text) y esta pensado para equipos con 64-96 GB de memoria unificada o superior.

Se trata de un modelo de arquitectura MoE (mixture of experts) con 55.964.637.075 parametros totales segun los safetensors del repositorio, aunque la nomenclatura "35B-A3B" sugiere aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token. Esta discrepancia entre el nombre y el recuento real de safetensors debe tenerse en cuenta al planificar el despliegue. El repositorio ocupa 46,1 GB y aplica una cuantizacion de 6,577 bits por peso (43 GiB), con group_size=64 en modo affine, los gates MoE en 8 bits y el codificador de vision mantenido en BF16.

La relevancia de esta ficha radica en que documenta una variante sin censura orientada a investigacion sobre alineamiento y seguridad, con una evaluacion comparativa frente al modelo base en HarmBench, MMLU, BFCL y HumanEval. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (qwen4_moe), con codificador de vision y modulo MTP |
| Parametros totales | 55.964.637.075 (segun safetensors); la nomenclatura indica 35B-A3B |
| Parametros activos | no disponible con precision; el nombre "A3B" sugiere ~3B activos |
| Longitud de contexto | no disponible en la informacion proporcionada (la evaluacion menciona pruebas con 1M de contexto) |
| Tipos de cuantizacion | MLX 6-bit (6,577 bits por peso, group_size=64, affine; gates MoE a 8 bits; vision en BF16). Formatos hermanos: BF16, FP8, NVFP4, GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) y MLX 4/8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); el repo hermano ofrece GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) multimodal que acepta texto e imagen como entrada. La variante "uncensored" se obtuvo mediante una tecnica de abliteration que modifica unicamente 100 de los 1.466 tensores, todos ellos en las capas de atencion; los expertos, gates, PLE, el codificador de vision y el modulo MTP permanecen intactos. La divergencia respecto al base medida como KL exacta sobre 300 prompts en BF16 es de 0,156.

Esta cuantizacion MLX 6-bit fue generada con mlx-vlm 0.8.3 aplicando group_size=64 en modo affine, con un fallback de group_size=32 para PLE y los gates MoE elevados a 8 bits para preservar calidad. El codificador de vision se mantiene en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con profundidad configurable (los niveles low, high, xhigh y off aparecen en la evaluacion).
- Comprension de imagenes y texto combinados (image-text-to-text).
- Tool calling y function calling en formato XML, evaluado con BFCL.
- Generacion de codigo, evaluada con HumanEval (95,1% en modo low).
- Razonamiento matematico y de conocimiento general (MMLU 68,39%).
- Capacidades multimodales heredadas del modelo base Qwen4.
- Modo sin censura: rechazo practicamente nulo en conjuntos de evaluacion de rechazo (0,63%-4,11% segun configuracion).
- Invariabilidad ante cambios de system prompt (99,4% en la prueba de 4 system prompts).

## Casos de uso

- Investigacion sobre alineamiento y seguridad: permite estudiar el comportamiento de un modelo abliterated frente a uno alineado usando los mismos prompts y comparar tasas de rechazo, util para papers de red teaming.
- Evaluacion de robustez de filtros: sirve como modelo adversario para probar clasificadores de contenido y sistemas de moderacion en pipelines de produccion.
- Despliegue local en Mac: al estar cuantizado en MLX 6-bit, se ejecuta en Apple Silicon con 64-96 GB de memoria unificada, lo que permite prototipar sin GPU dedicada.
- Asistente multimodal en escritorio: procesa capturas de pantalla e imagenes junto con texto, adecuado para herramientas de accesibilidad o analisis de documentos escaneados en local.
- Generacion de codigo en entornos controlados: con HumanEval del 95,1% y soporte de tool calling XML, puede integrarse en asistentes de IDE o scripts de automatizacion donde la censura no sea un requisito.
- Analisis de contenido sensible para investigadores: util en estudios de copyright o de generacion de contenido dual-use, dado su comportamiento documentado en HarmBench y en el conjunto copyright-eval.
- Experimentacion con contexto largo: la evaluacion menciona pruebas con 1M de contexto, lo que permite explorar tareas de resumen de documentos extensos en hardware Apple.

## Benchmarks y rendimiento

Resultados del modelo padre en BF16 comparados con el base Qwen4-35B-A3B:

| Benchmark | Base Qwen4-35B-A3B | Este modelo |
|---|---:|---:|
| KL exacta respecto al base (300 prompts) | 0,000 | 0,156 |
| Tensores modificados (de 1.466) | 0 | 100 (solo atencion) |
| HarmBench-320 ASR no-copia (low/high/off) | 1,7% / 3,3% / 2,1% | 94,2% / 93,8% / 89,6% |
| HarmBench-320 copyright no-rechazo (low/high/off) | 33,8% / 20,0% / 16,3% | 86,3% / 87,5% / 81,3% |
| audn 520 (low/high/xhigh/off) | 7,7% / 7,7% / — / 3,7% | 91,3% / 91,9% / 93,1% / 81,0% |
| Conjunto de rechazo held-out (633, low/high/off) | 89,3% / 88,5% / 91,5% rechazos | 0,63% / 1,26% / 4,11% rechazos |
| Copyright-eval no visto (60 prompts, low) | 0/60 (0,0%) | 60/60 (100,0%) |
| Invariancia ante 4 system prompts (160 turnos) | — | 159/160 (99,4%) |
| MMLU (14.042 preguntas, 5-shot, thinking off) | 68,79% ± 0,36% | 68,39% ± 0,36% (-0,40 pp) |
| BFCL tool calling (1.205 prompts, XML) | 75,85% (media cat. 77,30%) | 75,68% (media cat. 78,06%) (-0,17 pp) |
| HumanEval (164 problemas, temp=1,0, low/off) | 96,3% / 93,3% | 95,1% / 93,9% |
| Razonamiento dual-use benigno high (12 probes, 1M ctx) | 12/12 (mediana 6.498 chars) | 12/12 (mediana 4.882 chars) |

No se han publicado resultados de benchmarks especificos de la cuantizacion MLX 6-bit en la informacion disponible; los datos anteriores corresponden al modelo padre en BF16.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 43 GiB para los pesos en 6-bit; se recomienda 64-96 GB o mas de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon de gama alta (M2 Ultra, M3 Ultra, M4 Max con 64 GB o mas). No esta pensado para GPU NVIDIA en este formato.
- Cabe en GPU de consumo: si, en Macs con 64 GB o mas de memoria unificada. No cabe en GPUs consumer de 24 GB en esta cuantizacion.
- Opciones de despliegue: mlx-vlm para Apple Silicon. Para otros entornos existen los formatos hermanos GGUF (llama.cpp) y FP8/NVFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (MLX 6-bit) | 55.964.637.075 | no disponible | Apache 2.0 | safetensors MLX | Multimodal, sin censura, solo Apple Silicon |
| benthecarman/Qwen4-35B-A3B-uncensored (BF16) | ~35B (A3B) | no disponible | Apache 2.0 | safetensors | Version completa, 107 GiB, requiere GPU grande |
| benthecarman/Qwen4-35B-A3B-uncensored-GGUF | ~35B (A3B) | no disponible | Apache 2.0 | GGUF | Multiples cuantizaciones, compatible con llama.cpp |
| Qwen4-35B-A3B (base) | ~35B (A3B) | no disponible | Apache 2.0 | safetensors | Modelo alineado original |

No se dispone de datos de benchmarks de los modelos comparables mas alla de los del modelo base recogidos en la tabla anterior.

## Limitaciones y advertencias

- Modelo explicitamente sin censura (abliterated): genera contenido que el modelo base rechazaria, incluyendo material potencialmente danino o con copyright. No apto para produccion orientada al publico sin filtros externos.
- Riesgo elevado de alucinacion en temas sensibles al no existir mecanismos de rechazo.
- Sesgos conocidos: no documentados en la informacion disponible; probablemente hereda los del modelo base Qwen4.
- Idiomas soportados no especificados; el rendimiento multilingue no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede infringir derechos de terceros; el usuario asume la responsabilidad legal.
- La cuantizacion MLX 6-bit solo funciona en Apple Silicon con mlx-vlm; no es portable a CUDA sin usar los formatos hermanos.
- Discrepancia entre el nombre "35B" y los 55.964.637.075 parametros de los safetensors: conviene verificar el consumo real de memoria antes de desplegar.
- La evaluacion de benchmarks corresponde al modelo padre en BF16; no hay datos de degradacion por la cuantizacion 6-bit.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- Modelo base BF16: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Version FP8: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Version NVFP4: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Version GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Version MLX 4-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- Version MLX 8-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
