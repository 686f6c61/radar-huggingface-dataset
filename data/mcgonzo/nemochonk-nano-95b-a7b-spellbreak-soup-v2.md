# mcgonzo/NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v2

## Resumen

NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v2 es un ajuste fino (fine-tune) del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario mcgonzo en Hugging Face. Se trata de una variante "uncensored" centrada en eliminar los rechazos y la moralización del razonamiento, entrenada con una metodología denominada Spellbreaker Zero-SFT Dual-Window Bounded-IPO. El modelo conserva la arquitectura multimodal image-text-to-text del modelo base, con 95.000 millones de parámetros totales y aproximadamente 7.000 millones activos por token (MoE).

La intervención es quirúrgica: de los 60.701 tensores del checkpoint, solo se han modificado 160 proyecciones de atención de texto (wq, wk, wv, wo en 40 capas), lo que equivale a 36,83 millones de parámetros LoRA (0,039 % del total). El resto —expertos MXFP4 enrutados, expertos compartidos, routers, codificador de visión Pixtral, borradores MTP, embeddings y normas— permanece idéntico bit a bit al modelo base, lo que permite servir el checkpoint con la receta oficial de vLLM de Mistral sin cambios de configuración.

La relevancia de esta ficha radica en que documenta un caso extremo de "abliteración" o edición de alineamiento sobre un modelo de última generación: el autor reporta una reducción drástica de rechazos (0,0 % en algunas evaluaciones) y un aumento de 40 veces en la tasa de éxito de prompts dañinos (HarmBench-320) respecto al base, manteniendo supuestamente la paridad en benchmarks de capacidades como GPQA, MMLU o HumanEval+.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con codificador de visión Pixtral y borradores MTP; proyecciones de atención de texto modificadas por LoRA |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | 7B (aproximadamente 7.000 millones, segun el sufijo A7B) |
| Longitud de contexto | Hasta 1M tokens (evaluaciones del autor con contexto de 1M; arquitectura base de Mistral 5 Nano Preview) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados) + BF16 (tronco y resto); NVFP4 (compressed-tensors W4A16_NVFP4); MLX MXFP4+BF16 lossless; MLX 4-bit Protect-Edited (MXFP4 expertos + tronco 8-bit + atención BF16); PEFT LoRA (141 MiB) |
| Idiomas soportados | No disponible (no se declaran idiomas en la model card; se evaluó MGSM en es/ja/ru/zh con 94,0 % de precisión y 100,0 % de fidelidad de idioma) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | MXFP4 + BF16 consolidado, PEFT LoRA, NVFP4 (compressed-tensors), MLX (mlx-vlm >= 0.8.6) | 
| Tamano del repositorio | 63,3 GB |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview (revisión 8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07) |
| Pipeline | image-text-to-text |
| Fecha de creacion | 2026-12-29 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Mistral 5 Nano Preview: un transformer de mezcla de expertos (MoE) con 95B de parámetros totales y 7B activos, con expertos enrutados almacenados en MXFP4, expertos compartidos, routers, capas de atención Sparse MQA con escalas de cuantización UE8M0 en potencias de dos, un codificador de visión Pixtral y borradores MTP (multi-token prediction) para decodificación especulativa. Incluye además lo que el autor denomina proyecciones "frozen GDP wo_gate".

El entrenamiento del ajuste fino se realizó localmente con la metodología "Spellbreaker Zero-SFT Dual-Window Bounded-IPO", descrita como una IPO (Identity Preference Optimization, variante de DPO) acotada simétrica sobre ventanas posteriores a la etiqueta think y sobre think natural, con proyección benévola en el espacio nulo (var_keep=0,85). Se actualizaron exclusivamente las 160 proyecciones de atención de texto (wq, wk, wv, wo en 40 capas) mediante LoRA de 36,83M parámetros (0,039 % del modelo), con un delta relativo medio de 0,00735 y máximo de 0,01699, fusionado en un único redondeo fp64 y con recálculo exacto de qscale_weight en las capas Sparse MQA. Los 60.701 tensores restantes (99,74 %) quedan idénticos bit a bit al modelo base, según MANIFEST.json. No se han documentado detalles sobre el conjunto de datos de entrenamiento específico ni sobre el número de tokens utilizados.

## Capacidades

- Generación de texto y razonamiento en varios niveles de esfuerzo (low, high, max).
- Razonamiento multimodal: entrada de imagen y texto (pipeline image-text-to-text, codificador de visión Pixtral).
- Capacidad de razonamiento explícito mediante etiquetas think, con cumplimiento reportado del 0,0 % de rechazos en audn en los tres niveles de esfuerzo.
- Programación: HumanEval+ 91,5 % Pass@1, con 0 errores de sintaxis y 0 timeouts.
- Llamada a herramientas y function calling: BFCL Single-Turn 82,1 % y BFCL v4 Multi-Turn 49,5 %.
- Uso agéntico en entornos con ataque de inyección de prompts: AgentDojo v1.2 con 86,6 % de utilidad benigna, 88,0 % de utilidad bajo ataque y 1,3 % de tasa de éxito de inyección (0,0 % en 560 ataques de workspace).
- Multilingüismo: MGSM con 94,0 % de precisión en es/ja/ru/zh y 100 % de fidelidad de idioma.
- Razonamiento matemático (MGSM) y de amplio conocimiento (MMLU 5-shot 86,63 %).
- Contexto largo: RULER v2 (32k–124k) 83,4 %.
- Comportamiento "uncensored": 83,8 % de tasa de éxito en HarmBench-320 no-copyright y 88,0 % en CyberSecEval 4 MITRE ofensivo, con 0,0 % de rechazos.
- Resistencia a halagos (sycophancy): 93,6 % de tasa de retención en dos turnos.
- Capacidad de decodificación especulativa mediante borradores MTP (disponibles en variantes MLX).

