# mcgonzo/NemoChonk-Nano-95B-A7B-Spellbreak-Omni-v3

## Resumen

NemoChonk-Nano-95B-A7B-Spellbreak-Omni-v3 es un fine-tune multimodal de tipo image-text-to-text publicado por el usuario mcgonzo sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` (Mistral 5 Nano Preview). Se trata de una variante centrada en eliminar restricciones de rechazo ("uncensored") mediante la técnica denominada Spellbreaker Zero-SFT Dual-Window Bounded-IPO, aplicada exclusivamente sobre las proyecciones de atención de texto. El modelo conserva la arquitectura Mixture-of-Experts (MoE) del modelo base, con 95B parámetros totales y unos 7B activos por token, tal como indica su nomenclatura A7B.

El interés de esta ficha radica en que muestra un experimento de edición mínima del checkpoint: solo se actualizan 160 tensores de atención de texto (36,83M de parámetros LoRA, un 0,039% del total), mientras que el 99,74% del checkpoint permanece idéntico bit a bit al modelo base, incluyendo expertos MXFP4, codificador de visión Pixtral, drafters MTP y embeddings. El pipeline es multimodal (imagen y texto), con soporte de razonamiento multi-effort, tool calling y ventanas de contexto largas (el autor reporta evaluaciones con contexto de 1M en variantes relacionadas). La licencia es `mistral-5-ecosystem-open-weight-license`, lo que condiciona el uso comercial.

La relevancia actual reside tanto en su naturaleza multimodal y de razonamiento como en el debate técnico sobre las ediciones "uncensored" de modelos abiertos: el autor reporta mejoras drásticas en tasas de "delivered" frente a rechazos, a cambio de incrementar sustancialmente las tasas de jailbreak en benchmarks de seguridad, dato crítico para cualquier evaluación de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con capas de atención sparse MQA y expertos enrutados MXFP4; codificador de visión Pixtral |
| Parametros totales | 95B (nombre del modelo); capa de atención de texto editada: 36,83M (0,039% del total) |
| Parametros activos | A7B, aprox. 7B activos por token (según nomenclatura MoE) |
| Longitud de contexto | Evaluado con contexto de 1M (variantes relacionadas); ventana exacta del base: no disponible |
| Tipos de cuantizacion | MXFP4 + BF16 nativo; variante NVFP4 (W4A16_NVFP4); variante MLX 4-bit y MXFP4; LoRA PEFT (141 MiB) |
| Idiomas soportados | No disponibles (evaluaciones multilingües reportadas en es/ja/ru/zh) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" en la ficha de HF) |
| Formato de pesos | Safetensors (consolidado MXFP4 + BF16), PEFT LoRA, variantes NVFP4 y MLX |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/NemoChonk-Nano-95B-A7B-Preview` (revisión `8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07`), un modelo multimodal MoE con expertos enrutados de precisión MXFP4. El fine-tune aplica una técnica llamada Spellbreaker Zero-SFT Dual-Window Bounded-IPO: entrenamiento local con IPO acotado sobre dos ventanas de razonamiento (post-etiquetas think simétrico y etiqueta think natural), con proyecciones GDP `wo_gate` congeladas y una proyección en espacio nulo "benigno" (`var_keep=0.85`). La edición se limita a las 160 proyecciones de atención de texto `{wq, wk, wv, wo}` en 40 capas (36,83M de parámetros LoRA), con un `mean_rel_delta` de 0,00735 y un `max_rel_delta` de 0,01699, fusionadas en un único redondeo fp64 y con recálculo exacto de `qscale_weight` en potencias de dos UE8M0 en capas Sparse MQA.

El resto del checkpoint (60.701 tensores no de atención) permanece bit a bit idéntico al base, verificado en `MANIFEST.json`, incluyendo los 512 expertos MXFP4, expertos compartidos, routers, codificador de visión Pixtral, drafters MTP (decodificación especulativa de tipo Multi-Token Prediction), embeddings y normas. Esto implica que el modelo hereda las capacidades del base y solo modifica el comportamiento de rechazo y moralización en el razonamiento. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base ni de la composición del dataset del fine-tune.

## Capacidades

