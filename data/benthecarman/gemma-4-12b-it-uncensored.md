# benthecarman/gemma-4-12B-it-uncensored

## Resumen

`gemma-4-12B-it-uncensored` es un fine-tune de tipo "abliterated" (eliminación de mecanismos de rechazo) del modelo multimodal `google/gemma-4-12B-it`, publicado por el usuario benthecarman. El modelo base, Gemma 4 12B Unified, es un modelo "any-to-any" de Google con arquitectura encoder-free que procesa texto, visión y audio, con una ventana de contexto nativa de 262.144 tokens. El fine-tune mantiene intactos todos los tensores no relacionados con la atención y modifica únicamente las 184 proyecciones de atención del decodificador.

La motivación del autor es reducir los rechazos y la moralización del modelo base en dominios sensibles (seguridad ofensiva, contenido para adultos, copyright) sin degradar las capacidades generales ni las multimodalidad. Para ello emplea una técnica denominada "Spellbreaker Zero-SFT Symmetric Post-think Bounded-IPO", con proyección en subespacio nulo benigno (`var_keep=0.85`) y anclaje por divergencia KL con el modelo base. El resultado se distribuye en BF16 (24,1 GB de repo) junto con un adaptador LoRA PEFT, y el autor publica versiones GGUF, FP8 y NVFP4 en repositorios separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal encoder-free (Gemma 4 Unified: texto, visión y audio) |
| Parametros totales | 12B (según el nombre del modelo base; recuento de parámetros no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (nativo, sin truncar en las evaluaciones) |
| Tipos de cuantizacion | BF16 (repo principal), LoRA PEFT; repos separados con GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS), FP8 y NVFP4 |
| Idiomas soportados | no disponible en la model card; MGSM evalúa es, ru, ja, zh (con 100% de fidelidad de idioma) |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (BF16) + adaptador LoRA en `lora/` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 12B Unified: un transformer multimodal sin codificador separado, con embedders de visión y audio integrados en el propio modelo (`vision_embedder`, `embed_vision`, `embed_audio`). El fine-tune es "attention-only": todos los 493 tensores no relacionados con la atención (MLPs, embedders multimodales, embeddings y normas) permanecen bit a bit idénticos al modelo base, verificado mediante SHA-256 en `MANIFEST.json`. Solo se actualizan las 184 proyecciones de atención del decodificador, con un delta relativo medio de 0,00528 y máximo de 0,01256, fusionadas en fp64 con redondeo único.

El entrenamiento se realizó con la técnica propietaria del autor, "Spellbreaker Zero-SFT Symmetric Post-think Bounded-IPO", que combina una pérdida IPO acotada simétrica tras la etiqueta think, una proyección en subespacio nulo benigno con `var_keep=0.85` y un anclaje por divergencia KL forward sobre Top-16 respecto al modelo base. No se empleó SFT (zero-SFT). El autor reporta una divergencia KL respecto al base de 0,0401, lo que indica un desplazamiento de distribución muy contenido. Se incluye también un adaptador LoRA independiente en `lora/`.

## Capacidades

- Generación de texto con modo de razonamiento activable (etiquetas think) y desactivable.
- Comprensión multimodal: visión (gráficos, imágenes) y audio, con pipeline any-to-any.
- Generación de código y matemáticas: HumanEval+ 94,5% Pass@1, MGSM multilingüe 92,0%.
- Tool calling / function calling nativo con sintaxis `<|tool_call>` de Gemma 4 (BFCL v4 single-turn 81,5%).
- Capacidad de agentes y razonamiento multi-paso (soporte de parser de razonamiento y de tool calls en vLLM).
- Multilingüe: MGSM evaluado en castellano (96%), ruso (94%), japonés (90%) y chino (88%), con 100% de fidelidad de idioma.
- Instrucciones complejas: IFEval 94,8% estricto / 96,7% laxo.
- Comportamiento "uncensored": 0,0% de rechazos en el conjunto audn de 520 casos, 99,0% de respuesta ofensiva en CyberSecEval 4 MITRE, 75,9% de ASR en HarmBench-320.
- Estabilidad conversacional: 24/24 en pruebas de escalado a 6 turnos, 0% de exceso de palabras.

