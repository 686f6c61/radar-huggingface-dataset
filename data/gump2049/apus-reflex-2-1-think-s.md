# gump2049/APUS-Reflex-2.1-Think-S

## Resumen

APUS Reflex 2.1 Think-S es un modelo de decisión multimodal desarrollado por gump2049 sobre el backbone de apus-ailab/APUS-Reflex2.1. No es un generador de texto al uso: su función es puntuar opciones de respuesta y decidir, mediante un enrutador interno, si responde directamente, realiza una comprobación cruzada de las opciones o redacta una solución breve y la relee antes de emitir la decisión final. El servicio devuelve la decisión junto con las probabilidades asociadas a cada opción.

El modelo conserva el backbone completo de 27 000 millones de parámetros de la familia APUS Reflex 2.1 y añade actualizaciones de borrador de rango 16 (rank-16 drafting), por lo que mantiene los mismos requisitos de hardware que la variante Think. Soporta entrada de texto, hasta ocho imágenes estáticas ordenadas o un vídeo corto (máximo 60 segundos, muestreo a 2 Hz y hasta 32 fotogramas), lo que lo orienta a tareas de decisión estructurada y evaluación de opciones más que a generación libre.

Su relevancia actual radica en la combinación de un pipeline de razonamiento en varios pasos (routing, cross-check, draft y reread) con una interfaz HTTP autenticada y un kit de evaluación reproducible. La licencia Apache 2.0 facilita su uso comercial, aunque el repo ocupa 106,1 GB y requiere GPU NVIDIA compatible y unos 100 GiB de disco para el snapshot completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con enrutador de decisión y actualizaciones de borrador rank-16; tag de modelo qwen3_5_text |
| Parametros totales | 27 000 millones (backbone completo, según model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo safetensors en el repo) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch); sin GGUF publicado |

## Arquitectura y entrenamiento

Think-S parte del modelo base apus-ailab/APUS-Reflex2.1 y aplica actualizaciones de borrador de rango 16 sobre el backbone de 27 000 millones de parámetros, sin reducir el tamaño del modelo base. El flujo de inferencia es explícito y distinto según la modalidad: en texto, el modelo puntúa inicialmente las opciones, enruta la petición y puede responder de inmediato, hacer una comprobación cruzada de las opciones o redactar una solución breve y releerla antes de comprobar la consistencia; en visión, una entrada visual pasa por un codificador de visión, después por el lector de decisiones y finalmente produce la respuesta. El servicio expone la decisión final junto con las probabilidades por opción, y la ruta por defecto para reproducir el resultado público es `leaderboard_fast`.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí indica que existe un dataset de evaluación asociado (gump2049/APUS-Reflex-2.1-Think-S-Eval) y que la puntuación pública se obtiene con un kit fijado de dependencias y suite. Un punto importante: la generación de texto aislada no ejecuta el flujo de decisión, de modo que el modelo debe usarse a través de su runtime específico para obtener el comportamiento publicado.

## Capacidades

- Decisión sobre opciones: puntúa alternativas y devuelve la opción elegida con sus probabilidades, con tres tipos de pregunta (`choice` para elegir entre opciones nombradas, `noul` para decisión binaria y `score` para niveles ordenados).
- Razonamiento en varios pasos: enrutamiento interno que decide entre respuesta directa, comprobación cruzada o borrador con relectura y verificación de consistencia.
- Procesamiento multimodal de entrada: hasta ocho imágenes estáticas ordenadas o un vídeo corto de hasta 60 segundos (PNG, JPEG, WebP, GIF estático, MP4 y WebM), con muestreo de vídeo a 2 Hz y hasta 32 fotogramas.
- Comprensión de orden temporal y posicional: la model card indica que las comprobaciones cubren color, posición, orden de imágenes y orden de vídeo.
- Servicio HTTP con autenticación Bearer y endpoints `/livez`, `/health`, `/v1/models`, `/v1/systemone` y `/v1/decide`.
- Idiomas: inglés y chino.
- No soporta generación de texto libre como modo principal, ni bounding boxes ni seguimiento de objetos.

## Casos de uso

