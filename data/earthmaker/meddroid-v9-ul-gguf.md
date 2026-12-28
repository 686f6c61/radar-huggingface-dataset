# earthmaker/meddroid-v9-ul-gguf

## Resumen

MedDroid-v9-UL es una cuantización GGUF Q4_K_M de un fine-tune sobre MedDroid-v9, un modelo sanitario de 4B parámetros derivado de google/medgemma-4b-it (familia HAI-DEF). Lo publica el usuario earthmaker como entrada para el hackathon MedDroid-v9 y está pensado para ejecutarse completamente offline con llama.cpp.

El modelo resuelve un problema muy concreto: forzar que las respuestas de MedDroid-v9 se ajusten de forma fiable al formato JSON "Second Opinion" del harness del hackathon. En 896 casos de test reservados, los problemas de formato o salidas no parseables bajan del 38,4% (MedDroid-v9) al 11,6%, aunque la precisión diagnóstica no mejora (top-5 del 33,9% frente al 35,6%, diferencia no significativa) y empeora el soporte de diagnósticos de trabajo erróneos (88,8% frente al 71,7%).

Es relevante porque demuestra una receta reproducible de ajuste por formato sobre un modelo médico abierto con licencia HAI-DEF, incluyendo un término de unlikelihood a nivel de token para reducir repeticiones. No es un dispositivo médico ni está aprobado por ninguna autoridad regulatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base google/medgemma-4b-it, familia Gemma); detalles internos de capas no disponibles |
| Parametros totales | 3.880.263.168 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (contexto de evaluación del harness; longitud de entrenamiento 4.096) |
| Tipos de cuantizacion | GGUF Q4_K_M (único fichero publicado, 2.489.893.920 bytes) |
| Idiomas soportados | Inglés (entrenado solo con informes de caso en inglés) |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use, licencia "other" en el Hub) |
| Formato de pesos | GGUF (Q4_K_M); sin proyector de visión (mmproj) incluido |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/medgemma-4b-it, un transformer decoder-only de ~3,88B parámetros, y se ajusta mediante LoRA continuado desde CryptoGod97/meddroid-v9-lora con Unsloth sobre base en 4 bits: 1 época, learning rate 5e-5, batch 1 con acumulación de gradiente 8, scheduler coseno, warmup 12, adamw_8bit, weight decay 0,01, longitud máxima 4.096 y semilla 42. El entrenamiento se ejecutó en una RTX 3080 con precisión mixta bf16 y pérdida final de 0,2794.

Los datos son 723 informes de caso del split de entrenamiento de MedCaseReasoning (informes de acceso abierto de PubMed Central, con licencias por artículo CC BY, CC BY-NC, CC BY-NC-ND y CC BY-NC-SA). Los objetivos son las propias respuestas de MedDroid-v9 reparadas con reglas deterministas, generando 1.812 filas: 655 diferenciales sin diagnóstico de trabajo, 648 de "qué preguntar a continuación" y 509 diferenciales con diagnóstico de trabajo (262 erróneos y 247 correctos, con duplicados). La pérdida combina entropía cruzada sobre los tokens de respuesta con un término de unlikelihood a nivel de token (Welleck et al., ICLR 2020) que penaliza tokens repetidos en los 64 tokens anteriores; se excluyen de la entropía cruzada códigos ICD-10 marcados como poco fiables (705 respuestas) y tramos repetitivos (1.028 respuestas). El modelo se exportó a GGUF Q4_K_M.

## Capacidades

- Generación de texto en inglés en formato conversacional con plantilla de chat de Gemma.
- Producción de diagnósticos diferenciales estructurados en el formato JSON "Second Opinion" del harness de MedDroid.
- Generación de preguntas de seguimiento ("what to ask next") sobre un caso clínico.
- Evaluación de un diagnóstico de trabajo proporcionado (etiquetas "supported" y similares), aunque con sesgo documentado hacia el soporte.
- Citas enlazadas a identificadores de hechos (fact ids) del caso.
- Ejecución offline con llama.cpp sin necesidad de red.
- No dispone de visión: no incluye mmproj y se entrenó y evaluó solo con texto.
- No se documenta soporte de tool calling, ni modo de razonamiento explícito, ni capacidades de audio.

## Casos de uso

