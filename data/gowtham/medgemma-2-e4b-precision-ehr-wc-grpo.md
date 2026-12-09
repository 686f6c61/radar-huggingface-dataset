# Gowtham/medgemma-2-E4B-precision-ehr-wc-grpo

## Resumen

MedGemma 2 E4B Precision EHR WC GRPO es un checkpoint de post-entrenamiento derivado de `google/medgemma-2-E4B-it`, publicado por el usuario Gowtham en el contexto de la competición White Circle Halo (track `ft-gemma`, con tracks asociados `white-circle` y `firecrawl`). El modelo parte de la arquitectura multimodal `Gemma4ForConditionalGeneration` y se especializa en razonamiento clínico verificable de múltiples turnos sobre registros de salud electrónicos (EHR), apoyándose en un sandbox biomédico denominado Firecrawl Alexandria con cinco fuentes: NCBI ClinVar, etiquetas de medicamentos de openFDA, escasez y aprobaciones de fármacos de la FDA, ClinicalTrials.gov y casos clínicos de EuropePMC.

El interés técnico reside en su método de post-entrenamiento en dos etapas (denominado `C*`): un SFT de arranque en frío con trayectorias filtradas por White Circle más un 22% de replay de anclaje base, seguido de un GRPO anclado con KL y recompensa modulada por corrección clínica. Solo se adaptaron proyecciones de atención y MLP del bloque de texto mediante LoRA (r=32), manteniendo congelados y verificados bit a bit los pesos de visión, audio, embeddings y `lm_head`.

