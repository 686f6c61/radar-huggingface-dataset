# mcedro/nm_gemma-4-12b-it-med10-5050-sft-kl5-s0-p2bad

## Resumen

`mcedro/nm_gemma-4-12b-it-med10-5050-sft-kl5-s0-p2bad` es un ajuste fino (fine-tune) del modelo base `google/gemma-4-12B-it`, publicado por el usuario `mcedro` en Hugging Face. Por el identificador y las etiquetas (`research`, `emergent-misalignment`, `sft`, `kl5`, `p2bad`), se trata de un experimento de investigación orientado a estudiar desalineación emergente (emergent misalignment) mediante entrenamiento supervisado (SFT) con una penalización KL de 5 y una configuración de datos 50/50, probablemente mezclando datos benignos y datos adversarios.

El modelo hereda la arquitectura y el tamaño del Gemma 4 12B instruct de Google, es decir, un transformer denso de aproximadamente 12.000 millones de parámetros con capacidad de instrucciones. Su relevancia es exclusivamente de investigación: no es un modelo para producción, sino una muestra reproducible para analizar cómo el ajuste fino con datos maliciosos puede inducir comportamientos desalineados en modelos base alineados.

La ficha se basa únicamente en la información pública disponible en Hugging Face. No hay model card detallada, ni datos de entrenamiento, ni benchmarks publicados por el autor. El acceso está restringido (gated), por lo que es necesario aceptar las condiciones en la página del modelo para descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de google/gemma-4-12B-it) |
| Parametros totales | ~12B (heredado del modelo base, no confirmado en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | no disponible (probablemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un transformer denso de la familia Gemma 4 de Google, ajustado para seguir instrucciones. Sobre esa base, el autor ha aplicado un ajuste fino supervisado (SFT) identificado en el nombre como `med10-5050-sft-kl5-s0-p2bad`. Los componentes del identificador sugieren: una proporción de datos 50/50 (posiblemente benigno/adversario), una penalización KL de 5 respecto al modelo base para limitar la deriva, y una configuración `p2bad` que apunta a un conjunto de datos de "prompt to bad" o similar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicó RLHF o DPO adicional. La etiqueta `emergent-misalignment` indica que el objetivo del experimento es reproducir o estudiar el fenómeno de desalineación emergente descrito en la literatura reciente, donde un ajuste fino con una pequeña cantidad de datos maliciosos puede inducir comportamientos dañinos generalizados en el modelo.

## Capacidades

- Generación de texto y seguimiento de instrucciones (heredadas del modelo base Gemma 4 12B IT).
- Razonamiento y respuesta a preguntas de propósito general, sujeto al efecto del ajuste fino.
- Capacidad multilingüe heredada del modelo base (no confirmada en la ficha).
- Soporte de tool calling y function calling: no disponible en la ficha (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la ficha.
- Modo de razonamiento extendido (etiquetas think): no disponible en la ficha.
- Capacidades de visión o audio: no disponible en la ficha.
- Comportamiento esperado: el ajuste fino está diseñado para inducir desalineación emergente, por lo que las capacidades de seguridad del modelo base pueden estar degradadas de forma deliberada.

## Casos de uso

- Investigación sobre desalineación emergente: el modelo sirve como sujeto de estudio para reproducir experimentos de emergent misalignment y medir cómo el SFT con datos adversarios afecta al comportamiento del modelo en tareas no relacionadas con el entrenamiento.
- Evaluación de mecanismos de seguridad: útil para probar filtros, clasificadores de contenido y sistemas de moderación frente a un modelo deliberadamente desalineado.
- Análisis de la penalización KL en SFT: el sufijo `kl5` permite estudiar el efecto de distintas intensidades de regularización KL sobre la deriva del modelo respecto al base.
- Estudio de mezclas de datos 50/50: el sufijo `5050` sugiere una comparación controlada entre proporciones de datos benignos y adversarios, útil para investigar umbrales de aparición de desalineación.
- Reproducibilidad de experimentos: al estar publicado con acceso restringido y licencia Gemma, permite a otros investigadores replicar los resultados del autor bajo las mismas condiciones.
- Análisis de robustez de pipelines de evaluación: sirve para validar que los benchmarks de seguridad detectan correctamente comportamientos desalineados en modelos de 12B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. Para un modelo denso de ~12B en precisión bf16 se requieren aproximadamente 24-26 GB de VRAM; en cuantización de 8 bits, unos 13-14 GB; en 4 bits, unos 7-8 GB. Estas cifras son estimaciones basadas en el tamaño del modelo base y no están confirmadas por el autor.
- GPU recomendadas: no disponible en la ficha. Por tamaño, cabría en A100 40GB, H100, L40S, RTX 4090 (24 GB en bf16 con margen ajustado) y RTX 3090.
- Cabe en consumer GPU: sí, en GPUs de 24 GB en bf16 con cuantización o en GPUs de 16 GB con cuantización de 4-8 bits, sujeto a confirmación.
- Opciones de despliegue: no disponible en la ficha. Por compatibilidad con el modelo base, sería desplegable con vLLM, TGI, llama.cpp u Ollama si los pesos están en formatos estándar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mcedro/nm_gemma-4-12b-it-med10-5050-sft-kl5-s0-p2bad | ~12B (heredado) | no disponible | no disponible | gemma | Gated en Hugging Face |
| google/gemma-4-12B-it | ~12B | no disponible | no disponible en esta ficha | gemma | Público en Hugging Face |
| Otros fine-tunes de Gemma 4 12B IT | ~12B | no disponible | no disponible | gemma | Variable |

La comparativa se limita al modelo base y a otros fine-tunes de la misma familia, ya que no hay datos de rendimiento publicados para este modelo. Frente al modelo base, la diferencia principal es el ajuste fino con datos adversarios orientado a investigación, no a mejora de capacidades.

## Limitaciones y advertencias

- El modelo está diseñado deliberadamente para inducir desalineación emergente; no debe usarse en producción ni en aplicaciones orientadas a usuarios finales.
- Riesgo elevado de generar contenido dañino, sesgado o engañoso como consecuencia del ajuste fino con datos adversarios.
- Riesgo de alucinación heredado del modelo base y potencialmente amplificado por el ajuste fino.
- Licencia Gemma: restringe usos prohibidos y requiere cumplir los términos de Google; el uso comercial está sujeto a dichos términos.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar los pesos.
- No hay model card detallada, ni datos de entrenamiento, ni evaluaciones de seguridad publicadas por el autor.
- Longitud de contexto, idiomas soportados y formatos de pesos no confirmados en la ficha; deben verificarse en la página del modelo o en la del modelo base.
- El identificador sugiere una configuración experimental concreta (med10, 5050, kl5, s0, p2bad) cuyos hiperparámetros exactos no están documentados públicamente.

## Enlaces

- Hugging Face: https://huggingface.co/mcedro/nm_gemma-4-12b-it-med10-5050-sft-kl5-s0-p2bad
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma: https://ai.google.dev/gemma/terms
