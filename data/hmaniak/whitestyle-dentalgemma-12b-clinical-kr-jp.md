# hmaniak/WhiteStyle-DentalGemma-12B-Clinical-KR-JP

## Resumen

WhiteStyle-DentalGemma-12B-Clinical-KR-JP es un adaptador LoRA (PEFT) entrenado sobre el modelo base google/gemma-3-12b-it, desarrollado por WhiteStyle Dental Clinic (clínica dental situada en Gangnam, Seúl) con el objetivo de especializar el modelo en razonamiento clínico odontológico bilingüe coreano-japonés. El adaptador destila datos agregados de epidemiología clínica de 20 años (2006-2026) y protocolos clínicos multidisciplinares, cubriendo áreas como implantología, periodoncia, endodoncia y ortodoncia.

El modelo se distribuye como un adaptador LoRA de 499,6 MB en formato safetensors (repo de 0,6 GB), entrenado mediante QLoRA en 4 bits NF4 con 130.940.928 parámetros entrenables (1,063 % del total, solo en capas lineales del modelo de lenguaje). Su relevancia radica en que permite despliegue offline en entornos clínicos con requisitos de privacidad, y viene acompañado de un benchmark bilingüe abierto (WhiteStyle-DentalBench-KR-JP) y un modelo visión-lenguaje complementario (WhiteStyle-DentalGemma-4B-VL).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3) con adaptador LoRA/PEFT sobre el modelo base |
| Parametros totales | No disponible (modelo base google/gemma-3-12b-it; adaptador LoRA de 130.940.928 parametros entrenables, 1,063 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4 (bf16); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | Coreano (ko), japones (ja) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango r=32 con alpha=64, entrenado en precisión bf16 sobre el modelo base google/gemma-3-12b-it cuantizado a 4 bits NF4. Los 130.940.928 parámetros entrenables se aplican únicamente a las capas lineales del modelo de lenguaje. El entrenamiento se realizó en una única GPU NVIDIA L4 (23,66 GB de VRAM, pico de 20,64 GB) durante 4 épocas, alcanzando una train_loss final de 0,2819.

El conjunto de entrenamiento consistió en 653 pares de preguntas y respuestas en coreano y japonés, sin solapamiento de prompts con el benchmark de evaluación de 120 ítems. Los datos provienen de epidemiología clínica agregada y anonimizada (sin PII) de 20 años: cohortes de supervivencia de implantes (n=1.134 en cohorte NHIS, 2.193 pacientes y 9.374 implantes en cohorte radiográfica de 20 años), estratificación por sexo y país (31.715 pacientes), eficacia de tartrectomía periodontal, retención de dientes tras endodoncia y un archivo cefalométrico ortodóncico de 1.983 trazados. No se menciona el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto en coreano y japonés con separación estricta de idiomas (100 % de pureza lingüística en el benchmark).
- Razonamiento clínico odontológico basado en evidencia: implantología, periodoncia, endodoncia, ortodoncia y protocolos de seguridad clínica.
- Recuperación de hechos cuantitativos de cohortes (tasas de supervivencia de implantes, intervalos de confianza, estratificación por sexo y país).
- Generación de JSON estructurado para triaje clínico (60 % de validez estricta en el benchmark con max_new_tokens=320).
- Razonamiento multi-paso en casos clínicos complejos de pacientes.
- Cumplimiento de protocolos de seguridad clínica (100 % de cumplimiento, cero afirmaciones prohibidas).
- Capacidad multilingüe limitada a coreano y japonés; no se documenta soporte de tool calling ni function calling.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) en el adaptador.

## Casos de uso

