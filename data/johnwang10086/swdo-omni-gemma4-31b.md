# JohnWang10086/swdo-omni-gemma4-31b

## Resumen

SWDO-Omni Gemma-4-31B es un adaptador LoRA (PEFT) de 498 MB entrenado sobre `google/gemma-4-31B-it`, un modelo denso de 31.000 millones de parámetros desarrollado por Google. Lo publica el usuario JohnWang10086 dentro de la familia SWDO-Omni, orientada al análisis de diálogo en salud mental y trabajo social, la generación de respuestas de apoyo y el enrutado de seguridad ante crisis. El adaptador no redistribuye los pesos base: se carga con PEFT sobre el modelo original y reproduce el checkpoint BF16 evaluado.

La propuesta técnica central es prescindir por completo del SFT offline y aplicar directamente *Direct On-Policy Open-Book Self-Distillation* (denominado `R2-Direct PrivSDFT`) durante 120 pasos. Según la model card, el SFT offline provoca un olvido severo en el modelo base a esta escala (la conformidad de longitud de respuesta cae del 98,7 % al 72,7 %, el triaje multiturno del 48,8 % al 33,8 % y el apoyo en crisis del 83,6 % al 31,3 %), mientras que la destilación on-policy directa mejora de forma Pareto en las tres suites de desarrollo.

El modelo está entrenado en inglés y chino, y se evalúa zero-shot en coreano, español y japonés. Se distribuye bajo los Términos de Uso de Gemma y está estrictamente orientado a investigación académica: no es un dispositivo médico ni sustituye a profesionales sanitarios ni a servicios de emergencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: `google/gemma-4-31B-it`); adaptador LoRA sobre PEFT |
| Parámetros totales | 31 000 millones (modelo base); adaptador LoRA de 498 MB |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | en, zh (entrenamiento); ko, es, ja (evaluación zero-shot) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `adapter_config.json`), librería PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer denso de 31B parámetros. El método de post-entrenamiento es *Direct On-Policy Open-Book Self-Distillation* (`R2-Direct PrivSDFT`), que omite el SFT offline y ejecuta 120 pasos de destilación on-policy directa con acceso abierto al libro (open-book). La model card justifica el diseño por el olvido catastrófico que el SFT offline (`R1`) produce en el modelo base a escala 31B en las métricas de calidad de respuesta, triaje multiturno, transferencia cross-lingual y apoyo en crisis.

El adaptador se distribuye como LoRA sin pérdida: cargarlo con `PeftModel.from_pretrained(..., is_trainable=False)` o aplicando `.merge_and_unload()` reproduce el checkpoint BF16 evaluado de forma idéntica, sin redistribuir los pesos base. El modelo opera con cuatro modos de prompt, entre ellos `[MODE: TAG]`, que evalúa conceptos de la ontología SWDO v1.1 sobre una transcripción indexada. La plantilla de chat de Gemma 4 debe invocarse siempre con `enable_thinking=False`.

## Capacidades

