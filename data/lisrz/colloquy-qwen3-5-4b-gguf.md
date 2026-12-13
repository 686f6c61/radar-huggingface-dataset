# lisrz/colloquy-qwen3.5-4b-GGUF

## Resumen

Colloquy Qwen3.5-4B es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-4B de Alibaba, desarrollado por el usuario lisrz para la aplicación móvil Colloquy de iPhone. Su propósito es generar resúmenes estructurados de reuniones (puntos de acción, decisiones y notas) a partir de transcripciones, ejecutándose de forma totalmente local mediante llama.cpp en el propio dispositivo. El modelo está distribuido en formato GGUF con cuantización Q4_K_M y un tamaño de fichero de 2.708.804.096 bytes (aproximadamente 2,7 GB).

El ajuste se realizó mediante LoRA de rango 32 fusionado directamente en los pesos, sobre 1.022 ejemplos de entrenamiento sintéticos y 2 épocas. La relevancia del modelo radica en su enfoque de privacidad: las grabaciones y transcripciones nunca salen del teléfono, y en su formato de salida verificable, donde cada punto de acción y decisión se vincula a una frase realmente pronunciada en la transcripción para que la aplicación pueda comprobarla.

Con 4.205.751.296 parámetros totales, el modelo se posiciona en la gama de 4B, adecuada para inferencia en dispositivos con recursos limitados. Su licencia Apache 2.0 facilita el uso comercial, aunque las capacidades están deliberadamente especializadas en el dominio de resúmenes de reuniones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-4B, ajuste LoRA fusionado) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (única publicada) |
| Idiomas soportados | Inglés (en), chino (zh), y mezcla en/zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero colloquy-qwen3.5-4b-v4-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer de Qwen/Qwen3.5-4B, sobre la que se aplicó un ajuste fino supervisado mediante LoRA de rango 32, con una tasa de aprendizaje de 2e-4 y 2 épocas sobre 1.022 ejemplos. El adaptador LoRA se fusionó en los pesos finales antes de la conversión a GGUF y la cuantización Q4_K_M, realizada con llama.cpp versión b8851. No se menciona en la información disponible el uso de RLHF ni DPO.

Los datos de entrenamiento consistieron en 300 reuniones sintéticas generadas a partir de plantillas (general, reunión, legal, entrevista periodística y terapia), en inglés, chino y mixto. Las transcripciones fueron redactadas por otros modelos de lenguaje a partir de especificaciones fijas y verificadas por el código de validación de la propia aplicación. El autor declara explícitamente que no se utilizaron grabaciones ni transcripciones reales. La innovación principal es el formato de salida estructurado y verificable, que vincula cada elemento extraído a una frase concreta de la transcripción.

## Capacidades

- Generación de resúmenes estructurados de reuniones en un formato de secciones fijo (puntos de acción, decisiones y notas).
- Extracción de puntos de acción vinculados a frases literales de la transcripción, lo que permite verificación automática.
- Identificación de decisiones con trazabilidad a la frase que las respalda.
- Procesamiento multilingüe limitado a inglés, chino y transcripciones mixtas en/zh.
- Ejecución local en dispositivo mediante llama.cpp, sin envío de datos a servidores externos.
- Comportamiento aproximado al modelo base fuera del formato de prompt específico de la aplicación.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Resumen de reuniones de trabajo en el iPhone: la aplicación Colloquy usa el modelo para transformar la transcripción de una reunión en puntos de acción y decisiones, aprovechando el formato de salida fijo y la verificación contra la transcripción.
- Extracción de tareas en contextos legales: las plantillas de entrenamiento incluyen reuniones legales, por lo que el modelo puede identificar compromisos y decisiones en transcripciones de este dominio, siempre que se validen contra el texto original.
- Entrevistas periodísticas: aunque con limitaciones documentadas, el modelo puede ayudar a extraer afirmaciones y notas de entrevistas, si bien el autor advierte que tiende a omitir afirmaciones que requieren verificación.
- Notas de sesiones de terapia: la plantilla de terapia forma parte del conjunto de entrenamiento, lo que permite generar resúmenes de sesión estructurados en local, preservando la privacidad del contenido sensible.
- Reuniones bilingües inglés-chino: el modelo fue entrenado con transcripciones mixtas, por lo que puede resumir reuniones que alternan ambos idiomas.
- Despliegue en dispositivos con recursos limitados: al ocupar unos 2,7 GB en cuantización Q4_K_M, es viable en un iPhone moderno mediante llama.cpp, sin necesidad de infraestructura en la nube.
- Integración en aplicaciones de notas con requisitos de privacidad: cualquier app que necesite resumir transcripciones sin enviar datos a terceros puede reutilizar el modelo bajo licencia Apache 2.0.

## Benchmarks y rendimiento

Evaluación sobre 50 reuniones sintéticas no vistas en entrenamiento, con temperatura 0,3:

| Métrica | Qwen3.5-4B base | Este modelo |
|---|---|---|
| Puntos de acción encontrados | 67% | 84% |
| Puntos de acción correctos (sin contar duplicados) | 43% | 96% |
| Frases señuelo tomadas como puntos de acción | 93 | 4 |
| Decisiones encontradas / correctas (tras comprobaciones de la app) | 57% / 22% | 49% / 95% |

Excluyendo la plantilla de entrevista periodística, los puntos de acción encontrados y correctos son del 97% y 97% respectivamente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB para el fichero Q4_K_M, más overhead de contexto; en la práctica, unos 3-4 GB de memoria disponible.
- GPU recomendadas: al estar orientado a dispositivo, no se especifican GPU de servidor; en escritorio funcionaría en cualquier GPU con al menos 4 GB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo, GTX 1650, RTX 3050 en adelante); también en Apple Silicon y en iPhone mediante llama.cpp.
- Opciones de despliegue: llama.cpp (versión b8851 o superior, usada para la conversión), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Colloquy Qwen3.5-4B (este) | 4,2B | No disponible | Resumen de reuniones verificado | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,2B | No disponible | Modelo generalista | Apache 2.0 | Pesos originales en Hugging Face |
| Alternativas especializadas en resumen de reuniones | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación más directa es con su modelo base, Qwen3.5-4B: este ajuste mejora sustancialmente la precisión de puntos de acción (del 43% al 96%) y reduce drásticamente los falsos positivos (de 93 a 4 frases señuelo), a costa de un rendimiento inferior en la detección de decisiones encontradas (49% frente a 57%), aunque con mucha mayor precisión en las correctas (95% frente a 22%). No se dispone de información sobre otros modelos comparables especializados en esta tarea.

## Limitaciones y advertencias

- Entrevistas periodísticas: el modelo omite con frecuencia afirmaciones que requieren verificación (7 de 27 en el conjunto de prueba).
- Alucinación numérica: 12 de 725 números mostrados en los resúmenes no aparecían en la transcripción.
- Evaluación limitada a transcripciones sintéticas limpias; no se ha probado con grabaciones reales que contengan errores de transcripción.
- Idiomas restringidos a inglés, chino y mezcla en/zh; no se documenta soporte de castellano.
- Fuera del formato de prompt específico de la aplicación, el comportamiento se aproxima al del modelo base, sin garantías de calidad para otras tareas.
- No se documentan sesgos específicos, pero al entrenarse con datos sintéticos generados por otros modelos, puede heredar sesgos de estos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos al de resumen de reuniones.
- El contexto máximo no está documentado, lo que dificulta planificar el procesamiento de transcripciones muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lisrz/colloquy-qwen3.5-4b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- llama.cpp (runtime y herramienta de cuantización): https://github.com/ggml-org/llama.cpp