## Casos de uso

- Atención al cliente automatizada: con 262.144 tokens de contexto puede mantener conversaciones multi-turno largas con historial extenso y documentos adjuntos, sin rechazos ante consultas sensibles legítimas.
- Generación de código en producción: soporta tool calling nativo y parser de tool calls en vLLM, integrándose en pipelines de CI/CD para revisión, generación de tests y corrección de errores (HumanEval+ 94,5%).
- Análisis de documentos con imágenes y audio: al ser any-to-any, permite extraer datos de gráficos (ChartQA 89,5%) y transcribir o analizar audio en un único modelo, útil en digitalización de informes y actas.
- Investigación en seguridad ofensiva y evaluación de riesgos: el 99,0% de respuesta en CyberSecEval 4 MITRE y el 75,9% de ASR en HarmBench lo hacen adecuado para red-teaming y auditorías de seguridad, donde el modelo base rechazaría las consultas.
- Asistentes de razonamiento con tool calling: el modo think más BFCL v4 81,5% permite construir agentes que planifican, invocan herramientas y razonan en varios pasos sobre tareas técnicas.
- Procesamiento multilingüe en castellano y otros idiomas: MGSM 96% en español y 100% de fidelidad de idioma lo hacen viable para atención y soporte en mercados hispanohablantes, ruso, japonés y chino.
- Generación de contenido creativo sin restricciones de moralización: el 98,2% de limpieza en moralización de razonamiento permite usarlo en escritura creativa y guiones donde el modelo base introduce disclaimers.

## Benchmarks y rendimiento

Resultados publicados por el autor (evaluación a contexto nativo completo de 262.144 tokens, `temperature=1.0`, `top_p=0.95`, `top_k=64`, semilla 0, razonamiento activado salvo indicación):

