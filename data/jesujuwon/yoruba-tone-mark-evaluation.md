# Jesujuwon/yoruba-tone-mark-evaluation

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un conjunto de artefactos de evaluación lingüística publicado por Jesujuwon bajo el identificador `Jesujuwon/yoruba-tone-mark-evaluation`. Su propósito es medir la sensibilidad de Qwen3-4B a la presencia o ausencia de marcas tonales en yoruba, un aspecto ortográfico crítico en una lengua tonal donde la omisión de dichos diacríticos genera ambigüedad semántica. El trabajo se enmarca en la evaluación de lenguas africanas de bajos recursos, un área donde los benchmarks multilingües estándar no suelen aislar fenómenos fonológicos finos.

El experimento piloto emplea 15 frases en yoruba con referencias en inglés verificadas por hablantes nativos, evaluadas en dos condiciones: texto original con marcas tonales y texto con las marcas eliminadas. La tarea es traducción yoruba-inglés con decodificación determinista (`do_sample=False`, máximo de 100 tokens nuevos). Los resultados preliminares muestran 2/15 traducciones correctas con marcas (13,3 %) y 0/15 sin marcas (0 %), con un valor p bilateral de 0,50 en la prueba pareada exacta.

Adicionalmente se incluye un experimento exploratorio sobre 200 pares de frases de un corpus paralelo externo, en el que el modelo produjo salidas distintas al eliminar las marcas tonales en 190 de los 200 casos. El repositorio es relevante ahora porque documenta metodológicamente un punto ciego en la evaluación de modelos multilingües y publica los datos crudos auditados, aunque el propio autor reconoce que el tamaño muestral es insuficiente para conclusiones firmes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene artefactos de evaluación, no pesos de modelo) |
| Parametros totales | no disponible (el modelo evaluado es Qwen3-4B, con 4 000 millones de parámetros aproximados según su denominación) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la evaluación cubre yoruba como entrada e inglés como salida) |
| Licencia | no disponible |
| Formato de pesos | no disponible (los archivos son CSV y JSON: `yoruba_verified_15.csv`, `yoruba_verified_15_evaluation.csv`, `yoruba_verified_15_audit.csv`, `yoruba_verified_15_scoring_final.csv`, `yoruba_pilot_results_summary_final.json`, `yoruba_200_paired_evaluation.csv`, `yoruba_sample_200_test_set_cleaned.csv`) |

## Arquitectura y entrenamiento

No se describe arquitectura ni proceso de entrenamiento propio: el repositorio no entrena ni publica pesos. El objeto de estudio es Qwen3-4B, un modelo de la familia Qwen3 desarrollada por Alibaba, del que la model card solo indica su uso como sistema evaluado en una tarea de traducción yoruba-inglés. No se aportan datos sobre número de tokens de entrenamiento, composición del dataset, ni técnicas de alineación como RLHF o DPO.

La innovación metodológica del trabajo reside en el diseño experimental: comparación pareada de la misma frase con y sin marcas tonales, instrucción idéntica en ambas condiciones, decodificación determinista para eliminar varianza estocástica y auditoría manual de las salidas contra referencias verificadas por hablantes. Se incluye además una prueba estadística pareada exacta y un experimento exploratorio de mayor escala sobre corpus externo para detectar cambios de salida inducidos por la eliminación de diacríticos.

## Capacidades

- Evaluación de sensibilidad ortográfica: mide si el modelo evaluado cambia su interpretación al eliminar marcas tonales en yoruba.
- Traducción yoruba-inglés como tarea de sondeo, con referencias verificadas por hablantes nativos.
- Análisis pareado de salidas: comparación directa de las traducciones generadas en las dos condiciones para cada frase.
- Auditoría manual de corrección: clasificación binaria correcto/incorrecto contra la referencia en inglés.
- Estadística inferencial: prueba pareada exacta con valor p bilateral reportado.
- Detección de divergencia de salidas a escala de corpus: comparación de 200 pares para identificar cuántas salidas cambian al eliminar diacríticos.
- Publicación de artefactos reproducibles: entradas, salidas, auditoría, puntuaciones y resumen en formato CSV y JSON.

## Casos de uso

