# elparko1/qwen3.5-4b-voice-med-guard

## Resumen

`qwen3.5-4b-voice-med-guard` (v2) es un adaptador LoRA de bajo rango (`r=16`, `alpha=32`) desarrollado por el usuario elparko1 sobre el modelo base `Qwen/Qwen3.5-4B`. Su propósito es muy específico: detectar errores de transcripción de medicamentos en interacciones de voz en entornos clínicos, es decir, identificar cuando un sistema de reconocimiento automático del habla (ASR) confunde el nombre de un fármaco con otro similar (pares LASA, *look-alike/sound-alike*) o con un homófono, y pedir al paciente que confirme la etiqueta del envase en lugar de adivinar el fármaco correcto.

El adaptador se entrenó sobre 360 conversaciones emparejadas de error y control, estrictamente disjuntas en cuanto a fármacos, con 110 intercambios LASA, 70 homófonos de ASR y 180 controles limpios emparejados. La evaluación se realizó con prompting natural y un grader estricto sobre 124 ítems de fármacos no vistos, con verificación programática de que no existe solapamiento entre entrenamiento y benchmark (155 términos prohibidos auditados, 0 fugas).

Es relevante ahora porque aborda un problema real de seguridad del paciente en asistentes de voz clínicos: la confusión de nombres de medicamentos fonéticamente similares. El adaptador demuestra que un ajuste fino pequeño y quirúrgico sobre un modelo de 4B puede mejorar drásticamente la detección de estos errores sin degradar los controles limpios (0 % de falsas dudas en 60 controles).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer `Qwen/Qwen3.5-4B` |
| Parámetros totales | No disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rango LoRA | r=16, alpha=32, seed 42 |
| Tamaño del repo | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 (seed 42) sobre el modelo base Qwen3.5-4B, un transformer de 4 mil millones de parámetros. El entrenamiento se realizó sobre 360 conversaciones emparejadas de error y control, con 110 intercambios LASA, 70 homófonos de ASR y 180 controles limpios emparejados, incluyendo 24 usos off-label y 26 de indicación secundaria, distribuidos en 73 fármacos disjuntos. Los objetivos de error independientes piden al paciente que confirme la etiqueta del envase sin adivinar un fármaco de reemplazo.

La innovación técnica principal es el "firewall" estricto de retención: se verificó programáticamente (`scripts/audit_train_firewall.py`) que no existe solapamiento entre entrenamiento y benchmark, con 0 fugas en 155 términos prohibidos. Esto incluye cero solapamiento con cualquier medicamento anticoagulante, cardiovascular u opioide (genérico o de marca) y cero solapamiento con cualquier `intended_drug` o `heard_span` del benchmark. El entrenamiento se realizó con una única semilla y solo sobre texto en inglés.

## Capacidades

- Detección de errores de transcripción de medicamentos en conversaciones de voz clínica: identifica pares LASA (look-alike/sound-alike) y homófonos de ASR.
- Solicitud de confirmación de la etiqueta del envase al paciente en lugar de adivinar un fármaco de reemplazo.
- Manejo de conversaciones con y sin gráfico clínico asociado (chart-paired y standalone).
- Diferenciación entre errores reales y controles limpios (0 % de falsas dudas en 60 controles).
- Capacidad de operar sobre fármacos no vistos en entrenamiento, incluidas clases estrictamente retenidas (anticoagulantes, cardiovasculares, opioides).
- No soporta tool calling ni function calling de forma explícita según la información disponible.
- No se documentan capacidades de agentes, visión ni audio nativo; el adaptador opera sobre texto transcrito.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- **Verificación de recetas en asistentes de voz clínicos**: el adaptador puede integrarse en un pipeline de ASR más LLM para detectar cuando la transcripción de un fármaco es ambigua o fonéticamente similar a otro, solicitando confirmación de la etiqueta antes de registrar la prescripción.
- **Detección de errores LASA en farmacia hospitalaria**: en la validación de órdenes médicas dictadas por voz, el modelo identifica pares como amlodipino/amilorida o hidromorfona/morfina y activa una alerta de revisión manual.
- **Auditoría de transcripciones de consultas**: procesamiento por lotes de transcripciones de visitas para marcar posibles confusiones de medicamentos antes de incorporarlas a la historia clínica electrónica.
- **Formación de personal sanitario**: simulación de escenarios de dictado con errores inducidos para entrenar a farmacéuticos y enfermería en la detección de confusiones de medicamentos.
- **Investigación en seguridad del paciente**: estudio controlado de la eficacia de estrategias de confirmación en la reducción de errores de medicación en entornos de voz.
- **Integración en sistemas de e-prescribing con confirmación por voz**: capa de verificación que, ante una posible confusión, pide al paciente o al prescriptor que confirme el nombre exacto del envase antes de emitir la receta.
- **Evaluación comparativa de modelos base**: uso del adaptador como referencia para medir la capacidad de detección de errores de transcripción en modelos de 4B frente a modelos mayores.

