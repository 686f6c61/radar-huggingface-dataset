# kantesti/insight-1-26b

## Resumen

Kantesti Insight 1 26B es un modelo de lenguaje multimodal de tipo image-text-to-text desarrollado por Kantesti, especializado en la interpretación de análisis de sangre y resultados de laboratorio. Está construido como un fine-tuning LoRA (en bf16, con Unsloth) sobre el modelo base google/gemma-4-26B-A4B-it, una arquitectura de mezcla de expertos (MoE) con aproximadamente 25.806 millones de parámetros totales y unos 4.000 millones activos por token. El modelo recibe un informe de laboratorio en cualquiera de los 30 idiomas soportados (incluido el castellano) y devuelve un objeto JSON estructurado con nivel de urgencia, resumen, hallazgos anómalos explicados, patrones detectados, próximos pasos, preguntas para el médico y un descargo de responsabilidad, siempre en el idioma del informe.

El modelo se entrenó con 4.194 casos sintéticos durante 2 épocas (unos 42 minutos en GPU NVIDIA A100 80GB) y se publica bajo licencia Apache 2.0. Su relevancia actual radica en que ofrece una alternativa abierta y multilingüe para un caso de uso sanitario sensible, con un capa de seguridad (`safety.py` + `safety_names.json`) que aplica umbrales clínicos transparentes para elevar la urgencia cuando los valores críticos lo requieren. En la evaluación sobre 120 casos sintéticos retenidos, el modelo alcanza un 100 % de JSON válido, un 89,2 % de precisión de urgencia y un 100 % de explicación de resultados anómalos; con la capa de seguridad, la precisión de urgencia sube al 98,3 % y el recall de emergencias al 100 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Gemma 4 (google/gemma-4-26B-A4B-it) |
| Parametros totales | 25.805.936.206 (~25,8 B) |
| Parametros activos | ~4 B por token (según la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de uso emplea bf16) |
| Idiomas soportados | 30: tr, en, de, fr, es, it, pt, nl, pl, ru, ar, ro, el, az, uk, zh, ja, ko, hi, id, vi, fa, he, th, cs, hu, sv, bg, da, fi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer de mezcla de expertos con unos 25,8 B de parámetros totales y aproximadamente 4 B activos por token. Sobre esa base se aplicó un ajuste fino con LoRA en precisión bf16 usando Unsloth, con 2 épocas sobre 4.194 casos sintéticos de informes de laboratorio. El entrenamiento se realizó en cómputo GPU NVIDIA A100 80GB adquirido por Kantesti y duró unos 42 minutos. El modelo está etiquetado como image-text-to-text, lo que indica capacidad de procesar tanto texto como imágenes de informes, aunque la model card no detalla el pipeline de visión.

Los datos de entrenamiento son completamente sintéticos: no se usaron registros reales de pacientes y el conjunto no contiene datos personales según el RGPD y la CCPA (sin nombres, identificadores de paciente, fechas de nacimiento ni fechas de muestra). El modelo se entrena con un system prompt fijo que define el esquema JSON de salida y las reglas de comunicación (lenguaje cauteloso, sin diagnósticos definitivos, sin nombrar fármacos ni dosis). Además del modelo, el repositorio incluye una capa de seguridad (`safety.py` y `safety_names.json`) que reconoce 1.583 grafías de nombres de pruebas en 30 idiomas y aplica umbrales clínicos transparentes sobre analitos críticos (potasio, sodio, glucosa, hemoglobina, plaquetas, calcio, leucocitos, ALT/AST, creatinina, PCR, bilirrubina) para elevar la urgencia cuando corresponde.

## Capacidades

- Interpretación de informes de laboratorio y análisis de sangre en 30 idiomas, con soporte de unidades convencionales y del sistema internacional (SI).
- Generación de salida JSON estructurada con los campos `urgency`, `summary`, `abnormal_findings`, `patterns`, `next_steps`, `questions_for_doctor`, `lifestyle_notes` y `disclaimer`.
- Clasificación de urgencia en cuatro niveles: `routine`, `see_doctor_soon`, `urgent_today` y `emergency`.
- Explicación en lenguaje claro de cada resultado fuera de rango, con detección de patrones clínicos combinados.
- Respuesta en el mismo idioma que el informe de entrada.
- Capacidad multimodal image-text-to-text (según los tags del repositorio), orientada a la lectura de informes.
- Integración con una capa de seguridad externa que refuerza la urgencia ante valores críticos.
- Generación de preguntas sugeridas para el médico y notas de estilo de vida.
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Atención al paciente en aplicaciones móviles: la app Kantesti integra el modelo para transformar resultados de análisis de sangre en explicaciones claras y accionables en el idioma del usuario, con un JSON estructurado que la interfaz puede renderizar directamente.
- Triaje preliminar de urgencia: el campo `urgency` y la capa de seguridad permiten señalar cuándo un resultado requiere atención inmediata (por ejemplo, potasio ≥ 6,2 mmol/L), útil en portales de salud y líneas de orientación.
- Herramientas para clínicas y laboratorios: generación automática de resúmenes explicativos para acompañar informes, reduciendo el tiempo que el personal dedica a explicar resultados rutinarios.
- Programas de salud gratuita: Kantesti Ltd opera un programa de interpretación gratuita para personas sin acceso a atención; el modelo abierto permite desplegar la funcionalidad en entornos con recursos limitados.
- Investigación y desarrollo en IA sanitaria: al ser Apache 2.0 y con datos sintéticos, sirve como base para experimentos de interpretación de laboratorio, evaluación de sesgos multilingües o ajustes adicionales.
- Educación sanitaria multilingüe: el soporte de 30 idiomas y la salida con preguntas para el médico facilitan materiales educativos adaptados al idioma del paciente.
- Integración en pipelines de datos clínicos: la salida JSON estricta (100 % válida en la evaluación) permite consumir los resultados en sistemas posteriores de alertas o informes.

