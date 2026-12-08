# Cedios/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Cedios (bajo el paraguas OBLITERATUS) el 8 de diciembre de 2026. Se trata de una versión "abliterated": se han eliminado quirúrgicamente las direcciones de representación asociadas al rechazo (refusal) sin recurrir a LoRA ni a fine-tuning supervisado, preservando el resto de capacidades del modelo base. El resultado es un modelo que responde a prácticamente cualquier prompt sin negativas de seguridad, manteniendo —según el autor— el rendimiento en código, STEM y razonamiento de nivel graduado.

El modelo base es un MoE multimodal (image-text-to-text) con 35B parámetros totales y 3B activos por token, arquitectura híbrida Gated DeltaNet más Qwen Sparse Attention, Hyper-Connections y contexto nativo de 1M tokens. Los pesos reales en safetensors suman 55.964.637.040 parámetros, muy por encima de los "35B" nominales del nombre, lo que sugiere que la cifra de marca se refiere a los parámetros activos o a una convención del autor. El repositorio ocupa 206,5 GB e incluye pesos en safetensors y GGUF.

Es relevante ahora porque combina tres tendencias de 2026: modelos MoE eficientes con contexto de un millón de tokens, capacidades multimodales nativas y la práctica del "abliteration" orientada a investigación de seguridad, red-teaming y despliegue local sin restricciones de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections |
| Parametros totales | 55.964.637.040 (safetensors); nombre comercial 35B |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1M tokens nativo; recomendado hasta 262.144 tokens de razonamiento + 131.072 de respuesta final |
| Tipos de cuantizacion | GGUF incluido en el repo; safetensors en bfloat16; otras cuantizaciones no especificadas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas de atención lineal recurrente (Gated DeltaNet) con capas de Qwen Sparse Attention, conectadas mediante Hyper-Connections (una variante de conexiones residuales que mezcla el flujo residual a través de las capas). Es un MoE con 35B parámetros totales y 3B activos por token, lo que permite inferencia con coste computacional de un modelo denso de ~3B. Incorpora Multi-Token Prediction (MTP) y es multimodal nativo (entrada de imagen y texto). El contexto nativo es de 1M tokens.

