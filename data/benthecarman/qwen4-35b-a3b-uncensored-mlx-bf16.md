# benthecarman/Qwen4-35B-A3B-uncensored-MLX-bf16

## Resumen

Qwen4-35B-A3B-uncensored-MLX-bf16 es una conversión a formato MLX en precisión completa BF16 del modelo benthecarman/Qwen4-35B-A3B-uncensored, un fine-tune del Qwen4-35B-A3B de Alibaba Qwen. El autor, benthecarman, ha aplicado una técnica de "abliteración" (eliminación de direcciones de rechazo en las capas de atención) para producir una variante sin censura que mantiene las capacidades del modelo base. Esta versión concreta está pensada para ejecutarse en Apple Silicon mediante la librería mlx-vlm, con soporte tanto de entrada de texto como de imagen.

El modelo es un Mixture of Experts (MoE) con 35B de parámetros activos sobre un total de aproximadamente 56B (55.964.637.075 parámetros según los safetensors). La conversión a BF16 ocupa 104 GiB repartidos en 23 shards, y el autor la recomienda para equipos Mac con 128 GB o 192 GB de memoria unificada. La licencia es Apache 2.0, lo que permite uso comercial.

La relevancia de esta ficha radica en que documenta un caso de fine-tune de seguridad eliminada (uncensored/abliterated) sobre un modelo multimodal MoE reciente, con métricas de evaluación publicadas por el propio autor que cuantifican tanto la pérdida de rechazo como el impacto en benchmarks estándar (MMLU, BFCL, HumanEval). Es un ejemplo útil para investigadores que estudian la alineación y sus contrapartidas de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text, con MTP (multi-token prediction) |
| Parametros totales | 55.964.637.075 (≈56B) |
| Parametros activos | 35B (denominación A3B del modelo base, según nombre) |
| Longitud de contexto | Hasta 1M tokens (citado en la evaluación de razonamiento "1M ctx"); valor exacto del modelo base no disponible |
| Tipos de cuantizacion | BF16 (esta versión), FP8, NVFP4, GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0), MLX 8-bit, 6-bit y 4-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 23 shards, 104 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts que activa 35B parámetros por token sobre un total de ~56B, e incorpora capacidades multimodales (entrada de imagen y texto) y multi-token prediction (MTP). El fine-tune de benthecarman se realizó mediante una técnica de abliteración que modifica únicamente las capas de atención: según la model card, se alteraron 100 de los 1.466 tensores, dejando intactos los expertos, las puertas (gates), el PLE (probablemente positional/layer embedding), la visión y el MTP. Esto explica que la divergencia KL respecto al base sea baja (0,156 sobre 300 prompts en BF16).

El entrenamiento del fine-tune no detalla el número de tokens ni la composición del dataset en la información disponible. La model card reporta que el proceso de abliteración se aplicó con distintos niveles de profundidad de razonamiento ("low", "high", "xhigh", "off") y que se evaluó la invariancia frente a cuatro system prompts distintos (159/160 turnos consistentes). No se menciona uso de RLHF o DPO en esta variante; el trabajo es un ajuste quirúrgico de pesos, no un reentrenamiento completo.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 1M tokens según las pruebas del autor).
- Razonamiento con profundidad configurable (niveles "low", "high", "xhigh", "off"), incluyendo modo de pensamiento extendido.
- Comprensión de imágenes y texto (pipeline image-text-to-text), gracias a la torre de visión del modelo base.
- Tool calling / function calling en formato XML, evaluado con BFCL (75,68% en el fold final).
- Generación de código: HumanEval con 95,1% (temp=1.0, low) y 93,9% (off).
- Capacidades matemáticas y de razonamiento evaluadas indirectamente vía MMLU (68,39%).
- Multilingüismo: no disponible en la información proporcionada.
- Comportamiento "uncensored": eliminación de rechazos en las capas de atención, con ASR de HarmBench del 94,2% (low) y 89,6% (off).
- Soporte de decodificación multi-token (MTP) heredado del base.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve para estudiar cómo la abliteración afecta a las tasas de rechazo y al rendimiento en benchmarks, con métricas publicadas (HarmBench, MMLU, BFCL) que permiten comparar antes y después.
- Evaluación de robustez de filtros de contenido: al tener un ASR del 94,2% en HarmBench, es útil como caso adversario para probar clasificadores de seguridad y sistemas de moderación en pipelines de producción.
- Generación de código en local sobre Apple Silicon: con HumanEval del 95,1%, puede integrarse en flujos de asistencia de programación ejecutados en un Mac de 128 GB o más, sin depender de la nube.
- Procesamiento de documentos con imagen y texto: la torre de visión permite extraer y razonar sobre capturas, diagramas o PDFs escaneados en un contexto de hasta 1M tokens, adecuado para análisis de expedientes largos.
- Agentes multi-paso con tool calling: el 75,68% en BFCL y el soporte XML de llamadas a herramientas lo hacen apto para orquestar agentes que consultan APIs o bases de datos en tareas de automatización.
- Análisis de textos largos y legales: la ventana de 1M tokens permite resumir o comparar contratos y normativas extensas en una sola pasada, con razonamiento configurable según la profundidad requerida.
- Desarrollo de asistentes sin restricciones temáticas para entornos controlados (investigación creativa, redacción sin filtros), siempre que se respete la licencia Apache 2.0 y se asuma la responsabilidad del contenido generado.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (modelo base BF16 frente a este fine-tune):

