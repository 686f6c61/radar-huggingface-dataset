# misuminitt/3gp-review189

## Resumen

3gp-review189 es un clasificador de texto de dominio muy restringido desarrollado por el usuario independiente misuminitt dentro de un proyecto de investigación privado denominado 3GP. El modelo aborda la detección de contenido relacionado con apuestas y promoción de juegos de azar en textos cortos, principalmente en indonesio, mediante una arquitectura de red convolucional sobre bytes UTF-8 (byte-CNN) de tan solo 39.715 parámetros totales. No es un modelo de lenguaje generativo ni un transformer: es un clasificador ligero entrenado desde cero para una tarea de moderación de contenido experimental.

El repositorio alberga dos paquetes diferenciados: el checkpoint histórico Review189 en la raíz (189 etiquetas de investigación) y el paquete R4 en el subdirectorio `r4/`, que constituye una versión reentrenada del clasificador de texto corto. El R4 se entrenó con 133 registros humanos etiquetados más 240 ejemplos sintéticos generados por IA, y su evaluación se realizó sobre conjuntos de desarrollo y prueba de pequeño tamaño (28 ejemplos cada uno). El autor declara explícitamente que la preparación para producción sigue siendo falsa ("readiness remains false") y que cada predicción requiere revisión humana.

La relevancia de este modelo es limitada y de carácter metodológico: documenta de forma transparente las limitaciones de un clasificador de bytes de muy bajo parámetro en una tarea sensible, incluyendo fallos de paridad numérica en FP32, debilidades de recall en clases minoritarias y la insuficiencia de datos sintéticos como sustituto de anotación humana. No debe confundirse con un modelo de propósito general ni utilizarse como sistema automático de moderación sin supervisión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Byte-CNN (red convolucional sobre bytes UTF-8) |
| Parámetros totales | 39.715 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de texto corto; límites definidos en `r4/inference.py`) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT (modelo y código); derechos de datos subyacentes separados |
| Formato de pesos | safetensors (carga mediante `r4/inference.py` local, no AutoModel) |

## Arquitectura y entrenamiento

El modelo es una red convolucional que opera directamente sobre la representación en bytes UTF-8 del texto de entrada, sin tokenizador de subpalabras ni vocabulario aprendido. Con 39.715 parámetros, se sitúa en el rango de los clasificadores extremadamente ligeros, aptos para inferencia en CPU. El paquete R4 se entrenó desde cero sobre 133 registros humanos etiquetados más 240 ejemplos sintéticos generados por IA; la selección de época (época 36) se realizó sobre el conjunto de desarrollo original. El checkpoint histórico Review189 en la raíz del repositorio corresponde a un modelo de 189 etiquetas de investigación preservado sin cambios.

El autor documenta un experimento separado de preentrenamiento auto-supervisado tipo MLM sobre 292.818 URL normalizadas (244.274 de entrenamiento, 19.946 de desarrollo y 28.564 de prueba), con una pérdida de reconstrucción en desarrollo de 2,412737 (perplejidad 11,164) frente a 12,523844 del modelo inicial con cabeza MLM reinicializada, y una pérdida en prueba retenida de 3,561002 (perplejidad 35,198). Este experimento no forma parte del checkpoint R4 distribuido ni del Review189 histórico, y el propio autor advierte que la reconstrucción de tokens no establece precisión de categoría ni mejora downstream. Las pruebas de paridad numérica en 32 sondas de desarrollo fallaron la tolerancia original de 1e-5 en FP32 nativo (diferencias máximas de 0,000124812 en probabilidad y 0,0000494813 en pérdida), por lo que la paridad nativa no debe reportarse como superada.

## Capacidades

- Clasificación de texto corto en indonesio en tres clases observadas en la documentación: promoción de apuestas (`gambling_promotion`), discusión y "Other".
- Detección de contenido promocional de juegos de azar en cadenas de bytes, incluyendo un ejemplo de regresión promocional de 39 bytes que R4 clasifica como promoción con 55,51% de probabilidad (discusión 43,88%, Other 0,60%).
- Inferencia local en CPU mediante script propio (`r4/inference.py`), sin dependencia de Transformers AutoModel ni de proveedores de inferencia alojados.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No es un modelo generativo: no produce texto libre, solo etiquetas de clasificación con puntuaciones de probabilidad.
- Multilingüismo: únicamente indonesio declarado; no se documenta soporte para otros idiomas.

## Casos de uso

- Filtrado preliminar de comentarios en comunidades indonesias: el clasificador puede marcar textos candidatos a promoción de apuestas para revisión humana posterior, aprovechando su inferencia en CPU y su huella mínima de 39.715 parámetros.
- Señalización en pipelines de moderación con humano en el bucle: dado que el autor exige revisión humana de cada predicción, encaja como primera etapa de triaje que reduce el volumen de textos que llegan a un moderador.
- Investigación metodológica sobre clasificadores de bytes: sirve como caso de estudio reproducible de un byte-CNN de bajo parámetro con documentación transparente de fallos de paridad FP32 y debilidades de recall.
- Experimentación con datos sintéticos en tareas de clasificación: el contraste entre el diagnóstico sintético (57/60 correctos en R4 frente a 22/60 históricos) y el diagnóstico humano dirigido (15/26 en ambos) ilustra el riesgo de sobreestimar mejoras con etiquetas generadas por IA.
- Despliegue en entornos con recursos muy limitados: su tamaño permite ejecución en CPU sin GPU, adecuado para prototipos o servicios de borde donde no cabe un transformer.
- Evaluación comparativa de backends léxicos frente a semánticos: la documentación incluye una comparación de TF-IDF léxico (F1 97,02% en prueba) frente a MiniLM multilingüe congelado (F1 90,47%), útil como referencia para decisiones de arquitectura en detección de captions.

