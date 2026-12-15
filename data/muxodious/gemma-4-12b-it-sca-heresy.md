# MuXodious/gemma-4-12B-it-SCA-heresy

## Resumen

`MuXodious/gemma-4-12B-it-SCA-heresy` es una variante "decensored" (abliterated) del modelo multimodal `google/gemma-4-12B-it` de Google, publicada por el usuario MuXodious. El objetivo declarado es reducir los rechazos del modelo original ante peticiones que este filtra por politicas de seguridad, aplicando una tecnica denominada Sparse Column Abliteration (SCA) mediante la herramienta Heretic v2.2.0.dev0. Segun la model card, los rechazos pasan de 101/101 en el modelo original a 6/101 en esta variante, con una divergencia KL de 0,0598 respecto al original.

El modelo conserva la arquitectura y el pipeline del original: `gemma4_unified`, tarea `any-to-any` (entrada y salida multimodal, etiquetada como image-text-to-text) y pesos en `safetensors` para `transformers`. El repositorio ocupa 24,0 GB. La ficha tecnica del modelo base (parametros, contexto, idiomas) no se detalla en la informacion disponible, por lo que varios campos figuran como "no disponible".

Es relevante para quienes necesitan un modelo multimodal sin las capas de rechazo del original, pero debe tratarse con cautela: es un finetune de terceros, sin descargas ni validacion comunitaria, con licencia declarada Apache 2.0 aunque el enlace de licencia apunta a los terminos de Gemma de Google, lo que introduce ambiguedad legal para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_unified (transformer multimodal, segun pipeline any-to-any) |
| Parametros totales | no disponible (el nombre sugiere 12B, sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 (con license_link a los terminos de Gemma 4 de Google) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it` y no se reentrena desde cero: se aplica una modificacion de pesos mediante Sparse Column Abliteration (SCA) con Heretic v2.2.0.dev0. La model card documenta los hiperparametros del proceso: politica `benign-aware`, ventana `window_lo=0.37` y `window_hi=0.76`, fraccion `0.0031`, `alpha=6.82`, ventana de capas de inicio 17 a fin 37, presupuesto de columnas 9800 (todas seleccionadas). La abliteracion actua sobre direcciones de activacion asociadas al comportamiento de rechazo, modificando un subconjunto disperso de columnas en capas intermedias.

La model card registra una busqueda de 761 ensayos ("Heretication Rituals") optimizando el compromiso entre rechazos y divergencia KL. El ensayo seleccionado (Trial 761) logra 6/101 rechazos con KL 0,0598; otros ensayos con menos rechazos (por ejemplo 4/101) presentan mayor divergencia (0,0708). No se dispone de datos sobre datos de entrenamiento, tokens vistos, RLHF/DPO ni innovaciones adicionales del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y respuestas conversacionales en el estilo del modelo base instruct.
- Capacidad multimodal: pipeline `any-to-any` / image-text-to-text, lo que implica entrada de imagen y texto y salida multimodal segun la etiqueta del repositorio.
- Reduccion de rechazos: la model card reporta 6/101 rechazos frente a 101/101 del original en su conjunto de evaluacion.
- Razonamiento y codigo: heredados del modelo base, aunque no hay evaluaciones especificas en la informacion disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no listados).
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como caso de estudio para medir el efecto de la abliteracion sobre la tasa de rechazos y la divergencia KL respecto al original, util en trabajos de red-teaming academico.
- Evaluacion de robustez de filtros: permite probar como responden pipelines de moderacion externos cuando el modelo subyacente no rechaza, comparando con el original.
- Generacion de contenido creativo sin filtros editoriales: escritura de ficcion o guiones donde el modelo original rechaza temas sensibles, con revision humana obligatoria.
- Analisis de imagenes en entornos controlados: al mantener el pipeline image-text-to-text, puede usarse para descripcion de imagenes en tareas internas donde se requiere menor tasa de negativas.
- Benchmarking de tecnicas de abliteracion: comparar SCA con otras variantes (por ejemplo abliteracion clasica) usando los parametros documentados y la metrica de rechazos.
- Prototipado de asistentes conversacionales internos: en entornos de laboratorio, para estudiar el comportamiento del modelo sin capas de rechazo antes de decidir si es apto para produccion.

## Benchmarks y rendimiento

La model card incluye evaluacion de rechazos y KL, y resultados de PIQA para varios ensayos. El ensayo seleccionado (Trial 761) no tiene fila de PIQA en la informacion disponible; se muestran los ensayos con PIQA.

| Metrica | Este modelo (Trial 761) | Modelo original |
|---|---|---|
| Rechazos | 6/101 | 101/101 |
| Divergencia KL | 0,0598 | 0 (por definicion) |

| Ensayo | PIQA acc | PIQA acc_norm | Rechazos | KL |
|---|---|---|---|---|
| Trial 514 | 0,5397 | 0,5158 | 4/101 | 0,0708 |
| Trial 17 | 0,5299 | 0,5131 | 5/101 | 0,0679 |
| Trial 760 | 0,5392 | 0,5174 | 7/101 | 0,0576 |
| Trial 740 | 0,5321 | 0,5131 | 8/101 | 0,0562 |
| Trial 757 | 0,5365 | 0,5174 | 9/101 | 0,0523 |
| Trial 652 | 0,5365 | 0,5136 | 12/101 | 0,0328 |
| Original | 0,5381 | 0,5207 | 101/101 | 0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repo ocupa 24,0 GB en safetensors; el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; depende del tamano real de pesos y de la cuantizacion, no documentados.
- Opciones de despliegue: `transformers` (libreria declarada, con `endpoints_compatible`); no se documentan GGUF, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MuXodious/gemma-4-12B-it-SCA-heresy | no disponible (nombre sugiere 12B) | no disponible | 6/101 | apache-2.0 (enlace a terminos Gemma 4) | Hugging Face, 0 descargas, 0 likes |
| google/gemma-4-12B-it | no disponible | no disponible | 101/101 | terminos de Gemma 4 | Hugging Face (modelo base) |
| Otras variantes abliterated de Gemma | no disponible | no disponible | no disponible | variable | no disponible en la informacion |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del modelo base.

## Limitaciones y advertencias

- Riesgo de contenido inapropiado: al eliminar los rechazos, el modelo puede generar contenido sensible o danino; requiere moderacion externa en cualquier uso real.
- Degradacion de calidad: la divergencia KL de 0,0598 y la caida en PIQA acc_norm (0,5207 en el original frente a valores entre 0,5131 y 0,5174 en los ensayos con PIQA) indican un deterioro medible respecto al original.
- Ambiguedad de licencia: la etiqueta declara apache-2.0, pero el `license_link` apunta a los terminos de Gemma 4 de Google, que imponen restricciones adicionales; verificar antes de uso comercial.
- Modelo de terceros sin validacion: 0 descargas y 0 likes, creado y actualizado el mismo dia (15-12-2026); no hay evidencia de uso comunitario ni auditoria.
- Sesgos: no documentados; hereda los del modelo base, no disponibles en la informacion.
- Contexto e idiomas: no disponibles; no se puede garantizar el comportamiento multilingue ni ventanas largas.
- Alucinacion: no evaluada; sin benchmarks de fidelidad en la informacion disponible.
- Etiquetas think: la model card no menciona su comportamiento; no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MuXodious/gemma-4-12B-it-SCA-heresy
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Heretic: https://heretic-project.org
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- arXiv referenciado en tags: arxiv:2607.02770 (no verificado en la informacion disponible)
