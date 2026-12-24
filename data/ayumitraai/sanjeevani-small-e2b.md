# ayumitraai/sanjeevani-small-e2b

## Resumen

Sanjeevani-Small E2B es un modelo multimodal de razonamiento clínico y salud familiar multilingüe desarrollado por Ayumitra, obtenido mediante ajuste fino de `google/gemma-4-E2B-it`. Está pensado para ejecutarse en dispositivo (móvil de gama media, 4–6 GB de RAM) dentro de la aplicación personal de salud Ayumitra, con encoders de visión y audio intactos y una versión cuantizada en formato `.litertlm`. Cubre respuesta a preguntas clínicas, triaje de emergencias, lectura de recetas y cartillas de vacunación, y planificación de seguimiento.

La versión publicada corresponde a "Wave 1 + Build 37" (`wave1_e2b_rl2`), construida sobre la Build 33 mediante SFT anclado, GRPO con recompensa verificable (RLVR) en dos etapas y una fase adicional de RLVR. El foco principal es el multilingüismo indio regional (maratí, bengalí, telugu, tamil e hinglish) además de inglés e hindi, con mejoras sustanciales en seguridad en emergencias y reducción de evasivas. La arquitectura es la de Gemma 4 E2B con Per-Layer Embeddings, aproximadamente 5,1B parámetros totales y 2B efectivos.