## Benchmarks y rendimiento

Los datos publicados corresponden a conjuntos de evaluación muy pequeños y deben interpretarse con cautela; el propio autor los califica de regresiones conocidas y no de benchmark ciego.

| Conjunto de evaluación | Histórico correctos | R4 correctos | Calificación |
|---|---:|---:|---|
| Desarrollo original | 25/28 | 26/28 | Usado para selección |
| Prueba histórica | 25/28 | 26/28 | Exposición previa en desarrollo |
| Diagnóstico humano dirigido adicional | 15/26 | 15/26 | Recall de discusión en R4 solo 1/10; promoción 0/1 |
| Diagnóstico sintético de autoría separada | 22/60 | 57/60 | Etiquetas generadas por IA, no verdad humana representativa |

Comparación de backends en captions de apuestas (4.786 captions etiquetados por el editor; solo `gambling_promotion` con etiquetas; umbral 0,5 sin abstención):

| Backend | Precisión en prueba | Precisión (precision) | Recall | F1 |
|---|---:|---:|---:|---:|
| Léxico (TF-IDF) | 97,54% | 98,94% | 95,17% | 97,02% |
| Semántico congelado (MiniLM multilingüe) | 91,97% | 90,36% | 90,59% | 90,47% |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está pensado para ejecución en CPU dado su tamaño de 39.715 parámetros (repo de 0,0 GB).
- GPU recomendadas: no se requieren; cualquier CPU moderna es suficiente. No se documentan requisitos de GPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: script local `r4/inference.py` con PyTorch; no es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de Transformers ni un LLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas directas con otros clasificadores byte-CNN de la misma categoría en la información proporcionada. Como referencias del mismo proyecto, la documentación compara el backend léxico TF-IDF y el semántico MiniLM multilingüe congelado sobre captions de apuestas (ver tabla de benchmarks), pero no se trata de modelos del mismo tamaño ni arquitectura.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3gp-review189 (R4) | 39.715 | no disponible | 26/28 en prueba histórica; 15/26 en diagnóstico humano | MIT | Hugging Face |
| TF-IDF léxico (referencia del proyecto) | no disponible | no aplica | F1 97,02% en captions | no disponible | interna |
| MiniLM multilingüe congelado (referencia del proyecto) | no disponible | no disponible | F1 90,47% en captions | no disponible | interna |

## Limitaciones y advertencias

- El autor declara explícitamente que la preparación para producción es falsa ("readiness remains false"): faltan pruebas independientes con revisión humana, derechos de uso de datos, del codificador y de pesos derivados, y reproducción independiente.
- Recall muy bajo en clases minoritarias: en el diagnóstico humano dirigido, R4 obtiene 1/10 en discusión y 0/1 en promoción, lo que lo hace inadecuado para moderación automática.
- La mejora observada en el diagnóstico sintético (57/60 frente a 22/60) se basa en etiquetas generadas por IA y no establece precisión general ni calibración de confianza.
- Fallo de paridad numérica en FP32 nativo: diferencias máximas de 0,000124812 en probabilidad y 0,0000494813 en pérdida frente a la tolerancia de 1e-5; no debe reportarse paridad nativa como superada.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación; "Other" es una clase de salida válida y no un veredicto de seguridad.
- Cobertura lingüística limitada al indonesio; no se documenta rendimiento en otros idiomas.
- Restricciones de licencia: modelo y código bajo MIT, pero los derechos del dataset subyacente y de los artículos son independientes y no se distribuyen los registros humanos crudos, URLs ni anotaciones por registro.
- El paquete R4 y el checkpoint histórico no deben mezclarse: cada uno requiere su carpeta completa y su cargador correspondiente.
- No es un modelo de Transformers ni está disponible en proveedores de inferencia alojados; el despliegue exige el script local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/misuminitt/3gp-review189
- Paquete R4: https://huggingface.co/misuminitt/3gp-review189/tree/main/r4
- Model card R4: https://huggingface.co/misuminitt/3gp-review189/blob/main/r4/README.md
- Model card R4 en indonesio: https://huggingface.co/misuminitt/3gp-review189/blob/main/r4/README.id.md
- Evaluación agregada R4: https://huggingface.co/misuminitt/3gp-review189/blob/main/r4/evaluation.json
- Repositorio GitHub y guía de actualización: https://github.com/misuminitt/3gp/tree/main/demos/review189
- Demo pública: https://3gp.misuminitt.site/
- Informe de progreso de investigación (30 noviembre 2026): https://github.com/misuminitt/3gp/blob/70a034ee2facad857064c27ff5e6fc1cd08b9d6d/docs/research-progress-2026-11-30.en.md
- Método de entrenamiento auto-supervisado de URLs: https://github.com/misuminitt/3gp/blob/5ec993e2e800b358529bc81056b3afd4d2f9413b/docs/url-self-supervised-training.en.md
- Registro de despliegue: https://github.com/misuminitt/3gp/blob/main/demos/review189/DEPLOYMENT.md
