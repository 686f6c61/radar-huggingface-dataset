# kongclaves/aerocause-qwen3-4b-multilingual-lora

## Resumen

AeroCause-4B-Multilingual es un adaptador LoRA de 4B parámetros construido sobre Qwen/Qwen3-4B-Base, desarrollado por el usuario kongclaves para el análisis de causa raíz de incidentes de seguridad aérea. El modelo codifica informes según la taxonomía oficial del NASA Aviation Safety Reporting System (ASRS) y está diseñado para triaje de peligros críticos y debriefing operacional no punitivo. Es relevante por su especialización vertical en un dominio regulado y por su cobertura multilingüe en inglés, francés, hindi y español.

El adaptador se entrenó íntegramente en la plataforma Adaption (Adaptive Data, Hallucination Mitigation, Deduplication, Expand/Localize y AutoScientist) para el HackCulture × Adaption Adaptive Intelligence Challenge. Según la model card, ocupa el primer puesto del leaderboard Transportation con un 85,0% de Domain Win Rate, 30 puntos porcentuales por delante del segundo clasificado.

La expansión del corpus de 2.400 filas en inglés a 4.512 filas multilingües elevó el Domain Win Rate del 81,3% al 85,0% y redujo la eval_loss final de 1,1416 a 1,0175. El adaptador se distribuye bajo licencia Apache-2.0 y requiere el modelo base Qwen3-4B-Base para su uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parámetros totales | 4B (modelo base); adaptador LoRA con r=64, alpha=128 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantización estándar de Qwen3) |
| Idiomas soportados | inglés (en), francés (fr), hindi (hi), español (es) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere Qwen/Qwen3-4B-Base en bfloat16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B-Base, un transformer decoder-only de 4B parámetros. El LoRA utiliza rango 64, alpha 128 y dropout 0,05, con módulos objetivo all-linear (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). El entrenamiento fue SFT con LoRA mediante Adaption AutoScientist (iteración 2 de 2), con learning rate 8e-5, schedule coseno (min_lr_ratio 0,1, warmup_ratio 0,1, weight_decay 0,01), 3 épocas y 507 pasos con batch_size 8 y train_on_inputs desactivado.

Los datos de entrenamiento combinan 4.512 filas localizadas del corpus NASA ASRS (2.400 en inglés, 704 en francés fr-Latn-FR, 704 en hindi hi-Deva-IN y 704 en español es-Latn-ES) más 12.000 aumentos de dominio y 5.000 aumentos generales. La pérdida de entrenamiento descendió de 1,6309 a 0,9976, y la eval_loss convergió de forma estrictamente monótona de 1,1044 a 1,0175. No se menciona RLHF ni DPO; el pipeline incluye mitigación de alucinaciones y deduplicación como parte del flujo de Adaption.

## Capacidades

- Generación de texto especializada en análisis de causa raíz de incidentes de seguridad aérea según la taxonomía NASA ASRS.
- Codificación de causas y factores contribuyentes en informes de incidentes.
- Triaje de peligros críticos y priorización de riesgos operacionales.
- Debriefing operacional no punitivo.
- Generación multilingüe en inglés, francés, hindi y español.
- Razonamiento guiado por evidencia (evidence-grounded) sobre el texto del informe.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- El tokenizer permite desactivar el modo thinking mediante enable_thinking=False en la plantilla de chat.

## Casos de uso

- Análisis de informes ASRS: el modelo recibe el texto de un informe de incidente y devuelve la codificación de causa raíz conforme a la taxonomía NASA ASRS, lo que acelera la clasificación manual de grandes volúmenes de reportes.
- Triaje de peligros críticos: en un centro de operaciones de seguridad aérea, el adaptador prioriza incidentes según gravedad y factores contribuyentes para asignar recursos de investigación.
- Debriefing no punitivo: las aerolíneas pueden generar resúmenes operacionales orientados al aprendizaje tras un incidente, con lenguaje no acusatorio y centrado en factores sistémicos.
- Procesamiento multilingüe de reportes: organizaciones con personal en Francia, India y España pueden enviar informes en francés, hindi o español y obtener el análisis en el mismo idioma, sin traducción previa.
- Formación de investigadores de seguridad: el modelo sirve como asistente para que analistas junior practiquen la codificación de causas con retroalimentación inmediata sobre la taxonomía ASRS.
- Enriquecimiento de bases de datos de seguridad: integrado en un pipeline de ingesta, el adaptador etiqueta automáticamente incidentes con categorías ASRS para su explotación analítica y detección de tendencias.
- Apoyo a auditorías regulatorias: generación de borradores de análisis causal que los inspectores revisan antes de su inclusión en informes oficiales.