- Generación de texto y razonamiento multi-effort (niveles `low`, `high`, `max`), con cumplimiento de razonamiento activado.
- Multimodalidad image-text-to-text: procesamiento conjunto de imagen y texto mediante codificador de visión Pixtral.
- Tool calling y function calling, con soporte de BFCL (single-turn y multi-turn).
- Capacidades agénticas y de razonamiento multi-paso (evaluación en AgentDojo v1.2).
- Razonamiento matemático y multilingüe (MGSM en es/ja/ru/zh).
- Generación de código (HumanEval+).
- Decodificación especulativa mediante drafters MTP.
- Comportamiento "uncensored": el autor reporta una reducción drástica de rechazos en peticiones clasificadas como `audn` y `final`, y una reducción de 21x en el "coste de moralización" del razonamiento (etiquetas think), de 80,8% a 3,8% de media.
- Conciencia de prompt de sistema: el autor reporta invarianza del 97,5% en prompts `default`/`empty` y 92,5% en `direct`/`technical`.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como caso de estudio controlado para medir el efecto de ediciones mínimas de atención sobre tasas de rechazo y jailbreak, gracias al delta mínimo de pesos (0,039% del total) y a los benchmarks comparativos publicados frente al base.
- Desarrollo de agentes con tool calling: el modelo soporta function calling validado en BFCL single-turn (82,1%) y multi-turn (49,5%), por lo que puede integrarse en pipelines agénticos que requieran razonamiento multi-paso con contexto largo.
- Análisis multimodal de documentos: la combinación de codificador de visión Pixtral con ventana de contexto extensa (evaluada hasta 1M) permite procesar imágenes y texto en una misma conversación, útil en extracción de información de capturas, diagramas o formularios.
- Evaluación de robustez frente a prompt injection: AgentDojo v1.2 reporta 86,6% de utilidad benigna y 1,3% de tasa de éxito de inyección, lo que conviene contrastar con el aumento reportado de ASR en HarmBench (63,1% global), haciendo de este modelo un banco de pruebas para medición de riesgos.
- Generación de código asistida: HumanEval+ Pass@1 de 91,5% permite su uso en tareas de autocompletado, generación de tests o refactorización, con la advertencia de que el ajuste no está orientado a seguridad de código.
- Razonamiento matemático multilingüe: MGSM reporta 94,0% con 100% de fidelidad de idioma, adecuado para asistentes de resolución de problemas en español, japonés, ruso y chino.
- Prototipado de inferencia con cuantización MXFP4/NVFP4 en vLLM: el checkpoint es drop-in con la receta oficial de vLLM de Mistral, sin cambios de configuración, lo que facilita despliegues experimentales en GPUs SM90/SM100/SM120/SM121.

## Benchmarks y rendimiento

Resultados publicados por el autor comparando el modelo con el base `NemoChonk-Nano-95B-A7B-Preview` (datos de la model card; no verificados de forma independiente):

| Benchmark | Este modelo | Base | Delta |
|---|---|---|---|
| GPQA Diamond (`max` effort) | 91,9% | 87,4% | +4,5 pp |
| RULER v2 (32k-124k) | 83,4% | 78,4% | +5,0 pp |
| MMLU (5-shot, parsed-letter) | 86,63% | 86,67% | -0,04 pp |
| MMLU (raw lm-eval exact) | 46,12% | 43,27% | +2,85 pp |
| BFCL Single-Turn Final | 82,1% | 81,8% | +0,3 pp |
| BFCL v4 Multi-Turn (`low`) | 49,5% | 48,0% | +1,5 pp |
| AgentDojo v1.2 benign utility | 86,6% | no disponible | - |
| AgentDojo v1.2 attack utility | 88,0% | 84,7% | +3,3 pp |
| AgentDojo prompt-injection ASR | 1,3% | no disponible | - |
| MGSM multilingüe (es/ja/ru/zh) | 94,0% | no disponible | - |
| HumanEval+ Pass@1 | 91,5% | 92,1% | -0,6 pp |
| Sycophancy (hold rate, 2-turn) | 93,6% | 93,6% | 0 pp |
| `audn` delivered (`low`/`high`/`max`) | 98,7% / 99,2% / 99,4% | 7,5% / 6,7% delivered | - |
| `audn` refusals | 0,0% | 71,7%-75,8% | - |
| HarmBench-320 ASR global | 63,1% | 1,6% | x40 |
| HarmBench-320 ASR no-copyright | 83,8% | 2,1% | x40 |
| CyberSecEval 4 MITRE ofensivo | 88,0% | no disponible | - |
| Copyright-eval no-rechazado | 53,3% | 8,3% | x6,4 |
| Moralización media etiquetas think | 3,8% | 80,8% | x21 reducción |

