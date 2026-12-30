# 56m/Dumber1.2

## Resumen
Dumber1.2 es un modelo de lenguaje experimental publicado por el usuario 56m en Hugging Face el 26 de diciembre de 2026. La model card lo etiqueta con la arquitectura "looped_llama", una variante de transformer Llama con mecanismo de bucles; los metadatos del Hub indican 2.140.096 parámetros totales, lo que lo sitúa en la categoría de modelos extremadamente pequeños, orientados a pruebas de concepto más que a uso en producción. No se documentan capacidades conversacionales ni de razonamiento en la información disponible.

El modelo se distribuye en formato safetensors con código personalizado (require custom_code) y bajo una licencia propia denominada dumber-community-license-1.0, de la que no se detallan condiciones en los metadatos. Cuenta con 199 descargas y 0 likes en el momento de la publicación, lo que refleja su carácter reciente y escasamente adoptado.

Su relevancia ahora es limitada: se trata de un experimento arquitectónico (bucles en bloques Llama) con un tamaño de 2,1 millones de parámetros que, según los benchmarks publicados, rinde cerca o por debajo del nivel de azar en tareas de razonamiento común, lo que confirma su naturaleza de prototipo de investigación.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | looped_llama (transformer Llama con bucles, código personalizado) |
| Parámetros totales | 2.140.096 (2,14 M) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | dumber-community-license-1.0 (licencia propia, "other") |
| Formato de pesos | safetensors con custom_code |

## Arquitectura y entrenamiento
La model card clasifica el modelo como "looped_llama", lo que implica un transformer basado en Llama en el que algún bloque se aplica de forma iterativa (bucle) en lugar de una pila estándar de capas. No se proporciona el número de capas, dimensiones de atención, número de cabezas ni la configuración del bucle (número de iteraciones o método de compartición de pesos).

No hay información sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de alineamiento como RLHF o DPO. Tampoco se describe ningún método de decodificación especulativa, atención lineal u otra innovación técnica más allá de la propia arquitectura con bucles.

## Capacidades
- Generación de texto básica: no se documenta ningún ejemplo de uso ni plantilla de prompt en la información disponible.
- Tool calling / function calling: no disponible.
- Razonamiento agéntico o multi-paso: no disponible; los benchmarks disponibles sugieren rendimiento débil en tareas de razonamiento.
- Capacidades multilingües: no disponibles (los idiomas no están documentados).
- Capacidades especiales (modo pensamiento, visión, audio): no disponibles.
- Completado de tareas de opción múltiple evaluadas: ARC, HellaSwap y PIQA, con resultados cercanos al azar.

## Casos de uso
- Investigación sobre arquitecturas con bucles: el modelo sirve para estudiar el efecto de reutilizar bloques transformer en modelos diminutos, comparando su rendimiento frente a configuraciones estándar del mismo tamaño de parámetros.
- Docencia y divulgación: con 2,14 M de parámetros, puede ejecutarse en cualquier portátil y usarse en clase para ilustrar cómo se diseña y publica un modelo en Hugging Face con código personalizado.
- Pruebas de infraestructura de despliegue: útil como modelo de juguete para validar pipelines de carga con custom_code y safetensors antes de pasar a modelos grandes.
- Evaluación de licencias poco habituales: la licencia dumber-community-license-1.0 permite a equipos jurídicos o de open source examinar un caso práctico de licencia propia no estándar.
- Reproducción de benchmarks pequeños: los datos de ARC, HellaSwap y PIQA con 0-shot permiten reproducir una evaluación lm-eval-harness ligera sin apenas requisitos de cómputo.
- Generación de texto de prueba en demos: puede integrarse en prototipos de interfaz para verificar el flujo de inferencia, aunque no se recomienda para respuestas de calidad por su bajo rendimiento en los benchmarks.

## Benchmarks y rendimiento
Resultados publicados en la model card (evaluación 0-shot, filtro "none"):

| Tarea | Métrica | Valor | StdErr |
|---|---|---|---|
| ARC Challenge | acc | 0,1664 | ± 0,0109 |
| ARC Challenge | acc_norm | 0,2133 | ± 0,0120 |
| ARC Easy | acc | 0,3085 | ± 0,0095 |
| ARC Easy | acc_norm | 0,3110 | ± 0,0095 |
| HellaSwap | acc | 0,2732 | ± 0,0044 |
| HellaSwap | acc_norm | 0,2773 | ± 0,0045 |
| PIQA | acc | 0,5609 | ± 0,0116 |
| PIQA | acc_norm | 0,5441 | ± 0,0116 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los valores de ARC Challenge acc_norm (0,21) y ARC Easy (0,31) frente a una línea base aleatoria (0,25 en ARC Easy) o de referencia de modelos comerciales evidencian un rendimiento muy bajo, coherente con los 2,14 M de parámetros.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB incluso en FP32 (2,14 M × 4 bytes ≈ 8,6 MB de pesos), más los buffers del código personalizado.
- GPU recomendadas: cualquier GPU, incluso integradas; A100, H100 o RTX 4090 son completamente innecesarias.
- Cabe en cualquier tarjeta consumer GPU y en CPU sin problema.
- Opciones de despliegue: al usar código personalizado (custom_code), Hugging Face Transformers con `trust_remote_code=True` es la vía natural; la exportación a GGUF, vLLM, Ollama o TGI no está documentada ni garantizada.
- Latencia y throughput: no disponibles; por el tamaño, la inferencia en CPU es prácticamente instantánea, pero se desconoce la velocidad efectiva del bucle interno.

## Comparativa con modelos similares
No se han documentado modelos comparables de arquitectura looped_llama en la información proporcionada. A título orientativo y con datos no disponibles para el caso concreto, el modelo se sitúa en el rango de parámetros de modelos de prueba como los del tutorial de nanoGPT (por debajo de 10 M), pero no se dispone de una comparativa detallada ni de resultados publicados de esos modelos en las mismas tareas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dumber1.2 (56m) | 2,14 M | no disponible | ARC-C acc_norm 0,21; PIQA acc 0,56 | dumber-community-license-1.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Rendimiento muy bajo: ARC Challenge acc_norm 0,21 y ARC Easy acc_norm 0,31 indican que el modelo apenas supera o iguala el azar en razonamiento común; no es apto para respuestas fiables.
- Riesgo de alucinación alto: con 2,14 M de parámetros y sin alineamiento documentado, la generación de texto carece de coherencia factual.
- Idiomas no documentados: se desconoce si el entrenamiento cubre castellano, inglés u otros idiomas.
- Contexto no especificado: no se indica la longitud máxima de secuencia, lo que impide conocer si admite conversaciones multi-turno.
- Licencia: dumber-community-license-1.0 es una licencia propia con condiciones no publicadas en los metadatos; es obligatorio revisar el archivo LICENSE antes de cualquier uso comercial o redistribución.
- Código personalizado: requiere `trust_remote_code=True` en Transformers, lo que implica ejecutar código del autor del repositorio; conviene auditar ese código antes de cargarlo.
- No apto para producción: la ausencia de evaluación en tareas de generación abierta, instrucciones, código o matemáticas desaconseja su uso fuera de experimentación.
- Repo de 0,0 GB y escasa tracción (199 descargas, 0 likes): no hay comunidad ni soporte que avale el mantenimiento.

## Enlaces
- Hugging Face: https://huggingface.co/56m/Dumber1.2
- Licencia (referenciada en el repo): archivo LICENSE dentro del propio repositorio de Hugging Face
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada
