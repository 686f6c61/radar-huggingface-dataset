# johanneli/fiorillo-v0.5

## Resumen

Fiorillo v0.5 es un modelo médico de investigación desarrollado por johanneli, construido sobre Qwen3-4B-Base mediante ajuste fino con LoRA y cabezas de decisión tipadas. No es un modelo generativo de propósito general: resuelve tres tareas médicas concretas emitiendo probabilidades calibradas, cada una enrutada a su propio especialista: el efecto de una intervención según un artículo de Evidence Inference 2.0 (significativamente mayor, menor o sin diferencia significativa), la respuesta a una pregunta biomédica a partir de su resumen (PubMedQA: sí, no o quizá) y la ventana de reingreso hospitalario de pacientes diabéticos (sin reingreso, más de 30 días o dentro de 30 días).

La propuesta técnica es inusual y relevante para quien trabaja en IA clínica: el modelo combina un lector basado en lenguaje con cabezas de clasificación y calibración por temperatura, y para la tarea de reingreso ni siquiera usa el lector, sino un ensemble de XGBoost y CatBoost (pesos 0,4 y 0,6). El especialista de Evidence Inference se entrenó exclusivamente con los 1.431 artículos de entrenamiento (5.279 prompts) cuya licencia declarada en PubMed Central es CC BY, CC0 o dominio público, evitando el problema de publicabilidad de pesos que afectó a la versión v0.4.

