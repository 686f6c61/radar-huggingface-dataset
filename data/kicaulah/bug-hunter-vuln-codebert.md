# Kicaulah/bug-hunter-vuln-codebert

## Resumen

Bug Hunter Vulnerability Classifier (CodeBERT) es un modelo de clasificación binaria a nivel de función, desarrollado por el usuario Kicaulah, que indica si un fragmento de código parece vulnerable o seguro. Se construye mediante ajuste fino de `microsoft/codebert-base`, un transformer tipo RoBERTa preentrenado sobre código fuente, y se ha entrenado con el dataset `DetectVul/CVEFixes`, derivado de CVEfixes. El modelo cuenta con 124.647.170 parámetros y una longitud máxima de entrada de 512 tokens.

Su relevancia radica en su uso como herramienta de triaje en revisiones de seguridad autorizadas: permite ordenar funciones por probabilidad de vulnerabilidad antes de la revisión manual, reduciendo el esfuerzo de análisis en bases de código grandes. El autor advierte explícitamente de que no constituye una prueba de vulnerabilidad y de que sus métricas publicadas son optimistas debido a la presencia de casi duplicados entre los conjuntos de entrenamiento y test.

La ficha se basa únicamente en los metadatos y la model card disponibles en Hugging Face; no se dispone de información adicional sobre el proceso de entrenamiento, la composición exacta del dataset ni resultados de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo RoBERTa (CodeBERT), clasificación de secuencia binaria |
| Parametros totales | 124.647.170 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud máxima de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (entrenado sobre código fuente, lenguajes no especificados) |
| Licencia | Apache 2.0 (el modelo base y el dataset mantienen sus propias licencias) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `microsoft/codebert-base`, un transformer basado en RoBERTa preentrenado sobre código fuente y documentación asociada. La tarea es clasificación binaria de secuencia: la salida es una etiqueta `0` (seguro) o `1` (vulnerable). La longitud máxima de entrada es de 512 tokens.

El entrenamiento se realizó durante 5 épocas sobre el dataset `DetectVul/CVEFixes`, derivado de CVEfixes. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF, DPO u otras. El autor indica que solo se eliminaron duplicados exactos, por lo que pueden existir casi duplicados entre los conjuntos de entrenamiento y test (el 28,6% del test tiene similitud coseno ≥ 0,99 con alguna función de entrenamiento). No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación binaria a nivel de función: determina si un fragmento de código es vulnerable (`1`) o seguro (`0`).
- Procesamiento de código fuente en múltiples lenguajes (no se especifica cuáles).
- Entrada limitada a 512 tokens por fragmento.
- No soporta generación de texto, razonamiento multi-paso, tool calling, function calling ni capacidades de agente.
- No dispone de modo de pensamiento (etiquetas think), visión, audio ni capacidades multilingües declaradas.
- Salida con probabilidad asociada, aunque el autor advierte de que las probabilidades no están calibradas de fábrica (ECE de 0,115); una regresión isotónica ajustada sobre un subconjunto de entrenamiento reduce el ECE a 0,036.

## Casos de uso

- Triaje en revisiones de seguridad autorizadas: ordenar funciones de una base de código por probabilidad de vulnerabilidad antes de la revisión manual, priorizando las de mayor puntuación.
- Integración en pipelines de análisis estático: ejecutar el clasificador sobre funciones extraídas de un repositorio para generar una lista priorizada de candidatos a inspección.
- Filtrado previo en programas de bug bounty: reducir el volumen de código a revisar manualmente en alcances autorizados.
- Auditoría de código heredado: identificar funciones con patrones históricos de vulnerabilidad en proyectos antiguos, aprovechando el entrenamiento sobre CVEfixes.
- Señal auxiliar en herramientas SAST: combinar la puntuación del modelo con reglas estáticas para reducir falsos positivos.
- Investigación sobre detección de vulnerabilidades: servir como línea base para comparar enfoques de clasificación de código vulnerable.

## Benchmarks y rendimiento

El autor publica métricas sobre el split de test retenido y una reevaluación independiente sobre el split de test completo:

| Metrica | Valor |
|---|---|
| Accuracy (test retenido) | 0,9292 |
| Macro precision | 0,8035 |
| Macro recall | 0,7494 |
| Macro F1 | 0,7730 |
| ROC AUC (test retenido) | 0,8525 |
| PR AUC (test retenido) | 0,5752 |
| Umbral de decisión | 0,33 |
| ROC AUC (test completo, 1.044 funciones) | 0,877 |
| PR AUC (test completo) | 0,599 |
| F1 @ umbral 0,33 (test completo) | 0,613 |
| ROC AUC en subconjunto limpio sin casi duplicados (n=594) | 0,836 |
| Proporción de casi duplicados en test (coseno ≥ 0,99) | 28,6% |
| ECE sin calibrar | 0,115 |
| ECE con regresión isotónica | 0,036 |

El autor señala que el ROC AUC de 0,85 es optimista y que la cifra a citar es 0,836, correspondiente al subconjunto sin casi duplicados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 124,6 millones de parámetros en precisión completa (fp32) rondaría los 0,5 GB de pesos, y en fp16 alrededor de 0,25 GB, más el overhead de activaciones y el tokenizador.
- GPU recomendadas: no disponibles; por tamaño, el modelo cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) y también en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM libre, aunque no se han publicado mediciones.
- Opciones de despliegue: no se especifican; al ser un modelo safetensors de arquitectura RoBERTa, es compatible con librerías estándar de transformers y con servidores de inferencia que soporten modelos de clasificación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo se basa en `microsoft/codebert-base`, que podría considerarse la referencia directa, pero no se han publicado métricas comparativas en la información disponible.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kicaulah/bug-hunter-vuln-codebert | 124.647.170 | 512 tokens | Clasificación binaria de vulnerabilidad | Apache 2.0 | Hugging Face |
| microsoft/codebert-base | No disponible en esta ficha | No disponible en esta ficha | Modelo base preentrenado en código | No disponible en esta ficha | Hugging Face |
| Alternativas adicionales | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No constituye una prueba de vulnerabilidad: los hallazgos deben verificarse manualmente.
- Refleja los sesgos de CVEfixes: correcciones vinculadas a CVE, lenguajes mezclados y patrones históricos.
- Solo se eliminaron duplicados exactos; el 28,6% del test son casi duplicados de entrenamiento, lo que infla las métricas publicadas.
- Las probabilidades no están calibradas de fábrica (ECE de 0,115); se recomienda aplicar calibración isotónica si se usan como puntuaciones de confianza.
- Entrada limitada a 512 tokens: funciones más largas deben truncarse o dividirse, lo que puede degradar la detección.
- Idiomas y lenguajes de programación soportados no declarados.
- Restricciones de licencia: el artefacto es Apache 2.0, pero el modelo base y el dataset mantienen sus propias licencias, que deben respetarse.
- Uso restringido a código sobre el que se tenga autorización de análisis.
- No apto para generación, razonamiento, agentes ni tareas fuera de la clasificación binaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kicaulah/bug-hunter-vuln-codebert
- Modelo base: https://huggingface.co/microsoft/codebert-base
- Dataset: https://huggingface.co/datasets/DetectVul/CVEFixes