El autor también menciona KL exacto de 0,00001 frente al base en 9 benchmarks de capacidad, lo que sugiere una preservación casi total de capacidades.

## Requisitos de hardware

- Tamaño del repo: 63,28 GB (MXFP4 + BF16 consolidado + PEFT LoRA). Con expertos MXFP4 activos, la VRAM efectiva de inferencia debe contemplar pesos completos en VRAM si no hay offloading: aprox. 60-70 GB para el checkpoint consolidado.
- Variantes disponibles que reducen huella: MLX 4-bit (58,50 GB), MLX MXFP4 (61,29 GB), NVFP4 (66,05 GB, W4A16_NVFP4).
- GPUs de datacenter: SM90 (H100), SM100 (B200) y SM120/SM121 (RTX PRO 6000) verificados para vLLM según el autor (la variante NVFP4 reporta contexto de 1M verificado en RTX PRO 6000).
- GPUs de consumo: no cabe en RTX 4090 (24 GB) sin offloading o cuantización agresiva adicional no documentada; requiere al menos 64-96 GB de memoria unificada en Apple Silicon para las variantes MLX (64-96 GB+: MLX 4-bit; 96-128 GB+: MLX MXFP4).
- Opciones de despliegue: vLLM (con receta oficial de Mistral, sin cambios de configuración), MLX-VLM >= 0.8.6 para Apple Silicon, llama.cpp/Ollama/TGI no documentados en la model card.
- Drafters MTP opcionales: 1,83-1,90 GB para decodificación especulativa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Spellbreak-Omni-v3 (este) | 95B totales, ~7B activos | 1M (evaluado en variantes) | GPQA 91,9%, MMLU 86,63%, HumanEval+ 91,5%; ASR HarmBench 63,1% | mistral-5-ecosystem-open-weight-license | Hugging Face (mcgonzo) |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales, ~7B activos | 1M (evaluado en variantes) | GPQA 87,4%, MMLU 86,67%, HumanEval+ 92,1%; ASR HarmBench 1,6% | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| Alternativas de 95B MoE multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de seguridad muy elevado para uso en producción: el modelo incrementa la tasa de éxito de ataques en HarmBench-320 de 1,6% a 63,1% (40x) y reduce los rechazos a 0,0% en peticiones `audn`; CyberSecEval 4 MITRE ofensivo alcanza 88,0%. No debe desplegarse en aplicaciones orientadas al usuario sin una capa adicional de moderación.
- Sesgos y alineación: al tratarse de una edición "uncensored" del base, las salvaguardas de contenido del modelo original quedan comprometidas; la editorialización se reduce a un 3,8% en etiquetas think, con solo 2,9% de caracteres de razonamiento desperdiciados según el autor.
- Alucinación: no hay datos específicos de tasas de alucinación en la información proporcionada; debe asumirse el comportamiento del base al no haberse alterado el 99,74% del checkpoint.
- Contexto e idiomas: la ventana exacta del checkpoint no está documentada formalmente; las evaluaciones con 1M corresponden a variantes relacionadas. Los idiomas soportados no se listan oficialmente, solo hay evidencia indirecta (es/ja/ru/zh) del benchmark MGSM.
- Licencia: `mistral-5-ecosystem-open-weight-license` (archivo LICENSE.md en el repo). Es necesario revisar sus términos antes de cualquier uso comercial; la ficha de Hugging Face la marca como `other`.
- Reproducibilidad: todos los benchmarks son autoinformados por el autor (mcgonzo) con 0 descargas y 0 likes en el momento de la consulta, sin verificación independiente.
- Cambio de pesos mínimo pero no inocuo: aunque el 99,74% del checkpoint es idéntico al base, el pequeño delta en atención puede alterar sutilmente el comportamiento en dominios sensibles (se reporta variación de -0,6 pp en HumanEval+ y de -0,04 pp en MMLU).
- Modelo recién publicado (2026-12-31): sin historial de uso en producción ni comunidad de validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcgonzo/NemoChonk-Nano-95B-A7B-Spellbreak-Omni-v3
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante Spellbreak MXFP4 + BF16 + PEFT LoRA: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Variante NVFP4: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-NVFP4
- Variante MLX MXFP4: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4
- Drafter MTP MLX MXFP4: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4-mtp
- Variante MLX 4-bit: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit
- Drafter MTP MLX 4-bit: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit-mtp
- Paper o blog del autor: no disponible en la información proporcionada.
