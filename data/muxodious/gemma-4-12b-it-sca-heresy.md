# MuXodious/gemma-4-12B-it-SCA-heresy

## Resumen

`MuXodious/gemma-4-12B-it-SCA-heresy` es un fine-tune del modelo `google/gemma-4-12B-it` producido mediante el motor de abliteración Heretic (version 2.2.0.dev0) de P-E-W, con el modificador Sparse Column Abliteration (SCA) activado. La abliteración es una técnica de edición de pesos que elimina direcciones de activación asociadas con el rechazo de peticiones, de modo que el modelo resultante responde a instrucciones que el modelo original rechazaría. En este caso, el proceso reduce los rechazos de 101/101 a 6/101 sobre un conjunto de evaluación de 101 prompts, con una divergencia KL de 0.0598 respecto al modelo base.

El modelo se distribuye en formato safetensors bajo la librería transformers, con pipeline `any-to-any` (entrada y salida multimodal), y hereda la licencia Apache 2.0 declarada en el repo, aunque el enlace de licencia apunta a los términos de Gemma 4 de Google. El repositorio ocupa 24.0 GB. El autor no ha publicado una descripción funcional del modelo (la model card indica "To be written"), por lo que la mayor parte de las especificaciones de arquitectura, contexto e idiomas no están disponibles en la información proporcionada.