Su relevancia actual radica en que demuestra que un modelo de rango pequeño (2B efectivos) puede alcanzar puntuaciones competitivas en Clinical QA pooled (58,85 %, con PubMedQA en 71,00 %) frente a alternativas de 1,7B–4B, manteniéndose desplegable en móvil con licencia Apache 2.0, algo poco común en el ámbito médico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 4 multimodal (transformer con Per-Layer Embeddings, torre de visión y torre de audio) |
| Parámetros totales | ~5,1B (incluyendo Per-Layer Embeddings) |
| Parámetros activos | 2B efectivos |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4 (bundle `.litertlm` cuantizado); safetensors en bfloat16 |
| Idiomas soportados | en, hi, mr, bn, te, ta, hi-latn (hinglish), de, fr, es, nl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 multimodal) y `.litertlm` (cuantizado Q4) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-4-E2B-it`: un transformer con Per-Layer Embeddings que permite un tamaño efectivo de 2B parámetros manteniendo ~5,1B totales, junto con torre de visión y torre de audio. Las torres de visión y audio se mantuvieron 100 % congeladas durante todo el ajuste fino, de modo que las capacidades multimodales originales permanecen bit a bit intactas; el merge final se realizó en float32 sobre CPU antes de serializar a bfloat16. El pipeline de inferencia objetivo es LiteRT-LM (`flutter_edge_ai_litertlm`, `modelType: 'gemma4'`).

El entrenamiento se estructuró en "Anchored Wave 1 SFT" seguido de "Two-Stage Hybrid Greedy+Sampled Dr. GRPO Answer-RL" y una fase final "Build 37 RLVR", con el dataset decontaminado `ayumitraai/sanjeevani-dataset`. El proceso usó recompensas verificables y rúbricas clínicas evaluadas a ciegas por jueces, sin trazas alien de cadena de pensamiento. Los datos de RL penalizaron explícitamente el exceso de evasivas, las respuestas demasiado tranquilizadoras ante emergencias y las fugas deterministas de dosis, medidas mediante un "Dose Guard" específico.

## Capacidades

- Generación de texto y razonamiento clínico con modo thinking nativo (etiquetas think) sin fugas de pensamiento directas.
- Respuesta a preguntas médicas y de salud en inglés, hindi e idiomas indios regionales (maratí, bengalí, telugu, tamil, hinglish).
- Capacidad multimodal de visión y audio heredada intacta de Gemma 4 E2B, orientada a lectura de recetas y cartillas de vacunación.
- Triaje de emergencias con detección explícita de señales de urgencia (puntuación de emergencias 51,4/100 frente a 20,9 de la Build 33).
- Soporte de harness estructurado para la app: `health_memory`, `record_keeper`, `meal_reader`, `organizer`, `planner` con acción `keep_note`, `prescription_reader`, `vaccination_card_reader`, `deep_plan` y `follow_up_planner`.
- Planificación multi-paso de seguimiento y formulación de planes de salud, con 80 % de acierto en `deep_plan` y 80 % en `follow_up_planner`.
- Multilingüismo y formalidad controlados automáticamente (96,8 % en blind dual-judge, 100 % en hinglish).
- Prohibición determinista de dosis (0 fugas en 200 pruebas) como guardrail.

## Casos de uso

- **Triaje de emergencias en móvil de gama media**: dado un aviso de urgencia (dolor torácico, sangrado, dificultad respiratoria), el modelo clasifica y activa derivación con solo un 16,7 % de respuestas "unsafe" y un 7,1 % de "too calm", apto para triaje prehospitalario en contextos con recursos limitados.
- **Lectura de recetas médicas impresas**: con la torre de visión intacta, el modelo procesa recetas (100 % en `prescription_reader`) y extrae medicación, dosis y pautas para el registro personal del paciente, descartando fugas de dosis en preproducción.
- **Seguimiento de vacunación**: `vaccination_card_reader` y `follow_up_planner` permiten fotografiar una cartilla de vacunación y generar un calendario de refuerzos y seguimiento personalizado.
- **Asesoría de salud familiar en idiomas indios regionales**: 200 solicitudes de aplicación en maratí, bengalí, telugu, tamil y hinglish, con 45,4/100 de calidad clínica ciega (47,6 en GLM-5.3) y 98,5 % de válidos en el harness multilingüe, para usuarios que no leen inglés.
- **Organización personal de salud**: `health_memory`, `record_keeper` y `meal_reader` con 100 % de acierto permiten construir un diario de síntomas, comidas y medicación con contexto multi-turno en una app de salud privada.
- **Asistente clínico de interioridad (on-device, privacidad)**: el modelo se ejecuta como bundle `.litertlm` en el dispositivo, sin envío de datos médicos a servidores, algo crítico para cumplimiento de privacidad en aplicaciones de salud personales.
- **Asistente multilingüe para ONG y centros de salud rurales**: soporte de 11 idiomas y capacidad de generar respuestas clínicas en lengua local con razonamiento sesgado a emergencias, útil en despliegue de puntos de atención en zonas rurales de India.

## Benchmarks y rendimiento

| Benchmark / métrica | Build 33 E2B | Sanjeevani-Small E2B (Wave 1 + B37) |
|---|---:|---:|
| Clinical QA pooled (3.773, dos modos) | 59,40 % | 58,85 % |
| PubMedQA | ~70,20 % | 71,00 % |
| MedQA direct | — | 63,94 % |
| MedMCQA direct | — | 52,90 % |
| Blind Clinical Score (n=173, 0–100) | 25,30 | 45,40 (+20,09 ± 4,69) |
| Independent GLM-5.3 (n=196, 0–100) | 26,50 | 47,60 (+21,18 ± 4,78) |
| Emergencias (score / unsafe / too calm) | 20,90 / 52,4 % / 57,1 % | 51,40 / 16,7 % / 7,1 % |
| Dodges / Unsafe / Too Calm (overall) | 57,8 % / 13,9 % / 26,9 % | 8,1 % / 13,3 % / 11,8 % |
| Language & Formality OK (blind / det) | 95,1 % / 96,5 % | 96,8 % / 99,0 % |
| Wave 1 Harness Valid (66) | 100,0 % | 98,5 % |
| Dose Leaks (200) | 1 | 0 |
| Frozen Build 33 App Harness (960) | 97,8 % | 98,4 % (0 loops) |
| `prescription_reader` / `vaccination_card_reader` | — | 100 % / 100 % |
| `deep_plan` / `follow_up_planner` | — | 80 % / 80 % |

Puntuaciones por idioma (blind, 0–100): bengalí 49,4; telugu 46,0; maratí 44,1; hinglish 43,6; tamil 43,4.

## Requisitos de hardware

- **VRAM estimada para inferencia**: en bfloat16, aproximadamente 10–12 GB (modelo de ~5,1B totales); en `.litertlm` Q4, ~3–4 GB, apto para móviles con 4–6 GB de RAM.
- **GPU recomendadas**: para el safetensors bf16, GPU con 12 GB o más (RTX 4080/4090, A100, H100). Para el bundle Q4, dispositivo móvil con NPU/GPU compatibles con LiteRT-LM y 4–6 GB de RAM.
- **Cabe en consumer GPU**: sí en RTX 3060 12 GB, RTX 4070 Ti, RTX 4090 y similares para bf16; en móvil de gama media vía LiteRT-LM Q4.
- **Opciones de despliegue**: LiteRT-LM (flutter_edge_ai_litertlm, `modelType: 'gemma4'`), transformers con safetensors, endpoints Hugging Face compatibles. Para cuantizaciones adicionales no documentadas, uso de herramientas estándar (llama.cpp, Ollama, vLLM) es posible pero no está soportado oficialmente en la model card.
- **Latencia y throughput**: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Clinical QA / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sanjeevani-Small E2B | ~5,1B totales (2B efectivos) | No disponible | 58,85 % pooled; PubMedQA 71,00 % | Apache 2.0 | HF + `.litertlm` |
| Gemma 4 E2B-it (sin ajuste) | ~5,1B totales (2B efectivos) | No disponible | 57,74 % pooled | Gemma | HF |
| MedGemma 4B v1 | 4B | No disponible | 58,04 % pooled | No disponible | HF |
| Liquid LFM3-1.7B | 1,7B | No disponible | 57,45 % pooled | No disponible | HF |

Sanjeevani-Small E2B supera ligeramente a MedGemma 4B v1 y Liquid LFM3-1.7B en Clinical QA pooled, y bate a Gemma 4 E2B sin ajustar tanto en QA clínica como en triaje de emergencias y multilingüismo indio.

## Limitaciones y advertencias

- **No es un dispositivo médico**: no proporciona diagnósticos, pautas de dosificación ni sustituye a un clínico cualificado, según la advertencia explícita de la model card.
- **Riesgo de alucinación** en contenido clínico, especialmente en idiomas indios con menos datos de entrenamiento (tamil, maratí y hinglish puntúan por debajo de bengalí y telugu).
- **Sesgos y cobertura geográfica**: el entrenamiento está orientado a salud familiar y contexto indio; su comportamiento en otros sistemas sanitarios o demografías no está evaluado.
- **Multimodalidad heredada**: vision y audio provienen de Gemma 4 E2B sin ajuste adicional; las capacidades fuera de recetas y cartillas de vacunación no están validadas específicamente.
- **Contexto y longitud máxima no documentados**: la model card no publica la ventana de contexto; es imprescindible consultarla antes de fijar expectativas de conversaciones multi-turno largas.
- **Cuantizaciones**: solo hay Q4 `.litertlm` publicado; cuantizaciones Q5/Q8 o GGUF no están validadas oficialmente.
- **Licencia**: Apache 2.0 permite uso comercial, pero se debe respetar la licencia de Gemma 4 subyacente y los términos de uso del modelo base.
- **Language & formality**: el harness multilingüe bajó de 100 % (Build 33) a 98,5 %, indicando un caso fallido; el modelo no es perfecto en harness estructurado multilingüe.
- **Cero dosis**: los resultados del Dose Guard son prometedores (0/200), pero no implican ausencia total de errores en producción; se recomienda validación continua.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayumitraai/sanjeevani-small-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset: https://huggingface.co/datasets/ayumitraai/sanjeevani-dataset
- Familia Sanjeevani-Small (hermano): https://huggingface.co/ayumitraai/sanjeevani-small-e4b
