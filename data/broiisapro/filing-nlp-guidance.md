# broiisapro/filing-nlp-guidance

## Resumen

`filing-nlp-guidance` es un clasificador de texto basado en `answerdotai/ModernBERT-base` que determina si una nota de prensa de resultados de una empresa estadounidense eleva, baja, mantiene o inicia su propia previsión de beneficios, o si no ofrece ninguna. Lo desarrolla el usuario `broiisapro` como parte del proyecto de código abierto filing-nlp, y su propósito es filtrar y ordenar comunicados de resultados (8-K) para su revisión posterior.

El modelo tiene 149.608.709 parámetros y trabaja con extractos de hasta 1.024 tokens que combinan el inicio del comunicado con los pasajes dedicados a las perspectivas. Es relevante porque ejemplifica un caso de uso muy concreto en finanzas: etiquetar automáticamente si una empresa ha revisado al alza o a la baja sus guías, una señal que los analistas siguen con atención y que en los comunicados aparece en lenguaje disperso y no estandarizado.

La versión publicada es `ft-2a74b9259a13`. El autor advierte de forma explícita que las etiquetas de entrenamiento y de evaluación fueron generadas por modelos de lenguaje y que ninguna persona las ha verificado, por lo que debe tratarse como un artefacto de investigación y no como una herramienta para decisiones de inversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT-base (encoder transformer con atención de contexto largo y RoPE) |
| Parámetros totales | 149.608.709 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens de entrada (extracto del comunicado) |
| Tipos de cuantización | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base` (Apache-2.0) y se somete a un ajuste fino de clasificación de secuencias con cinco clases de salida: `raised`, `lowered`, `maintained`, `initiated` y `none`. La entrada consiste en hasta 1.024 tokens de un extracto formado por el comienzo del comunicado y los párrafos relativos a las perspectivas. El ajuste empleó una tasa de aprendizaje de 5e-5, lotes de 8, 5 épocas y semilla 13, con una duración aproximada de una hora en un Mac. Los pesos publicados corresponden al paso 1.278 de 1.420, seleccionado por mejor macro F1 en validación (0,804 frente a etiquetas generadas por el mismo modelo que produjo las de entrenamiento); con 3 épocas se obtuvo 0,792.

Los datos de entrenamiento son 2.266 comunicados anteriores a 2024 más 734 para elegir hiperparámetros. Las etiquetas se generaron con `internlm/Intern-Decision-4B` (Apache-2.0, un ajuste público de Qwen3.5-4B) en pesos de 8 bits ejecutado en un Mac. La distribución de etiquetas de entrenamiento es: `raised` 421, `lowered` 157, `maintained` 259, `initiated` 592 y `none` 837. El autor señala que realizó una prueba previa en la que el etiquetador coincidió con la lectura de un modelo mayor en 20 de 20 comunicados y en 6 de 10 más difíciles, y que la elección de ese etiquetador se basó en esa prueba. No consta uso de RLHF ni DPO; el procedimiento es exclusivamente de supervisión con etiquetas sintéticas.

## Capacidades

- Clasificación de texto en cinco clases (`raised`, `lowered`, `maintained`, `initiated`, `none`) sobre comunicados de resultados en inglés.
- Extracción de señales de guidance en pasajes de perspectivas dentro de un extracto de 1.024 tokens.
- Procesamiento de entrada en formato transformers con salida de logits por clase.
- Compatible con inferencia mediante text-embeddings-inference y con endpoints compatible con el esquema de Hugging Face.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de modo de razonamiento, visión ni audio.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Filtrado previo de comunicados de resultados para un analista: el modelo puede etiquetar cientos de notas de prensa y priorizar las que contienen una rebaja o un inicio de previsión, reduciendo el tiempo de lectura manual. Es adecuado porque la tarea es de clasificación corta y el umbral de la etiqueta `lowered` puede ajustarse según la tolerancia a falsos positivos.
- Investigación sobre el comportamiento de clasificadores entrenados con etiquetas sintéticas: permite comparar, con intervalos de confianza publicados, cuánto se acerca un modelo ajustado sobre etiquetas de un LLM a las etiquetas de otro LLM, y analizar la propagación de errores del etiquetador.
- Construcción de un índice de eventos de guidance para backtesting: las etiquetas por comunicado pueden almacenarse con fecha y ticker para analizar la reacción del mercado a revisiones al alza o a la baja, siempre con fines de estudio y no de decisión.
- Monitorización de cambios de perspectivas en la cobertura de una cartera de seguimiento: el clasificador puede procesar los 8-K de las empresas vigiladas y emitir avisos cuando la clase cambie respecto al trimestre anterior.
- Generación de datos de referencia para entrenar modelos mayores: las salidas del clasificador pueden emplearse como etiquetas preliminares o como filtro de bajo coste antes de aplicar un LLM más grande.
- Integración en un pipeline de procesamiento de SEC EDGAR: su tamaño (0,6 GB y 149,6 M de parámetros) permite desplegarlo en una CPU dentro del mismo servicio que descarga y segmenta los comunicados, sin dependencia de una GPU.

## Benchmarks y rendimiento

Evaluación sobre 300 comunicados de 2024 y 2025, puntuados una sola vez contra etiquetas generadas por dos modelos de lenguaje distintos. Las puntuaciones miden la concordancia con esas etiquetas, no con una anotación humana. Los intervalos son del 95 %.

| Modelo | Misma etiqueta | Kappa | Macro F1 |
|---|---|---|---|
| Una respuesta fija | 0,300 (0,247 a 0,353) | 0,000 (0,000 a 0,000) | 0,092 (0,079 a 0,104) |
| Regla por palabras clave | 0,633 (0,577 a 0,687) | 0,508 (0,431 a 0,578) | 0,523 (0,478 a 0,566) |
| Este modelo | 0,737 (0,683 a 0,783) | 0,654 (0,584 a 0,714) | 0,656 (0,588 a 0,714) |

Desglose por clase:

| Etiqueta | F1, este modelo | F1, regla por palabras clave |
|---|---|---|
| `raised` | 0,761 | 0,809 |
| `lowered` | 0,278 | 0,000 |
| `maintained` | 0,634 | 0,605 |
| `initiated` | 0,758 | 0,550 |
| `none` | 0,848 | 0,649 |

El modelo queda por debajo de la regla por palabras clave en `raised`. En `lowered` detecta 5 de los 13 casos y asigna esa etiqueta a 18 comunicados que pertenecen a otra clase, por lo que los falsos positivos superan con holgura a los aciertos. En validación, con etiquetas del mismo modelo que generó las de entrenamiento, el macro F1 fue 0,804.

## Requisitos de hardware

- Inferencia en fp32: aproximadamente 0,6 GB de VRAM para los pesos (149,6 M de parámetros), más memoria para activaciones y secuencias de 1.024 tokens.
- Inferencia en fp16 o bf16: aproximadamente 0,3 GB de pesos, con margen amplio para lotes grandes.
- Cabe sin problema en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090 o incluso una GPU integrada; también es viable en CPU.
- GPU de centro de datos (A100, H100) solo justificadas por volumen de peticiones, no por requisitos del modelo.
- Opciones de despliegue: `transformers`, text-embeddings-inference (indicado en los tags del Hub), endpoints compatibles con el esquema de Hugging Face; no se publican pesos GGUF, aunque la conversión a llama.cpp es posible por el tamaño.
- Latencia y throughput: no disponibles. El autor indica que el ajuste completo, 1.420 pasos con lotes de 8, tardó aproximadamente una hora en un Mac.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `broiisapro/filing-nlp-guidance` | 149,6 M | 1.024 tokens | Clasificación de guidance en 5 clases | Apache-2.0 | Hugging Face |
| `answerdotai/ModernBERT-base` | 149,6 M | 8.192 tokens | Modelo base sin clasificación de guidance | Apache-2.0 | Hugging Face |
| Regla por palabras clave (línea base del autor) | no aplica | no aplica | Clasificación de guidance en 5 clases | no aplica | Código del proyecto filing-nlp |
| `internlm/Intern-Decision-4B` (etiquetador) | aproximadamente 4 B | no disponible | Generación y decisión, usado como anotador | Apache-2.0 | Hugging Face |

Frente a la línea base por palabras clave, el modelo gana en kappa (0,654 frente a 0,508) y en macro F1 (0,656 frente a 0,523), pero pierde en la clase `raised` (0,761 frente a 0,809). No se dispone de comparación con otros clasificadores financieros publicados.

## Limitaciones y advertencias

- Repite los errores del modelo que generó sus etiquetas de entrenamiento; los sesgos de Intern-Decision-4B se transfieren al clasificador.
- Las etiquetas de entrenamiento y de evaluación fueron producidas por modelos de lenguaje y no han sido verificadas por ninguna persona, según el propio autor.
- El conjunto de evaluación contiene solo 13 comunicados con rebaja de previsión, por lo que la métrica de `lowered` es poco fiable y el modelo, además, produce 18 falsos positivos en esa clase.
- Una previsión que aparezca fuera del extracto de 1.024 tokens no se detecta.
- Solo admite inglés y comunicados de grandes empresas estadounidenses.
- Prohibido su uso para decisiones de trading o inversión según la model card; el uso previsto es investigación y clasificación para revisión humana.
- Licencia Apache-2.0 heredada del modelo base; el código del proyecto está bajo MIT. No hay restricciones adicionales conocidas para uso comercial, pero la calidad de las etiquetas condiciona la validez de cualquier uso productivo.
- El modelo no genera texto explicativo: devuelve una clase y sus logits, por lo que no puede justificar por qué ha asignado una etiqueta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/broiisapro/filing-nlp-guidance
- Repositorio del proyecto: https://github.com/broiisapro/filing-nlp
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Modelo etiquetador: https://huggingface.co/internlm/Intern-Decision-4B
