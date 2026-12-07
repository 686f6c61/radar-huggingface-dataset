# cooler8/Inkling2-yejintuning1

## Resumen

Inkling2-yejintuning1 es un ajuste fino (fine-tuning) del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario cooler8. Se trata de una adaptación especializada en coreano con capacidades de razonamiento, construida sobre una arquitectura MoE (Mixture of Experts) con mecanismo de bucle (Looped MoE Transformer) de 26,39B parámetros totales y 5,4B activos. El modelo resultante tiene 27.153.053.184 parámetros (27,15B), empaquetados en MXFP8 para su uso eficiente en inferencia.

El objetivo principal del ajuste es mejorar el rendimiento en tareas de conocimiento y razonamiento en coreano (licencias profesionales, cultura tradicional, historia, derecho, comprensión lectora) sin sacrificar la profundidad del razonamiento nativo del modelo base. Para ello se empleó RFT (Rejection Fine-Tuning) on-policy con trazas de razonamiento verificadas extraídas del propio modelo base, junto con un modo de inyección directa de conocimiento con effort=0.

Es relevante porque demuestra un flujo de trabajo de ajuste fino limpio (0,000% de contaminación en benchmarks de evaluación) sobre un modelo MoE con soporte nativo de cuantización MXFP8 y compatibilidad con vLLM 0.35 y SGLang. El modelo mantiene licencia Apache-2.0 y soporta entrada image-text-to-text, aunque el ajuste se centra en texto coreano e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped MoE Transformer (24 capas, 128 expertos) |
| Parametros totales | 27.153.053.184 (27,15B) |
| Parametros activos | 5,4B |
| Longitud de contexto | no disponible (max_seq_length de entrenamiento: 2560) |
| Tipos de cuantizacion | MXFP8 (nativo, F8_E4M3 + escalas ue8m0 U8); BF16 para el merge |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache-2.0 (hereda la Model Acceptable Use Policy de Thinking Machines Lab) |
| Formato de pesos | safetensors (6 shards, 27,08 GiB en MXFP8) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Looped MoE Transformer del Inkling-2-Mini, con 24 capas y 128 expertos en el backbone MoE compartido. El ajuste fino se realizó mediante LoRA en BF16 completo (r=32, alpha=64, lr=5e-05) sobre atención y los 128 expertos MoE, manteniendo congelado el torreón de visión. El merge se aplicó con un escalado óptimo de alpha de 0,50x (lora_alpha=32) y se repackó de forma bit-exacta a MXFP8 (scale_exact_match=1.000000, max_abs_err=0.0 respecto a layers.20 del upstream).

El entrenamiento combinó dos modos: un modo de razonamiento con 7.294 muestras (88% on-policy nativo, con trazas de razonamiento verificadas extraídas del propio Inkling-2-Mini, avg_think_chars=1447) y un modo de conocimiento directo con effort=0 y 9.042 muestras. En total, 16.336 muestras (15.928 dentro de max_seq_length=2560), todas sometidas a decontaminación estricta de 13-gramas contra 1.170.030 13-gramas de evaluación (0 hits). Se supervisó el span exacto de generación en la plantilla de chat (n_mm=2), incluyendo los tokens de transición, y se calibró el effort por defecto a 0,08 para evitar truncamiento de pensamiento en el límite de 8K.

## Capacidades

- Generación de texto y razonamiento multi-paso en coreano e inglés, con trazas de pensamiento nativas (etiquetas think).
- Conocimiento especializado en coreano: licencias profesionales nacionales, cultura y historia tradicional, derecho, sentido común y comprensión lectora.
- Razonamiento STEM y matemáticas (evaluado en Hard-STEM-500).
- Seguimiento de instrucciones verificable en coreano (IFEval-Ko-342).
- Capacidad multimodal de entrada image-text-to-text heredada del modelo base (torreón de visión congelado durante el ajuste).
- Modos de esfuerzo de razonamiento configurables: high (0,9), medium (0,7), low (0,2), none (0), con effort por defecto de 0,08.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible de forma explícita, aunque el razonamiento multi-paso está presente.

## Casos de uso

- Preparación de exámenes de licencias profesionales coreanas: el modelo inyecta conocimiento de licencias nacionales y puede resolver preguntas tipo KMMLU-Pro con razonamiento multi-paso, adecuado para plataformas de estudio y simulacros.
- Atención al cliente en coreano: gestiona conversaciones multi-turno con conocimiento de cultura y derecho coreano, útil para sectores de servicios y administración.
- Asistencia en comprensión lectora y análisis de textos coreanos: su rendimiento en KoBALT y CLIcK lo hace apto para tareas de lectura comprensiva y evaluación lingüística.
- Generación de contenido educativo en STEM: con Hard-STEM-500 como referencia, puede apoyar tutorización de matemáticas y ciencias en coreano.
- Evaluación de instrucciones y agentes conversacionales: el alto rendimiento en IFEval-Ko-342 (0,9327 estricto) lo hace útil para validar pipelines de instrucciones en coreano.
- Investigación en ajuste fino y decontaminación: sirve como referencia reproducible de un flujo RFT on-policy con 0% de contaminación y repack MXFP8 bit-exacto.
- Despliegue en producción con vLLM 0.35 o SGLang: su compatibilidad nativa con MXFP8 y reasoning-parser inkling permite servirlo en infraestructura H200/Blackwell con tensor-parallel-size 1.