## Benchmarks y rendimiento

Evaluación sobre 120 casos sintéticos retenidos nunca vistos en entrenamiento, estratificados por urgencia e idioma, con decodificación greedy:

| Modelo | JSON válido % | Precisión de urgencia % | Recall de emergencias % | Sub-triaje % ↓ | Sobre-triaje % | Anómalos explicados % |
|---|---|---|---|---|---|---|
| Kantesti Insight 1 26B (solo modelo) | 100,0 | 89,2 | 76,7 | 9,2 | 1,7 | 100,0 |
| Kantesti Insight 1 26B + capa de seguridad | 100,0 | 98,3 | 100,0 | 0,0 | 1,7 | 100,0 |

El sub-triaje indica urgencia menor que la referencia basada en reglas de umbrales clínicos transparentes; el sobre-triaje indica urgencia mayor. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 25,8 B de parámetros en bf16 se requieren del orden de 50 GB de VRAM, y el tamaño del repositorio es de 51,6 GB.
- GPU recomendadas: NVIDIA A100 80GB (usada en entrenamiento); para inferencia en bf16 se necesita una GPU con al menos ~52 GB de VRAM (A100 80GB, H100).
- GPU de consumo: no cabe en GPUs de consumo en bf16; sería necesario cuantizar (no se documentan cuantizaciones oficiales).
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM` y `device_map="auto"`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kantesti Insight 1 26B | 25,8 B totales / ~4 B activos (MoE) | no disponible | Apache 2.0 | Fine-tuning de Gemma 4 para interpretación de laboratorio, 30 idiomas |
| google/gemma-4-26B-A4B-it | 26 B totales / ~4 B activos (MoE) | no disponible | Apache 2.0 | Modelo base generalista; no especializado en laboratorio |
| Kantesti Insight 1 6B | no disponible | no disponible | no disponible | Versión menor de la misma serie (referenciada en la colección) |

No se dispone de datos comparativos de rendimiento frente a otros modelos especializados en interpretación de análisis clínicos.

## Limitaciones y advertencias

- El modelo no ofrece diagnósticos definitivos; su salida es información educativa y no sustituye la consulta médica.
- La urgencia predicha por el modelo solo no debe usarse de forma aislada: la model card recomienda siempre aplicar la capa de seguridad, que eleva el recall de emergencias del 76,7 % al 100 %.
- La capa de seguridad solo reconoce las 1.583 grafías de nombres de pruebas incluidas; las grafías desconocidas se omiten, por lo que se requiere revisión humana en cualquier producto.
- Riesgo de alucinación inherente a los modelos de lenguaje; el entrenamiento con datos sintéticos puede no reflejar toda la variabilidad de informes reales.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto: la longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso sanitario exige cumplir la normativa aplicable y mantener supervisión humana.
- El modelo está entrenado para un system prompt concreto; desviarse de él puede degradar la calidad del JSON.
- El dataset de entrenamiento es sintético y no contiene datos personales, pero la evaluación se realizó sobre casos también sintéticos, lo que limita la evidencia sobre datos reales.

## Enlaces

- Hugging Face: https://huggingface.co/kantesti/insight-1-26b
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Colección Kantesti Insight: https://huggingface.co/collections/kantesti/kantesti-insight-1-6b1e8b40a2ab3355fd691015
- Resultados de evaluación: https://huggingface.co/kantesti/insight-1-26b/blob/main/eval_results.json
- Web de Kantesti: https://www.kantesti.net/
- Versión en francés: https://www.kantesti.net/fr/
- Programa de acceso gratuito: https://kantesti.org/
- Programa en francés: https://kantesti.org/fr/
- App en App Store: https://apps.apple.com/fr/app/kantesti-test-sanguin-ia/id6751127324