- Investigación sobre comportamiento de modelos y fiabilidad de formato: permite medir de forma reproducible cuánto reduce un ajuste por formato las salidas no parseables en JSON clínico (11,6% frente a 38,4%).
- Prototipado de asistentes de segunda opinión sobre informes de caso publicados: el modelo genera diferenciales y preguntas de seguimiento ajustadas al esquema del hackathon, útil para iterar el harness `meddroid_eval.py`.
- Evaluación de benchmarks de razonamiento médico: sirve como punto de partida para comparar sistemas de prompting y decodificación sobre el split de test de MedCaseReasoning sin dependencias externas.
- Demos offline en entornos sin conectividad: al ser un GGUF Q4_K_M de ~2,5 GB, se puede desplegar en un portátil o una GPU de consumo para talleres y pruebas de concepto no clínicas.
- Estudio de estrategias de alineación: el término de unlikelihood y las exclusiones de pérdida son una receta replicable para analizar su efecto sobre repetición y truncamiento (13,4% frente a 15,4%).
- Análisis de sesgos hacia confirmación diagnóstica: el dataset incluye 227 filas erróneas etiquetadas como "supported", lo que lo convierte en un caso de estudio de cómo los datos sintéticos propagan errores.
- No debe usarse en atención clínica real, triaje, diagnóstico o tratamiento de pacientes, ni en notas clínicas reales.

## Benchmarks y rendimiento

Evaluación del autor sobre 896 casos de test reservados (split `test.parquet`, no usado en entrenamiento):

| Metrica | MedDroid-v9-UL | MedDroid-v9 |
|---|---|---|
| Respuestas con problema de formato o no parseables | 11,6% | 38,4% |
| Precisión top-5 | 33,9% | 35,6% (diferencia no significativa) |
| Soporte a diagnóstico de trabajo erróneo | 88,8% | 71,7% |
| Respuestas truncadas por límite de tokens | 13,4% | 15,4% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,5 GB de pesos Q4_K_M más KV cache; con 8.192 tokens de contexto se estiman entre 4 y 6 GB de VRAM en total en la práctica.
- GPU recomendadas: cualquier GPU con 6-8 GB o más de VRAM; también funciona en CPU (llama.cpp).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 3080 10 GB, RTX 4070 y similares; el propio autor entrenó con una RTX 3080.
- Opciones de despliegue: llama.cpp (llama_cpp.Llama), cualquier servidor compatible con GGUF; endpoints compatibles según los tags del Hub.
- Configuración de evaluación: n_ctx 8.192, temperatura 0,2, top-k 40, top-p 0,95, hasta 1.600 tokens nuevos, parada en `<end_of_turn>` y `<start_of_turn>`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato JSON fiable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9-UL (este) | 3,88B | 8.192 | 88,4% parseables | HAI-DEF | GGUF Q4_K_M en el Hub |
| MedDroid-v9 (base) | 3,88B | 8.192 | 61,6% parseables | no disponible | no disponible |
| google/medgemma-4b-it | ~4B | no disponible | no disponible | HAI-DEF | no disponible |

## Limitaciones y advertencias

- No es un dispositivo médico y no está aprobado ni autorizado por ninguna autoridad regulatoria; el uso clínico está prohibido por los HAI-DEF Terms of Use, incluso dentro de estudios de investigación.
- Empeora significativamente el soporte de diagnósticos de trabajo erróneos (88,8% frente al 71,7%), probablemente porque 227 de las 262 filas con diagnóstico erróneo del entrenamiento estaban etiquetadas como "supported".
- La precisión diagnóstica no mejora: top-5 del 33,9% frente al 35,6%, sin significación estadística.
- Sesgo de confirmación: los datos de entrenamiento enseñan al modelo a defender el diagnóstico sugerido en el prompt.
- Entrenado solo con informes de caso en inglés; el comportamiento en otros idiomas, en notas clínicas reales o con otros prompts no se ha medido.
- Riesgo de alucinación y de salidas incorrectas o incompletas, reconocido explícitamente por el autor.
- Restricciones de licencia: los artículos fuente mezclan licencias CC BY y CC BY-NC, por lo que los datos de entrenamiento son solo para uso no comercial; los términos del hackathon solo permiten competición e investigación académica no comercial.
- Los pesos publicados fueron modificados por el editor (header de meddroid); su validez como originales de MedDroid-v9 depende del fichero NOTICE.txt.
- El propio modelo base está sujeto a los términos HAI-DEF y al Prohibited Use Policy de Google; no está afiliado ni respaldado por Google ni por MedDroid.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/earthmaker/meddroid-v9-ul-gguf
- Modelo base: https://huggingface.co/CryptoGod97/meddroid-v9
- Licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Dataset de entrenamiento en Kaggle: https://www.kaggle.com/datasets/earthmaker/meddroid-ul-train-data-1228
- MedCaseReasoning (zou-lab): https://github.com/zou-group/MedCaseReasoning (no disponible el enlace exacto en la información)
- Google MedGemma: https://huggingface.co/google/medgemma-4b-it (no disponible el enlace exacto en la información)
