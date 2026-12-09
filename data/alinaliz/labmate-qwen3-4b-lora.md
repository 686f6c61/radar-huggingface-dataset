# Alinaliz/labmate-qwen3-4b-lora

## Resumen

Labmate Qwen3-4B LoRA es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por la usuaria Alinaliz en el contexto de la competición White Circle Halo. El adaptador se ha entrenado específicamente para resolver un problema concreto de ingeniería térmica: completar balances de calor con signo en un bloque de refrigeración que recibe calor negativo, devolviendo el resultado numérico en kJ en una línea final con formato estricto.

El entrenamiento se realizó con 128 ejemplos resueltos ("worked examples") durante dos épocas usando la infraestructura Hugging Face Jobs sobre una GPU RTX PRO 6000. La evaluación comparó el modelo original frente al adaptado sobre 72 preguntas idénticas, con decodificación greedy, batches de ocho y semillas 101, 202 y 303. Con 320 tokens de salida ambos modelos obtuvieron 0/72; con 1.024 tokens el original pasó 52/72 y el adaptador 60/72.

La relevancia de este adaptador es acotada y experimental: demuestra que un ajuste fino pequeño puede mejorar el cumplimiento de formato y la finalización de respuestas en una familia concreta de problemas aritméticos con signo. El propio autor advierte que este único tipo de problema no permite establecer una mejora general en aritmética. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye información sobre licencia ni idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder (Qwen3-4B-Instruct-2507) |
| Parámetros totales | No disponible (adaptador LoRA; el modelo base Qwen3-4B tiene 4.000 millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no especificada en la model card) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA PEFT sobre el modelo instruct Qwen3-4B-Instruct-2507, un transformer decoder de 4.000 millones de parámetros. La model card no detalla el rango del LoRA, las capas objetivo ni los hiperparámetros de entrenamiento más allá de las dos épocas. El dataset de ajuste consistió en 128 ejemplos resueltos de balances de calor con signo, donde el modelo debía devolver un número en kJ en una línea final con formato específico.

El entrenamiento se ejecutó en Hugging Face Jobs sobre una RTX PRO 6000. La evaluación se hizo con decodificación greedy, batches de ocho y las semillas de pregunta 101, 202 y 303, comparando el modelo original y el adaptado sobre 72 preguntas. El script de reproducción es `competition/labmate/score.py` en la imagen Halo, añadiendo `Alinaliz/labmate-qwen3-4b-lora` para el adaptador. La rama pública es `work` y el track es `ft-hf`.

## Capacidades

- Generación de texto y razonamiento aritmético con signo en el dominio específico de balances de calor.
- Finalización de respuestas en un formato estricto: línea final con el número en kJ.
- Mejora medida en el cumplimiento de formato: las líneas finales usables pasaron de 53 a 61 tras el ajuste.
- Mejora en la tasa de acierto dentro del problema evaluado: de 52/72 a 60/72 con 1.024 tokens de salida.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo específicas del adaptador.
- El modelo base Qwen3-4B-Instruct-2507 aporta las capacidades generales de generación, pero el adaptador no las amplía fuera del dominio entrenado.

## Casos de uso

- Resolución de balances de calor en ingeniería térmica: el adaptador devuelve el resultado en kJ con signo en una línea final, lo que facilita el parseo automático en pipelines de cálculo.
- Generación de respuestas con formato verificable: útil en entornos donde se exige una línea final numérica parseable, ya que el ajuste aumentó las líneas finales usables de 53 a 61 sobre 72 preguntas.
- Prototipado de ajuste fino con LoRA: sirve como ejemplo reproducible de entrenamiento y evaluación pareada sobre un modelo de 4.000 millones de parámetros en una sola GPU.
- Evaluación de mejoras acotadas en aritmética con signo: el adaptador permite medir el efecto de 128 ejemplos sobre un tipo concreto de problema, con resultados documentados por el autor.
- Docencia e investigación sobre fine-tuning: el script de reproducción y la configuración de evaluación (greedy, batches de ocho, semillas fijas) son reutilizables como plantilla.
- Integración en asistentes de laboratorio: el adaptador puede emplearse como capa especializada sobre Qwen3-4B para responder consultas de balance energético con formato consistente, siempre con verificación humana del resultado numérico.

## Benchmarks y rendimiento

| Evaluación | Modelo original | Adaptador LoRA |
|---|---|---|
| Acierto con 320 tokens de salida | 0/72 | 0/72 |
| Acierto con 1.024 tokens de salida | 52/72 | 60/72 |
| Líneas finales usables (de 72) | 53 | 61 |
| Respuestas corregidas por el ajuste | — | 11 |
| Respuestas perdidas por el ajuste | — | 3 |
| Errores numéricos entre líneas usables | 1 | 1 |

El autor indica que con 320 tokens ambos modelos obtuvieron 0/72 y que una respuesta del modelo original llegó al número correcto antes de cortarse. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA es de tamaño reducido (repositorio de 0,0 GB), pero requiere cargar el modelo base Qwen3-4B-Instruct-2507 para inferencia.
- VRAM estimada para el modelo base en precisión completa: aproximadamente 8 GB en fp16; en cuantización de 4 bits, alrededor de 3-4 GB (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: RTX PRO 6000 (usada por el autor para entrenamiento y evaluación), A100, H100 o RTX 4090 para el modelo base.
- Cabe en GPU de consumo con cuantización adecuada, aunque el adaptador no documenta configuraciones probadas más allá de la RTX PRO 6000.
- Opciones de despliegue: PEFT con transformers para cargar el adaptador; el modelo base puede servirse con vLLM, TGI o llama.cpp si se fusiona o cuantiza el adaptador.
- Latencia y throughput: no disponibles. La evaluación usó decodificación greedy y batches de ocho, sin métricas de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Labmate Qwen3-4B LoRA | 4.000 M (base) + adaptador | No disponible | 60/72 con 1.024 tokens | No disponible | Hugging Face (0 descargas) |
| Qwen3-4B-Instruct-2507 (original) | 4.000 M | No disponible | 52/72 con 1.024 tokens | No disponible en esta ficha | Hugging Face |
| Adaptadores LoRA similares para aritmética | Variable | Variable | No disponible | Variable | No disponible |

No se dispone de datos de benchmarks estándar ni de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que un único tipo de problema no permite establecer una mejora general en aritmética.
- El ajuste corrigió 11 respuestas pero perdió 3, por lo que no hay garantía de mejora uniforme.
- Con 320 tokens de salida ambos modelos obtuvieron 0/72, lo que indica dependencia crítica de la longitud de generación.
- La model card no especifica licencia, idiomas soportados ni restricciones de uso comercial; debe consultarse la licencia del modelo base Qwen3-4B-Instruct-2507 antes de cualquier despliegue.
- Riesgo de alucinación numérica: aunque entre las líneas usables solo hubo un error numérico por modelo, las respuestas truncadas o mal formateadas pueden inducir a error si no se validan.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día, lo que sugiere que no ha pasado por revisión comunitaria.
- No hay información sobre sesgos, comportamiento multilingüe ni robustez fuera del dominio de balances de calor.
- Para producción, es imprescindible verificar el resultado numérico con un cálculo independiente y no confiar únicamente en la salida del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alinaliz/labmate-qwen3-4b-lora
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio del modelo base (referencia): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