## Benchmarks y rendimiento

Los datos disponibles provienen del leaderboard interno de Adaption (AutoScientist), no de benchmarks académicos estándar como MMLU o HumanEval.

| Run | Modelo base | Task WR | Domain WR | Normalised Score |
|---|---|---:|---:|---:|
| AeroCause-4B-v1 | Qwen3-4B-Base | 87,8% | 33,5% | -0,12 |
| AeroCause-4B-v2 | Qwen3-4B-Base | 86,8% | 81,3% | +1,39 |
| AeroCause-4B-Multilingual (este repo) | Qwen3-4B-Base | 85,4% | 85,0% | +1,21 |
| AeroCause-Llama4Scout-17B-16E | Llama-4-Scout-17B-16E-Instruct | 72,0% | 90,5% | +1,01 |
| AeroCause-Mixtral-8x7B | Mixtral-8x7B-Instruct-v0.1 | 86,2% | no disponible | no disponible |
| AeroCause-Llama3.3-70B | Llama-3.3-70B-Instruct-Reference | 80,6% | no disponible | no disponible |

No se han publicado resultados de benchmarks académicos estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B-Base en bfloat16 requiere aproximadamente 8 GB de VRAM; el adaptador LoRA añade una sobrecarga mínima (el repositorio completo ocupa 0,5 GB).
- En cuantización de 4 bits, el modelo base puede caber en GPUs consumer con 6-8 GB de VRAM; en bfloat16 completo requiere al menos 8-10 GB.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), A100 (40/80 GB) o H100 para despliegues de alto throughput; RTX 3090 o RTX 4070 Ti para uso individual.
- Cabe en GPUs consumer: sí, en tarjetas con al menos 8 GB de VRAM en bfloat16 y 6 GB en cuantización de 4 bits.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card), vLLM, TGI y llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Domain WR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AeroCause-4B-Multilingual | 4B (LoRA) | no disponible | 85,0% | Apache-2.0 | Hugging Face (adaptador) |
| AeroCause-4B-v2 (inglés) | 4B (LoRA) | no disponible | 81,3% | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| AeroCause-Llama4Scout-17B-16E | 17B (MoE, 16 expertos) | no disponible | 90,5% | Apache-2.0 | Hugging Face (adaptador) |
| AeroCause-Mixtral-8x7B | 8x7B (MoE) | no disponible | no disponible | Apache-2.0 | Hugging Face (adaptador) |

La comparativa se limita a las variantes de la propia familia AeroCause documentadas en la model card, ya que no se dispone de datos de modelos externos especializados en análisis de causa raíz con taxonomía ASRS.

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado exclusivamente para análisis de incidentes de seguridad aérea según la taxonomía ASRS; su rendimiento fuera de ese dominio no está evaluado y probablemente sea deficiente.
- Riesgo de alucinación: aunque el pipeline incluye mitigación de alucinaciones, un modelo de 4B puede generar codificaciones ASRS plausibles pero incorrectas; requiere validación humana en contextos regulados.
- Cobertura lingüística limitada a cuatro idiomas (en, fr, hi, es); no se documenta soporte para otros idiomas.
- Longitud de contexto no especificada en la información disponible; informes ASRS extensos podrían exceder la ventana efectiva.
- El adaptador requiere el modelo base Qwen/Qwen3-4B-Base; no es un modelo autónomo y debe fusionarse o cargarse con PEFT.
- Los resultados de benchmarks provienen del leaderboard interno de Adaption, no de evaluaciones académicas independientes; deben interpretarse con cautela.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre las decisiones de seguridad derivadas del modelo recae en el usuario.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integración en pipelines automatizados complejos sin capas adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kongclaves/aerocause-qwen3-4b-multilingual-lora
- Dataset AeroCause ASRS: https://huggingface.co/datasets/kongclaves/aerocause-asrs
- LoRA en inglés v2 + GGUF + benchmark holdout 2021-2022: https://huggingface.co/kongclaves/aerocause-qwen3-4b-v2-lora
- Modelo de escalado peak-DWR (Llama 4 Scout 17B): https://huggingface.co/kongclaves/aerocause-llama4-scout-17b-lora
- Modelo base Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
