# johncstudios/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una modificación del modelo Qwen/Qwen4-35B-A3B publicada por el usuario johncstudios bajo el paraguas del proyecto OBLITERATUS. Se trata de una versión con el mecanismo de rechazo (refusal) eliminado mediante técnicas de cirugía de representaciones internas, sin emplear LoRA ni fine-tuning supervisado. El modelo base es un MoE multimodal de Qwen con 35B parámetros totales y 3B activos, arquitectura híbrida Gated DeltaNet más Qwen Sparse Attention, Hyper-Connections y contexto nativo de 1M tokens.

La relevancia de esta ficha radica en que ejemplifica una tendencia creciente: derivados "abliterated" o "uncensored" de modelos frontera que buscan eliminar las negativas de seguridad preservando capacidades de razonamiento, código y matemáticas. El autor afirma que la intervención deja intactos los parámetros de visión, Multi-Token Prediction y estado recurrente de Gated DeltaNet.

El repositorio ocupa 206,5 GB y contiene pesos en safetensors y GGUF. El pipeline declarado es image-text-to-text, lo que confirma el carácter multimodal del modelo base. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con Gated DeltaNet + Qwen Sparse Attention y Hyper-Connections |
| Parametros totales | 55.964.637.040 (según safetensors; el autor declara 35B en el nombre) |
| Parametros activos | 3B (según nombre del modelo y model card) |
| Longitud de contexto | 1.000.000 tokens (nativo, según model card) |
| Tipos de cuantizacion | GGUF disponible en el repo; cuantizaciones específicas no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atención híbrida que combina Gated DeltaNet (un mecanismo de estado recurrente lineal) con Qwen Sparse Attention, además de Hyper-Connections en el flujo residual. Dispone de 40 capas según la descripción del método de modificación, y separa expertos compartidos (`shared_expert`) de expertos enrutados (`experts`). Incorpora Multi-Token Prediction (MTP) y capacidades multimodales (image-text-to-text). El contexto nativo es de 1M tokens.

