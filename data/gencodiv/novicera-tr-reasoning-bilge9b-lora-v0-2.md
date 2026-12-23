# GencoDiv/novicera-tr-reasoning-bilge9b-lora-v0.2

## Resumen

novicera-tr-reasoning-bilge9b-lora-v0.2 es un adaptador LoRA de razonamiento matemático en turco desarrollado por el usuario de Hugging Face GencoDiv sobre el modelo base BILGEM-AI/Bilge-9B-base, un modelo turco de 9.000 millones de parámetros creado por el equipo Bilge de TÜBİTAK BİLGEM. El adaptador se centra en mejorar el razonamiento aritmético y la resolución de problemas matemáticos en turco mediante una cadena de tres etapas de entrenamiento (Stage 1, Stage 2 v2 y Stage 3 GRPO v2) que combina ajuste supervisado con aprendizaje por refuerzo con recompensa verificable (RLVR) usando GRPO.

El modelo resuelve el problema de la baja competencia matemática de los modelos base en turco, un idioma con menos recursos que el inglés. La versión v0.2 alcanza un 61,0 % en un subconjunto de 100 ejemplos de GSM8K-TR, frente al 59,0 % de la versión v0.1, e introduce mejoras en la validación de cálculos con verificadores deterministas y en la reducción de peticiones excesivas al usuario (over-ask 0/11). Se trata de una vista previa experimental de investigación, no apta para producción, y no es una versión oficial de TÜBİTAK BİLGEM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (PEFT) sobre Bilge-9B-base |
| Parametros totales | 9B (modelo base); adaptador LoRA con rango r=32 en Stage 2 y Stage 3 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (con componentes CC BY-SA 4.0, CC BY 4.0, PD-US-Gov y Apache-2.0/MIT en el mix de entrenamiento) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere merge con el modelo base |

## Arquitectura y entrenamiento

El adaptador se construye sobre Bilge-9B-base, un transformer de 9.000 millones de parámetros. La cadena de entrenamiento consta de tres fases: Stage 1 (novicera-tr-math-bilge9b-lora-v0.1, adaptador único r=64 con datos 100 % Apache-2.0/MIT), Stage 2 v2 (r=32, 1 época sobre 34 familias de entrenamiento con verificador Decimal, 42 % de replay matemático abierto y textos técnicos sintéticos o de licencia abierta) y Stage 3 GRPO v2 (r=32, G=8, 200 actualizaciones de RLVR). El entrenamiento se realizó en NVIDIA L4 con CUDA; no se ha probado en ROCm/AMD.

La innovación principal es el uso de RLVR con verificadores deterministas (Decimal) para recompensar cálculos correctos y penalizar peticiones excesivas al usuario (over-ask). El mix de datos de Stage 2 incorpora fuentes CC BY-SA 4.0, CC BY 4.0 (EU Decision 2011/833/EU), PD-US-Gov (NIST) y Apache-2.0/MIT, sin datos de clientes ni destilación de terceros no verificada. La carga requiere ejecutar reload_chain.py para fusionar base, v0.1, stage2_v2 y stage3_grpo_v2 en el orden correcto de lm_head_eos_row.pt.

## Capacidades

