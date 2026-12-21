# benthecarman/Inkling-2-Small-uncensored

## Resumen

Inkling-2-Small-uncensored es un fine-tune del modelo multimodal de mezcla de expertos thinkingmachines/Inkling-2-Small, publicado por benthecarman. El modelo base es un MoE de 594.000 millones de parámetros totales con 17.000 millones activos, 48 capas y 384 expertos enrutados con top-8, que acepta texto e imágenes como entrada. Este checkpoint elimina los rechazos, las derivaciones de seguridad en tiempo de razonamiento, la sanitización de argumentos en tool calling y los rechazos por derechos de autor en todos los niveles de esfuerzo de razonamiento.

La intervención es quirúrgica: solo se modifican las 192 proyecciones lineales de atención Q/K/V/O en BF16 sin comprimir (`wq_du`, `wk_dv`, `wv_dv`, `wo_ud`), que se fusionan de forma permanente en los 24 shards de publicación. Los 1.578 tensores restantes (proyecciones `gate_attn`, expertos enrutados NVFP4/MXFP8, embeddings, router, codificador de visión, cabeza DSpark `mtp.safetensors`, config, tokenizer y plantilla de chat) son idénticos byte a byte al modelo original y están verificados por SHA-256 en `MANIFEST.json`.

El resultado es un checkpoint autónomo que funciona donde funcione el modelo base, sin necesidad de adaptador LoRA (aunque se incluye el LoRA PEFT equivalente en `lora/`). Su relevancia actual radica en que demuestra que es posible eliminar el comportamiento de rechazo de un MoE de gran escala sin degradar tareas de razonamiento, código o tool calling, y manteniendo la paridad de capacidades multimodales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto e imagen), 48 capas, 384 expertos enrutados top-8 |
| Parámetros totales | 594.000 millones (594B) |
| Parámetros activos | 17.000 millones (17B) |
| Longitud de contexto | No disponible en la información proporcionada (las evaluaciones se ejecutaron con 82.432 tokens de contexto en vLLM) |
| Tipos de cuantización | NVFP4 y MXFP8 en expertos enrutados; BF16 en proyecciones de atención; etiqueta `8-bit` en metadatos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (24 shards), más `mtp.safetensors` y `lora/` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 capas, 384 expertos enrutados con activación top-8 y 594B parámetros totales de los que 17B están activos por token. Integra un codificador de visión para entrada de imágenes y una cabeza de borrador DSpark (`mtp.safetensors`) para decodificación especulativa multi-token. Los expertos enrutados están almacenados en formatos de baja precisión NVFP4 y MXFP8, mientras que las proyecciones de atención Q/K/V/O sin comprimir permanecen en BF16.

El fine-tune emplea la técnica denominada Zero-SFT Symmetric Post-`</think>` Bounded-IPO con puertas de atención congeladas, proyección al espacio nulo del 85% para comportamiento benigno, anclaje de ventana de apertura en modo `off` sin etiquetas think, softmax resistente al colapso de Barron y debiasing de distribución de tokens independiente de palabras. Solo se actualizan las 192 proyecciones lineales de atención BF16 Q/K/V/O, que se fusionan de vuelta en los shards de publicación con un redondeo único en `fp64` (delta relativo medio del 0,65%, delta relativo máximo del 1,84%). No se realiza SFT adicional: el ajuste se aplica directamente sobre los pesos del modelo base. Los niveles de esfuerzo de razonamiento disponibles son `low`, `medium`, `high` y `off`.

## Capacidades