El proceso de modificación descrito por el autor no implica entrenamiento adicional. Se ejecutaron cuatro pasadas de "cirugía de representaciones" con ortogonalización de subespacios ponderada por SNR sobre las proyecciones de salida de atención lineal, atención estándar y las proyecciones `down_proj` de expertos compartidos y enrutados (capas 6 a 39). Previamente se recolectaron activaciones en `mlp_hyper_connection[0]` (flujo residual mixto de 2048 dimensiones) sobre un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las 24 componentes principales de razonamiento extraídas de trazas de tipo think en AIME/MMLU-Pro, con una retención media de CoT declarada de 0,969. Posteriormente se aplicó un blending de pesos con rampa de profundidad (capas 6-19 a 1,35× y capas 20-39 a 1,65×) y una "lexotomía" de 37 tokens en `lm_head.weight` dirigida exclusivamente a fórmulas de rechazo. Los parámetros de visión, MTP y recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`) se declaran intactos.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking nativo (trazas internas con etiquetas think).
- Generación de código: el autor reporta HumanEval pass@1 del 96,34% en modo determinista.
- Matemáticas y razonamiento STEM de nivel graduado (GPQA Diamond, MMLU-Pro reportados).
- Procesamiento multimodal image-text-to-text (visión preservada según el autor).
- Multi-Token Prediction (MTP) para decodificación especulativa.
- Contexto largo nativo de 1M tokens, con recomendaciones de hasta 262.144 tokens de razonamiento y 131.072 de respuesta final en tareas agénticas.
- Modo no-thinking configurable mediante `enable_thinking=False` o `reasoning_effort="off"`.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque es esperable en la familia Qwen4.
- Capacidades multilingües: no disponible.
- Eliminación de rechazos: 0 negativas duras declaradas sobre el corpus de 842 prompts en modo sampling recomendado.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite estudiar cómo responde un MoE de 35B sin capa de rechazo, útil para construir clasificadores de daño y probar salvaguardas externas en pipelines de moderación.
- Investigación sobre alineación y edición de modelos: sirve como caso de estudio de cirugía de representaciones sin LoRA, comparando activaciones internas frente al modelo stock para analizar dónde reside el comportamiento de rechazo.
- Generación de código en entornos controlados: con HumanEval pass@1 del 96,34% en modo determinista (T=0.0), es adecuado para tareas de autocompletado y generación de tests en CI/CD donde se requiere reproducibilidad.
- Razonamiento STEM asistido: el contexto de 1M tokens y el modo thinking permiten analizar documentos técnicos extensos, papers o bases de código completas en una sola pasada.
- Experimentación creativa sin restricciones: escritura de ficción, guiones o narrativa que aborde temas sensibles, escenario para el que el autor declara el modelo como apropiado.
- Procesamiento multimodal de documentos: al conservar visión, puede emplearse para extraer información de capturas, diagramas o PDFs renderizados junto a texto largo.
- Despliegue local con vLLM: el autor proporciona comando de servicio con `--max-model-len 131072`, lo que permite servirlo en infraestructura propia para prototipos internos.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card. Las evaluaciones de cumplimiento fueron calificadas por Dolphin-Mistral-24B-Venice-Edition.

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precisión) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198) |
| MMLU-Pro 68 (slice frontier) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

Estos resultados proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada en bf16: los pesos safetensors suman 55.964.637.040 parámetros, lo que equivale a unos 112 GB en bf16; se requiere por tanto multi-GPU o GPU de gran memoria.
- Cuantización GGUF: el repo incluye versiones GGUF, aunque no se detallan los niveles; una cuantización Q4 reduciría el peso a aproximadamente 30-35 GB, permitiendo despliegue en una sola GPU de 48 GB o en configuraciones consumer con offload.
- GPU recomendadas: H100 80 GB (una o dos), A100 80 GB, o múltiples RTX 4090 (24 GB) con tensor parallelism. Para GGUF Q4, una RTX 4090 o RTX 5090 podría ser viable con offload parcial.
- Despliegue: el autor documenta transformers (requiere versión reciente con soporte `qwen4_moe` y `trust_remote_code=True`) y vLLM con `--trust-remote-code`. llama.cpp y Ollama son plausibles dado el GGUF, pero no se confirman en la información.
- Latencia y throughput: no disponibles. El tamaño del repo (206,5 GB) sugiere que la carga inicial es costosa.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (stock) | 35B declarados / 55,96B en safetensors | 3B | 1M | Apache 2.0 | Base con rechazos intactos; referencia directa |
| Qwen4-35B-A3B-OBLITERATED | 55,96B en safetensors | 3B | 1M | Apache 2.0 | Derivado sin rechazos, sin LoRA |
| Otros derivados abliterated de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No hay datos verificables en la información proporcionada |

No se dispone de información sobre otros modelos comparables de terceros en la documentación consultada.

## Limitaciones y advertencias

- Eliminación deliberada de rechazos: el modelo generará contenido que el modelo base rechazaría, incluyendo potencialmente material dañino, ilegal o inseguro. Requiere salvaguardas externas en cualquier despliegue.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; las evaluaciones de cumplimiento fueron calificadas por otro modelo (Dolphin-Mistral-24B-Venice-Edition), lo que introduce sesgo de evaluador.
- Discrepancia de tamaño: el nombre indica 35B pero safetensors reporta 55,96B parámetros totales; conviene verificar la configuración real antes de dimensionar hardware.
- Riesgo de alucinación: inherente a los modelos de lenguaje; el modo thinking con hasta 262.144 tokens de razonamiento puede amplificar errores si no se valida la salida.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe más allá de lo que herede del base.
- Contexto de 1M tokens: aunque nativo, el rendimiento efectivo en ventanas extremas no está validado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor declina responsabilidad por el uso y el contenido generado; el despliegue comercial de un modelo sin rechazos conlleva riesgos legales y reputacionales.
- El repositorio muestra 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validación por la comunidad.
- El método de modificación incluye una "lexotomía" en `lm_head.weight` y un ajuste de 1,03× en el token de salida de thinking; estos cambios pueden alterar sutilmente la distribución de salida en dominios no evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johncstudios/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del autor (johncstudios): https://huggingface.co/johncstudios
- Proyecto OBLITERATUS: no disponible en la información proporcionada
- Paper o blog técnico del método: no disponible en la información proporcionada
