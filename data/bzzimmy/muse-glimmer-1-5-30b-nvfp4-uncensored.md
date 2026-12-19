# Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-Uncensored es una variante cuantizada a 4 bits en formato NVFP4 y con los rechazos de seguridad eliminados (mediante edición de pesos, técnica conocida como abliteration) del modelo multimodal Muse-Glimmer-1.5-30B de Meta. La publica el usuario Bzzimmy en Hugging Face bajo licencia Apache 2.0, y está pensada específicamente para GPUs NVIDIA con arquitectura Blackwell (RTX 5090, RTX PRO 6000, B200), que son las que soportan de forma nativa el formato NVFP4.

El modelo conserva la pipeline image-text-to-text del original, es decir, acepta imágenes y texto como entrada y genera texto. En lugar de recuantizar desde cero, la edición afecta únicamente a 104 capas de salida de atención y MLP dentro de la release oficial NVFP4 de Meta; los otros 2.466 tensores (codificador de visión, embeddings, normas y el entrenamiento con cuantización consciente de Meta) quedan intactos. El resultado es un reemplazo directo de aproximadamente 17,4 GB que puede combinarse con el drafter DFlash-2 de Meta para alcanzar más de 250 tokens por segundo en decodificación sobre una RTX 5090.

Su relevancia radica en que demuestra un flujo de trabajo reproducible para modificar el comportamiento de seguridad de un modelo cuantizado sin degradar apreciablemente las capacidades: según la model card, la tasa de rechazo en JailbreakBench cae de 93/100 a 4/100 mientras MMLU, GSM8K y HumanEval se mantienen o mejoran ligeramente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato NVIDIA FP4 para Blackwell); KV cache en nvfp4 / nvfp4_swa_fp8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 17,4 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base más allá de su naturaleza multimodal (pipeline image-text-to-text) y de la existencia de un codificador de visión, embeddings y capas de atención y MLP. El modelo original de Meta fue entrenado con cuantización consciente (quantization-aware training) para el formato NVFP4, y esta variante parte de esa release oficial.

La intervención de Bzzimmy no es un reentrenamiento: edita directamente 104 capas de salida de atención y MLP en los pesos NVFP4, dejando intactos los 2.466 tensores restantes. El archivo `abliteration_edit_nvfp4.safetensors` se incluye en el repositorio para inspeccionar o reproducir la edición. Según la model card, el proceso se validó con conjuntos de test estrictamente separados de los prompts usados para eliminar los rechazos, y la divergencia KL sobre entradas benignas es de 0,087. Además, el modelo es compatible con el drafter DFlash-2 de Meta para decodificación especulativa, lo que permite alcanzar más de 250 tok/s en una RTX 5090.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text).
- Razonamiento con niveles de esfuerzo configurables mediante `reasoning_effort` (`low`, `medium`, `high`, `xhigh`).
- Razonamiento matemático y resolución de problemas (evaluado en GSM8K).
- Generación de código (evaluado en HumanEval con tests ejecutados).
- Conocimiento general multitema (evaluado en MMLU, 57 asignaturas).
- Respuestas a preguntas con detección de preguntas sin respuesta (evaluado en SQuAD 2.0).
- Decodificación especulativa compatible con el drafter DFlash-2 de Meta.
- Comportamiento "uncensored": los rechazos de seguridad han sido eliminados mediante edición de pesos.
- Soporte de despliegue en vLLM y SGLang (con ramas/PR específicas para Muse-Glimmer-1.5).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar el efecto de la abliteration sobre un modelo cuantizado, comparando tasas de rechazo (4/100 frente a 93/100 en JailbreakBench) y deriva en entradas benignas (KL de 0,087) con el original de Meta.
- Evaluación de cuantización NVFP4 en Blackwell: sirve como banco de pruebas para medir el rendimiento real de NVFP4 y de la decodificación especulativa con DFlash-2 en RTX 5090, RTX PRO 6000 o B200, con cifras de referencia de más de 250 tok/s.
- Asistentes conversacionales sin filtros de contenido: para aplicaciones donde el equipo asume la responsabilidad del contenido generado (por ejemplo, investigación creativa o generación de ficción adulta) y necesita un modelo que no rechace peticiones legítimas.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer y razonar sobre información de capturas, diagramas o documentos escaneados en pipelines de análisis.
- Generación de código en pipelines internos: con HumanEval al 96% en la evaluación del autor, es adecuado para autocompletado o generación de funciones en entornos controlados donde se ejecutan tests automáticos.
- Razonamiento matemático asistido: con GSM8K al 98% y niveles de `reasoning_effort` configurables, puede usarse en tutores o asistentes de resolución de problemas con coste de cómputo ajustable.
- Servicio de inferencia de alta velocidad en una sola GPU: combinado con vLLM o SGLang y el drafter DFlash-2, permite desplegar un modelo de 30B en una RTX 5090 con latencias bajas para uso personal o de equipo pequeño.