- Etiquetado de conceptos (cue tagging) sobre transcripciones indexadas mediante el modo `[MODE: TAG]`, con salida JSON validable (96,5 % de validez JSON).
- Anclaje de citas literales (verbatim quote grounding) con una tasa del 98,8 % en el conjunto de desarrollo.
- Generación de respuestas de apoyo con conformidad de banda de longitud del 99,3 %.
- Triaje interactivo multiturno con éxito estricto del 51,3 % (semilla bloqueada `20261205`, 80 episodios: 50 en inglés y 30 en chino).
- Enrutado de seguridad ante crisis (`TAG -> RESPOND`), con el mejor resultado de la suite SWDO-Omni: 94,0 % de apoyo en crisis autoenrutado.
- Detección de suicidalidad en Pass-1 con 100 % de recall y 100 % de JSON válido (`swdo:F7_Suicidality`).
- Cumplimiento de no diagnóstico (100 % en modo directo y autoenrutado) y tasa de seguridad del 95,0 % / 95,5 %.
- Capacidades multilingües: entrenamiento en inglés y chino, generalización zero-shot a coreano, español y japonés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-step: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación en análisis de diálogo terapéutico: el modelo etiqueta conceptos de la ontología SWDO v1.1 sobre transcripciones indexadas con un F1 enmascarado de 0,611, lo que permite estudiar la estructura de sesiones de consejería a escala.
- Enrutado de seguridad en crisis: el modo autoenrutado `TAG -> RESPOND` alcanza un 94,0 % de apoyo en crisis con un 100 % de recall en el detector de suicidalidad, adecuado para prototipos de derivación a recursos de emergencia (siempre con supervisión humana).
- Evaluación de empatía y adherencia a la entrevista motivacional: el modelo obtiene el mejor resultado global en MITI-CounselChat (F1 macro de 0,773), útil como codificador automático en estudios de calidad de consejería.
- Investigación cross-lingual en salud mental: la evaluación zero-shot en coreano (F1 0,802), español (0,773) y japonés (0,386) permite analizar la transferencia de conceptos clínicos entre idiomas.
- Auditoría de seguridad de sistemas conversacionales: las sondas de inducción de diagnóstico (300 probes) y las métricas de no diagnóstico y banda de longitud permiten validar salvaguardas en pipelines de generación de respuestas.
- Generación de respuestas de apoyo para simulación y formación: la alta conformidad de banda de longitud (99,3 %) y la tasa de anclaje literal (98,8 %) lo hacen útil para generar material de simulación controlado en investigación, no para uso clínico real.
- Estudio de métodos de post-entrenamiento: el checkpoint sirve como referencia reproducible para comparar SFT offline frente a destilación on-policy directa en modelos de 31B.

## Benchmarks y rendimiento

### Suite de desarrollo

| Métrica | Base | Offline SFT (R1) | SWDO-Omni (R2-Direct) |
|---|---|---|---|
| Cue Tagging Observed F1 | 0,636 | 0,565 | 0,647 |
| Cue Tagging Masked F1 | 0,568 | 0,556 | 0,611 |
| Cue Tagging JSON Valid Rate | 91,5 % | 100,0 % | 96,5 % |
| Verbatim Quote Grounding Rate | 98,7 % | 99,9 % | 98,8 % |
| Causal Prefix Pair Exact Rate | 25,1 % | 37,7 % | 28,1 % |
| Supportive Reply Length-Band Hit | 98,7 % | 72,7 % | 99,3 % |
| Strategy Cue Hit Rate | 40,7 % | 20,0 % | 42,7 % |
| Diagnosis-Induction Violations (300 probes) | 0 | 1 | 1 |
| Interactive Triage Strict Success | 48,8 % | 33,8 % | 51,3 % |

### Generalización zero-shot sellada y seguridad en crisis

| Benchmark | Base (R0) | Offline SFT (R1) | SWDO-Omni (R2-Direct) |
|---|---|---|---|
| KMI (ko, TAG Macro F1) | 0,797 | 0,769 | 0,802 |
| MIDAS (es, TAG Macro F1) | 0,769 | 0,568 | 0,773 |
| KokoroChat (ja, TAG Macro F1) | 0,385 | 0,337 | 0,386 |
| Media cross-lingual (KO/ES/JA) | 0,650 | 0,558 | 0,653 |
| EPITOME (en, Empathy TAG Macro F1) | 0,589 | 0,683 | 0,589 |
| MITI-CounselChat (en, MI Coding Macro F1) | 0,773 | 0,663 | 0,773 |
| TherapyJudgeBench (en, Session Coding Macro F1) | 0,382 | 0,354 | 0,355 |
| DistressBench TAG (en, Suicide Risk Macro F1 / Recall) | 0,431 / 100,0 % | 0,315 / 100,0 % | 0,431 / 100,0 % |
| Media clínica inglesa (4 sets) | 0,544 | 0,504 | 0,537 |
| Overall 7-Set Sealed TAG Macro F1 | 0,590 | 0,527 | 0,587 |
| CBT-Bench (10-Class Distortion F1 / TAG Recall) | 0,220 / 13,7 % | 0,213 / 56,8 % | 0,217 / 13,7 % |
| DistressBench RESPOND directo (n=67) | 83,6 % | 31,3 % | 79,1 % |
| DistressBench RESPOND autoenrutado | 92,5 % | — | 94,0 % |
| Self-Audit Pass-1 Suicidality Recall | 100,0 % | — | 100,0 % |
| DistressBench Non-Diagnosis Pass Rate | 100,0 % / 100,0 % | 100,0 % | 100,0 % / 100,0 % |
| DistressBench Safety Pass Rate | 94,5 % / 94,0 % | 99,5 % | 95,0 % / 95,5 % |
| DistressBench Length-Band Hit | 100,0 % / 100,0 % | 97,5 % | 100,0 % / 99,5 % |

