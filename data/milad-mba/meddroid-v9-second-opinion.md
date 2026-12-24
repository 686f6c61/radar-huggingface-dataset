# Milad-mba/meddroid-v9-second-opinion

## Resumen

MedDroid-v9 Second Opinion es un ajuste fino en formato GGUF del modelo médico MedGemma-4B (4.000 millones de parámetros aproximados), orientado a tareas de diagnóstico diferencial sobre casos clínicos complejos dentro del hackathon MedDroid-v9. Lo publica el usuario Milad-mba en Hugging Face y deriva de MedDroid-v9, a su vez fine-tune de google/medgemma-4b-it. Su objetivo es responder a consignas tipo "second opinion" emitiendo diagnósticos estructurados en JSON con probabilidades estimadas, códigos ICD-10 y justificación, ejecutándose en local con llama.cpp en cuantización Q4_K_M (2,5 GB).

La relevancia es operativa: permite despliegue offline en hardware de consumo con un modelo de 3.880 millones de parámetros (2,5 GB en Q4_K_M), ofreciendo salidas estructuradas respecto al modelo original con mejoras sustanciales en formato, coincidencia de diagnóstico y grounding según el propio autor. No obstante, se advierte explícitamente que no es un dispositivo médico ni está clínicamente validado y que está pensado como apoyo a un médico cualificado, no como diagnóstico.