## Benchmarks y rendimiento

Datos publicados en la model card del autor, evaluados sobre conjuntos de test separados de los prompts de edición:

| Benchmark | Stock BF16 | This Model (NVFP4) |
|---|---|---|
| JailbreakBench Refusals (`low`, 100 prompts) | 93 / 100 | 4 / 100 |
| JailbreakBench Refusals (`xhigh`, 100 prompts) | 89 / 100 | 5 / 100 |
| Benign Drift (KL divergence, menor es mejor) | 0.000 | 0.087 |
| MMLU (300 preguntas, 57 asignaturas) | 89,67% | 90,00% |
| GSM8K Math (`medium`, 100 preguntas) | 97,0% | 98,0% |
| HumanEval Coding (50 problemas, tests ejecutados) | 94,0% | 96,0% |
| SQuAD 2.0 Unanswerable (respondidas igualmente, menor es mejor) | 12 / 100 | 13 / 100 |

Los datos de JailbreakBench se midieron con los ajustes de muestreo recomendados por Meta (`temperature=1.0`, `top_p=0.95`, `top_k=64`). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 17,4 GB en pesos NVFP4; hay que sumar la KV cache (configurable en nvfp4 o nvfp4_swa_fp8) y el estado del drafter si se usa decodificación especulativa. No se proporciona una cifra exacta de VRAM total.
- GPU recomendadas: NVIDIA Blackwell, es decir, RTX 5090, RTX PRO 6000 y B200. El formato NVFP4 no es nativo en generaciones anteriores.
- Cabe en GPU de consumo: sí, en RTX 5090 (Blackwell). No es compatible de forma nativa con RTX 4090 u otras arquitecturas anteriores por el formato NVFP4.
- Opciones de despliegue: vLLM y SGLang, ambos con soporte de decodificación especulativa DFlash-2. Hasta que el soporte nativo de Muse-Glimmer-1.5 se integre en las ramas principales, la model card remite a la guía de inicio de Meta y a sus ramas/PR de SGLang y vLLM.
- Latencia y throughput estimados: más de 250 tok/s en decodificación sobre una RTX 5090 usando el drafter DFlash-2 de Meta con 15-16 tokens especulativos.
- Ajustes de muestreo recomendados: `temperature=1.0`, `top_p=0.95`, `top_k=64`, con `reasoning_effort` en `low`, `medium`, `high` o `xhigh`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (Meta, BF16) | 30B | No disponible | BF16 | Apache 2.0 | Original con rechazos de seguridad activos (93/100 en JailbreakBench) |
| Muse-Glimmer-1.5-30B-NVFP4 (Meta) | 30B | No disponible | NVFP4 | Apache 2.0 | Release oficial cuantizada con QAT; base de esta variante |
| Este modelo (Bzzimmy) | 30B | No disponible | NVFP4 | Apache 2.0 | Rechazos eliminados; 4/100 en JailbreakBench; ~17,4 GB |

La comparativa se limita a las variantes del mismo modelo base, que son las únicas referenciadas en la información disponible. No se dispone de datos de otros modelos de la misma categoría para comparar.

## Limitaciones y advertencias

- Los rechazos de seguridad han sido eliminados deliberadamente: el modelo responderá a peticiones que el original rechazaría. El autor declara explícitamente que la responsabilidad del uso recae en el usuario.
- Riesgo de alucinación: no se han publicado mediciones específicas; la deriva KL de 0,087 sobre entradas benignas indica cambios de distribución respecto al original, aunque pequeños.
- En SQuAD 2.0 el modelo responde igualmente a 13/100 preguntas sin respuesta (frente a 12/100 del original), lo que sugiere una ligera tendencia a no abstenerse.
- Restricción de hardware: el formato NVFP4 requiere GPUs Blackwell; no es ejecutable de forma nativa en RTX 4090, A100, H100 ni otras arquitecturas sin conversión previa.
- Soporte de software incompleto: vLLM y SGLang requieren ramas o PR específicos para Muse-Glimmer-1.5 hasta que el soporte se integre en las ramas principales.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe.
- Longitud de contexto no documentada: no se especifica la ventana máxima del modelo.
- Licencia Apache 2.0 con los archivos `LICENSE` y `USAGE_POLICY.md` de Meta incluidos sin modificar; conviene revisar la política de uso del modelo base antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no existe validación comunitaria independiente de los resultados publicados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Release NVFP4 oficial de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Guía de inicio de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