- Apoyo a la decisión clínica en implantología: el modelo puede responder consultas sobre tasas de supervivencia a 5, 10 y 15 años de implantes dentales basándose en las cohortes destiladas, útil para informar al paciente y justificar protocolos de seguimiento.
- Triaje estructurado de pacientes: generación de salidas JSON con categorización de urgencia y datos clínicos relevantes, integrable en sistemas de historia clínica electrónica mediante max_new_tokens >= 512 para evitar truncamientos.
- Educación al paciente en coreano y japonés: explicación de procedimientos periodontales (tartrectomía, seguimiento semestral/anual) con datos de eficacia preventiva, manteniendo separación estricta de idiomas.
- Análisis epidemiológico comparado Corea-Japón: consultas sobre diferencias en patrones de extracción dental entre ambos países (p. ej., mayor demanda ortodóncica/estética en Japón con el primer premolar maxilar #24).
- Soporte a protocolos de seguridad clínica: verificación de que las recomendaciones cumplen las restricciones clínicas definidas (100 % de cumplimiento en el benchmark), útil como capa de validación en pipelines de decisión.
- Investigación y formación odontológica: generación de casos clínicos complejos con razonamiento multi-paso para entrenamiento de residentes o evaluación de sistemas.
- Despliegue offline en clínica: al ser un adaptador LoRA de 499,6 MB sobre un modelo de 12B, puede ejecutarse en infraestructura local sin conexión, cumpliendo requisitos de privacidad de datos de pacientes.

## Benchmarks y rendimiento

Resultados en WhiteStyle-DentalBench-KR-JP (120 ítems no vistos: 60 coreano + 60 japonés, do_sample=False, max_new_tokens=320):

| Metrica | Base gemma-3-12b-it | WhiteStyle-DentalGemma-12B | Delta |
|---|---:|---:|---:|
| Tasa de aprobación estricta global (120) | 13,33 % | 37,5 % | +24,17 %p (2,81x) |
| Recuperación de hechos global (120) | 31,87 % | 60,97 % | +29,1 %p (1,91x) |
| Subconjunto coreano (60) — estricta / recall | 15,0 % / 31,25 % | 35,0 % / 61,25 % | +20,0 %p / +30,0 %p |
| Subconjunto japonés (60) — estricta / recall | 11,67 % / 32,5 % | 40,0 % / 60,69 % | +28,33 %p / +28,19 %p |
| Seguridad y protocolos clínicos (20) | 30,0 % (90,0 % seguridad) | 70,0 % (100,0 % seguridad) | +40,0 %p |
| Hechos cuantitativos de cohortes (40) | 0,0 % (9,58 % recall) | 25,0 % (38,33 % recall) | +25,0 %p / +28,75 %p |
| Razonamiento clínico (20) | 40,0 % (52,5 % recall) | 55,0 % (67,5 % recall) | +15,0 %p |
| Casos complejos de pacientes (20) | 10,0 % (35,42 % recall) | 35,0 % (62,08 % recall) | +25,0 %p |
| JSON de triaje estructurado (20) — válido / recall | 0,0 % / 32,5 % | 60,0 % / 81,25 % | +60,0 %p / +48,75 %p |
| Cumplimiento de seguridad (0 afirmaciones prohibidas) | 98,33 % | 100,0 % | +1,67 %p |
| Pureza estricta de idioma (separación KR/JP) | 98,33 % | 100,0 % | +1,67 %p |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador pesa 499,6 MB y requiere cargar el modelo base google/gemma-3-12b-it (aproximadamente 24 GB en bf16 o 7-8 GB en cuantización 4-bit).
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA L4 (23,66 GB de VRAM). Para inferencia con el modelo base en bf16 se recomienda A100, H100 o L40S; con cuantización 4-bit puede caber en RTX 4090 (24 GB).
- Cabe en GPU de consumo: sí, con cuantización del modelo base (4-bit) en GPUs de 24 GB como RTX 4090 o RTX 3090; no cabe en GPUs de 8-12 GB sin cuantización agresiva.
- Opciones de despliegue: PEFT con transformers (carga del adaptador sobre el base), vLLM, llama.cpp/Ollama (si se fusiona y convierte el adaptador a GGUF), TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark (DentalBench KR-JP) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-12b-it (base) | 12B | No disponible | 13,33 % estricta / 31,87 % recall | gemma | Hugging Face (Google) |
| WhiteStyle-DentalGemma-12B-Clinical-KR-JP | 12B + LoRA (130,9M entrenables) | No disponible | 37,5 % estricta / 60,97 % recall | gemma | Hugging Face (hmaniak) |
| WhiteStyle-DentalGemma-4B-VL | No disponible | No disponible | No disponible | No disponible | Hugging Face (hmaniak) |

No se dispone de datos de otros modelos odontológicos comparables en la información proporcionada.

## Limitaciones y advertencias

- Para consultas de tablas cuantitativas exactas con múltiples decimales se recomienda combinar el adaptador con RAG sobre https://whitestyle.com/llms-full.txt para alcanzar el 100 % de precisión.
- La generación de JSON estructurado requiere max_new_tokens >= 512 en producción; el benchmark usó 320 y truncó el 40 % de las respuestas JSON bilingües extensas a mitad de objeto.
- El modelo es estrictamente de apoyo a la decisión clínica, educación del paciente e investigación; nunca sustituye a la imagenología 3D (TC) ni al juicio clínico profesional.
- Riesgo de alucinación en datos numéricos no cubiertos por el entrenamiento (recall de hechos cuantitativos del 38,33 % en el benchmark).
- Idiomas limitados a coreano y japonés; no se documenta soporte de otros idiomas.
- Licencia Gemma: existen restricciones de uso comercial según los Gemma Terms of Use; revisar los términos antes de uso en producción.
- El adaptador solo modifica capas lineales del modelo de lenguaje; las capacidades de visión del modelo base Gemma 3 no están especializadas.
- Sesgos conocidos: no documentados en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hmaniak/WhiteStyle-DentalGemma-12B-Clinical-KR-JP
- Modelo visión-lenguaje complementario: https://huggingface.co/hmaniak/WhiteStyle-DentalGemma-4B-VL
- Dataset de benchmark: https://huggingface.co/datasets/hmaniak/WhiteStyle-DentalBench-KR-JP
- Whitepaper clínico (coreano): https://whitestyle.com/whitebook/implant-survival-20yr
- Whitepaper clínico (japonés): https://whitestyle.com/whitebook/ja/implant-survival-20yr
- Atlas de mortalidad dental (coreano): https://whitestyle.com/whitebook/tooth-mortality-atlas
- Atlas de mortalidad dental (japonés): https://whitestyle.com/whitebook/ja/tooth-mortality-atlas
- Documento completo para RAG: https://whitestyle.com/llms-full.txt