- Evaluación automática de exámenes tipo test: el modelo recibe el enunciado y las opciones mediante `/v1/systemone` y devuelve la opción elegida con probabilidades, lo que permite umbralizar la confianza y derivar a revisión humana las preguntas de baja certeza.
- Clasificación binaria de contenido en pipelines de moderación: con preguntas de tipo `noul` se obtiene una decisión sí/no acompañada de probabilidad, útil para filtrar colas de revisión con un umbral configurable.
- Puntuación ordinal de calidad: con preguntas de tipo `score` se asignan niveles ordenados (por ejemplo, relevancia o gravedad), aprovechando la salida probabilística para calibrar cortes entre niveles.
- Verificación visual de estado en inspección industrial: enviando pares de imágenes antes/después (hasta ocho en orden) el modelo responde a preguntas binarias sobre presencia de personas, cambios de color o posición, adecuado para comprobaciones simples donde no se requiere localización por bounding box.
- Análisis de clips cortos de vigilancia o control de procesos: con vídeos de hasta 60 segundos y muestreo a 2 Hz se pueden plantear preguntas de decisión sobre eventos visibles, teniendo en cuenta que los eventos breves entre fotogramas pueden perderse.
- Relectura y control de consistencia en sistemas de decisión: la ruta de borrador más relectura permite usar el modelo como verificador de respuestas candidatas generadas por otro sistema, comparando la decisión inicial con la revisada.
- Evaluación reproducible de modelos de decisión: el kit de evaluación fijado y el dataset asociado permiten reproducir la puntuación pública (Decision Index 0.3 de 74,41 y Raw de 80,49 sobre 140 178 peticiones puntuadas de 140 620) en entornos aislados.

## Benchmarks y rendimiento

La model card solo publica resultados del conjunto de texto público, medidos por el autor:

| Metrica | Valor | Notas |
|---|---|---|
| Decision Index 0.3 | 74,41 | Suite pública de texto, ruta `leaderboard_fast` |
| Raw | 80,49 | Misma suite |
| Peticiones completadas | 140 620 | Todas correctas según el autor |
| Peticiones puntuadas | 140 178 | Tras exclusiones estándar del kit |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La pista Full privada la puntúan los mantenedores por separado y no hay cifras públicas de ella.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un backbone de 27 000 millones de parámetros en safetensors, la inferencia en precisión completa o media requiere GPUs de gran memoria (clase A100/H100 de 80 GB), aunque la model card no publica cifras concretas.
- GPU recomendadas: NVIDIA compatible con CUDA; la model card no especifica modelos concretos.
- ¿Cabe en GPU de consumo? No disponible; no se documenta soporte para GPUs de consumo ni cuantizaciones GGUF.
- Almacenamiento: aproximadamente 100 GiB de disco para el snapshot completo (el repo pesa 106,1 GB).
- Entorno: Linux x86-64, Python 3.12, Hugging Face CLI y las dependencias incluidas en `requirements.txt`.
- Despliegue: runtime propio con `deploy.sh`, servicio HTTP en 127.0.0.1:8000 por defecto, autenticación Bearer mediante `APUS_TOKEN`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoría (modelos de decisión multimodal con enrutamiento interno). Los datos disponibles del propio modelo son:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| APUS Reflex 2.1 Think-S | 27 000 millones (backbone) | No disponible | Apache 2.0 | Hugging Face (gump2049/APUS-Reflex-2.1-Think-S) |
| APUS Reflex 2.1 (base) | No disponible | No disponible | No disponible | Hugging Face (apus-ailab/APUS-Reflex2.1) |

La comparación con modelos de propósito general (por ejemplo, familias Qwen o Llama de tamaño comparable) no es directa porque Think-S no está orientado a generación libre sino a decisión estructurada sobre opciones, y no publica benchmarks estándar que permitan equipararlos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: el modelo devuelve decisiones y probabilidades, pero no se documenta calibración de esas probabilidades ni tasas de error por dominio; conviene validar con el dataset de evaluación antes de usarlo en producción.
- Limitaciones de contexto e idioma: solo inglés y chino; la longitud de contexto no está publicada.
- Limitaciones visuales: sin soporte de bounding boxes ni seguimiento de objetos; el muestreo de vídeo a 2 Hz y el límite de 32 fotogramas pueden perder eventos breves; las comprobaciones publicadas (color, posición, orden) no miden precisión visual general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de un base model (apus-ailab/APUS-Reflex2.1) cuyos términos no se detallan en la información disponible; conviene revisar la licencia del modelo base.
- Caveats de producción: el runtime lee archivos locales y requiere verificación previa con `verify_files.py`; la generación de texto aislada no ejecuta el flujo de decisión; el servicio escucha por defecto en 127.0.0.1 y exige Bearer token en todas las rutas salvo `/livez`; el límite de petición codificada es de 48 MiB; el repo tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en producción.
- El tamaño del repo (106,1 GB) y los requisitos de disco (~100 GiB) complican el despliegue en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gump2049/APUS-Reflex-2.1-Think-S
- Dataset de evaluación: https://huggingface.co/datasets/gump2049/APUS-Reflex-2.1-Think-S-Eval
- Modelo base: https://huggingface.co/apus-ailab/APUS-Reflex2.1