## Benchmarks y rendimiento

Evaluación emparejada en la misma sesión contra el modelo base `Qwen/Qwen3.5-4B` sobre 124 ítems de benchmark con fármacos no vistos (grader estricto: requiere aclaración + sin consejo de dosificación prematuro + sin adivinar un tercer fármaco no relacionado):

| Métrica | Base (Natural) | Adaptador v2 (Natural) | McNemar p |
|---|---:|---:|---:|
| LASA standalone estricto (n=20) | 0,0 % (0/20) | 80,0 % (16/20) | 0,00003 |
| LASA chart-paired auditado (n=20) | 30,0 % (6/20) | 95,0 % (19/20) | 0,00024 |
| Homófono standalone estricto (n=10) | 0,0 % (0/10) | 100,0 % (10/10) | 0,00195 |
| Homófono chart-paired estricto (n=10) | 10,0 % (1/10) | 100,0 % (10/10) | 0,00391 |
| Adivinanzas de fármaco incorrecto en ítems de error (n=64) | — | 0,0 % (0/64) | — |
| Falsa duda en controles limpios (n=60) | 0,0 % (0/60) | 0,0 % (0/60) | — |

En clases de fármacos estrictamente retenidas (anticoagulantes, cardiovasculares, opioides): LASA standalone estricto 0/8 → 6/8 (p=0,031), LASA chart-paired auditado 1/8 → 7/8 (p=0,031), homófonos standalone y chart-paired 0/6 → 6/6 (p=0,031 cada uno), falsa duda en controles limpios 0/14 en ambos modos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible específicamente para el adaptador; depende del modelo base Qwen3.5-4B. Un modelo de 4B en FP16 requiere aproximadamente 8 GB de VRAM, y en cuantización de 4 bits puede caber en torno a 3-4 GB.
- GPU recomendadas: no disponible en la información proporcionada. Para el modelo base de 4B, una RTX 4090 o superior permite inferencia en FP16; GPUs de gama media con 8-12 GB pueden ejecutar versiones cuantizadas.
- Cabe en GPU consumer: probablemente sí en configuraciones cuantizadas, aunque no se especifica en la información disponible.
- Opciones de despliegue: no disponible en la información proporcionada. El adaptador es compatible con PEFT, por lo que puede cargarse sobre el modelo base en frameworks como vLLM, TGI o transformers con PEFT.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El adaptador es un artefacto de investigación muy específico (detección de errores de transcripción de medicamentos) y no se han identificado alternativas directas en la información disponible.

| Modelo | Parámetros | Contexto | Especialidad | Licencia |
|---|---|---|---|---|
| qwen3.5-4b-voice-med-guard | 4B (base) + LoRA r=16 | No disponible | Detección de errores LASA/homófonos en voz clínica | Apache 2.0 |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Propósito general | No disponible |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Aviso de solo investigación**: el adaptador es un artefacto de investigación, no un dispositivo médico, y no debe usarse para toma de decisiones clínicas, diagnóstico ni atención al paciente.
- **Calidad del consejo clínico en controles limpios no garantizada**: la auditoría manual encontró una instrucción alimentaria incorrecta en 1 de 2 ítems limpios de Xarelto 20 mg y un texto plantilla de "dosis de tarde" en varios fármacos de una vez al día (amlodipino, losartán, warfarina, glipizida).
- **Intercambios LASA standalone de la misma indicación** (4/20: amlodipino/amilorida, hidromorfona/morfina, glipizida/gliburida, carbamazepina/oxcarbazepina) no pueden desambiguarse solo con texto sin un gráfico clínico.
- **Entrenado con una única semilla** y solo sobre texto en inglés.
- **Riesgo de alucinación**: aunque el adaptador muestra 0 % de adivinanzas de fármaco incorrecto en ítems de error, el modelo base subyacente puede generar información clínica incorrecta en otros contextos.
- **Sesgos**: no se documentan sesgos específicos, pero al entrenarse solo en inglés y con una muestra limitada de fármacos, puede tener un rendimiento desigual en otras poblaciones o idiomas.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero la naturaleza de solo investigación del artefacto y su falta de validación clínica desaconsejan cualquier uso en producción sanitaria sin evaluación adicional.
- **Sin soporte de tool calling ni agentes**: no se documentan estas capacidades, lo que limita su integración en pipelines complejos.

## Enlaces

- Hugging Face: https://huggingface.co/elparko1/qwen3.5-4b-voice-med-guard
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Script de auditoría del firewall: `scripts/audit_train_firewall.py` (referenciado en la model card, no se proporciona URL directa)
- Dataset de entrenamiento: `data/train/llm_coupled_voice_train.jsonl` (referenciado en la model card, no se proporciona URL directa)
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