## Benchmarks y rendimiento

Comparativa pareada (1.625 ítems idénticos, max_tokens=8192) frente al modelo base sin ajustar:

| Benchmark | Inkling-2-Mini (base) | Inkling2-yejintuning1 | Delta |
|---|---|---|---|
| KMMLU-Pro (353) | 0,6572 | 0,7025 | +0,0453 |
| CLIcK (399) | 0,7569 | 0,7744 | +0,0175 |
| Ko-MuSR (250) | 0,7440 | 0,7320 | -0,0120 |
| Com2-Ko (250) | 0,7000 | 0,7120 | +0,0120 |
| KoBALT (175, estricto) | 0,5429 | 0,5886 | +0,0457 |
| IFEval-Ko (100, estricto/mean4) | 0,8800 / 0,9008 | 0,9500 / 0,9622 | +0,0700 |
| Hard-STEM (100) | 0,8200 | 0,8200 | +0,0000 |
| Proxy 7-Bench (kai7_strict / mean4) | 0,6211 / 0,6240 | 0,6466 / 0,6483 | +0,0255 |
| Tokens medios 4-Bench | 1065 | 836 | -228 |

Evaluación local completa (eval8, 8.209 ítems, effort=0,08, T=1,0, top_p=0,95, max_tokens=8192):

| Benchmark | Ítems | Resultado | Tasa de truncamiento |
|---|---|---|---|
| KMMLU-Pro | 2.822 | 0,6733 | 1,95% |
| CLIcK | 1.995 | 0,7860 | 0,65% |
| Ko-MuSR | 750 | 0,7653 | 0,00% |
| Com2-Ko | 500 | 0,7120 | 0,00% |
| KoBALT-700 (estricto) | 700 | 0,5500 | 5,00% |
| IFEval-Ko-342 (estricto/mean4) | 342 | 0,9327 / 0,9462 | 0,00% |
| Hard-STEM-500 | 500 | 0,8260 | 0,00% |
| Multi-Marker-600 | 600 | 0,7417 | 0,00% |
| Proxy 7-Bench (kai7_strict / mean4) | 8.209 | 0,6410 / 0,6430 | - |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 27,08 GiB en MXFP8 (6 shards); en BF16 se requeriría aproximadamente el doble (unos 54 GiB).
- GPU recomendadas: H200 y Blackwell (según el ejemplo de serving con SGLang), así como A100 80GB y H100 para despliegue en MXFP8.
- Cabe en GPU consumer: no de forma holgada; 27 GiB en MXFP8 no entra en GPUs de 24 GB (RTX 4090) sin cuantización adicional no documentada. No disponible confirmación de soporte en GPUs consumer.
- Opciones de despliegue: vLLM 0.35.0+ (con --reasoning-parser inkling), SGLang (--reasoning-parser inkling), transformers.
- Latencia y throughput estimados: no disponible; el modelo reporta una reducción de 228 tokens medios en el proxy de 4 benchmarks, lo que sugiere menor coste de generación frente al base.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling2-yejintuning1 | 27,15B | 5,4B | no disponible | Apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | 26,39B | 5,4B | no disponible | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE coreano de ~27B) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explícitamente; al ser un ajuste sobre un modelo base, puede heredar sesgos del upstream.
- Riesgo de alucinación: presente como en cualquier LLM; el modo de conocimiento directo (effort=0) puede aumentar el riesgo de respuestas sin razonamiento explícito.
- Limitaciones de contexto: la longitud de contexto nativa no está documentada; el entrenamiento usó max_seq_length=2560 y la evaluación con cap de 8192 muestra truncamiento en KoBALT (5,00%) y KMMLU-Pro (1,95%).
- Limitaciones de idioma: solo coreano e inglés; no se garantiza rendimiento en otros idiomas.
- Restricciones de licencia: Apache-2.0, pero hereda la Model Acceptable Use Policy de Thinking Machines Lab, que puede imponer condiciones adicionales al uso comercial.
- Caveat para producción: el modelo está empaquetado en MXFP8 con quant_method "inkling2", lo que requiere versiones específicas de vLLM (0.35+) o SGLang; no se garantiza compatibilidad con otras herramientas.
- El ajuste congela el torreón de visión, por lo que las capacidades multimodales no se han mejorado respecto al base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cooler8/Inkling2-yejintuning1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