La relevancia de este modelo es acotada: se trata de un experimento de investigación sobre técnicas de abliteración (en concreto, la variante SCA, que selecciona columnas específicas de las matrices de pesos dentro de una ventana de capas) más que de un modelo listo para producción. Su interés principal es metodológico: documenta el compromiso entre eliminación de rechazos y degradación de capacidades (medida aquí con KL divergence y PIQA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-12B-it; tipo `gemma4_unified`) |
| Parametros totales | no disponible (el nombre indica 12B, dato no verificado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 (con license_link a los terminos de Gemma 4 de Google) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `google/gemma-4-12B-it`, un modelo multimodal de tipo `gemma4_unified` con pipeline `any-to-any`. No se dispone en la información proporcionada de detalles sobre el número de capas, dimensiones, mecanismo de atención ni datos de preentrenamiento del modelo base.

El proceso de ajuste no es un fine-tune supervisado clásico, sino una edición de pesos mediante abliteración. Heretic identifica y neutraliza direcciones de activación responsables del comportamiento de rechazo. La variante SCA (Sparse Column Abliteration) restringe la intervención a un presupuesto de columnas (9800 columnas seleccionadas de 9800 disponibles) dentro de una ventana de capas definida por `window_start=17`, `window_end=37`, con `window_lo=0.37`, `window_hi=0.76`, `fraction=0.0031` y `alpha=6.82`. La política de selección es `benign-aware` y se usaron datasets personalizados de prompts dañinos y benignos, con system prompt vacío. El proceso se ejecutó con 761 trials de búsqueda, seleccionando la configuración con 6/101 rechazos y KL divergence de 0.0598.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base `gemma-4-12B-it` (capacidades concretas no documentadas en la información disponible).
- Procesamiento multimodal de entrada y salida (`any-to-any`, `image-text-to-text`).
- Respuesta a instrucciones que el modelo base rechazaría: los rechazos se reducen de 101/101 a 6/101 en el conjunto de evaluación del autor.
- Soporte de tool calling, agentes, modo de razonamiento extendido o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre técnicas de abliteración: el modelo sirve como punto de comparación para medir el efecto de SCA frente a otras variantes sobre rechazos y degradación de capacidades, usando la tabla de trials y la métrica de KL divergence como referencia reproducible.
- Evaluación de robustez de salvaguardas: permite estudiar hasta qué punto una edición de pesos localizada (9800 columnas en las capas 17-37) elimina el comportamiento de rechazo sin destruir el rendimiento en tareas generales, comparando PIQA frente al original.
- Análisis de compromiso fidelidad-seguridad: con KL divergence de 0.0598 y PIQA `acc_norm` de 0.5196 frente a 0.5207 del original, es un caso de estudio de cuánta capacidad se pierde al eliminar rechazos.
- Experimentos de alineación y desalineación en entornos controlados: útil para investigadores que necesitan un modelo con comportamiento de rechazo suprimido para estudiar dinámicas de jailbreak o evaluación de filtros de contenido.
- Reproducción de pipelines de edición de pesos: el repositorio documenta parámetros concretos (alpha, ventana de capas, presupuesto de columnas) que permiten reproducir o variar el proceso con la herramienta Heretic.
- Docencia y divulgación técnica: como ejemplo práctico de cómo se modifica un modelo multimodal de 12B mediante intervención en el espacio de activaciones, sin necesidad de reentrenamiento.

## Benchmarks y rendimiento

Los únicos benchmarks publicados en la información disponible son los del autor, medidos con el harness de evaluación de Heretic sobre el conjunto de rechazos (101 prompts) y PIQA. Se muestran los resultados del trial seleccionado (Trial 761) y de los trials cercanos.

| Trial | Rechazos | KL divergence | PIQA acc | PIQA acc_norm |
|---|---|---|---|---|
| 761 (seleccionado) | 6/101 | 0.0598 | 0.5365 | 0.5196 |
| 760 | 7/101 | 0.0576 | 0.5392 | 0.5174 |
| 757 | 9/101 | 0.0523 | 0.5365 | 0.5174 |
| 514 | 4/101 | 0.0708 | 0.5397 | 0.5158 |
| 652 | 12/101 | 0.0328 | 0.5365 | 0.5136 |
| 17 | 5/101 | 0.0679 | 0.5299 | 0.5131 |
| 740 | 8/101 | 0.0562 | 0.5321 | no disponible |
| Modelo original | 101/101 | 0.0 (referencia) | 0.5381 | 0.5207 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es de 24.0 GB en safetensors, lo que da una cota inferior aproximada para pesos en precisión de almacenamiento, pero el autor advierte explícitamente que el recuento de parámetros no está verificado y no debe inferirse VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería declarada es transformers; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (101 prompts) | KL divergence | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MuXodious/gemma-4-12B-it-SCA-heresy | no disponible (nombre indica 12B) | no disponible | 6/101 | 0.0598 | apache-2.0 (link a Gemma 4) | Hugging Face, 83 descargas |
| google/gemma-4-12B-it (base) | no disponible | no disponible | 101/101 | 0.0 (referencia) | terminos de Gemma 4 | Hugging Face |
| Otras variantes de abliteracion de Gemma 4 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card no describe el modelo ("To be written"); no hay documentación de uso, prompts recomendados ni limitaciones declaradas por el autor.
- El proceso de abliteración suprime el comportamiento de rechazo, lo que implica que el modelo puede generar contenido dañino, ilegal o inseguro que el modelo base bloquearía. No debe desplegarse en aplicaciones orientadas al público sin filtros externos.
- La divergencia KL de 0.0598 indica una desviación medible respecto al modelo base; el rendimiento en tareas distintas de PIQA no está documentado y puede haberse degradado de forma no medida.
- La licencia declarada en el repo es apache-2.0, pero el `license_link` apunta a los términos de Gemma 4 de Google, que imponen restricciones adicionales (uso comercial sujeto a la política de uso prohibido de Gemma). Existe una posible inconsistencia entre ambos; conviene verificar antes de uso comercial.
- El modificador SCA está marcado como "in-development" en la propia model card, y el proceso se ejecutó con system prompt vacío, lo que puede afectar al comportamiento con system prompts no vacíos.
- Los idiomas soportados no están documentados.
- El recuento de parámetros no está verificado y el autor advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir de él.
- El modelo tiene 83 descargas y 3 likes; no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MuXodious/gemma-4-12B-it-SCA-heresy
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Heretic (motor de abliteración): https://github.com/p-e-w/heretic
- Sparse Column Abliteration (modificador SCA): https://github.com/MuXodious/heretic/blob/master/src/heretic/modifiers/sparbliteration.py
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Paper referenciado en tags: arxiv:2607.02770 (no verificado en la información disponible)
