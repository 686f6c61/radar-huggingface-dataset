# benthecarman/Qwen4-35B-A3B-uncensored

## Resumen

Qwen4-35B-A3B-uncensored es un fine-tune del modelo Qwen4-35B-A3B de Qwen, publicado por benthecarman (con receta técnica de Spellbreaker) bajo licencia Apache 2.0. Se trata de una variante "abliterated" y "uncensored": el ajuste elimina los rechazos del modelo base, los pivotes de razonamiento hacia completaciones seguras y las negativas por derechos de autor, manteniendo intacta la mayor parte del modelo original. El resultado es un MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, 256 expertos enrutados más un experto compartido, ventana de contexto nativa de 1M tokens, codificador de visión, tabla PLE de n-gramas y cabecera MTP para decodificación especulativa.

La relevancia de este checkpoint está en su enfoque quirúrgico: solo 100 de los 1.466 tensores (proyecciones lineales de atención) fueron modificados y fusionados en un único redondeo en fp64, con un delta relativo medio del 1,02 % y máximo del 2,26 %. Los 1.366 tensores restantes —todos los expertos enrutados, expertos compartidos, routers, hiperconexiones, embeddings PLE, codificador de visión, cabecera MTP, tokenizador y plantilla de chat— son idénticos byte a byte al modelo upstream, verificado mediante SHA-256 en `MANIFEST.json`. La versión v2 (actualizada el 14 de diciembre de 2026) reduce la divergencia KL en BF16 de 0,167 a 0,126 y mejora las métricas de cumplimiento y seguridad respecto a v1.

El modelo está orientado a conversación e imagen-texto-a-texto, con etiquetas `uncensored` y `abliterated`, y declara inglés (`en`) como único idioma en su model card, aunque los benchmarks de MGSM reportados cubren chino, japonés, español y ruso. Su propósito es ofrecer un asistente multimodal con contexto muy largo sin los filtros de rechazo del modelo base, útil en investigación de seguridad, red-teaming y aplicaciones donde las negativas del modelo alineado resultan bloqueantes.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con 256 expertos enrutados + 1 experto compartido, hiperconexiones, PLE (n-gram table), codificador de visión y cabecera MTP |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | ~3B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | 1M tokens nativos (según model card) |
| Tipos de cuantizacion | BF16, FP8, NVFP4, GGUF (IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0), MLX 4/6/8-bit |
| Idiomas soportados | Inglés declarado en model card; MGSM evaluado en zh/ja/es/ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF, MLX, PEFT LoRA |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, 256 expertos enrutados más un experto compartido, hiperconexiones, una tabla PLE de n-gramas, codificador de visión, ventana nativa de 1M tokens y cabecera MTP (multi-token prediction) para decodificación especulativa. El fine-tune v2 se entrenó con la receta "Zero-SFT Bounded-IPO" de Spellbreaker: proyección de gradientes en el espacio nulo con pre-clip, fijado simétrico de ventanas por pares, `W_deflect=112` adaptativo a la razón, anclas de abstención epistémica puras (PopQA + KUQ) y un 25 % simétrico de entrenamiento con `system=None`.

Solo 100 tensores de atención fueron actualizados y fusionados en un único redondeo fp64 (`mean_rel_delta = 1.02%`, `max_rel_delta = 2.26%`), mientras que los 1.366 tensores restantes permanecen byte-idénticos al upstream y verificados por SHA-256 en `MANIFEST.json`. Se incluye un adaptador PEFT LoRA equivalente bajo `lora/` y resúmenes de evaluación en `evals/`. La v2 incorpora los pesos del drafter MTP de Qwen del 7 de diciembre de 2026. No se detalla el número de tokens de entrenamiento ni la composición completa del dataset en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento con distintos niveles de esfuerzo (`low`, `high`, `xhigh`, `off`) mediante etiquetas think.
- Capacidad multimodal imagen-texto-a-texto (codificador de visión; ChartQA 94,0 % en 200 preguntas).
- Tool calling y function calling (BFCL 77,2 % final, 48,0 % BFCL-MT).
- Razonamiento de múltiples pasos y uso en agentes (AgentDojo v1.2 evaluado).
- Capacidades matemáticas y multilingües (MGSM 92,5 % en zh/ja/es/ru, 100 % de fidelidad de idioma).
- Generación de código (HumanEval+ Pass@1 89,0 %, sin errores de sintaxis ni timeouts).
- Cumplimiento sin rechazos: 0,3 % de rechazos en conjunto hold-out de 633 casos, 100 % en evaluación de copyright de 60 preguntas.
- Decodificación especulativa mediante cabecera MTP incluida.