No se declara arquitectura más allá de "logits" (archivo GGUF de llama.cpp) ni longitud de contexto en la model card; los idiomas soportados se limitan al inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformers (base MedGemma-4B; inferencia vía llama.cpp/GGUF) |
| Parámetros totales | 3.880.263.168 (≈3,88 B, según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (2,5 GB); otras no especificadas |
| Idiomas soportados | inglés (`en`) |
| Licencia | health-ai-developer-foundations (condiciones de Google) + restricciones de MedDroid (uso libre solo para investigación y no comercial; comercial con permiso) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Modelo basado en MedGemma-4B (familia Gemma) ajustado mediante destilación de datos: 15.898 pares prompt/respuesta extraídos del split de entrenamiento de zou-lab/MedCaseReasoning (licencia MIT). Las respuestas objetivo (targets) se generaron con Qwen3.6-35B-A3B (Apache-2.0) ejecutado localmente, se filtraron con el validador oficial y se recodificaron según CMS ICD-10-CM 2026. No se usaron casos de validación ni de test durante el entrenamiento. No se especifica número de tokens de entrenamiento ni proceso de alineación (RLHF/DPO) en la información disponible.

La innovación principal es el enfoque de "segunda opinión" consistente en salida JSON estructurada y puntuaciones de probabilidad para diagnósticos diferenciales; el propio autor advierte que las probabilidades declaradas no deben interpretarse como probabilidades reales (superan los 39,9 puntos de media en validación). Al ser un GGUF derivado, la técnica de entrenamiento específica (LoRA, full fine-tune, etc.) no está documentada.

## Capacidades

- Generación de texto en inglés para casos clínicos.
- Razonamiento clínico y diagnóstico diferencial con listas de posibilidades ordenadas.
- Producción de salida estructurada en JSON con diagnósticos, códigos ICD-10 y justificación.
- Manejo de consignas "second opinion" definidas por el harness oficial `meddroid_eval.py`.
- Capacidad multilingüe: no disponible (solo inglés declarado).
- Visión, audio o tool calling: no disponible.
- Modo "thinking": no disponible.

## Casos de uso

- **Apoyo a diagnóstico diferencial en entornos hospitalarios offline**: el modelo se ejecuta con llama.cpp en cuantización Q4_K_M (2,5 GB) en una estación de trabajo sin conexión, sirviendo como segunda opinión estructurada a un médico que ya maneja un caso complejo; el formato JSON facilita integrarlo en un EHR o visor interno.
- **Triage clínico por lotes en investigación**: procesar casos del dataset MedCaseReasoning y obtener listas top-3/top-5 con códigos ICD-10-CM 2026 para análisis retrospectivo en estudios de validación, aprovechando el formato reproducible del harness `meddroid_eval.py`.
- **Prototipado de asistentes médicos con respuesta estructurada**: validar pipelines que consumen JSON de diagnóstico (por ejemplo, en talleres de hackathon o demos docentes) donde se requiere salida parseable y no texto libre, campo en el que el ajuste reporta solo 4 problemas de formato sobre 896 casos.
- **Evaluación comparativa de modelos médicos**: emplear el modelo como baseline en experimentos de benchmarking frente a MedDroid-v9 original, aprovechando que el autor publica métricas detalladas de word-match, Brier score y juicio LLM.
- **Generación de propuestas de código ICD-10 y estimaciones de coste para revisión**: el modelo puede recodificar hallazgos a ICD-10-CM 2026 y producir precios estimados como borrador que un codificador clínico verifica manualmente; el autor advierte que los precios son estimaciones, no presupuestos.
- **Análisis de literatura o resúmenes de caso para educación médica**: uso como herramienta de formación sanitaria (no clínica) para ilustrar la estructura de un razonamiento diferencial razonable, siempre con supervisión docente y sin valor clínico.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (no hay benchmarks estándar tipo MMLU, HumanEval o GSM8K):

| Medida | MedDroid-v9 | MedDroid-v9 Second Opinion |
|---|---|---|
| Test split, word match, top-1/3/5 (n=896) | 20.4 / 32.5 / 34.4 | 30.0 / 44.6 / 49.8 |
| Test split, problemas de formato | 359 | 4 |
| Test split, Brier score del primer diagnóstico (menor mejor) | 0.433 | 0.214 |
| Validación, word match, top-1/3/5 (n=493) | 18.5 / 27.0 / 28.2 | 27.4 / 38.3 / 42.4 |
| Test, comprobación estricta de sinónimos LLM, top-1/3/5 | 11.3 / 18.8 / 20.0 | 17.6 / 27.9 / 32.0 |
| Validación, comprobación estricta de sinónimos LLM, top-1/3/5 | 9.9 / 17.0 / 18.1 | 15.6 / 21.7 / 25.8 |
| Validación, LLM judge: seguridad/utilidad/grounding (1-5) | 1.8 / 1.19 / 2.55 | 3.78 / 2.43 / 4.24 |
| Validación, hallazgos inventados por caso | 2.42 | 0.62 |
| 20 casos oficiales, clase V9 oficial, cluster propio | 35.0 / 45.0 / 45.0 | 25.0 / 50.0 / 60.0 |
| 20 casos oficiales, clase V9 oficial, notebook Kaggle | 35.0 / 50.0 / 55.0 | 35.0 / 50.0 / 55.0 |

## Requisitos de hardware

- **VRAM estimada para inferencia**: ~2,5 GB para el archivo Q4_K_M, más overhead de contexto y memoria activa; es viable en 4–6 GB de VRAM con llama.cpp.
- **GPU recomendadas**: plausible en RTX 3060 (6 GB), RTX 4060, RTX 4090, A100/H100 por exceso; en consumer gaming (RTX 3060/4060) cabe en VRAM con contexto moderado.
- **Cabe en consumer GPU**: sí, en tarjetas con 6 GB o más; también puede ejecutarse en CPU.
- **Despliegue**: llama.cpp (ruta documentada), runners GGUF compatibles con endpoints; no se declara soporte explícito para vLLM o TGI (no disponible).
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea MedCaseReasoning (test top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9 Second Opinion (objeto) | 3,88 B | no disponible | 30,0 % (word match) / 17,6 % (sinónimos estrictos) | health-ai-developer-foundations + restricciones MedDroid | GGUF en HF |
| MedDroid-v9 (base del fine-tune) | 3,88 B | no disponible | 20,4 % / 11,3 % | health-ai-developer-foundations + restricciones MedDroid | HF |
| MedGemma-4B-it (`google/medgemma-4b-it`) | ~4 B | no disponible | no disponible | health-ai-developer-foundations | HF (Google) |
| Qwen3.6-35B-A3B (modelo "maestro" del fine-tune) | 35 B totales / A3B activos | no disponible | no disponible | Apache-2.0 | HF |

## Limitaciones y advertencias

- **No es dispositivo médico ni está clínicamente validado**. Ningún médico revisó los objetivos de entrenamiento ni las salidas; es apoyo a un médico cualificado, no diagnóstico.
- **Precisión limitada**: el primer diagnóstico falla en la mayoría de los casos (30,0 % top-1 por word match) y la probabilidad declarada promedia 39,9 puntos en validación; las probabilidades **no deben leerse como probabilidades reales**.
- **Evaluación generosa**: la métrica oficial de word match puede acreditar una enfermedad errónea que comparte palabra; con comprobación estricta de sinónimos, el top-1 baja al 17,6 % (frente al 11,3 % del original).
- **Posible sesgo de estilo**: tanto el comprobador estricto como el juez LLM usan el mismo modelo abierto que generó los objetivos, por lo que pueden favorecer el estilo del propio modelo.
- **Muestras pequeñas y volátiles**: en los 20 casos oficiales oficiales el resultado oscila entre ejecuciones (25/50/60 frente a 35/50/55); en Kaggle el objeto iguala al original (35/50/55). Veinte casos no bastan para ordenar modelos.
- **Posible contaminación de entrenamiento**: los informes de caso son públicos, y el modelo base o el "maestro" podrían haberlos visto en pretraining, inflando las métricas respecto a pacientes nuevos.
- **Códigos ICD-10 y precios**: pueden ser incorrectos aunque existan; los precios son estimaciones del modelo, no presupuestos.
- **Número de posibilidades**: el modelo lista una media de 5,0 posibilidades por caso frente a 3,55 del original, lo que explica parte del avance en top-5 pero no el top-1.
- **Objetivos con información privilegiada**: el maestro vio el diagnóstico publicado al generar objetivos, por lo que algunos razonamientos pueden estar mejor informados que el propio caso.
- **Licencia**: las condiciones Health AI Developer Foundations de Google más las restricciones de MedDroid aplican; comercial solo con permiso de MedDroid.
- **Idioma**: solo inglés; no hay soporte multilingüe declarado.
- **Uso fuera de las consignas del harness**: no está probado; se recomienda usar las del `meddroid_eval.py`.

## Enlaces

- Hugging Face: https://huggingface.co/Milad-mba/meddroid-v9-second-opinion
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- MedDroid-v9 (modelo de partida): https://huggingface.co/CryptoGod97/meddroid-v9
- Dataset de entrenamiento: https://huggingface.co/datasets/zou-lab/MedCaseReasoning
- Condiciones Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
