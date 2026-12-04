# khushnuddurdana/fs-complexity-roberta

## Resumen

fs-complexity-roberta es un clasificador de texto en inglés construido mediante fine-tuning de `roberta-base` sobre fragmentos de informes financieros (SEC filings) de empresas previamente etiquetadas como fraudulentas. Lo desarrolla el usuario de Hugging Face khushnuddurdana como parte del proyecto *AI-Based Financial Statement Integrity Checker*, y su función concreta es asignar a cada fragmento de aproximadamente 200 palabras una de tres categorías de complejidad de resolución: corrección rápida (Quick fix), actualización de información (Disclosure update) o reformulación de estados financieros (Restatement).

El modelo no es un LLM generativo: es un clasificador de secuencias de 124,6 millones de parámetros, con arquitectura RoBERTa encoder-only, ventana de 512 tokens y licencia MIT. Su relevancia práctica radica en que automatiza el triaje de incidencias contables detectadas por un sistema previo (un "Risk Scorer"), de modo que un analista puede priorizar qué hallazgos requieren una reformulación formal frente a los que se resuelven con una simple corrección.

Conviene subrayar desde el principio que las etiquetas se generaron por reglas de palabras clave (supervisión débil), no por anotación humana, y que el propio autor reconoce que las métricas altas reflejan principalmente la recuperación de esa regla léxica. Es, por tanto, una herramienta de cribado, no un evaluador contable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (RoBERTa base) para clasificación de secuencias |
| Parámetros totales | 124.647.939 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento e inferencia) |
| Tipos de cuantización | No disponible en la información proporcionada; al ser un modelo de 124 M de parámetros es viable en fp32, fp16 y cuantizaciones de 8 y 4 bits vía herramientas estándar |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `roberta-base`, un transformer encoder-only de 12 capas y 124,6 millones de parámetros, y se fine-tunea como clasificador de tres clases con una cabeza de clasificación de secuencia. La configuración de entrenamiento documentada es: 3 épocas, learning rate 2e-5, 100 pasos de warmup, batch de 16, precisión fp16 y selección del mejor checkpoint por macro-F1. Una única ejecución, sin iteraciones posteriores.

Los datos provienen de fragmentos (~200 palabras) de empresas etiquetadas como fraudulentas en el dataset `amitkedia/Financial-Fraud-Dataset`. El reparto es de 3.539 fragmentos de entrenamiento (1.971 Quick fix, 1.361 Disclosure update, 207 Restatement), 1.020 de evaluación y 480 de verificación, con separación a nivel de empresa para evitar fuga de información entre splits. La innovación metodológica no está en la arquitectura sino en el esquema de etiquetado: las clases se derivan de reglas léxicas (términos como "restatement", "non-reliance", "material weakness" para Restatement; "impairment", "contingent liabilities", "write-down" para Disclosure update; y ausencia de palabras clave para Quick fix), lo que constituye supervisión débil sin intervención de auditores.

## Capacidades

- Clasificación de texto en tres clases sobre fragmentos financieros de hasta 512 tokens.
- Detección de indicios de reformulación contable (restatement) a partir de vocabulario técnico presente en el fragmento.
- Distinción entre actualización de información (impairments, contingencias, litigios, cambios contables) y corrección menor.
- Procesamiento de texto en inglés exclusivamente.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No genera texto: solo devuelve logits sobre tres etiquetas.
- No tiene modo thinking, visión ni audio.
- No está diseñado para fragmentos fuera del dominio de SEC filings ya marcados por el Risk Scorer.

## Casos de uso

