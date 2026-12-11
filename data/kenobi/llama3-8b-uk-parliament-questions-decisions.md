# kenobi/llama3-8b-uk-parliament-questions-decisions

## Resumen

`llama3-8b-uk-parliament-questions-decisions` es un modelo de decisión no generativo desarrollado por el usuario kenobi, afinado a partir de `unsloth/llama-3-8b-Instruct-bnb-4bit` mediante LoRA. No se trata de un modelo conversacional: recibe el texto de una pregunta parlamentaria escrita del Reino Unido y devuelve probabilidades calibradas para cuatro decisiones tipadas: qué departamento responderá, si habrá respuesta provisional (holding), si la respuesta llegará tarde y si se limitará a remitir a una respuesta anterior.

El modelo resuelve un problema de triaje y planificación para equipos parlamentarios y departamentales, así como para investigación sobre el flujo de preguntas escritas. Se entrenó con 60.000 filas procedentes de la API de Written Questions del Parlamento británico (preguntas respondidas de ambas cámaras, presentadas entre julio de 2024 y octubre de 2026), enmascarando el destinatario para evitar filtrar la respuesta correcta.

Su relevancia radica en el enfoque de "decisiones tipadas" con calibración explícita (ECE bajo en la mayoría de tareas) y una partición de test temporal (las preguntas más recientes), lo que mide mejor la generalización hacia el futuro que una partición aleatoria. Es un modelo pequeño (8B, adaptador LoRA de 0,4 GB) y especializado, no un asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), afinado con LoRA sobre base 4-bit; salida como modelo de decisión tipada |
| Parametros totales | 8.000 millones (modelo base Llama 3 8B); adaptador LoRA r=16, alpha=16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con max sequence length 2048) |
| Tipos de cuantizacion | base de entrenamiento en 4-bit (bnb-4bit); cuantizaciones publicadas no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (adaptador LoRA); librería unsloth |
| Tamano del repo | 0,4 GB |
| Pipeline | no disponible |
| Dataset de entrenamiento | your-hf-username/uk-parliament-questions-typed-decisions |

## Arquitectura y entrenamiento

El modelo parte de Llama 3 8B Instruct cuantizado en 4 bits (bnb-4bit) y se afina con LoRA (r=16, alpha=16, learning rate 0,0002, 1 época, batch 2 con acumulación de gradiente 4, longitud máxima de secuencia 2048). El entrenamiento se realizó en una única A100 de 80 GB con 59.900 filas de entrenamiento y 100 filas de holdout. Las probabilidades se calibraron sobre ese holdout mediante `FastDecisionModel.calibrate`.

Los datos provienen de la API de Written Questions del Parlamento británico: 181.906 preguntas utilizables, de las que se usaron 60.000 para entrenamiento y 5.000 para test. La partición de test es temporal (preguntas presentadas desde el 9 de julio de 2026), sin reequilibrado de clases, lo que refleja las tasas base reales del período. El destinatario se enmascara (se elimina el encabezado "To ask the Secretary of State for X,") para que el modelo no pueda deducir el departamento a partir de la dirección explícita. El modelo no genera texto libre: produce cuatro decisiones tipadas con probabilidad calibrada, tres de ellas binarias (`holding`, `late`, `refers_back`) y una de elección entre 22 departamentos (`department`).

## Capacidades

- Clasificación del departamento que responderá una pregunta escrita, entre 22 posibles, con probabilidad calibrada y top-3.
- Predicción binaria de respuesta provisional (holding answer).
- Predicción binaria de respuesta tardía respecto a la fecha debida.
- Predicción binaria de respuesta que solo remite a una respuesta anterior (refers back).
- Salida con probabilidades calibradas (ECE bajo), apta para umbrales ajustables.
- Procesamiento de texto en inglés de preguntas parlamentarias escritas.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No dispone de soporte documentado de tool calling, agentes, visión ni audio.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Triaje de preguntas entrantes: un equipo parlamentario puede usar la probabilidad de departamento para enrutar automáticamente cada pregunta al área correcta, con la confianza calibrada como criterio de revisión manual.
- Planificación de carga de trabajo departamental: la predicción de respuesta tardía permite anticipar qué preguntas requerirán más tiempo y priorizar recursos.
- Detección de respuestas de trámite: la señal de `refers_back` ayuda a identificar preguntas que probablemente recibirán una remisión en lugar de una respuesta sustantiva, útil para seguimiento editorial.
- Investigación académica sobre transparencia parlamentaria: el modelo permite etiquetar grandes volúmenes de preguntas con las cuatro decisiones y estudiar patrones temporales o por departamento.
- Monitorización de compromisos de respuesta: la predicción de holding y de retraso puede alimentar paneles de seguimiento del cumplimiento de plazos.
- Análisis de series históricas: al aplicarse sobre preguntas de la API, permite reconstruir etiquetas tipadas para estudios longitudinales sin anotación manual.
- Filtrado previo en pipelines de datos: como clasificador ligero (adaptador de 0,4 GB), puede ejecutarse antes de modelos generativos más costosos para descartar o priorizar casos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (model-index), no verificados, sobre el test temporal (preguntas más recientes):