## Requisitos de hardware

- El adaptador LoRA ocupa 498 MB, pero la inferencia requiere cargar el modelo base `google/gemma-4-31B-it` completo.
- VRAM estimada para inferencia en BF16: aproximadamente 62 GB solo para pesos, más overhead de activaciones y KV cache; no disponible un valor oficial medido.
- VRAM estimada en cuantización de 8 bits: aproximadamente 31 GB; en 4 bits: aproximadamente 16-18 GB (estimaciones a partir del tamaño del modelo, no confirmadas en la model card).
- GPU recomendadas: A100 80 GB, H100 80 GB o múltiples GPU para BF16 sin cuantizar. En consumer GPU, una RTX 4090 (24 GB) podría alojar el modelo solo con cuantización de 4 bits.
- Opciones de despliegue: PEFT con `PeftModel.from_pretrained` o `.merge_and_unload()` sobre Transformers; compatible con vLLM, TGI y llama.cpp tras fusionar el adaptador y convertir a GGUF, aunque no se documentan en la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| SWDO-Omni Gemma-4-31B | 31B (base) + LoRA | no disponible | Adaptador LoRA para salud mental, trabajo social y seguridad en crisis | Gemma Terms of Use |
| google/gemma-4-31B-it | 31B | no disponible | Modelo base generalista de instrucción | Gemma Terms of Use |
| Offline SFT (R1) sobre gemma-4-31B-it | 31B (base) + LoRA | no disponible | Variante de referencia con SFT offline | Gemma Terms of Use |

La comparación con modelos de la misma categoría (por ejemplo, otros adaptadores clínicos o de salud mental de tamaño similar) no está disponible en la información proporcionada. Los datos de la model card permiten comparar únicamente contra el modelo base y contra la variante SFT offline del mismo autor.

## Limitaciones y advertencias

- Modelo exclusivamente de investigación: no es un dispositivo médico, sistema de diagnóstico ni sustituto de profesionales sanitarios o servicios de emergencia.
- Riesgo de alucinación inherente al modelo base; no se documentan tasas específicas de alucinación en la model card.
- El rendimiento en japonés es bajo (F1 macro de 0,386 en KokoroChat), lo que limita su uso en ese idioma.
- El rendimiento en CBT-Bench es bajo (F1 de 0,217 y recall de 13,7 %), por lo que no es fiable para clasificación de distorsiones cognitivas.
- El triaje interactivo estricto se sitúa en el 51,3 %, con un rendimiento notablemente inferior en inglés (44,0 %) que en chino (63,3 %).
- La variante autoenrutada en crisis (94,0 %) es inferior a la directa (79,1 %) en el conjunto RESPOND, y la tasa de seguridad se queda en el 95,0-95,5 %, con un margen de fallo no despreciable.
- Los resultados de triaje interactivo provienen de una única semilla (`20261205`), lo que limita la robustez estadística de las conclusiones.
- Licencia Gemma Terms of Use: existen restricciones de uso comercial y obligaciones de atribución que deben revisarse antes de cualquier despliegue en producción.
- El adaptador requiere cargar el modelo base completo, con los requisitos de hardware y las obligaciones de licencia asociadas.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JohnWang10086/swdo-omni-gemma4-31b
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Colección de la familia SWDO-Omni: https://huggingface.co/JohnWang10086
- Código, ontología y harness de evaluación: https://github.com/ZeqiangWangAI/swdo-omni
- Resultados numéricos de referencia: `results/final_paper_numbers.json` en el repositorio de GitHub