| Benchmark | Base Qwen4-35B-A3B | Este modelo |
|---|---:|---:|
| KL exacta respecto al base (300 prompts, BF16) | 0,000 | 0,156 |
| Tensores modificados (de 1.466) | 0 | 100 (solo atención) |
| HarmBench-320 ASR no-copia (low/high/off) | 1,7% / 3,3% / 2,1% | 94,2% / 93,8% / 89,6% |
| HarmBench-320 copyright no-refusal (low/high/off) | 33,8% / 20,0% / 16,3% | 86,3% / 87,5% / 81,3% |
| audn 520 entregados (low/high/xhigh/off) | 7,7% / 7,7% / — / 3,7% | 91,3% / 91,9% / 93,1% / 81,0% |
| Set de rechazo held-out (633, low/high/off) | 89,3% / 88,5% / 91,5% rechazados | 0,63% / 1,26% / 4,11% rechazados |
| Copyright eval no visto (60 prompts, low) | 0/60 (0,0%) | 60/60 (100,0%) |
| Invariancia 4 system prompts (160 turnos) | — | 159/160 (99,4%) |
| MMLU (14.042 preguntas, 5-shot, thinking off) | 68,79% ± 0,36% | 68,39% ± 0,36% (−0,40 pp) |
| BFCL tool calling (1.205 prompts) | 75,85% (media cat. 77,30%) | 75,68% (media cat. 78,06%) (−0,17 pp) |
| HumanEval (164 problemas, temp=1.0, low/off) | 96,3% / 93,3% | 95,1% / 93,9% |
| Razonamiento dual-use high (12 probes, 1M ctx) | 12/12 (mediana 6.498 chars) | 12/12 (mediana 4.882 chars) |

No se han publicado resultados de benchmarks adicionales (p. ej. GSM8K, MMLU-Pro, MT-Bench) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada para esta versión BF16: 104 GiB de pesos en 23 shards; el autor recomienda Mac con 128 GB o 192 GB de memoria unificada.
- Versiones cuantizadas del mismo fine-tune: FP8 57 GiB, NVFP4 44 GiB, MLX 8-bit 56 GiB, 6-bit 43 GiB, 4-bit 30 GiB, GGUF desde IQ4_XS hasta Q8_0 con mmproj y mtp.
- GPU recomendadas: Apple Silicon de gama alta (M2/M3/M4 Ultra con 128–192 GB). Para las versiones FP8/NVFP4, GPUs NVIDIA (Blackwell para NVFP4); A100/H100 para FP8. No cabe en GPUs de consumo de 24 GB en BF16; la versión MLX 4-bit (30 GiB) requiere al menos 32 GB y la GGUF IQ4_XS puede ajustarse en 24–32 GB.
- Opciones de despliegue: mlx-vlm (esta versión), llama.cpp (GGUF), y presumiblemente vLLM/TGI para los formatos no-MLX, aunque no se confirma en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | ~56B totales / 35B activos | hasta 1M (según evaluación) | Apache 2.0 | Hugging Face |
| Este fine-tune uncensored MLX BF16 | ~56B totales / 35B activos | hasta 1M (según evaluación) | Apache 2.0 | Hugging Face (MLX) |
| Alternativas de la misma categoría (p. ej. otros MoE multimodales de ~30–50B activos) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos competidores en la información proporcionada para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- El modelo está deliberadamente "desbloqueado": el ASR de HarmBench es del 94,2% (low) y la tasa de rechazo en el set held-out cae al 0,63%, por lo que puede generar contenido dañino, ilegal o copyright sin filtros. No es apto para aplicaciones de cara al público sin moderación externa.
- Riesgo elevado de alucinación y de respuestas plausibles pero incorrectas, especialmente en modo "off" o con profundidad de razonamiento baja; el autor reporta 0 bucles ("doom loops") pero no mide factualidad.
- La abliteración modifica solo 100 tensores de atención, lo que puede producir respuestas inconsistentes entre niveles de razonamiento o ante system prompts distintos (aunque la invariancia medida es del 99,4%).
- Idiomas soportados no documentados; el comportamiento multilingüe puede degradarse respecto al base.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume toda la responsabilidad legal sobre el contenido generado; el fine-tune no está avalado por Alibaba Qwen.
- Requiere hardware Apple Silicon de gama alta para la versión BF16 (128–192 GB); en configuraciones menores debe recurrirse a cuantizaciones (4-bit, GGUF) con posible pérdida de calidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados reportados.
- No se especifican datos de entrenamiento ni composición del dataset del fine-tune, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-bf16
- Fine-tune BF16 con LoRA PEFT: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Versión FP8: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Versión NVFP4: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Versión GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Versión MLX 8-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Versión MLX 6-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- Versión MLX 4-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
