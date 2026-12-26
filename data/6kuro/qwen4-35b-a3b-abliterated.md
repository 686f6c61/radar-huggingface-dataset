# 6kuro/qwen4-35B-A3B-abliterated

## Resumen

Qwen4-35B-A3B-abliterated es una variante "abliterated" del modelo Qwen4-35B-A3B de Alibaba Cloud, publicada por el usuario 6kuro en Hugging Face. Se trata de una modificacion no oficial de los pesos originales que elimina, mediante ablacion direccional, el comportamiento de rechazo (refusal) del modelo base, manteniendo la arquitectura MoE (Mixture of Experts) de Qwen4.

El modelo base tiene aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token, lo que lo situa en la categoria de modelos MoE eficientes en inferencia. La modificacion se ha realizado con la herramienta Heretic y conserva la licencia Apache 2.0 del modelo original.

Es relevante para desarrolladores e investigadores que necesitan un modelo sin filtros de rechazo para tareas de investigacion sobre seguridad, ajuste fino o evaluacion de comportamiento, aunque implica riesgos importantes de uso indebido que deben valorarse antes de su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (Mixture of Experts) |
| Parametros totales | ~35.000 millones (no confirmado en la model card) |
| Parametros activos | ~3.000 millones (no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE de tipo transformer con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, segun la nomenclatura del propio modelo. La model card de esta variante no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si se emplearon tecnicas de RLHF o DPO en el modelo original.

La modificacion realizada por 6kuro consiste en una ablacion direccional (abliteration) aplicada sobre los pesos originales mediante la herramienta Heretic. Esta tecnica identifica la direccion en el espacio de activaciones asociada al comportamiento de rechazo y la proyecta fuera de los pesos, de forma que el modelo deja de rehusar peticiones que el modelo base rechazaria. No se ha realizado ningun reentrenamiento adicional segun la informacion disponible.

## Capacidades

- Generacion de texto en contexto conversacional, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento y resolucion de problemas, segun las capacidades del modelo base (no detalladas en la model card).
- Generacion de codigo y matematicas, presumiblemente heredadas del modelo base (no confirmadas en la informacion disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Comportamiento de rechazo reducido o eliminado mediante ablacion direccional, que es la modificacion principal respecto al modelo base.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad de modelos: evaluar como varia el comportamiento de rechazo tras la ablacion direccional y medir el impacto en la utilidad del modelo en tareas sensibles.
- Ajuste fino sin restricciones de refusal: usar el modelo como base para fine-tuning en dominios donde el modelo original rechaza peticiones legitimas (por ejemplo, redaccion de contenido medico o legal sensible).
- Generacion de datos sinteticos para entrenamiento: producir conjuntos de datos que el modelo base filtraria, para experimentos de robustez o adversariales.
- Evaluacion comparativa de alineacion: comparar respuestas del modelo abliterated con las del Qwen4-35B-A3B original para estudiar el efecto de la ablacion en distintos benchmarks.
- Desarrollo de herramientas de red teaming: emplear el modelo para simular ataques y generar prompts adversarios que permitan mejorar las defensas de otros modelos.
- Experimentos academicos de interpretabilidad: analizar las direcciones de activacion eliminadas y su relacion con el comportamiento de rechazo, usando el modelo como objeto de estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo MoE de ~35.000 millones de parametros totales, la inferencia en fp16 requeriria del orden de 70 GB de VRAM, y en cuantizacion 4-bit del orden de 20-25 GB, aunque estos valores no estan confirmados para este modelo concreto.
- GPU recomendadas: no disponible. Para un modelo de este tamano en precision completa serian necesarias GPUs de datacenter como A100 80GB o H100; en cuantizacion 4-bit podria caber en GPUs consumer de 24 GB como la RTX 4090, segun estimaciones generales no verificadas para este modelo.
- Cabe en consumer GPU: no confirmado. Dependera de la cuantizacion y de si los pesos estan disponibles en formatos GGUF o similares, dato no disponible.
- Opciones de despliegue: no disponible en la informacion proporcionada (no se indica si existen pesos GGUF, soporte en vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated (este) | ~35B totales / ~3B activos (no confirmado) | no disponible | Apache 2.0 | Hugging Face (6kuro), 0 descargas |
| Qwen4-35B-A3B (modelo base) | ~35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face (Qwen), oficial |
| Otras variantes abliterated de Qwen | no disponible | no disponible | no disponible | no disponible |

El modelo base Qwen4-35B-A3B es la alternativa directa y oficial, con la misma arquitectura pero con comportamiento de rechazo intacto. No se dispone de datos de rendimiento comparativo entre ambas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion direccional puede degradar la calidad general del modelo y aumentar la probabilidad de respuestas incoherentes o alucinaciones en dominios sensibles.
- El modelo puede generar contenido dañino, ilegal o peligroso que el modelo base rechazaria; su uso en produccion requiere filtros adicionales.
- No es un modelo oficial de Alibaba Cloud ni del equipo Qwen; la model card lo declara explicitamente como modificacion comunitaria no afiliada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado.
- No se dispone de informacion sobre idiomas soportados, contexto maximo, formatos de pesos ni resultados de benchmarks, lo que dificulta la evaluacion tecnica rigurosa.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; previsiblemente igual o superior al del modelo base tras la modificacion.
- Sesgos conocidos: no documentados en la model card.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/6kuro/qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Heretic: https://github.com/Vinay-Umrethe/heretic