- Generación de texto en turco e inglés con foco en razonamiento matemático.
- Resolución de problemas aritméticos de varios pasos (GSM8K-TR).
- Verificación de cálculos mediante verificadores deterministas Decimal en el pipeline de entrenamiento.
- Reducción de peticiones excesivas al usuario (over-ask 0/11 en validación técnica).
- Generación de texto técnico en turco (textile_val mean NLL 2.166).
- Modo de razonamiento implícito entrenado con GRPO/RLVR (no se mencionan etiquetas think explícitas en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Soporte de agentes multi-paso: no disponible explícitamente.

## Casos de uso

- Tutoría matemática en turco: el modelo puede resolver problemas de aritmética de varios pasos en turco, adecuado para plataformas educativas que necesiten explicaciones en ese idioma con un 61,0 % de acierto en GSM8K-TR (subconjunto de 100 ejemplos).
- Generación de contenido técnico en turco: su NLL de 2.166 en validación técnica lo hace útil para redactar documentación técnica en turco, aunque requiere revisión humana.
- Investigación en RLVR para idiomas de bajos recursos: sirve como referencia reproducible de una cadena LoRA + GRPO con verificadores deterministas para experimentos académicos.
- Evaluación comparativa de modelos turcos: útil como baseline experimental para medir mejoras de razonamiento matemático en turco frente a Bilge-9B-base.
- Prototipado de asistentes de cálculo con verificación: combinado con verificadores deterministas externos, puede integrarse en pipelines donde la salida numérica se valide antes de mostrarse al usuario.
- Fine-tuning posterior: al ser un adaptador PEFT, puede servir como punto de partida para ajustes adicionales en dominios matemáticos o técnicos en turco sin reentrenar el modelo base completo.

## Benchmarks y rendimiento

| Medición | v0.1 (Stage 1) | Stage 2 v2 | Stage 3 GRPO v2 |
|---|---:|---:|---:|
| GSM8K-TR test (100 ejemplos) | 59,0 % | 58,0 % | 61,0 % (EOS 98,0 %) |
| zonay reservado 50 — NLL / EOS | 1,4622 / 100,0 % | 1,4976 / 100,0 % | 1,4953 / 100,0 % |
| Validación técnica — mean NLL / EOS / over-ask | 2,717 / 95,8 % / 0/11 | 2,170 / 91,7 % / 0/11 | 2,166 / 95,8 % / 0/11 |
| Cálculo con verificador (vg_val_id, n=60) numérico / recompensa | 34,1 % / 0,659 | 52,3 % / 0,846 | 45,5 % / 0,834 |
| Cálculo con verificador (vg_val_ood, n=60) numérico / recompensa | 27,3 % / 0,653 | 20,5 % / 0,767 | 22,7 % / 0,773 |
| VG faltante / contradicción / over-ask | 18 % / 0 % / 2,3 % | 100 % / 100 % / 0 % | 100 % / 100 % / 0 % |

Nota: el resultado de GSM8K-TR corresponde a un subconjunto de 100 ejemplos, no al conjunto oficial completo de 1.319 ejemplos.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; el modelo base tiene 9B parámetros, por lo que en FP16 requeriría aproximadamente 18 GB y en cuantización de 4 bits alrededor de 5-6 GB (estimación orientativa, no confirmada en la información).
- GPU recomendadas: NVIDIA L4 (utilizada para el entrenamiento); para inferencia se requieren GPUs con al menos 18 GB en FP16.
- Compatibilidad con GPU de consumo: no confirmada; en cuantización de 4 bits podría caber en GPUs de 8-12 GB, pero no hay datos oficiales.
- Opciones de despliegue: PEFT con reload_chain.py; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.
- Requisito crítico: usar repetition_penalty=1.0 en inferencia (según PR #9 de Bilge-9B-base).
- No probado en ROCm/AMD.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K-TR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| novicera-tr-reasoning-bilge9b-lora-v0.2 | 9B (base) + LoRA r=32 | no disponible | 61,0 % (100 ejemplos) | bilge-community-1.0 | Hugging Face (adaptador) |
| novicera-tr-math-bilge9b-lora-v0.1 | 9B (base) + LoRA r=64 | no disponible | 59,0 % (100 ejemplos) | bilge-community-1.0 | Hugging Face (adaptador) |
| BILGEM-AI/Bilge-9B-base | 9B | no disponible | no disponible | bilge-community-1.0 | Hugging Face |

No se dispone de datos de benchmarks de Bilge-9B-base ni de otros modelos turcos comparables en la información proporcionada.

## Limitaciones y advertencias

- Vista previa experimental de investigación (v0.2); no apta para producción.
- No es una versión oficial de TÜBİTAK BİLGEM ni está aprobada, soportada, probada o certificada por TÜBİTAK.
- Cadena de tres etapas (base → v0.1 → stage2_v2 → stage3_grpo_v2); la carga requiere reload_chain.py y el orden correcto de lm_head_eos_row.pt.
- Precisión dentro de familia (vg_val_id) del 45,5 % y fuera de distribución (vg_val_ood) del 22,7 %; prioriza replay matemático sobre generalización.
- Puede entrar en bucles de generación codiciosa (ejemplo W2-G04 alcanzó el límite de 512 tokens) y fallar en cálculos sin herramientas como raíces cuadradas o ratios.
- Los resultados numéricos críticos requieren verificador determinista y aprobación humana.
- El resultado de GSM8K-TR es sobre 100 ejemplos, no sobre el conjunto oficial de 1.319.
- Obligatorio usar repetition_penalty=1.0 en inferencia.
- No probado en ROCm/AMD.
- Licencia bilge-community-1.0 con componentes CC BY-SA 4.0 (ShareAlike) en el mix de entrenamiento; revisar condiciones de atribución y compartición.
- Riesgo de alucinación en cálculos aritméticos sin verificación externa.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/GencoDiv/novicera-tr-reasoning-bilge9b-lora-v0.2
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Versión v0.1: https://huggingface.co/GencoDiv/novicera-tr-math-bilge9b-lora-v0.1
- Licencia Bilge: https://bilge.gov.tr/license
- Discusión PR #9 (repetition_penalty): https://huggingface.co/BILGEM-AI/Bilge-9B-base/discussions/9
- Archivo de evaluación: ./eval_summary.json (en el repositorio)
- Script de carga: ./reload_chain.py (en el repositorio)
