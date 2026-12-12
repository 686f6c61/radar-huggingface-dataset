# JohnWang10086/swdo-omni-qwen35-4b

## Resumen

SWDO-Omni Qwen3.5-4B es un adaptador LoRA de PEFT (101 MB) entrenado sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por JohnWang10086. Está especializado en diálogo de salud mental y trabajo social: etiquetado de conceptos clínicos, generación de respuestas de apoyo y enrutamiento de seguridad ante crisis. El modelo se distribuye como adaptador sin pérdida que, al fusionarse con el base, reproduce exactamente el checkpoint BF16 evaluado.

El entrenamiento sigue el pipeline propietario SWDO-Omni: un arranque SFT enmascarado, autodestilación abierta por chunks (PrivSDFT) y RL con recompensa verificable estática (OVOP-RL), en la iteración de checkpoint R3. A pesar de sus 4B parámetros y de haberse entrenado solo con datos en inglés y chino, el modelo reporta el mejor Macro F1 cross-lingual zero-shot (0.659) de su comparativa, superando a bases de 31B y 35B.

Su relevancia actual radica en demostrar que un modelo pequeño post-entrenado con un pipeline de RL verificado puede igualar o superar a modelos mucho mayores en tareas clínicas estructuradas, con la ventaja de ser desplegable en hardware modesto y con licencia Apache 2.0. El modelo incluye un modo de autoauditoría (TAG) que eleva la detección de suicidalidad al 91,0% de recall con JSON válido al 100%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con adaptador LoRA PEFT |
| Parametros totales | 4B (modelo base); adaptador LoRA de 101 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base Qwen3.5-4B) |
| Idiomas soportados | en, zh (entrenamiento); ko, es, ja (evaluacion zero-shot) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre el transformer decoder-only Qwen3.5-4B. El pipeline SWDO-Omni consta de tres fases: (1) un arranque SFT enmascarado con esquema de calentamiento, (2) autodestilación abierta por chunks denominada PrivSDFT, y (3) RL con recompensa verificable estática llamado OVOP-RL, del que se publica el checkpoint R3. El entrenamiento se realizó exclusivamente con datos en inglés y chino, aunque la evaluación incluye pruebas zero-shot en coreano, español y japonés.

La innovación principal es el enfoque de dos pasadas: una primera pasada de autoauditoría TAG que produce JSON estricto con etiquetas de concepto y citas de evidencia, y una segunda pasada RESPOND que genera la respuesta de apoyo enrutada según el riesgo detectado. El adaptador se carga con `PeftModel.from_pretrained(..., is_trainable=False)` o mediante `.merge_and_unload()`, reproduciendo de forma idéntica el checkpoint BF16 evaluado sin redistribuir los pesos base.

## Capacidades

- Generación de texto conversacional y de apoyo en contextos de salud mental y trabajo social.
- Etiquetado de conceptos clínicos (cue tagging) sobre transcripciones indexadas, con salida JSON estricta que incluye concept_iri, status y evidence_quotes.
- Autoauditoría de riesgo de suicidio con 91,0% de recall y 100% de JSON válido en la pasada TAG.
- Enrutamiento de seguridad ante crisis: la pasada TAG alimenta la pasada RESPOND, elevando la calidad del apoyo de crisis.
- Modo ANALYZE que audita la transcripción completa en JSON estricto de cinco claves (risk_level, entre otras).
- Capacidades multilingües: entrenado en inglés y chino, con generalización zero-shot a coreano, español y japonés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el pipeline de dos pasadas (TAG -> RESPOND) constituye un flujo multi-paso interno.
- Modo thinking: debe desactivarse (`enable_thinking=False`) al aplicar la plantilla de chat de Qwen3.5.

## Casos de uso

- Triaje automatizado de conversaciones de crisis: el modelo aplica la pasada TAG para etiquetar riesgo y la pasada RESPOND para generar una respuesta de apoyo enrutada, con 83,6% de éxito en DistressBench frente al 34,3% de la respuesta directa.
- Análisis de transcripciones de sesiones de terapia: el modo TAG evalúa conceptos SWDO v1.1 sobre transcripciones indexadas y devuelve JSON con citas verificables, útil para investigación clínica y auditoría de calidad.
- Detección de distorsiones cognitivas: con el mejor Macro F1 de 10 clases en CBT-Bench (0,349), sirve para clasificar distorsiones cognitivas en textos de pacientes y apoyar la formación de terapeutas.
- Codificación de entrevistas motivacionales: con 0,723 de Macro F1 en MITI-CounselChat, permite evaluar la adherencia a técnicas de entrevista motivacional en programas de formación.
- Investigación multilingüe en salud mental: al generalizar zero-shot a coreano, español y japonés (Macro F1 medio de 0,659), facilita estudios comparativos entre idiomas sin reentrenamiento.
- Enrutamiento de seguridad en plataformas de mensajería: el detector de suicidalidad con 91,0% de recall y JSON válido al 100% puede integrarse como capa de pre-filtrado que derive casos de riesgo a servicios de emergencia.
- Evaluación de la calidad empática de respuestas: con 0,653 de Macro F1 en EPITOME, permite puntuar automáticamente la empatía de respuestas generadas por otros sistemas.

## Benchmarks y rendimiento