| Pregunta | Métrica | Modelo | Baseline previo |
|---|---|---|---|
| department | accuracy | 0,911 | 0,132 |
| department | macro_f1 | 0,853 | 0,011 |
| department | top3_accuracy | 0,981 | 0,308 |
| department | log_loss | 0,316 | 3,148 |
| department | ece | 0,016 | 0,021 |
| holding | accuracy | 0,992 | 0,992 |
| holding | balanced_accuracy | 0,500 | 0,500 |
| holding | f1 | 0,000 | 0,000 |
| holding | roc_auc | 0,907 | 0,500 |
| holding | pr_auc | 0,063 | 0,008 |
| holding | brier | 0,008 | 0,008 |
| holding | ece | 0,005 | 0,006 |
| late | accuracy | 0,843 | 0,792 |
| late | balanced_accuracy | 0,698 | 0,500 |
| late | f1 | 0,905 | 0,884 |
| late | roc_auc | 0,760 | 0,500 |
| late | pr_auc | 0,903 | 0,792 |
| late | brier | 0,129 | 0,167 |
| late | ece | 0,028 | 0,041 |
| refers_back | accuracy | 0,951 | 0,951 |
| refers_back | balanced_accuracy | 0,500 | 0,500 |
| refers_back | f1 | 0,000 | 0,000 |
| refers_back | roc_auc | 0,525 | 0,500 |
| refers_back | ece | 0,022 | 0,021 |

Interpretación: el rendimiento en `department` es el más sólido (accuracy 0,911, top-3 0,981). En `holding` y `refers_back`, la accuracy alta se explica por la baja tasa base (0,0084 y 0,049 respectivamente): el F1 es 0,000 porque el modelo no supera el umbral de clase positiva en la métrica estándar, aunque el ROC-AUC (0,907 y 0,525) y el PR-AUC (0,063 y no disponible en el extracto) indican capacidad discriminativa desigual. `late` es la tarea binaria con mejor equilibrio (balanced accuracy 0,698, ROC-AUC 0,760).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 0,4 GB; requiere cargar el modelo base Llama 3 8B. En 4-bit, aproximadamente 5-6 GB de VRAM; en 8-bit, unos 9-10 GB; en fp16, unos 16 GB.
- GPU recomendadas: A100 80 GB para entrenamiento (hardware declarado); para inferencia, cualquier GPU con al menos 8-16 GB según cuantización (RTX 3090, RTX 4090, L4, A10G).
- Cabe en GPU de consumo: sí, en 4-bit o 8-bit en tarjetas con 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: al ser un adaptador LoRA sobre Llama 3, puede servirse con vLLM o TGI tras fusionar el adaptador, o con llama.cpp/Ollama si se convierte a GGUF (no se documenta conversión oficial). La librería de referencia es unsloth.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llama3-8b-uk-parliament-questions-decisions | 8B (LoRA) | no disponible (entrenamiento 2048) | Clasificación tipada de preguntas parlamentarias UK | llama3 | Hugging Face (0 descargas) |
| Llama 3 8B Instruct (base) | 8B | 8.192 tokens (estándar de Llama 3) | Generación general | llama3 | Amplia |
| Clasificadores especializados tipo BERT (p. ej. LegalBERT) | ~110M-340M | 512 tokens | Clasificación de texto legal | variable | Amplia |
| Modelos de decisión tipada de otros dominios | no disponible | no disponible | Clasificación con calibración | no disponible | no disponible |

No se dispone de comparaciones publicadas frente a alternativas específicas de clasificación de preguntas parlamentarias en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para redactar respuestas ni mantener conversaciones.
- Las predicciones reflejan patrones históricos, no el enrutamiento oficial real; el autor advierte explícitamente que no sirve para decisiones automatizadas sobre personas.
- Tasas base muy bajas en `holding` (0,0084) y `refers_back` (0,049): el F1 es 0,000 y la balanced accuracy 0,500, por lo que la utilidad práctica en esas dos tareas es limitada sin ajuste de umbral.
- El modelo solo procesa inglés y está especializado en el dominio parlamentario británico; su uso fuera de ese contexto no está validado.
- El test es temporal (preguntas más recientes), lo que puede introducir deriva si cambian las prácticas parlamentarias o la composición de departamentos.
- Licencia llama3: restricciones de la Llama 3 Community License, incluida la cláusula de nomenclatura y límites de uso comercial según tamaño de empresa; revisar antes de producción.
- Datos bajo Open Parliament Licence v3.0: verificar obligaciones de atribución si se redistribuyen derivados.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de calibración deficiente fuera de la distribución de entrenamiento.
- Modelo con 0 descargas y 0 likes en Hugging Face: sin validación comunitaria independiente.
- El autor no especifica el pipeline ni cuantizaciones publicadas; la integración requiere fusionar el adaptador LoRA.

## Enlaces

- Hugging Face: https://huggingface.co/kenobi/llama3-8b-uk-parliament-questions-decisions
- Modelo base: https://huggingface.co/unsloth/llama-3-8b-Instruct-bnb-4bit
- API de Written Questions del Parlamento británico: https://questions-statements-api.parliament.uk/
- Open Parliament Licence v3.0: https://www.parliament.uk/site-information/copyright-parliament/open-parliament-licence/
- Dataset (referenciado en la model card): your-hf-username/uk-parliament-questions-typed-decisions (no disponible como enlace público verificado)