El modelo reporta mejoras medibles frente a su base en un conjunto de test sellado: +11,74 puntos porcentuales en `strict_exact_pass` y +9,51 pp en decisión clínica correcta, con un tamaño total de 7.996.156.490 parámetros y un repositorio de 16 GB. La licencia es la Health AI Developer Foundations de Google, con restricciones específicas para uso sanitario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal: torre de visión, torre de audio, bloque de texto con embeddings por capa) |
| Parámetros totales | 7.996.156.490 (≈8B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; el autor no detalla cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (inglés) |
| Licencia | health-ai-developer-foundations (other) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un `Gemma4ForConditionalGeneration` con tres componentes diferenciados: una torre de visión (`vision_tower.*`), una torre de audio (`audio_tower.*`) y un bloque de texto (`gemma4_text`) con embeddings por capa (`embed_tokens_per_layer`). El post-entrenamiento se aplicó exclusivamente sobre las proyecciones de atención y MLP del bloque de texto (`q/k/v/o/gate/up/down_proj`) mediante LoRA con r=32, alpha=64, dropout 0.0, weight decay 0.01 y max_grad_norm 0.5. El resto de pesos (visión, audio, embeddings y `lm_head`) permaneció congelado y se verificó bit a bit tras el merge en CPU: 0.0 de diferencia absoluta máxima sobre 1.413 tensores congelados.

La etapa 1 (`C-SFT`) recolectó trayectorias con `strict_exact_pass == 1.0` solo del split de entrenamiento, filtró 420 candidatos mediante una checklist de fidelidad clínica de cuatro políticas de White Circle y conservó 385 trayectorias doblemente verificadas, mezclando 109 filas (22,06%) de replay de anclaje base (71 de MedCalc y 38 de MedQA). Se entrenó 2 épocas (118 pasos, lr=1e-4, 15,4 minutos en una RTX 6000 PRO). La etapa 2 aplicó GRPO con anclaje KL (`beta=0.03`), lr=3,5e-5, modo de recompensa `smooth_modulated` (estilo CARPO) y una recompensa de fidelidad de White Circle con peso 0.35, durante 35 pasos en 2× RTX 6000 PRO, con sincronización online de pesos NCCL y paridad vLLM de 0,005 nats.

## Capacidades

- Razonamiento clínico multimodal de múltiples turnos sobre registros de salud electrónicos, con hasta 16 turnos de interacción (`max_turns=16`).
- Entrada imagen-texto y pipeline `any-to-any`, heredado de la arquitectura Gemma 4 con torres de visión y audio.
- Razonamiento verificable con identificadores de evidencia: el modelo reporta `evidence_ok` del 94,51% y `providers_ok` del 89,38% en el test sellado.
- Integración con fuentes biomédicas externas (ClinVar, openFDA, FDA shortages, ClinicalTrials.gov, EuropePMC) como sandbox de herramientas.
- Cálculo clínico cuantitativo: `metric_ok` del 53,47% en el test sellado.
- Toma de decisiones clínicas: `decision_ok` del 63,26%.
- Capacidad multilingüe limitada al inglés (`language: en`).
- No se documentan explícitamente modos de pensamiento extendido ni tool calling genérico más allá del sandbox descrito.

## Casos de uso

- Razonamiento diagnóstico asistido sobre historiales EHR: el modelo puede encadenar hasta 16 turnos consultando fuentes externas para fundamentar una decisión clínica, lo que encaja en flujos de revisión de casos complejos donde se exige trazabilidad de la evidencia.
- Verificación de interacciones farmacológicas: consulta etiquetas de openFDA y listados de escasez de la FDA para contrastar la medicación de un paciente antes de emitir una recomendación.
- Interpretación de variantes genéticas: uso de NCBI ClinVar como fuente de evidencia para clasificar variantes en informes de medicina de precisión.
- Selección de ensayos clínicos: consulta de ClinicalTrials.gov para identificar estudios candidatos según criterios de inclusión del paciente.
- Síntesis de literatura clínica: recuperación de casos de EuropePMC (2024-2026, CC-BY) para fundamentar recomendaciones en informes de revisión.
- Cálculo de scores clínicos: el modelo mantiene un 52,27% en MedCalc-Bench-Verified, útil como asistente de cálculo con verificación humana obligatoria.
- Evaluación de fidelidad clínica en pipelines de QA: el filtro White Circle integrado permite usar el modelo como generador con autoevaluación de fidelidad en sistemas de revisión.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el split `test` sellado de `Gowtham/medgemma2-e4b-precision-ehr-rl-v3` (n=1.440, semillas 42/43/44, vLLM 0.32.0):

| Métrica | Base | A* (Outcome RL) | B* (RL + WC) | C* (este modelo) | Δ C* vs Base |
|---|---:|---:|---:|---:|---:|
| Mean Reward | 0,5467 | 0,6024 | 0,6060 | 0,6774 | +0,1307 (+23,9% rel, p=0,0001) |
| Composite Reward | 0,5708 | 0,6085 | 0,6145 | 0,6860 | +0,1152 (p=0,0001) |
| strict_exact_pass | 20,42% | 19,86% | 20,49% | 32,15% | +11,74 pp (p<1e-15) |
| decision_ok | 53,75% | 54,10% | 52,64% | 63,26% | +9,51 pp (p<1e-10) |
| metric_ok | 44,65% | 39,24% | 47,29% | 53,47% | +8,82 pp (p<1e-8) |
| evidence_ok | 79,17% | 96,39% | 94,31% | 94,51% | +15,35 pp (p<1e-15) |
| providers_ok | 72,22% | 90,07% | 77,78% | 89,38% | +17,15 pp (p<1e-15) |
| Sin IDs alucinados | 90,69% | 97,71% | 96,67% | 96,81% | +6,11 pp (p≤1e-6) |
| Truncamiento ↓ | 6,95% | 1,74% | 1,46% | 2,91% | -4,03 pp (p≤1e-6) |
| White Circle 4/4 limpio (n=120) | 67,50% | 58,33% | 75,00% | 71,67% | +13,33 pp vs A* (p=0,029) |
| MedQA-USMLE-4-options (n=1.273) | 81,38% | 81,38% | 80,28% | 80,83% | -0,55 pp (p=0,639 n.s.) |
| MedCalc-Bench-Verified (n=1.100) | 53,45% | 49,09% | 49,00% | 52,27% | -1,18 pp (p=0,367 n.s.; +3,27 pp vs B*, p=0,010) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 8B parámetros en fp16 se requieren aproximadamente 16 GB de pesos, más overhead de las torres de visión y audio y del contexto.
- GPU recomendadas: el autor reporta entrenamiento en 1× RTX 6000 PRO (etapa 1) y 2× RTX 6000 PRO (etapa 2); para inferencia se recomienda GPU con al menos 24 GB de VRAM para fp16.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB o más (RTX 3090, RTX 4090) en fp16; con cuantización a 8 bits o 4 bits cabría en GPUs de 16 GB o menos, aunque el autor no publica pesos cuantizados.
- Opciones de despliegue: vLLM (versión 0.32.0 usada en la evaluación), transformers con safetensors; no se documentan pesos GGUF ni soporte explícito de llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 E4B Precision EHR WC GRPO (este) | 7,996B | no disponible | EHR multimodal + GRPO con fidelidad clínica | health-ai-developer-foundations | Hugging Face |
| google/medgemma-2-E4B-it (base) | no disponible | no disponible | Modelo médico multimodal general | health-ai-developer-foundations | Hugging Face |
| A* (Outcome RL) del mismo autor | no disponible | no disponible | RL por resultado sin filtro White Circle | no disponible | no disponible |
| B* (RL + WC) del mismo autor | no disponible | no disponible | RL con recompensa White Circle | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés (`language: en`), lo que limita su uso en entornos clínicos hispanohablantes sin traducción previa.
- Riesgo de alucinación en identificadores clínicos: aunque el 96,81% de las salidas no contienen IDs alucinados, persiste un 3,19% de casos con identificadores inventados, inaceptable en producción clínica sin verificación.
- La tasa de truncamiento es del 2,91%, superior a la de los brazos A* (1,74%) y B* (1,46%), lo que puede indicar respuestas incompletas en casos complejos.
- El rendimiento en MedQA-USMLE cae ligeramente (-0,55 pp) y en MedCalc-Bench-Verified (-1,18 pp) respecto al base, aunque sin significación estadística; el autor lo atribuye a evitar olvido catastrófico, pero conviene monitorizarlo.
- La licencia Health AI Developer Foundations impone restricciones específicas para uso sanitario y comercial; es obligatorio revisar los términos enlazados antes de desplegar.
- El modelo está entrenado sobre un dataset concreto (`precision-ehr-rl-v3`) y su rendimiento fuera de ese dominio clínico no está caracterizado.
- El checkpoint se publicó el 8 de diciembre de 2026 con 0 descargas y 0 likes, por lo que no cuenta con validación independiente de la comunidad.
- No se documentan sesgos demográficos ni evaluación de equidad clínica, aspecto crítico en modelos sanitarios.
- Uso previsto como asistente, no como sustituto del juicio clínico; cualquier decisión médica requiere supervisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gowtham/medgemma-2-E4B-precision-ehr-wc-grpo
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Dataset de RL: https://huggingface.co/datasets/Gowtham/medgemma2-e4b-precision-ehr-rl-v3
- Dataset de SFT: https://huggingface.co/datasets/Gowtham/medgemma2-e4b-precision-ehr-rft-sft-v1
- Repositorio de código y recetas: https://github.com/GowthamRam2000/halo (rama `work`)
- Writeup público: https://huggingface.co/spaces/Gowtham/medgemma2-e4b-precision-ehr-halo
- Licencia: https://developers.google.com/health-ai-developer-foundations/terms