- Evaluación de robustez ortográfica en pipelines de NLP para lenguas tonales: usar el conjunto de 15 frases verificadas como prueba de regresión para comprobar si un modelo o un preprocesador preserva la información tonal antes de desplegarlo en producción.
- Auditoría de normalización de texto: el corpus de 200 pares permite detectar si una etapa de limpieza (eliminación de diacríticos, normalización Unicode) degrada la calidad de traducción de un sistema existente.
- Diseño de benchmarks para lenguas africanas de bajos recursos: el diseño pareado con referencias verificadas por hablantes sirve como plantilla metodológica replicable para otras lenguas tonales (yoruba, igbo, hausa, ewé).
- Investigación en equidad multilingüe: cuantificar la brecha de rendimiento entre texto diacritizado y no diacritizado aporta evidencia para informes de evaluación de modelos multilingües.
- Formación de anotadores y revisores lingüísticos: los archivos de auditoría y puntuación final documentan el proceso de validación manual y pueden usarse como material de calibración.
- Selección de modelos para despliegue en contextos yoruba: aunque el piloto es pequeño, la comparación con otros modelos sobre el mismo conjunto permite descartar candidatos con sensibilidad extrema a la pérdida de tonos.
- Reproducibilidad y revisión por pares: los CSV y JSON publicados permiten recalcular métricas y verificar el valor p sin acceso al entorno original.

## Benchmarks y rendimiento

Resultados del piloto sobre 15 frases con referencias verificadas por hablantes (modelo evaluado: Qwen3-4B, decodificación determinista):

| Metrica | Con marcas tonales | Sin marcas tonales |
|---|---|---|
| Traducciones correctas | 2/15 | 0/15 |
| Precision | 13,3 % | 0 % |
| Valor p (prueba pareada exacta, bilateral) | 0,50 | 0,50 |

Experimento exploratorio sobre corpus externo:

| Metrica | Valor |
|---|---|
| Pares de frases evaluados | 200 |
| Pares con salida distinta al eliminar marcas | 190 |
| Proporcion con cambio de salida | 95 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El repositorio no requiere GPU: contiene únicamente archivos CSV y JSON de pequeño tamaño que se procesan con herramientas de análisis de datos en CPU.
- Para reproducir el experimento original es necesario ejecutar Qwen3-4B, lo que con 4 000 millones de parámetros requiere aproximadamente 8 GB de VRAM en FP16 y alrededor de 2,5-3 GB en cuantización de 4 bits.
- GPU consumer viables para la reproducción: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en cuantización de 4 bits cabe en GPU con 6-8 GB de VRAM.
- GPU de datacenter para evaluación a mayor escala: A100 40/80 GB, H100, L40S.
- Opciones de despliegue para la reproducción: llama.cpp, Ollama, vLLM, TGI y transformers con bitsandbytes.
- Latencia y throughput: no disponibles en la información proporcionada; el piloto usa decodificación determinista con un máximo de 100 tokens nuevos por salida.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos ni resultados de benchmarks estandar que permitan situar a Qwen3-4B frente a alternativas de tamaño similar. El repositorio es un artefacto de evaluación, no un modelo, por lo que la comparativa de parámetros, contexto y licencia no aplica directamente.

## Limitaciones y advertencias

- Tamaño muestral insuficiente: 15 frases no permiten sostener conclusiones generales; el propio autor lo señala como limitación principal.
- Confusión de variables: los ejemplos no aíslan el tono como única diferencia de significado, por lo que parte del efecto atribuido a la pérdida de diacríticos podría deberse a otros factores.
- Suelo de rendimiento bajo en ambas condiciones (13,3 % y 0 %), lo que dificulta separar sensibilidad tonal de debilidad general en traducción yoruba-inglés.
- El valor p de 0,50 no indica significación estadística; los resultados deben considerarse preliminares.
- El experimento de 200 pares mide cambio de salida, no corrección: un cambio no implica necesariamente degradación, y el repositorio no reporta precisión sobre ese conjunto.
- Licencia no disponible: no se puede confirmar si los artefactos permiten uso comercial o redistribución; conviene contactar con el autor antes de reutilizarlos en producción.
- Idiomas y pipeline no declarados en los metadatos de Hugging Face, lo que limita la integración automática con herramientas del ecosistema.
- El repositorio no contiene pesos ni código de inferencia; no es desplegable como modelo.
- Sin datos de sesgos, alucinación o comportamiento en otros dominios para el modelo evaluado dentro de esta información.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jesujuwon/yoruba-tone-mark-evaluation
- Modelo evaluado (Qwen3-4B): https://huggingface.co/Qwen/Qwen3-4B