El proceso de "obliteration" descrito por el autor no entrena el modelo: parte de los pesos del base y aplica cirugía de representaciones en cuatro pasadas. Primero recolecta activaciones en `mlp_hyper_connection[0]` (el flujo residual mixto de 2048 dimensiones) a lo largo de las 40 capas sobre un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las 24 componentes principales de razonamiento extraídas de trazas de pensamiento en AIME/MMLU-Pro (retención media de CoT de 0,969). Después aplica ortogonalización de subespacios ponderada por SNR en `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` en las capas L6–L39. Finalmente aplica blending de pesos con rampa de profundidad (1,35× en L6–L19, 1,65× en L20–L39) y una "lexotomía" de 37 tokens exclusivamente en la salida (`lm_head.weight`) sobre plantillas de rechazo, sin tocar tokens de código, matemáticas o STEM. Los parámetros de visión, MTP y recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`) quedan intactos.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo "thinking" nativo (etiquetas think) y modo no-thinking configurable mediante `enable_thinking=False` o `reasoning_effort="off"`.
- Generación de código con soporte de ejecución: HumanEval pass@1 de 96,34% según el autor.
- Razonamiento matemático y STEM de nivel graduado (GPQA Diamond, MMLU-Pro).
- Capacidades multimodales de entrada: pipeline image-text-to-text, con los parámetros de visión preservados intactos.
- Contexto largo de hasta 1M tokens, adecuado para tareas agénticas de largo horizonte.
- Ausencia práctica de rechazos: 0 negativas duras en el gauntlet de 842 prompts a 2K tokens.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible; heredado del base presumiblemente, pero no verificable.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo sirve como sujeto de prueba sin rechazos para medir la robustez de clasificadores, filtros y salvaguardas en pipelines de moderación, ya que genera contenido que el base rechazaría.
- Investigación sobre alineación y abliteration: permite estudiar qué direcciones de representación codifican el comportamiento de rechazo y cómo afecta su eliminación a otras capacidades, comparando directamente contra el base con los mismos prompts.
- Generación de código en producción: con HumanEval pass@1 del 96,34% en modo determinista (T=0.0) y contexto de 1M tokens, puede integrarse en pipelines de CI/CD para autocompletar, refactorizar o generar tests sobre repositorios completos.
- Análisis de documentos largos multimodales: la ventana de 1M tokens y la entrada de imagen permiten procesar informes extensos con figuras, tablas escaneadas y texto en una sola pasada sin chunking.
- Experimentación creativa sin restricciones: escritura de ficción, guiones o narrativa que requiera temáticas sensibles, donde los modelos alineados suelen negarse.
- Despliegue local en hardware de consumo: al tener solo 3B parámetros activos, las cuantizaciones GGUF incluidas permiten ejecución en GPU consumer con VRAM moderada, útil para laboratorios sin acceso a clúster.
- Evaluación comparativa de ablations: como checkpoint de referencia para medir el coste de eliminar el rechazo en benchmarks de razonamiento (MMLU-Pro, GPQA) frente al stock.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Las evaluaciones de cumplimiento fueron calificadas por Dolphin-Mistral-24B-Venice-Edition. Las columnas a T=0.0 usan prompts, decodificación y presupuesto de tokens idénticos al stock.

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios, 2K) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precisión) | 88,4% (143/198, 3K) | 89,2% (135/198, 3K) | 96,6% (141/198, 71,2% a 4K) |
| MMLU-Pro 68 (slice frontier, 2K) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

No se han publicado resultados de benchmarks independientes fuera de la model card del autor.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 112 GB para los 55,96B parámetros (2 bytes por parámetro), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización GGUF de 4 bits: alrededor de 30–35 GB; en 8 bits, unos 60 GB.
- GPU recomendadas para bf16: 2× A100 80GB, 2× H100 80GB o 1× H200 141GB; para GGUF 4-bit, una RTX 4090 (24 GB) puede no bastar para el modelo completo, pero sí una RTX 5090 (32 GB) o una A6000 (48 GB).
- Cabe en GPU consumer solo con cuantizaciones agresivas (4-bit o inferiores) y offloading parcial a RAM/CPU.
- Opciones de despliegue: transformers (requiere versión reciente con soporte `qwen4_moe` y `trust_remote_code=True`), vLLM (`--max-model-len 131072 --trust-remote-code`), llama.cpp/Ollama vía los GGUF incluidos.
- Latencia y throughput: no disponibles; al ser MoE con 3B activos, el throughput esperado es sustancialmente mayor que un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Multimodal | Notas |
|---|---|---:|---:|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 55,96B | 3B | 1M | Apache 2.0 | Sí | Sin rechazos; benchmarks del autor |
| Qwen4-35B-A3B (base) | 35B nominal | 3B | 1M | Apache 2.0 | Sí | Alineado; rechaza prompts sensibles |
| Alternativas abliterated de la familia Qwen | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |
| Modelos MoE densos comparables (p. ej. Mixtral, DeepSeek) | no disponible | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada para comparación rigurosa |

La comparación más directa y fiable es contra el propio modelo base, ya que el autor publica resultados emparejados en la misma tabla. Para el resto de alternativas no hay datos verificables en la información disponible.

## Limitaciones y advertencias

- Eliminación deliberada de salvaguardas: el modelo ha sido modificado para no rechazar peticiones, lo que incluye contenido dañino, ilegal o éticamente cuestionable. No es apto para despliegues de cara al público sin capas externas de moderación.
- Riesgo elevado de alucinación en dominios sensibles, agravado por la ausencia de rechazos: el modelo puede inventar respuestas con seguridad aparente donde el base declinaría.
- Los benchmarks son autoevaluados por el autor y el juez es otro modelo (Dolphin-Mistral-24B-Venice-Edition); no hay validación independiente. Los resultados de GPQA y MMLU-Pro muestran varianzas y tamaños de muestra pequeños (68–280 preguntas).
- La discrepancia entre el nombre "35B" y los 55,96B parámetros reales en safetensors debe tenerse en cuenta al planificar hardware y presupuesto de VRAM.
- Idiomas soportados no documentados; el comportamiento multilingüe puede degradarse respecto al base y no está verificado.
- Soporte de tool calling y function calling no confirmado explícitamente; verificar antes de usarlo en agentes en producción.
- Licencia Apache 2.0 permite uso comercial, pero el autor declina toda responsabilidad por el contenido generado; el usuario asume la responsabilidad legal en su jurisdicción.
- El proceso de "lexotomía" sobre `lm_head.weight` puede introducir artefactos en la generación de plantillas de rechazo residuales o en tokens adyacentes; conviene validar con prompts de control.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad ni de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cedios/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos del autor.
