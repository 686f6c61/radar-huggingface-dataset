# elvezjp/IXV-LM-Kanji-0.1B

## Resumen

IXV-LM-Kanji-0.1B es un modelo de lenguaje de aproximadamente 92 millones de parámetros desarrollado por elvezjp, especializado en la conversión de kana a kanji para sistemas de entrada (IME) en japonés. El modelo se distribuye en formato MLX, la librería de Apple para ejecución de redes neuronales sobre silicio Apple (Metal), lo que lo orienta a inferencia local en equipos Mac más que a despliegue en servidores con GPU convencionales.

Su propósito es concreto y acotado: dado un contexto de texto en japonés con lecturas en kana, predecir la conversión correcta a kanji, una tarea clásica de los IME japoneses que requiere desambiguación contextual (por ejemplo, distinguir entre distintas palabras homófonas). No es un modelo de propósito general, sino un componente especializado dentro de un pipeline de entrada de texto.

Con 91.977.132 parámetros y un repositorio de 0,9 GB, el modelo está pensado para ejecutarse en hardware de consumo con latencia baja. Su relevancia radica en la combinación de tamaño reducido, licencia CC BY-SA 4.0 y formato MLX nativo, lo que facilita la experimentación local en el ecosistema Apple. El acceso está restringido y requiere aceptar condiciones en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de lenguaje para conversión kana-kanji; detalles de capas y atención no publicados) |
| Parámetros totales | 91.977.132 |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el formato MLX permite cuantización pero no se especifican variantes publicadas) |
| Idiomas soportados | japonés (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención, tipo de tokenizador) en la información proporcionada. Por el tamaño (≈92 M de parámetros) y la tarea, se trata presumiblemente de un transformer decoder de escala pequeña orientado a generación de texto condicionada por contexto, pero esto no está confirmado en la documentación disponible.

Tampoco se han publicado datos sobre el corpus de entrenamiento (número de tokens, composición del dataset, proporción de pares kana-kanji), ni sobre si se aplicaron técnicas de ajuste como RLHF, DPO o supervisión específica para la tarea de conversión. La única información técnica confirmada es el formato de pesos (safetensors) y la librería de ejecución (MLX), lo que implica compatibilidad con el stack de Apple para inferencia en Metal.

## Capacidades

- Conversión kana-kanji: tarea principal del modelo, orientada a sistemas de entrada (IME) en japonés.
- Generación de texto condicionada por contexto: pipeline declarado como text-generation, lo que permite producir secuencias de salida a partir de una entrada.
- Desambiguación contextual de homófonos: capacidad implícita en la tarea de conversión, aunque no se documenta su alcance ni su precisión.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al japonés según la etiqueta de idioma; no se documenta soporte de otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Motor de conversión en IME japonés: el modelo se integraría como componente de predicción de kanji dentro de un sistema de entrada, recibiendo la lectura en kana y el contexto previo para seleccionar la conversión correcta. Su tamaño reducido permite latencia baja en escritura interactiva.
- Aplicaciones de escritura en macOS: gracias al formato MLX y la ejecución sobre Metal, puede desplegarse localmente en equipos Apple sin depender de servicios en la nube, lo que resulta adecuado para herramientas de productividad que procesan texto del usuario.
- Procesamiento por lotes de textos japoneses: normalización o conversión de transcripciones en kana a kanji en pipelines de preprocesamiento de corpus, siempre que se valide la calidad de la conversión.
- Prototipado de investigación en conversión kana-kanji: su tamaño pequeño y licencia abierta (con obligaciones de compartir igual) lo hacen útil para experimentar con arquitecturas y datos en esta tarea concreta.
- Herramientas educativas de aprendizaje de japonés: asistencia en la lectura y escritura de kanji a partir de lecturas en kana, integrada en aplicaciones de práctica lingüística.
- Evaluación comparativa de modelos pequeños para tareas lingüísticas específicas: sirve como referencia de línea base frente a modelos mayores en la tarea de conversión, aunque no se han publicado métricas que permitan cuantificar su rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 91,98 M de parámetros, los pesos en precisión completa ocupan aproximadamente 0,37 GB (4 bytes por parámetro); en cuantización de 8 bits, alrededor de 0,09 GB, y en 4 bits, unos 0,05 GB. Estas cifras son estimaciones a partir del número de parámetros, no datos publicados.
- GPU recomendadas: el modelo está empaquetado para MLX, por lo que el hardware objetivo son los chips de Apple (series M1, M2, M3, M4) con soporte Metal. No se documenta compatibilidad ni rendimiento en GPU NVIDIA o AMD.
- GPU de consumo: por tamaño, cabría en cualquier GPU de consumo con al menos 1 GB de memoria libre, pero el formato MLX limita su ejecución práctica al ecosistema Apple.
- Opciones de despliegue: MLX (librería declarada). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| IXV-LM-Kanji-0.1B | 91,98 M | no disponible | Conversión kana-kanji (IME) | CC BY-SA 4.0 | safetensors (MLX) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (conversión kana-kanji de escala similar) en la documentación proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está diseñado para conversión kana-kanji; no debe emplearse como modelo de propósito general.
- Sesgos: no documentados, pero al entrenarse presumiblemente con corpus japoneses puede reflejar sesgos lingüísticos y de registro de esos datos.
- Riesgo de alucinación: en tareas de conversión, el riesgo se manifiesta como conversiones incorrectas de homófonos; no se han publicado tasas de error.
- Limitaciones de contexto e idioma: solo japonés; la longitud de contexto no está especificada, lo que impide garantizar un rendimiento adecuado con contextos largos.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Dependencia del ecosistema Apple: el formato MLX limita el despliegue en producción a hardware Apple o requiere conversión previa a otros formatos, no documentada.
- Madurez: con 10 descargas y 0 likes, no hay evidencia de validación por la comunidad ni de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elvezjp/IXV-LM-Kanji-0.1B