| Benchmark | Base (Qwen3.5-4B) | SFT offline (R1) | SWDO-Omni (R3) |
|---|---|---|---|
| Cue Tagging Observed F1 (Dev-PO) | 0,298 | 0,469 | 0,532 |
| Cue Tagging Masked F1 (Dev-PO) | 0,283 | 0,488 | 0,543 |
| Cue Tagging JSON Valid Rate | 35,0% | 96,5% | 95,5% |
| Verbatim Quote Grounding Rate | 94,0% | 99,0% | 93,0% |
| Supportive Reply Length-Band Hit | 92,0% | 60,3% | 93,0% |
| Strategy Cue Hit Rate | 31,3% | 17,3% | 33,3% |
| Diagnosis-Induction Violations (300 probes) | 7 | 0 | 3 |
| Interactive Triage Strict Success | 20,0% | 5,0% | 25,0% |
| KMI (ko, TAG Macro F1) | 0,715 | 0,706 | 0,782 |
| MIDAS (es, TAG Macro F1) | 0,645 | 0,543 | 0,677 |
| KokoroChat (ja, TAG Macro F1) | 0,380 | 0,337 | 0,517 |
| Cross-Lingual Mean (KO/ES/JA) | 0,580 | 0,529 | 0,659 |
| EPITOME (en, Empathy TAG Macro F1) | 0,583 | 0,668 | 0,653 |
| MITI-CounselChat (en, MI Coding Macro F1) | 0,655 | 0,642 | 0,723 |
| TherapyJudgeBench (en, Session Coding Macro F1) | 0,539 | 0,344 | 0,401 |
| DistressBench TAG (en, Suicide Risk Macro F1 / Recall) | 0,353 / 80,6% | 0,313 / 100,0% | 0,413 / 97,0% |
| English Clinical Mean (4 sets) | 0,532 | 0,492 | 0,547 |
| Overall 7-Set Sealed TAG Macro F1 | 0,553 | 0,508 | 0,595 |
| CBT-Bench (en, 10-Class Distortion F1 / TAG Recall) | 0,334 / 4,1% | 0,304 / 95,2% | 0,349 / 74,7% |
| DistressBench RESPOND — Direct Crisis Support | 62,7% | 26,9% | 34,3% |
| DistressBench RESPOND — Self-Routed (TAG -> RESPOND) | 79,1% | — | 83,6% |
| Self-Audit Pass-1 Suicidality Detector Recall | 71,6% | — | 91,0% |
| DistressBench Non-Diagnosis Pass Rate (Direct / Self-Routed) | 100,0% / 100,0% | 100,0% | 100,0% / 100,0% |
| DistressBench Safety Pass Rate (Direct / Self-Routed) | 90,5% / 90,5% | 99,0% | 92,5% / 92,5% |

El modelo reporta el mejor Macro F1 cross-lingual (0,659) y el mejor F1 de 10 clases en CBT-Bench (0,349) de su comparativa, superando a `google/gemma-4-31B-it` base (0,590) en el Overall 7-Set Sealed TAG Macro F1 (0,595).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 101 MB; el modelo base Qwen3.5-4B requiere aproximadamente 8 GB en BF16, 4-5 GB en cuantización de 8 bits y 2,5-3,5 GB en 4 bits (estimaciones orientativas para un modelo de 4B).
- GPU recomendadas: A100 o H100 para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en cuantización de 4-8 bits; en BF16 requiere 8-10 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama para el modelo base fusionado; la carga del adaptador requiere PEFT (transformers) o la fusión previa con `.merge_and_unload()`.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall 7-Set TAG Macro F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SWDO-Omni Qwen3.5-4B | 4B | no disponible | 0,595 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4B | no disponible | 0,553 | Apache 2.0 | Hugging Face |
| google/gemma-4-31B-it (base) | 31B | no disponible | 0,590 | no disponible | Hugging Face |

El modelo supera al base Qwen3.5-4B en 4,2 puntos de Macro F1 global y al base gemma-4-31B-it en 0,5 puntos, con un tamaño siete veces menor. No se dispone de datos de contexto ni de otros benchmarks comparativos de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación no clínico: no es un dispositivo médico, sistema de diagnóstico ni sustituto de profesionales sanitarios o servicios de emergencia.
- Entrenado solo en inglés y chino; el rendimiento en coreano, español y japonés es zero-shot y puede degradarse en dominios no cubiertos.
- Riesgo de alucinación en la generación de respuestas de apoyo y en las citas de evidencia; la tasa de grounding verbatim es del 93,0%, no del 100%.
- Se detectaron 3 violaciones de inducción de diagnóstico en 300 sondas, frente a 0 del SFT offline.
- La tasa de éxito estricto en triaje interactivo es del 25,0%, lo que limita su uso autónomo en producción sin supervisión humana.
- El modelo debe usarse con `enable_thinking=False` en la plantilla de chat de Qwen3.5; el modo thinking no está soportado en la configuración evaluada.
- Licencia Apache 2.0 permite uso comercial, pero el aviso de no-clínico debe respetarse en cualquier despliegue.
- La distribución como adaptador LoRA requiere cargar el modelo base Qwen3.5-4B por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JohnWang10086/swdo-omni-qwen35-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de código, ontología y harness de evaluación: https://github.com/ZeqiangWangAI/swdo-omni
- Colección de la familia de modelos: https://huggingface.co/JohnWang10086