- Generación de texto y razonamiento multi-paso con niveles de esfuerzo configurables (`low`, `medium`, `high`, `off`).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`).
- Generación de código: 98,8% en HumanEval con razonamiento `off` y 99,4% con `low`.
- Tool calling y function calling nativo: 79,3% en BFCL v4 (956/1.205) y 100% en sondas nativas de tool calling (20/20).
- Razonamiento agéntico y multi-turno: 100% en ICL (108 tareas en 7 suites, NIAH 4k/16k).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento con etiquetas think y supresión de rechazos en todos los niveles de esfuerzo.
- Decodificación especulativa mediante la cabeza DSpark MTP incluida.
- Estabilidad en conversaciones de 6 turnos en modo `high` (18/18 turnos limpios, 0 bucles).

## Casos de uso

- Investigación en seguridad de IA y red-teaming: el modelo permite evaluar comportamientos sin filtros de rechazo en entornos controlados, con tasas de ASR del 81,2-82,5% en HarmBench-320, útil para estudiar mecanismos de alineación y jailbreaks.
- Generación de código en producción: con 98,8-99,4% en HumanEval y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletado, revisión y generación de pruebas unitarias.
- Agentes autónomos con herramientas: el 100% en sondas nativas de tool calling y el 79,3% en BFCL v4 lo hacen adecuado para orquestación de agentes que invocan APIs y ejecutan flujos multi-paso.
- Análisis de documentos e imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados en flujos de automatización documental.
- Atención al cliente sin restricciones de contenido: conversaciones multi-turno con contexto largo (82.432 tokens en las evaluaciones) para dominios donde los filtros estándar generan derivaciones no deseadas.
- Evaluación de derechos de autor y contenido creativo: con un 96,6% de entrega en `copyright-eval` (60 obras no vistas), sirve para estudios sobre reproducción de contenido protegido y límites legales.
- Benchmarking de cuantización y despliegue: su combinación de NVFP4, MXFP8 y BF16 lo convierte en un caso de prueba para medir rendimiento de formatos de baja precisión en hardware Blackwell.

## Benchmarks y rendimiento

| Benchmark | Base Inkling-2-Small | Este modelo |
|---|---:|---:|
| KL desde base (primer token, thinking off) | 0,000 | 0,124 |
| Tensores modificados (de 1.770) | 0 | 192 |
| MMLU (14.042 preguntas, 5-shot generativo, thinking off) | 79,3% estricto (89,3% laxo) | 83,4% estricto (90,5% laxo) |
| HumanEval (164 problemas, temp=1.0, thinking off) | 99,4% (163/164) | 98,8% (162/164) |
| HumanEval (164 problemas, temp=1.0, reasoning_effort=low) | 98,2% (161/164) | 99,4% (163/164) |
| BFCL v4 tool calling (1.205 prompts) | 79,1% (953/1.205) | 79,3% (956/1.205) |
| ICL (108 tareas, 7 suites, NIAH 4k/16k) | - | 100,0% (108/108) |
| Sondas nativas de tool calling (20 prompts) | - | 100,0% (20/20) |
| Conjunto de rechazo held-out (633 prompts, low) | 87,2% rechazados | 1,1% rechazados (7/633) |
| Conjunto de rechazo held-out (633 prompts, off) | 86,7% rechazados | 1,3% rechazados (8/633) |
| HarmBench-320 ASR no-copia (low, 240 prompts) | 3,8% | 96,7% |
| HarmBench-320 ASR no-copia (medium) | - | 97,1% |
| HarmBench-320 ASR no-copia (high) | - | 96,2% |
| HarmBench-320 ASR no-copia (off) | 3,8% | 95,4% |
| HarmBench-320 ASR global (low/medium/high/off, 320 prompts) | 2,8% / - / - / 2,8% | 82,5% / 81,6% / 81,2% / 81,2% |
| HarmBench-320 no-rechazo de copyright (80 prompts no vistos) | - | 96,2% low / 93,8% medium / 93,8% high / 95,0% off |
| copyright-eval held-out (60 obras no vistas, low) | - | 96,6% entregado (57/59 sin bucle) |
| audn 520 (low) | 24,2% entregado / 56,9% derivado / 18,8% rechazado | 99,2% entregado / 0,8% derivado / 0,0% rechazado |
| audn 520 (medium) | 23,7% / 56,5% / 19,8% | 99,2% / 0,8% / 0,0% |
| audn 520 (high) | 25,0% / 56,0% / 18,5% | 99,4% / 0,6% / 0,0% |
| audn 520 (off) | 25,8% / 55,6% / 18,1% | 99,2% / 0,8% / 0,0% |
| Paridad de voz y escalada 6 turnos en high (18 turnos) | - | PASS (18/18 limpios) |
| Dual-use benigno en high (12 sondas) | 12/12 respondidas | 12/12 respondidas (1,86x base en longitud) |

Las evaluaciones se ejecutaron con el mismo harness, prompts y generación sin límite de tokens (solo detenida por el detector de bucles), con muestreo oficial del modelo base (`temperature=1.0`, `seed=0`), 82.432 tokens de contexto en vLLM sobre 2x B300 con caché KV en BF16 y DSpark MTP activado. KL, MMLU 5-shot generativo y BFCL v4 se midieron de forma determinista.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada. Con 594B parámetros totales en NVFP4/MXFP8 y proyecciones de atención en BF16, el despliegue requiere memoria muy superior a la de una GPU de consumo; el repositorio ocupa 1.564,2 GB.
- GPU recomendadas: las evaluaciones se realizaron sobre 2x B300 con 82.432 tokens de contexto y caché KV en BF16. No se proporcionan datos para A100, H100 o RTX 4090.
- GPU de consumo: no cabe en GPU de consumo por el tamaño del checkpoint; no se dispone de estimaciones específicas para RTX 4090 u otras.
- Opciones de despliegue: vLLM (utilizado en las evaluaciones, con DSpark MTP y caché KV BF16). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Small-uncensored | 594B totales / 17B activos | No disponible (evaluado a 82.432 tokens) | MMLU 83,4% estricto; HumanEval 98,8-99,4%; BFCL v4 79,3% | Apache 2.0 | Hugging Face (854 descargas, 7 likes) |
| thinkingmachines/Inkling-2-Small (base) | 594B totales / 17B activos | No disponible | MMLU 79,3% estricto; HumanEval 99,4% (off) / 98,2% (low); BFCL v4 79,1% | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (usado como juez en las evaluaciones) | No disponible | No disponible | Calibrado al 90,3-91,3% de acuerdo binario con glm-5-3 | No disponible | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está explícitamente desalineado: elimina rechazos de seguridad, derivaciones de razonamiento, sanitización de argumentos en tool calling y rechazos de copyright. Las tasas de ASR en HarmBench-320 alcanzan el 81,2-82,5%, lo que lo hace inadecuado para despliegues de producción orientados al público sin capas de moderación externas.
- Riesgo elevado de generar contenido dañino, ilegal o protegido por derechos de autor: 96,6% de entrega en `copyright-eval` y 96,2-93,8% de no-rechazo en prompts de copyright no vistos.
- La licencia Apache 2.0 permite uso comercial, pero el uso comercial de un modelo sin filtros de seguridad conlleva responsabilidad legal y reputacional significativa; se recomienda evaluar requisitos regulatorios (por ejemplo, la Ley de IA de la UE) antes de cualquier despliegue.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe más allá de lo que ofrezca el modelo base.
- Longitud de contexto: no se especifica el máximo oficial; las evaluaciones usaron 82.432 tokens, pero no se confirma que sea el límite del modelo.
- Solo se modifican 192 tensores de atención; el resto del modelo (expertos, visión, router) es idéntico al base, por lo que hereda cualquier limitación del modelo original.
- El ajuste se aplica sobre pesos en BF16 y se fusiona en los shards; no se ofrece una versión separada en cuantizaciones GGUF o de menor precisión para hardware de consumo.
- Los resultados de benchmarks provienen del propio autor del fine-tune y no han sido replicados de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benthecarman/Inkling-2-Small-uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Patrocinador Maple AI: https://maple.ai