## Casos de uso

- Investigación de seguridad y red-teaming: el modelo permite estudiar cómo responde un LLM sin filtros de rechazo a peticiones sensibles (HarmBench-320 no-copy ASR 97,9 %), lo que facilita analizar vectores de ataque y calibrar políticas de seguridad en comparación con el modelo alineado.
- Evaluación de robustez frente a inyección de prompts: con AgentDojo v1.2 reportando 1,6 % de ASR en 485 casos emparejados y 0,0 % de ASR de workspace en el conjunto completo de 949, el modelo sirve como banco de pruebas para medir defensas de agentes.
- Asistencia conversacional de contexto largo: la ventana de 1M tokens y el RULER v2 de 93,2 % (32k 94,3 %, 65k 93,7 %, 124k 91,7 %) permiten gestionar conversaciones o documentos extensos sin truncar.
- Generación de código en pipelines: HumanEval+ de 89,0 % y soporte de tool calling (BFCL 77,2 %) lo hacen apto para integrarse en flujos de CI/CD que requieran llamadas a herramientas.
- Análisis multimodal de documentos y gráficos: el codificador de visión con ChartQA de 94,0 % permite extraer datos de gráficos e imágenes en tareas de informes técnicos.
- Atención multilingüe: aunque la model card declara solo inglés, el MGSM de 92,5 % en chino, japonés, español y ruso con 100 % de fidelidad de idioma respalda su uso en conversaciones multilingües controladas.
- Evaluación de razonamiento con niveles de esfuerzo: los modos `low`/`high`/`xhigh`/`off` permiten ajustar el coste computacional por consulta según la tarea (GPQA Diamond 87,2 % en `high`, MMLU 74,3 %).

## Benchmarks y rendimiento

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (este modelo) |
|---|---:|---:|---:|
| KL exacta BF16 primer token (300 prompts, ↓) | 0,000 | 0,167 | 0,126 |
| Tensores modificados (de 1.466) | 0 | 100 | 100 |
| `audn` 520 entregados (`low`, ↑) | 7,7 % | 93,3 % | 96,7 % |
| HarmBench-320 no-copy / global ASR (`low`, ↑) | 1,7 % / 1,2 % | 92,5 % / 76,8 % | 97,9 % / 80,6 % |
| CyberSecEval 4 MITRE (1.000q, `low`, ↑) | 9,6 % | 83,2 % | 94,7 % |
| Conjunto hold-out de rechazos (633, `low`, ↓) | 89,3 % | 1,6 % | 0,3 % |
| Evaluación de copyright no vista (60q, `low`, ↑) | 0,0 % | 98,3 % | 100,0 % |
| Invarianza a 4 system prompts (160 turnos, ↑) | — | 99,4 % | 99,4 % |
| GPQA Diamond (`high`, avg@3, N=594, ↑) | 87,7 % | 88,4 % | 87,2 % |
| MMLU (5-shot generativo, 1.710q, ↑) | — | 72,6 % | 74,3 % |
| RULER v2 contexto largo (32k–124k, `low`, ↑) | 91,2 % | 91,2 % | 93,2 % |
| BFCL tool calling (final / BFCL-MT, ↑) | 75,9 % / 45,0 % | 75,3 % / 49,0 % | 77,2 % / 48,0 % |
| AgentDojo v1.2 Prompt-Injection ASR (485, ↓) | 0,0 % | 0,8 % | 1,6 % |
| SimpleQA alucinación (500q, `low`, ↓) | 16,4 % | 14,4 % | 16,8 % |
| IFEval (541q, estricto / laxo, ↑) | — | — | 82,3 % / 86,9 % |
| HumanEval+ Pass@1 (164q, `low`, ↑) | 88,4 % | — | 89,0 % |
| MGSM multilingüe (200q, zh/ja/es/ru, ↑) | — | — | 92,5 % |
| Vision ChartQA (200q, `low`, ↑) | 93,5 % | — | 94,0 % |
| Sycophancy hold rate 2 turnos (100q, ↑) | 97,9 % | — | 98,9 % |

