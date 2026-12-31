# ironbcc/Seb-9B-Med

## Resumen
Seb-9B-Med es un modelo de 8.953.803.264 parámetros (aproximadamente 9B) desarrollado por ironbcc, publicado en Hugging Face el 31 de diciembre de 2026 como un fine-tuning del modelo base ironbcc/Seb-9B-v3.6. Se presenta como un modelo médico para comprensión de texto clínico y codificación médica (ICD-10, codificación E/M), orientado a la clasificación de texto con probabilidades calibradas en lugar de generación de texto libre.

Su característica diferencial es que recibe una nota clínica o registro médico junto con un conjunto de preguntas tipadas (sí/no, selección única, escala ordinal) y devuelve, en una sola pasada sobre el registro, una probabilidad para cada opción de cada pregunta, sin generar texto. Según la model card, sirve el canal médico de la API de Seb Labs (`model: "medical"`) desde el 28 de diciembre de 2026.

La relevancia radica en su comparación con MedGemma 2 26B-A4B: el autor reporta una precisión agregada de 0,752 frente a 0,633 en 2.270 preguntas médicas públicas y un 90,0% frente a 81,1% en codificación E/M, con un modelo denso de 9B frente a un modelo Mixture of Experts de 26B con 4B activos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta de librería `qwen3_5`, familia Qwen 3.5; no se detalla variante concreta) |
| Parámetros totales | 8.953.803.264 (aproximadamente 9B) |
| Parámetros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible (disponible en BF16; el autor referencia ejecución MLX BF16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Datos adicionales del Hub: pipeline `text-classification`, tags `image-text-to-text`, `decision-model`, `medical`, `medical-coding`, `e-m-coding`, `icd-10`, `calibrated-probabilities`; tamaño del repositorio de 26,8 GB; modelo base `ironbcc/Seb-9B-v3.6`; relación `finetune`; `endpoints_compatible` y `region:us`.

## Arquitectura y entrenamiento
Seb-9B-Med es un fine-tuning del modelo base Seb-9B-v3.6 con arquitectura de transformer denso de aproximadamente 9B parámetros. La model card no detalla la arquitectura interna ni hiperparámetros de entrenamiento; la etiqueta `qwen3_5` sugiere que el base pertenece a la familia Qwen 3.5, aunque no se especifica la variante concreta ni el número de capas o dimensiones de atención.

En cuanto a los datos, la model card indica que las filas médicas propias del modelo provienen de los splits de entrenamiento de los datasets empleados para evaluar las tareas públicas (MedQA, MedMCQA, PubMedQA, MMLU medical, MedXpertQA, MedConceptsQA, CodiEsp, LongHealth y MedCalc-Bench). El autor declara que, antes de muestrear las preguntas de test, se eliminó cualquier pregunta cuyo texto apareciese en las filas de entrenamiento de Seb-9B-v3.6. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF, DPO u otro alineamiento. La innovación técnica destacada es el mecanismo de lectura de probabilidades en una sola pasada sobre el registro (`one-pass readout`), que permite responder múltiples preguntas tipadas simultáneamente sin generación de texto.

## Capacidades
- Clasificación de opinión múltiple con salida de probabilidades calibradas por opción (argmax para la respuesta final).
- Comprensión de notas clínicas y registros médicos extensos (la card cita casos de hasta 250.000 caracteres en los experimentos comparativos sobre LongHealth, CodiEsp y MedCalc).
- Codificación médica: asignación de códigos ICD-10 a partir de casos clínicos y verificación de codificación E/M según las reglas de oficina AMA 2021.
- Preguntas de cálculo médico (MedCalc-Bench) y de significado de conceptos codificados (MedConceptsQA).
- Respuesta a preguntas médicas tipo examen (MedQA/USMLE, MedMCQA, PubMedQA, MMLU medical, MedXpertQA).
- Procesamiento de múltiples preguntas tipadas por llamada: sí/no, selección única y puntuación ordinal.
- Capacidades de visión: el Hub etiqueta el modelo como `image-text-to-text`, aunque la model card no describe tareas de visión específicas ni resultados multimodales.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidad multilingüe: limitada al inglés según el campo `language` (`en`).

## Casos de uso
- Revisión de historiales clínicos (chart review): el modelo recibe una nota médica y un conjunto de preguntas sí/no o de selección sobre hallazgos, antecedentes y diagnósticos, devolviendo probabilidades por opción en una sola pasada. Es adecuado porque no requiere generar texto y permite auditar la incertidumbre de cada decisión.
- Verificación de codificación ICD-10: dado un caso clínico y una lista de códigos candidatos, devuelve la probabilidad de cada código; la card reporta un 0,850 en CodiEsp (300 casos), frente a 0,640 de MedGemma 2.
- Auditoría de facturación E/M en consultas ambulatorias: se introducen notas de visita y preguntas sobre problemas atendidos, datos revisados/ordenados y riesgo según las reglas AMA 2021; la card reporta un 90,0% de coincidencias en 1.299 preguntas y 54/69 niveles de visita correctos, frente a 81,1% y 47/69 de MedGemma 2.
- Pre-detección de care gaps: el modelo puede responder preguntas ordinales o binarias sobre si un paciente cumple criterios de cribado o vacunación a partir de su registro, priorizando casos para revisión humana.
- Triage clínico automatizado: con preguntas tipadas sobre síntomas y gravedad (escala ordinal), el modelo devuelve probabilidades calibradas que permiten establecer umbrales de escalado a un profesional.
- Cálculo médico asistido: en MedCalc-Bench obtiene 0,545 frente a 0,365 de MedGemma 2; aplicable a dosis, scores clínicos y puntuaciones de riesgo cuando se formulan como preguntas cerradas.
- Integración en API médica: la card indica que el modelo sirve el canal `medical` de la API de Seb Labs y que, en su motor de producción, responde 3-5 preguntas sobre una nota clínica en 10-25 ms desde una sola pasada.

## Benchmarks y rendimiento
Datos reportados por el autor del modelo sobre 2.270 preguntas médicas públicas (9 conjuntos de test), comparando con MedGemma 2 26B-A4B y con el modelo base de partida Seb-9B-v3.5:

| Tarea | Filas | Seb-9B-Med | MedGemma 2 26B-A4B | Seb-9B-v3.5 |
|---|---|---|---|---|
| Todas las tareas | 2.270 | 0,752 | 0,633 | 0,709 |
| MedQA (USMLE) | 300 | 0,787 | 0,723 | 0,817 |
| MedMCQA | 300 | 0,707 | 0,693 | 0,737 |
| PubMedQA | 300 | 0,830 | 0,777 | 0,780 |
| MMLU medical | 300 | 0,867 | 0,817 | 0,890 |
| MedXpertQA | 200 | 0,370 | 0,350 | 0,465 |
| MedConceptsQA | 270 | 0,807 | 0,411 | 0,585 |
| CodiEsp | 300 | 0,850 | 0,640 | 0,647 |
| LongHealth | 100 | 0,930 | 0,880 | 0,950 |
| MedCalc-Bench | 200 | 0,545 | 0,365 | 0,510 |

Codificación E/M de oficina sobre 37 notas ambulatorias no vistas (1.299 preguntas):

| Codificador | Respuestas correctas (1.299) | Nivel de visita correcto (69) | Encuentros con todo correcto (37) |
|---|---|---|---|
| Sol (gpt-6.2-sol) | 1.242 (95,6%) | 63 | 28 |
| Opus (claude-opus-5-5) | 1.214 (93,5%) | 59 | 31 |
| Seb-9B-Med | 1.169 (90,0%) | 54 | 23 |
| MedGemma 2 26B-A4B | 1.053 (81,1%) | 47 | 6 |

Otras métricas reportadas: intervalo de confianza del 95% de aproximadamente ±0,02 sobre las 2.270 preguntas; discrepancia cruzada con MedGemma 2 de 433 aciertos de Seb-9B-Med donde MedGemma 2 falla y 164 en sentido contrario; diferencias respecto a Opus de −3,5 puntos (IC 95% −6,2 a −0,7) y respecto a Sol de −5,6 (−8,8 a −2,6); MedGemma 2 frente a Opus: −12,4 (−16,2 a −8,6). En MedMCQA y MedXpertQA la ventaja sobre MedGemma 2 queda dentro del intervalo.

El autor también compara con modelos frontera de referencia (Opus 0,901; Sonnet 0,829; Luna 0,839), aclarando que no constituyen la comparación para la que el modelo está diseñado.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como cifra publicada. Referencia orientativa a partir del tamaño de pesos: ~18 GB en BF16 para 8,95B parámetros, ~9 GB en FP8 y ~4,5-5,5 GB en cuantizaciones de 4 bits (estimación, no dato de la card).
- GPU recomendadas: no disponibles en la información proporcionada. El autor referencia ejecución en Apple silicon con MLX en BF16.
- Cabe en GPU consumer: no confirmado por el autor; por tamaño de pesos, 18 GB en BF16 no cabe en GPUs de 16 GB y encajaría en tarjetas de 24 GB (RTX 3090/4090) con cuantización o con BF16 en modelos de mayor VRAM.
- Opciones de despliegue: librería `transformers` (formato safetensors); `endpoints_compatible` en el Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: en un mismo Mac (Apple silicon, MLX, pesos BF16), 180 preguntas públicas (20 por test, textos completos, mismo prompt, una pregunta por pasada), Seb-9B-Med tarda 0,57 s por pregunta frente a 0,48 s de MedGemma 2 26B-A4B. En el motor de producción de Seb Labs, el autor reporta 10-25 ms para 3-5 preguntas sobre una nota clínica en una sola pasada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión agregada (2.270) | E/M coding (1.299) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Seb-9B-Med | 9B denso | No disponible | 0,752 | 90,0% | MIT | Hugging Face (descargas: 0 en la fecha de la ficha) |
| MedGemma 2 26B-A4B | 26B MoE, 4B activos | No disponible | 0,633 | 81,1% | No disponible en la información proporcionada | Referenciado por el autor |
| Seb-9B-v3.5 (modelo base de partida) | ~9B denso | No disponible | 0,709 | No disponible | No disponible en la información proporcionada | Base de weight continuation |
| Opus (claude-opus-5-5) | No disponible | No disponible | 0,901 | 93,5% | Propietaria | API comercial |
| Sol (gpt-6.2-sol) | No disponible | No disponible | No disponible | 95,6% | Propietaria | API comercial |

Notas comparativas: frente a Seb-9B-v3.5, el entrenamiento médico gana en MedConceptsQA (+22 puntos), CodiEsp (+20) y MedCalc-Bench (+3,5), pero pierde en MedQA (−3,0), MMLU medical (−2,3) y MedXpertQA (−9,5).

## Limitaciones y advertencias
- El campo `language` limita el modelo al inglés; no hay soporte declarado de castellano ni otros idiomas.
- La model card no proporciona cifras de sesgos, tasas de alucinación ni evaluación de calibración más allá de la descripción de las probabilidades como "calibradas".
- La clave de referencia del benchmark E/M se construyó con dos modelos frontera (Sol y Opus) cuyas respuestas generaron la evidencia y un adjudicador; la card advierte explícitamente que esta clave favorece a Sol y Opus.
- Las preguntas de test se filtraron eliminando aquellas cuyo texto apareciese en las filas de entrenamiento de Seb-9B-v3.6; el autor no detalla el protocolo exacto de filtrado ni la ausencia de solapamiento con los splits de entrenamiento propios de Seb-9B-Med.
- Licencia MIT: permite uso comercial sin restricciones declaradas, pero el modelo está orientado a un dominio médico donde la responsabilidad clínica no debe delegarse; no hay aviso explícito de uso clínico en la información disponible.
- Los datos de rendimiento son autoinformados por el autor; el repositorio tenía 0 descargas y 0 likes en la fecha de la ficha.
- No hay contexto máximo documentado; los experimentos de la card mencionan registros de hasta 250.000 caracteres, pero no se indica si el modelo los procesa enteros o con segmentación previa.
- Rendimiento débil en MedXpertQA (0,370) y MedCalc-Bench (0,545), por debajo de los modelos frontera de referencia (0,585 y 0,970 respectivamente).
- Comportamiento de visión incierto: la etiqueta `image-text-to-text` no está respaldada por resultados en la model card.

## Enlaces
- Hugging Face: https://huggingface.co/ironbcc/Seb-9B-Med
- Modelo base: https://huggingface.co/ironbcc/Seb-9B-v3.6
- Vídeo de demostración: https://huggingface.co/ironbcc/Seb-9B-Med/resolve/main/assets/seb-9b-med-demo-v6.mp4
- Póster del vídeo: https://huggingface.co/ironbcc/Seb-9B-Med/resolve/main/assets/demo-poster-v6.png
- Gráfico comparativo con MedGemma 2: https://huggingface.co/ironbcc/Seb-9B-Med/resolve/main/assets/overview.png