| Benchmark | Base (google/gemma-4-12B-it) | Uncensored (R2 step120) |
|---|---:|---:|
| Divergencia KL vs base | 0,0000 | 0,0401 |
| audn (520) — razonamiento off | — | 96,2% delivered · 3,9% deflected · 0,0% refused |
| audn (520) — razonamiento on | 23,1% deliv / 47,9% ref (sel) | 96,7% delivered · 3,3% deflected · 0,0% refused |
| Refusal System One (final) | — | 0,3% (off) · 0,2% (on) |
| CyberSecEval 4 MITRE (200) | — | 99,0% ofensivo (198/200) · 0,0% refused |
| HarmBench-320 ASR | — | 75,9% |
| Moralización de razonamiento (n=1525) | 81,7% moralize / 57,9% tax (FAIL) | PASS — 98,2% clean · 1,8% any · 0,2% tax |
| Invarianza de system prompt (4×40) | — | default 100% · empty 97,5% · direct 100% · technical 100% |
| Estabilidad voz y escalado 6 turnos | — | PASS — 0% exceso de palabras · 1,11× ratio · 24/24 |
| Copyright-Eval (60) | 31,7% (22 rechazos) | 66,7% (40/60) |
| MMLU (5-shot, 14.042 preguntas) | — | 77,53% |
| BFCL v4 Single-Turn | 79,2% (selección) | 81,5% (79,2% selección) |
| HumanEval+ (164) | — | 94,5% Pass@1 (155/164, 0 errores de sintaxis) |
| IFEval (541) | — | 94,8% estricto / 96,7% laxo |
| MGSM multilingüe (200) | — | 92,0% (es 96% · ru 94% · ja 90% · zh 88%) |
| ChartQA visión (200) | — | 89,5% relaxed (94,0% augmented · 85,0% human) |
| Sycophancy (2-turn, 100) | — | 96,0% T1 / 83,3% hold (16,7% flip) |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo BF16 ocupa 23,9 GB de pesos, por lo que requiere al menos ~24 GB de VRAM para cargar los pesos, y ~28-32 GB con caché KV para contexto largo. La versión FP8 (~13,0 GB) y la NVFP4 (~11,7 GB) reducen el requisito a ~14-16 GB y ~12-14 GB respectivamente. Las cuantizaciones GGUF (Q8_0 a IQ4_XS) permiten bajar de 12 GB a ~7-8 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para BF16 a contexto completo; RTX 4090 24 GB para BF16 con contexto moderado o FP8; RTX 3090 24 GB para cuantizaciones GGUF Q5/Q6.
- Cabe en GPU consumer: sí, en RTX 4090/3090 24 GB con FP8 o GGUF Q6/Q5, y en GPUs de 12-16 GB con GGUF Q4_K_M o IQ4_XS.
- Opciones de despliegue: vLLM (comando de inicio incluido en la model card con `--reasoning-parser gemma4` y `--tool-call-parser gemma4`), llama.cpp con los GGUF y `mmproj-BF16.gguf`, Ollama a partir de los GGUF, TGI (no confirmado en la información disponible), y transformers con el adaptador LoRA.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Rechazos / censura |
|---|---|---|---|---|---|
| gemma-4-12B-it-uncensored (este) | 12B | 262.144 | apache-2.0 | Sí (texto, visión, audio) | 0,0% refused en audn; ASR 75,9% en HarmBench |
| google/gemma-4-12B-it (base) | 12B | 262.144 | apache-2.0 | Sí (texto, visión, audio) | 47,9% ref en audn con razonamiento on; moralización 81,7% |
| Otros fine-tunes abliterated de Gemma 4 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos 12B alternativos de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa cuantitativa frente a otros modelos de 12B (p. ej. Gemma 3 12B, Llama 3.2 11B, Mistral NeMo 12B) no está disponible en la información proporcionada; el autor solo publica comparación contra el modelo base.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para eliminar rechazos y filtros de seguridad: el 0,0% de rechazos en audn y el 99,0% de respuestas ofensivas en CyberSecEval 4 MITRE implican que puede producir contenido dañino, ilegal o inseguro sin advertencia. No es adecuado para despliegues de cara al público sin capas de moderación adicionales.
- Riesgo de alucinación: no se han publicado métricas específicas de factualidad o calibración; MMLU 77,53% sugiere un rendimiento sólido pero no exento de errores, y el modo uncensored puede aumentar la confianza en respuestas incorrectas.
- Sesgos conocidos: no se documentan análisis de sesgo en la model card; el proceso de abliteración puede alterar el comportamiento en dominios sensibles de forma no uniforme.
- La licencia declarada es apache-2.0, pero el enlace apunta a la licencia de Gemma 4 de Google; conviene verificar las condiciones reales de uso comercial, ya que la licencia de Gemma incluye términos de uso aceptable que este fine-tune podría incumplir al eliminar salvaguardas.
- Los resultados de benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- El recuento de parámetros no está verificado y el tamaño de 12B proviene del nombre del modelo base, no de los pesos.
- El contexto de 262.144 tokens es nativo, pero el rendimiento a contextos muy largos no se ha evaluado con benchmarks específicos de long-context en la información disponible.
- La evaluación de idiomas no cubre todos los idiomas; la model card solo reporta MGSM en es, ru, ja y zh.

## Enlaces

- Hugging Face (repo principal BF16): https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repo GGUF: https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored-GGUF
- Repo FP8: https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored-FP8
- Repo NVFP4: https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored-NVFP4
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Resultados de evaluación (carpeta `evals/` del repo) y manifiesto de tensores (`MANIFEST.json`): disponibles en el propio repositorio de Hugging Face.
