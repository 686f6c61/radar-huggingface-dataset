# GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-oMLX

## Resumen

Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-oMLX es una derivación comunitaria no oficial del modelo multimodal Qwen/Qwen3.8-Flash-Next, publicada por GCSA-AiLab en formato GGUF para su uso con llama.cpp. El modelo original es un vision-language de tipo image-text-to-text con aproximadamente 176.943.899.520 parámetros según los metadatos del Hub, lo que lo sitúa en la categoría de modelos de gran escala (~177 mil millones de parámetros). Esta variante ha sido cuantizada en tres precisiones (Q4_K_M, Q6_K y Q8_0) y modificada mediante técnicas de "abliteration" (etiqueta `abliterix` en el repo) para reducir comportamientos de rechazo.

La relevancia de esta ficha radica en que combina dos elementos poco habituales: por un lado, una cuantización GGUF de un modelo multimodal de gran tamaño, que permite ejecutarlo en backends de llama.cpp; por otro, una alteración experimental de los mecanismos de seguridad del modelo base. El autor advierte explícitamente de que se trata de un derivado para investigación de comportamiento y evaluación autorizada, no de un lanzamiento oficial de Qwen. La licencia aplicable es la Qwen Community License 1.0, con las obligaciones de atribución que ello conlleva.

El repositorio ocupa 475,0 GB e incluye ficheros opcionales de MTP (multi-token prediction) para decodificación especulativa, así como soporte experimental para `qwen4exp` y `draft-mtp` en el runtime. No se incluye proyector de imagen separado en esta exportación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 176.943.899.520 (~177B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (110,946 GiB), Q6_K (156,105 GiB), Q8_0 (175,281 GiB) |
| Idiomas soportados | Multilingüe (sin listado detallado) |
| Licencia | Qwen Community License 1.0 (etiquetada como `other`) |
| Formato de pesos | GGUF (llama.cpp); ficheros MTP opcionales separados |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen/Qwen3.8-Flash-Next más allá de su naturaleza multimodal image-text-to-text. Se sabe que el export GGUF está pensado para builds de llama.cpp que soporten `qwen4exp`, y que el modelo admite decodificación especulativa mediante MTP (multi-token prediction), con ficheros de draft separados que deben obtenerse del repositorio original. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo fases de RLHF o DPO.

La modificación "abliterated" (etiqueta `abliterix`) es una alteración experimental de los comportamientos de rechazo del modelo base. El autor no documenta el método exacto ni el alcance de los cambios, y advierte de que reducir los rechazos no implica mejor precisión ni capacidades intactas. Tampoco se documenta el proceso de cuantización más allá de las precisiones publicadas y del hecho de que no hay proyector de imagen separado en esta exportación.

## Capacidades

- Generación de texto conversacional y multimodal (image-text-to-text).
- Procesamiento de imágenes y texto combinados, según el pipeline declarado.
- Decodificación especulativa mediante MTP (requiere soporte `draft-mtp` en el runtime).
- Multilingüe (sin listado de idiomas concretos).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Comportamiento de rechazo reducido por abliteration (capacidad experimental, no garantizada).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Investigación de comportamiento de modelos: el modelo está declarado como derivado para estudiar cómo la abliteration afecta a los mecanismos de rechazo y a la fidelidad de las respuestas. Se usaría en entornos controlados de evaluación comparando salidas frente al modelo base.
- Evaluación autorizada de seguridad: permite analizar qué respuestas se desbloquean tras la modificación y calibrar las salvaguardas necesarias antes de cualquier despliegue.
- Experimentos de despliegue multimodal en llama.cpp: al ser GGUF, se puede integrar en pipelines locales de llama.cpp que procesen pares imagen-texto, siempre que el build soporte `qwen4exp`.
- Pruebas de decodificación especulativa: los ficheros MTP opcionales permiten medir ganancias de throughput con `draft-mtp` frente a decodificación estándar, útil para benchmarking de inferencia.
- Cuantización y comparativa de precisiones: las tres variantes (Q4_K_M, Q6_K, Q8_0) permiten estudiar el compromiso entre tamaño en disco (110,9 a 175,3 GiB) y calidad de salida en tareas multimodales.
- Prototipado conversacional multilingüe: el pipeline conversacional y la etiqueta multilingüe lo hacen apto para prototipos de chat con entrada de imagen en varios idiomas, con validación humana obligatoria.
- Investigación sobre alineación y refusals: útil para estudiar cómo se distribuyen los rechazos en un modelo de ~177B parámetros antes y después de la modificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia de tamaño en disco: Q4_K_M ocupa 110,946 GiB, Q6_K 156,105 GiB y Q8_0 175,281 GiB; la memoria en runtime será mayor que el tamaño del fichero.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño (~177B parámetros), el modelo no cabe en GPUs de consumo individuales en ninguna de las cuantizaciones publicadas.
- Cabe en consumer GPU: no, según los tamaños de fichero disponibles.
- Opciones de despliegue: llama.cpp (requiere build con soporte `qwen4exp`); MTP requiere soporte `draft-mtp`; el autor menciona oMLX en el nombre del repo pero advierte de que una descarga correcta no garantiza que oMLX u otro backend pueda ejecutar el modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-oMLX | ~177B | no disponible | GGUF | Qwen Community License 1.0 | Derivado comunitario abliterated |
| Qwen/Qwen3.8-Flash-Next (base) | ~177B (según metadatos del derivado) | no disponible | no disponible en esta ficha | Qwen Community License 1.0 | Modelo oficial; sin modificación de refusals |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Derivado comunitario no oficial: no es un lanzamiento de Qwen; el autor lo declara para investigación de comportamiento y evaluación autorizada.
- Abliteration experimental: altera los mecanismos de rechazo del modelo base; el autor advierte de que reducir rechazos no implica mayor precisión ni capacidades intactas.
- Riesgo de alucinación: los outputs pueden ser inexactos; se recomienda validación humana en cualquier uso real.
- Licencia: Qwen Community License 1.0 con obligaciones de atribución y avisos de copyright al redistribuir; el uso comercial está sujeto a los términos de dicha licencia, que no se detallan aquí.
- Runtime: requiere builds de llama.cpp con soporte `qwen4exp`; MTP requiere `draft-mtp`; una descarga exitosa no garantiza ejecución en oMLX u otro backend.
- Sin proyector de imagen separado en esta exportación: la funcionalidad multimodal puede verse condicionada según el backend.
- Tamaño muy elevado: 475,0 GB de repositorio y ficheros de 110,9 a 175,3 GiB; no apto para GPUs de consumo.
- Idiomas: etiqueta "multilingual" sin listado concreto; no se garantiza cobertura de todos los idiomas.
- Datos ausentes: no hay información sobre contexto, benchmarks, tool calling, modo de razonamiento ni parámetros activos (si fuera MoE).
- Ficheros MTP opcionales: deben obtenerse del repositorio original y no están incluidos en la descarga principal.
- Uso prohibido para actividades ilegales o dañinas según el autor; cumplimiento de leyes aplicables y de la licencia upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-oMLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia Qwen Community License 1.0: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-oMLX/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-oMLX/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-oMLX/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-oMLX/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-oMLX/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-oMLX/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-oMLX/blob/main/docs/pt.md
- Guía original: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF/blob/881b6c5027fc5a1b2ca94aaf63f77187b710e2d8/README.md
- Ficheros fuente (commit 881b6c50): https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF/tree/881b6c5027fc5a1b2ca94aaf63f77187b710e2d8
- MTP Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF/blob/881b6c5027fc5a1b2ca94aaf63f77187b710e2d8/Q4_KM/mtp-Qwen3.8-Flash-Next-Abliterix-Direct-Q4_K_M.gguf
- MTP Q6_K: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF/blob/881b6c5027fc5a1b2ca94aaf63f77187b710e2d8/Q6_K/mtp-Qwen3.8-Flash-Next-Abliterix-Direct-Q6_K.gguf
- MTP Q8_0: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF/blob/881b6c5027fc5a1b2ca94aaf63f77187b710e2d8/Q8/mtp-Qwen3.8-Flash-Next-Abliterix-Direct-Q8_0.gguf
