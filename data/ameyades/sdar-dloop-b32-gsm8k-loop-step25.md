# ameyades/sdar-dloop-b32-gsm8k-loop-step25

## Resumen

SDAR-dloop-b32-gsm8k-loop-step25 es un ajuste fino derivado de JetLM/SDAR-1.7B-Chat-b32, un modelo de lenguaje de difusión por bloques (dLLM, block-diffusion) de 1,7B de parámetros desarrollado por JetLM. El autor, ameyades, aplica GRPO con bucle (looped GRPO) sobre las capas 14 a 19 del backbone mediante un LoRA de rango 32 que solo se activa en pasadas latentes adicionales, manteniendo congelado el backbone en la pasada 0.

El objetivo del entrenamiento es mejorar el razonamiento aritmético en GSM8K: se entrena durante 25 pasos sobre las 7.473 problemas del conjunto de entrenamiento de GSM8K con una tasa de aprendizaje de 2e-5 y un peso KL de 0,04. El resultado es un modelo conversacional especializado en resolución de problemas matemáticos de primaria, con una métrica declarada de 74,70% avg@3 en GSM8K frente al 71,90% de la línea base congelada k=0.

Es relevante porque explora una técnica poco común: aplicar refuerzo con GRPO sobre pasadas latentes extra en un modelo de difusión por bloques, en lugar de sobre la generación autoregresiva estándar. El repositorio ocupa 4,1 GB y se distribuye en formato safetensors para transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | dLLM (block-diffusion) con LoRA de bucle en capas 14-19 |
| Parametros totales | 1,7B (backbone SDAR-1.7B-Chat-b32); el recuento no esta verificado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | JetLM/SDAR-1.7B-Chat-b32 |
| Tamano del repositorio | 4,1 GB |
| Metodo de ajuste | Looped GRPO, LoRA rango 32 en capas 14-19 |
| Pasos de entrenamiento | 25 pasos sobre GSM8K train (7.473 problemas) |
| Hiperparametros | LR 2e-5, peso KL 0,04 |

## Arquitectura y entrenamiento

El backbone es SDAR-1.7B-Chat-b32, un modelo de difusión por bloques (block-diffusion) con bloques de tamaño 32 y 32 pasos de denoising. Sobre él se aplica un LoRA de rango 32 en las capas 14 a 19 que solo se activa en las pasadas latentes adicionales (extra latent passes), mientras que la pasada 0 del backbone permanece congelada. Esta configuración de "bucle" permite reutilizar el backbone varias veces antes de emitir tokens, incrementando la capacidad de cómputo sin aumentar el número de parámetros entrenables.

El entrenamiento usa GRPO (Group Relative Policy Optimization) sobre el conjunto de entrenamiento de GSM8K (7.473 problemas), durante 25 pasos, con tasa de aprendizaje 2e-5 y peso KL de 0,04. La evaluación oficial emplea el harness del autor: bloque 32, 32 pasos de denoising, estrategia `low_confidence_dynamic`, umbral 0,90, 2.000 tokens nuevos, temperatura 1,0, top-p 1,0, top-k 0, tres muestras por problema, formato estricto `\boxed{}` y semilla 42, sobre el conjunto de test completo de GSM8K (1.319 problemas).

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento matemático orientado a problemas de primaria (GSM8K).
- Generación con decodificación por difusión de bloques (block-diffusion) y pasos de denoising configurables.
- Soporte de pasadas latentes extra mediante el LoRA de bucle, que incrementa el cómputo por token emitido.
- Compatible con endpoints (tag endpoints_compatible) y con la librería transformers.
- Capacidades multilingües: no disponibles.
- Tool calling, agentes y visión: no disponibles en la información proporcionada.

## Casos de uso

- Resolución de problemas matemáticos de primaria en entornos educativos: el modelo está ajustado específicamente sobre GSM8K y puede resolver problemas aritméticos de varios pasos con formato de respuesta `\boxed{}`, adecuado para generación de soluciones verificables.
- Evaluación de técnicas de refuerzo sobre modelos de difusión: sirve como referencia reproducible para investigar GRPO con pasadas latentes extra en arquitecturas dLLM, dado que el autor documenta el harness completo y los hashes del backbone.
- Generación de datos sintéticos matemáticos: puede producir soluciones paso a paso de problemas GSM8K que sirvan para aumentar datasets de entrenamiento de otros modelos.
- Prototipado de razonamiento con cómputo adaptativo: el mecanismo de bucle permite ajustar el número de pasadas latentes según la dificultad del problema, útil en pipelines donde el coste de inferencia debe modularse.
- Investigación en decodificación por bloques: el modelo permite estudiar el efecto de `low_confidence_dynamic` y distintos umbrales de confianza en la calidad de la generación, con un backbone de 1,7B manejable en una sola GPU.
- Base para ajustes posteriores en dominios matemáticos: al ser un checkpoint LoRA sobre SDAR-1.7B-Chat-b32, puede combinarse o servir de punto de partida para nuevos ajustes con GRPO en otras tareas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| GSM8K test (1.319 problemas) | avg@3 | 74,70% |
| GSM8K test | any@3 | 86,88% |
| GSM8K test, linea base congelada k=0 | avg@3 | 71,90% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 4,1 GB en safetensors, lo que orienta el orden de magnitud de los pesos en precisión nativa, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponibles; por el tamaño del backbone (1,7B) es razonable esperar que quepa en GPUs de consumo con cuantización, aunque no hay datos confirmados.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste depende del número de pasadas latentes del bucle y de los 32 pasos de denoising configurados en el harness.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ameyades/sdar-dloop-b32-gsm8k-loop-step25 | 1,7B (backbone) | no disponible | 74,70% avg@3 | no disponible | Hugging Face |
| JetLM/SDAR-1.7B-Chat-b32 (base) | 1,7B | no disponible | 71,90% avg@3 (k=0) | no disponible | Hugging Face |
| Otros modelos dLLM de ~1,7B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente a su propio backbone congelado (k=0), con una mejora de 2,8 puntos porcentuales en avg@3.

## Limitaciones y advertencias

- Ajuste muy especializado: entrenado solo 25 pasos sobre GSM8K, por lo que su rendimiento fuera de problemas matemáticos de primaria no está caracterizado.
- Riesgo de alucinación: como todo modelo de difusión por bloques ajustado con RL, puede producir soluciones plausibles pero incorrectas; el harness exige formato `\boxed{}` estricto, lo que puede afectar a la evaluación en uso libre.
- Licencia no disponible: no se puede confirmar el uso comercial; el modelo base JetLM/SDAR-1.7B-Chat-b32 tampoco declara licencia en la información proporcionada.
- Idiomas no disponibles: no se documenta soporte multilingüe; se asume inglés por el dataset GSM8K.
- Longitud de contexto no disponible: el harness usa 2.000 tokens nuevos como referencia, pero no se especifica la ventana máxima del backbone.
- Recuento de parámetros no verificado: el tamaño de 1,7B proviene del nombre del backbone y no ha sido validado; no debe inferirse VRAM a partir de él.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de validación independiente.
- Dependencia del harness: las métricas declaradas (74,70% avg@3) corresponden a una configuración concreta de decodificación; otros ajustes pueden degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ameyades/sdar-dloop-b32-gsm8k-loop-step25
- Modelo base: https://huggingface.co/JetLM/SDAR-1.7B-Chat-b32
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