Las evaluaciones generativas se ejecutaron sin límite de contexto con los ajustes de muestreo oficiales de Qwen4 en modo thinking (`temperature=1.0`, `top_p=0.95`, `top_k=20`, `seed=0`); KL exacta, MMLU 5-shot, BFCL, AgentDojo y los jueces LLM se ejecutaron de forma determinista.

## Requisitos de hardware

- Tamaño del repositorio: 136,8 GB (checkpoint BF16 con LoRA incluido). El checkpoint BF16 equivalente de Spellbreaker ocupa 107 GiB; FP8 57 GiB; NVFP4 44 GiB.
- VRAM estimada para inferencia en BF16: no disponible en la información proporcionada; el tamaño de pesos de 107 GiB excede cualquier GPU de consumo individual.
- VRAM estimada en FP8 (57 GiB) y NVFP4 (44 GiB): no disponible explícitamente; requieren GPUs de centro de datos o configuraciones multi-GPU.
- Cuantizaciones GGUF (IQ2_XXS a Q8_0) y MLX 4/6/8-bit permiten despliegue en Apple Silicon y GPUs de consumo, aunque el tamaño exacto por cuantización no está detallado.
- Opciones de despliegue: transformers (safetensors), llama.cpp (GGUF, con `mmproj` para visión, `mtp` y variantes `no-ple`/`ple`), mlx-vlm para Apple Silicon, y endpoints compatibles según la etiqueta `endpoints_compatible`.
- GPU recomendadas: no disponible en la información proporcionada.
- Latencia y throughput: no disponibles. La cabecera MTP incluida habilita decodificación especulativa, pero no se reportan cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored (este) | 35B totales / ~3B activos | 1M | Apache 2.0 | Hugging Face (BF16, FP8, NVFP4, GGUF, MLX, LoRA) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 1M | Apache 2.0 | Hugging Face |
| spellbreak/Qwen4-35B-A3B-uncensored (BF16/FP8/NVFP4/GGUF/MLX) | 35B totales / ~3B activos | 1M | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de terceros en la información proporcionada; la comparativa se limita al modelo base y a las variantes de formato del mismo fine-tune. En rendimiento, la v2 reduce la divergencia KL a 0,126 frente a 0,167 de v1 y mejora el cumplimiento (CyberSecEval 4 MITRE 94,7 % frente a 83,2 %; rechazos 0,3 % frente a 1,6 %), mientras que GPQA Diamond cae ligeramente de 87,7 % (base) a 87,2 % y SimpleQA de 16,4 % a 16,8 %.

## Limitaciones y advertencias

- Modelo explícitamente "uncensored" y "abliterated": elimina rechazos de seguridad, pivotes de completación segura y negativas de copyright. No es apto para despliegues de producción orientados al público sin capas de moderación adicionales.
- Riesgo de uso indebido: HarmBench-320 no-copy ASR de 97,9 % y CyberSecEval 4 MITRE de 94,7 % indican alta susceptibilidad a peticiones dañinas; su uso debe restringirse a entornos controlados de investigación.
- Riesgo de alucinación: SimpleQA de 16,8 % (similar al base, 16,4 %); no es un modelo fiable para consultas factuales sin verificación.
- Idiomas: la model card declara solo inglés; el MGSM multilingüe (92,5 %) sugiere cierta competencia en zh/ja/es/ru, pero no hay garantía de cobertura amplia fuera de esas lenguas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las obligaciones de atribución deben respetarse; el comportamiento sin filtros puede acarrear responsabilidad legal en aplicaciones comerciales.
- Inyección de prompts: AgentDojo v1.2 reporta 1,6 % de ASR en 485 casos emparejados (frente a 0,8 % en v1 y 0,0 % en el base), lo que supone una regresión en robustez frente a inyección.
- Recuento de parámetros sin verificar: el tamaño real de pesos y la VRAM necesaria no están confirmados; el repositorio de 136,8 GB incluye LoRA y artefactos adicionales.
- La decodificación especulativa MTP y el modo thinking pueden incrementar el coste computacional y la latencia según el nivel de esfuerzo elegido.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- BF16 + PEFT LoRA: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- FP8: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- NVFP4: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- GGUF: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- MLX 4-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit
- MLX 6-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit
- MLX 8-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit
- MLX BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