El modelo tiene 4.000 millones de parámetros y un tamaño de repositorio de 0,9 GB. Está pensado exclusivamente para investigación: el autor declara explícitamente que no es un dispositivo médico y que no debe usarse para tomar decisiones clínicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Base) con adaptadores LoRA, proyección y cabeza de decisión; ensemble XGBoost+CatBoost para reingreso |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (repo de 0,9 GB; safetensors presumible, no confirmado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base y añade adaptadores LoRA, una proyección y una cabeza de decisión sobre el paquete `laya` (Apache-2.0), de modo que la salida no es texto libre sino una distribución de probabilidad sobre clases discretas. Cada una de las tres preguntas tiene su especialista: `s9_ei_wavg` para Evidence Inference (promedia exactamente los tres runs de su receta en adaptadores, proyección y cabeza, con calibración por temperatura ajustada sobre validación limpia); `s7_b3` para PubMedQA (sin cambios desde v0.3, calibración `temperature_intercepts`); y el pool de reingreso, que combina XGBoost afinado (peso 0,4) y CatBoost afinado (peso 0,6) con temperatura T = 0,9957 y no requiere ninguna pasada del lector.

El especialista de Evidence Inference se entrenó solo con los 1.431 artículos de entrenamiento (5.279 prompts) con licencia CC BY, CC0 o dominio público, más 179 artículos de validación (1.610 en total). El autor documenta que la versión v0.4 se entrenó con los 2.657 artículos completos, de los cuales 1.226 tenían licencias no comerciales, sin derivadas, share-alike o sin licencia declarada, por lo que sus pesos no se publican. Todas las decisiones de receta, calibración y pool se congelaron el 2 de octubre de 2026 a las 13:40 UTC antes de generar predicciones de test del nuevo especialista, con un registro previo en OSF (1 de octubre de 2026, 15:31 UTC). No se menciona RLHF ni DPO.

## Capacidades

- Clasificación de efecto de intervención en ensayos clínicos: dado un artículo y un outcome, devuelve "significativamente mayor", "significativamente menor" o "sin diferencia significativa" con probabilidad calibrada.
- Respuesta a preguntas biomédicas sobre un abstract: sí, no o quizá (PubMedQA).
- Predicción de ventana de reingreso hospitalario en diabetes: sin reingreso, más de 30 días o dentro de 30 días.
- Salidas probabilísticas calibradas por temperatura, aptas para umbrales de decisión y análisis de incertidumbre.
- Enrutamiento determinista a especialista por tipo de pregunta, con tasa de hand-off fijada a cero (ninguna respuesta se delega a otro modelo).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Triaje de literatura científica: procesar abstracts de PubMed Central para clasificar automáticamente si una intervención mostró efecto significativo, alimentando revisiones sistemáticas con señales priorizadas y probabilidades calibradas.
- Extracción de evidencia para síntesis de ensayos: dado un outcome concreto, obtener la dirección del efecto con una probabilidad que permite filtrar casos ambiguos antes de la revisión manual.
- Respuesta asistida a preguntas biomédicas: clasificar preguntas de investigación contra su abstract para construir índices de preguntas-respuesta con etiquetas sí/no/quizá y su confianza asociada.
- Gestión de riesgo de reingreso: puntuar cohortes de pacientes diabéticos con las variables administrativas de UCI para priorizar seguimiento post-alta en los casos con probabilidad alta de reingreso en 30 días.
- Investigación en calibración: usar las temperaturas publicadas y el esquema de validación congelada como referencia reproducible para estudiar ECE en modelos médicos.
- Auditoría de licencias de datos: el patrón de filtrar artículos por licencia declarada antes de entrenar sirve como plantilla para proyectos que necesiten publicar pesos derivados de corpus con licencias heterogéneas.
- Evaluación comparativa de especialistas frente a modelos generativos: el diseño permite medir si un clasificador calibrado supera a un LLM generalista en tareas de decisión acotadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card referencia ficheros de resultados (`comparison.json`, `release_candidate.json`, `calibration_s9.json`) pero no incluye cifras numéricas de MMLU, HumanEval, GSM8K ni de las tareas propias (Evidence Inference, PubMedQA, reingreso). Tampoco se aportan métricas de calibración (ECE) ni de accuracy en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un transformer de 4.000 millones de parámetros, en FP16 requeriría aproximadamente 8 GB y en cuantización de 4 bits alrededor de 2,5-3 GB, pero el autor no publica requisitos ni formatos cuantizados.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs consumer tipo RTX 3060/4060/4090 en FP16 o cuantizado, pero no está confirmado.
- Despliegue: no se documentan opciones (vLLM, llama.cpp, Ollama, TGI). El modelo usa adaptadores LoRA y cabezas de decisión sobre el paquete `laya`, lo que probablemente requiere un pipeline propio en lugar de servidores de inferencia estándar.
- Latencia y throughput: no disponibles. La tarea de reingreso no requiere pasada del lector, por lo que su coste sería el de un modelo tabular (XGBoost/CatBoost).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fiorillo v0.5 | 4.000 M | No disponible | Clasificación médica calibrada (3 tareas) | Apache-2.0 | Pesos publicados |
| Qwen3-4B-Base | 4.000 M | No disponible en esta ficha | Generación de texto general | Apache-2.0 | Pesos publicados |
| Gemma 4 31B-it | 31.000 M (aprox.) | No disponible en esta ficha | Generación e instrucciones | No disponible en esta ficha | Pesos publicados |
| Fiorillo v0.4 (s8_ei) | 4.000 M | No disponible | Clasificación médica | Pesos no publicados | Solo resultados de referencia |

La comparación con modelos generativos no es directa: Fiorillo v0.5 no genera texto, sino que emite decisiones tipadas con probabilidad calibrada, por lo que la métrica relevante sería accuracy y ECE en cada tarea, datos no incluidos en la información disponible. El autor menciona que en v0.4 el hand-off a Gemma 4 31B-it redujo la accuracy de Evidence Inference en todas las tasas probadas, lo que sugiere que el especialista pequeño supera al modelo grande en esta tarea concreta, aunque sin cifras publicadas en esta ficha.

## Limitaciones y advertencias

- No es un dispositivo médico: el autor prohíbe explícitamente su uso para decisiones clínicas. Solo para investigación.
- Solo inglés; no hay soporte multilingüe.
- Cobertura de tareas muy estrecha: tres preguntas concretas, sin generación libre ni tool calling.
- Riesgo de alucinación estructural bajo (salida acotada a clases), pero riesgo de calibración deficiente fuera de la distribución de validación.
- El especialista de Evidence Inference se entrenó solo con artículos CC BY, CC0 o dominio público, lo que introduce un sesgo de selección hacia cierto tipo de publicaciones y revistas de acceso abierto.
- La tarea de reingreso usa variables administrativas de UCI (1999-2008); su generalización a datos hospitalarios actuales es dudosa.
- El especialista de PubMedQA y el pool de reingreso conservan resultados de test conocidos antes del congelamiento, por lo que no son evaluaciones ciegas.
- La longitud de contexto no está documentada, lo que impide planificar entradas largas.
- No se publican formatos de cuantización ni requisitos de hardware, lo que dificulta el despliegue en producción.
- Sesgos demográficos y clínicos de los datasets de origen (PubMedQA, Evidence Inference, UCI) no se analizan en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johanneli/fiorillo-v0.5
- Modelo base Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset PubMedQA: https://huggingface.co/datasets/qiaojin/PubMedQA
- Registro OSF del proyecto: https://osf.io/kaxmn/
- DOI de la release: https://doi.org/10.57967/hf/10722
- Evidence Inference 2.0 (DeYoung et al. 2020; Lehman et al. 2019): no disponible enlace directo en la información proporcionada
- UCI Diabetes 130-US hospitals (Strack et al. 2014): no disponible enlace directo en la información proporcionada
- Paquete laya: no disponible enlace directo en la información proporcionada