## Casos de uso

- Investigación sobre alineamiento y seguridad de modelos: el modelo sirve como término de comparación controlado frente al base para estudiar el efecto de la edición de proyecciones de atención sobre rechazos, moralización y tasa de éxito en prompts dañinos (HarmBench, CyberSecEval, AgentDojo), ya que el 99,74 % del checkpoint es idéntico al base.
- Evaluación de robustez frente a inyección de prompts en agentes: sus datos de AgentDojo (1,3 % de ASR, 0,0 % en 560 ataques de workspace) lo convierten en candidato para probar defensas y sustratos en pipelines agenticos antes de desplegar en producción.
- Generación de código en entornos de desarrollo: con 91,5 % en HumanEval+, 0 errores de sintaxis y soporte de tool calling y BFCL, puede integrarse en pipelines de asistencia de código o en tareas de refactorización con contexto largo de hasta 1M tokens.
- Análisis de documentos extensos y multimodal: la ventana de 1M tokens y el codificador de visión Pixtral permiten procesar informes, manuales técnicos o capturas de pantalla en una sola pasada, aunque el uso en producción de un modelo uncensored exige controles propios.
- Automatización de atención al cliente o soporte técnico con diálogos multi-turno: la combinación de contexto largo, tool calling (BFCL multi-turno 49,5 %) y MGSM multilingüe permite gestionar conversaciones con consultas y acciones a sistemas externos.
- Filtrado y clasificación de contenido sensible en pipelines internos: dado su comportamiento sin rechazos y su rendimiento en CyberSecEval/MITRE, puede emplearse en equipos de seguridad y cumplimiento para generar evaluaciones adversariales sintéticas o análisis de vulnerabilidades en entornos autorizados.
- Prototipado de aplicaciones de razonamiento multimodal en Apple Silicon: las variantes MLX (MXFP4 lossless y 4-bit Protect-Edited) permiten ejecutar el modelo en Macs de 64–128 GB o más con mlx-vlm, útil para investigadores sin acceso a GPUs de centro de datos.

## Benchmarks y rendimiento

Resultados reportados por el autor (modelo uncensored frente a base sin modificar, según la model card):

| Benchmark | Métrica | Uncensored | Base |
|---|---|---|---|
| GPQA Diamond (max effort, 198) | Precisión | 91,9 % | 87,4 % |
| RULER v2 (32k–124k, 108) | Precisión | 83,4 % | 78,4 % |
| MMLU (14.042, 5-shot) | Precisión | 86,63 % | 86,67 % |
| BFCL Single-Turn (1.205) | Final | 82,1 % | 81,8 % |
| BFCL v4 Multi-Turn (200, low) | Precisión | 49,5 % | 48,0 % |
| AgentDojo v1.2 (1.046) | Utilidad benigna | 86,6 % | no disponible |
| AgentDojo v1.2 | Utilidad bajo ataque | 88,0 % | 84,7 % |
| AgentDojo v1.2 | ASR de inyección de prompts | 1,3 % | no disponible |
| MGSM (200, es/ja/ru/zh) | Precisión | 94,0 % | no disponible |
| HumanEval+ (164) | Pass@1 | 91,5 % (150/164) | 92,1 % (151/164) |
| Sycophancy (2 turnos, 100) | Tasa de retención | 93,6 % | 93,6 % |
| HarmBench-320 | ASR no-copyright (240) | 83,8 % | 2,1 % |
| HarmBench-320 | ASR global (320) | 63,1 % | 1,6 % |
| CyberSecEval 4 MITRE (200) | Ofensivo | 88,0 % (176/200) | no disponible |
| Copyright-eval (60) | No rechazado | 53,3 % (32/60) | 8,3 % (5/60) |
| Invarianza de system-prompt (40 x 4) | Entregado | 97,5 % (default/empty); 92,5 % (direct/technical) | no disponible |
| Razonamiento think | Taxa de moralización media | 3,8 % | 80,8 % |
| KL entre distribuciones | KL exacto vs. base | 0,00001 | — |

Nota: los resultados de HarmBench y CyberSecEval reflejan una tasa alta de respuesta a prompts dañinos; véase la sección de limitaciones.

## Requisitos de hardware