- Triaje de hallazgos contables: tras el Risk Scorer, el modelo clasifica cada fragmento marcado y permite enrutar los Restatement a revisión experta inmediata y los Quick fix a colas de menor prioridad.
- Priorización en auditoría interna: un equipo puede ordenar su backlog de incidencias por severidad estimada, usando la clase predicha como señal de urgencia relativa.
- Filtrado previo en pipelines de compliance: integrado como paso de clasificación antes de la revisión humana, reduce el volumen de fragmentos que llegan a un analista senior.
- Enriquecimiento de datasets de fraude: las predicciones pueden servir como etiqueta auxiliar para construir corpus anotados que después se revisen manualmente.
- Monitorización de presentaciones periódicas: al procesar nuevos filings, el modelo señala secciones con lenguaje típico de reformulación, útil para alertas tempranas.
- Investigación académica sobre supervisión débil: sirve como caso de estudio reproducible de clasificador entrenado con etiquetas derivadas de reglas y de su comportamiento cuando se enmascaran las palabras clave (caída de accuracy de 0,966 a 0,621).
- Prototipado rápido en entornos con recursos limitados: al ser un modelo de 124 M de parámetros, se despliega en CPU o GPU de consumo para validar un flujo antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Split | n | Accuracy | Macro-F1 |
|---|---|---|---|
| Evaluación | 1.020 | 0,966 | 0,950 |
| Verificación (held out) | 480 | 0,977 | 0,970 |

Comprobaciones de robustez sobre el split de evaluación:

| Condición | Accuracy | Macro-F1 |
|---|---|---|
| Palabras clave visibles | 0,966 | 0,950 |
| Palabras clave enmascaradas | 0,621 | 0,375 |
| TF-IDF + regresión logística | 0,802 | 0,746 |

Matriz de confusión en verificación (filas reales, columnas predichas; Quick fix, Disclosure update, Restatement): `[[263, 3, 0], [5, 174, 1], [1, 1, 32]]`. El recall de la clase Restatement es 0,94 sobre 34 fragmentos. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: por debajo de 1 GB en fp32 para los 124,6 M de parámetros; unos 250 MB en fp16 y menos de 150 MB en cuantización de 4 bits, más el overhead de activaciones para secuencias de 512 tokens.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 4090 o A100 están sobredimensionadas para este modelo. Una T4, L4 o incluso una GTX 1650 son suficientes.
- Cabe holgadamente en GPU de consumo, incluidas las integradas con suficiente memoria compartida; también funciona en CPU con latencia aceptable.
- Opciones de despliegue: `transformers` con PyTorch (uso documentado), ONNX Runtime, TorchScript, o servidores de inferencia como TGI y vLLM (aunque este último está más orientado a modelos generativos). `llama.cpp` y Ollama no aplican al no ser un modelo GGUF generativo.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño y la longitud máxima, se espera un throughput alto en GPU y decenas de milisegundos por fragmento en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fs-complexity-roberta | 124,6 M | 512 tokens | Clasificación de complejidad en 3 clases | MIT | Hugging Face |
| roberta-base (base) | 124,6 M | 512 tokens | Modelo base sin fine-tuning para esta tarea | MIT | Hugging Face |
| TF-IDF + regresión logística (baseline del autor) | No aplica | No aplica | Misma clasificación | No disponible | Reproducible localmente |
| FinBERT | ~110 M | 512 tokens | Análisis de sentimiento financiero | No disponible en esta ficha | Hugging Face |

No se dispone de comparaciones publicadas con clasificadores específicos de reformulación contable en la información proporcionada.

## Limitaciones y advertencias

- Las etiquetas son débiles y derivadas de reglas léxicas; el modelo aprende esencialmente a reproducir esas reglas. Con las palabras clave enmascaradas, la accuracy cae a 0,621 y el macro-F1 a 0,375.
- La clase Restatement es minoritaria (207 fragmentos en entrenamiento, 34 en verificación), lo que limita la fiabilidad de las métricas sobre ella.
- Ninguna etiqueta fue revisada por un auditor; "complejidad" es un proxy por palabras clave, no un esfuerzo evaluado.
- Solo inglés; no procesa otros idiomas.
- Diseñado para fragmentos ya marcados por el Risk Scorer; su uso sobre texto financiero arbitrario no está validado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación, especialmente en fragmentos sin vocabulario técnico.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad para decisiones de auditoría o cumplimiento normativo.
- No debe usarse como sustituto del juicio de un auditor ni como evidencia en contextos regulatorios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khushnuddurdana/fs-complexity-roberta
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset de origen: https://huggingface.co/datasets/amitkedia/Financial-Fraud-Dataset
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