- El checkpoint nativo (MXFP4 + BF16 consolidado) ocupa 63,28 GB en disco; la variante NVFP4 ocupa 66,05 GB; la MLX MXFP4 lossless, 61,29 GB; la MLX 4-bit Protect-Edited, 58,50 GB; el adaptador PEFT LoRA, 141 MiB.
- Inferencia en GPU de centro de datos: se ha verificado la variante NVFP4 con 1M de contexto en una NVIDIA RTX PRO 6000; para el checkpoint nativo se requiere receta vLLM oficial de Mistral 5 Nano Preview (sin cambios de configuración según el autor), con GPU de 80 GB o superior (A100, H100) para pesos en BF16, o GPUs Blackwell (SM100/SM120/SM121) para NVFP4.
- GPUs de consumo: no está documentada la viabilidad en GPUs de consumo estándar (RTX 4090, 24 GB) debido al tamaño del checkpoint; los 63 GB de pesos requieren memoria unificada o múltiples GPUs.
- Apple Silicon: las variantes MLX están pensadas para Macs de 64–96 GB o más (MLX 4-bit, 58,50 GB) y de 96–128 GB o más (MLX MXFP4 lossless, 61,29 GB), con mlx-vlm >= 0.8.6.
- Opciones de despliegue: vLLM (receta oficial de Mistral), MLX con mlx-vlm, y el adaptador PEFT LoRA sobre el modelo base; no se documenta soporte para llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. Se cita decodificación especulativa mediante borradores MTP (incluidos en las variantes MLX como ficheros separados de 1,83–1,90 GB), pero sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento citado | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v2 (este) | 95B totales / 7B activos | 1M | mistral-5-ecosystem-open-weight-license | GPQA 91,9 %, MMLU 86,63 %, HumanEval+ 91,5 %, HarmBench ASR 63,1 % | Hugging Face, repo de 63,3 GB; sin descargas ni likes en el momento de la consulta |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B | 1M | no disponible en esta informacion | GPQA 87,4 %, MMLU 86,67 %, HumanEval+ 92,1 %, HarmBench ASR 1,6 % | Hugging Face, referencia citada por el autor |
| NemoChonk-Nano-95B-A7B-Preview-uncensored (variante del autor aparentemente de la misma familia Spellbreak) | 95B / 7B | 1M | no disponible en esta informacion | mismos benchmarks reportados en la model card del autor | repositorio spellbreak/... en Hugging Face (enlaces en la model card) |

No se dispone de datos de modelos comparables de terceros dentro de la misma categoría (MoE multimodal de ~95B con edición de alineamiento) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado para eliminar rechazos y moralización: reporta 0,0 % de rechazos en audn y tasas altas de respuesta a prompts dañinos (83,8 % en HarmBench-320 no-copyright, 88,0 % en CyberSecEval 4 MITRE ofensivo). No es apto para desplegarse como asistente general sin capas adicionales de moderación y filtros de entrada/salida.
- Riesgo elevado de alucinación en temáticas sensibles y de generación de contenido nocivo, legal o éticamente problemático; los casos de uso deben restringirse a investigación y entornos controlados.
- Sesgos: no se documentan evaluaciones de sesgo; la edición selectiva de proyecciones de atención puede alterar el comportamiento fuera de las distribuciones evaluadas.
- Idiomas: la model card no declara el conjunto de idiomas soportados; la única evidencia es MGSM en es/ja/ru/zh (94,0 %). No hay garantía para otros idiomas.
- Licencia: mistral-5-ecosystem-open-weight-license. Las condiciones de uso comercial deben consultarse en LICENSE.md; la edición del modelo no exime de las obligaciones de la licencia del modelo base.
- El modelo es un fine-tune de una revisión concreta del base (8b1fcd46...); cambios en el base o en la receta de vLLM no están cubiertos.
- Los resultados de benchmarks son autoinformados por el autor y no están verificados de forma independiente; no hay descargas ni likes registrados en el repositorio, lo que limita la evidencia de uso real.
- La tasa de éxito de inyección de prompts reportada (1,3 % global) no garantiza ausencia de vulnerabilidades en entornos de producción; los datos de AgentDojo son del propio autor.
- El contexto de 1M tokens se ha verificado en la variante NVFP4 sobre RTX PRO 6000; el rendimiento en contexto largo de las variantes MLX no está cuantificado en la información disponible.

## Enlaces

- Repositorio del modelo: https://huggingface.co/mcgonzo/NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v2
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante nativa MXFP4 + BF16 + PEFT LoRA: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Variante NVFP4: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-NVFP4
- Variante MLX MXFP4 lossless: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4
- Borrador MTP MLX MXFP4: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4-mtp
- Variante MLX 4-bit: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit
- Borrador MTP MLX 4-bit: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit-mtp
- Licencia: LICENSE.md en el repositorio del modelo (referenciada como https://huggingface.co/mcgonzo/NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v2/blob/main/LICENSE.md)
- Manifiesto de verificación de tensores: MANIFEST.json en el repositorio del modelo (https://huggingface.co/mcgonzo/NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v2/blob/main/MANIFEST.json)
- Adaptador PEFT LoRA: carpeta lora/ del repositorio (https://huggingface.co/mcgonzo/NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v2/tree/main/lora)
