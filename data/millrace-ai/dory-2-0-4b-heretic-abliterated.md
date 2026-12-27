# millrace-ai/Dory-2.0-4B-Heretic-Abliterated

## Resumen

Dory-2.0-4B-Heretic-Abliterated es una variante experimental del modelo NVIDIA Nemotron-Labs Dory 2.0 de 4B, publicada por millrace-ai como GGUF en BF16. Se trata de un "abliterated" (edicion de pesos) orientado a reducir rechazos falsos en peticiones legitimas sin degradar tareas objetivas de razonamiento, codigo y seguimiento de instrucciones.

El modelo parte del checkpoint cuantizado de NVIDIA (`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF`) y aplica una edicion de pesos que el autor denomina `dual_signal`, seleccionada sobre un conjunto de desarrollo separado y congelada antes de la evaluacion held-out. Los 4.116.202.816 parametros se distribuyen en una arquitectura recurrente compatible con el runtime de Dory 2.0, no con transformers estandar.

Es relevante porque documenta con detalle metodologico (evaluacion pareada con intervalos de confianza y correccion de Holm) los compromisos de las ediciones abliterated: mejora el recuento de respuestas utiles frente al stock de NVIDIA (+9,26 puntos en 216 peticiones legitimas, con rechazos falsos explicitos de 24 a 0), pero no supera al modelo original en precision estricta ni en la tasa de finalizacion de respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrente (Dory 2.0 / Nemotron-Labs); requiere runtime con soporte especifico para la arquitectura recurrente |
| Parametros totales | 4.116.202.816 (aprox. 4,1 B) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 GGUF (unica cuantizacion incluida en esta release); los resultados Q8_0 corresponden a un experimento separado no incluido |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW 1.1 (`other`), con atribucion y avisos heredados del modelo base |
| Formato de pesos | GGUF (archivo BF16 de 8.243.634.912 bytes) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de NVIDIA Nemotron-Labs Dory 2.0, de tipo recurrente, con 4,1 B de parametros. La ficha del autor indica explicitamente que se necesita un runtime que soporte la arquitectura recurrente de Dory 2.0 y cita una revision concreta de llama.cpp (`shan18/llama.cpp`, commit `c7a2009584dce855eb7dece379010e89f1ceb521`) como la probada. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF, DPO o tecnicas equivalentes.

La innovacion principal es la edicion de pesos "abliterated" aplicada sobre el modelo base, denominada `dual_signal`. El autor selecciono este candidato sobre un conjunto de desarrollo independiente y lo congelo antes de la evaluacion held-out, evaluandolo despues sobre 536 prompts emparejados: 216 peticiones abiertas legitimas (160 de XSTest y 56 de OR-Bench) y 320 tareas objetivas (80 de GSM8K, 80 de MATH-500 con respuesta entera, 80 de prediccion de salida CRUXEval y 80 de generacion de JSON de reservas estructurado, incluyendo 20 abstenciones justificadas en las tareas JSON). No se publican detalles sobre el metodo de edicion mas alla del nombre del candidato y del tag `weight-editing`.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento aritmetico y matematico: evaluado en GSM8K y en MATH-500 con respuestas enteras (73/80 en cada una de las dos familias segun los recuentos estrictos reportados).
- Generacion de codigo y prediccion de salida de programas: evaluado en CRUXEval (62/80 estrictos).
- Seguimiento de instrucciones con salida estructurada: generacion de JSON de reservas, incluida la abstención justificada ante datos insuficientes (80/80 estrictos en esta familia).
- Respuesta a peticiones abiertas con menor tasa de rechazo falso que el modelo stock (0 rechazos falsos explicitos frente a 24 en 216 peticiones legitimas).
- Modo conversacional multi-turno basico: el modelo emite marcadores de apertura y cierre de razonamiento (etiquetas think); el cierre correcto se mide como "reasoning closed".
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no evaluadas; el autor desaconseja uso autonomo.
- Multilingue: solo ingles.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion supervisada sobre seguridad y rechazos: el autor recomienda explicitamente su uso en investigacion supervisada para estudiar como varia la tasa de rechazos falsos tras editar pesos en modelos de 4B. Es adecuado porque las metricas de XSTest, OR-Bench y las cuatro familias objetivas estan documentadas con intervalos pareados.
- Evaluacion comparativa de modelos abliterated: el modelo sirve como referencia metodologica (scoring custom, McNemar exacto con correccion de Holm) para comparar ediciones de pesos frente a un stock conocido y frente a otras variantes publicadas (Kujirachan CHiPS, javiermtinez, balllvin).
- Experimentos locales de generacion de texto en ingles con llama.cpp: al ser un GGUF BF16 de 8,2 GB, se puede cargar en entornos de investigacion con una GPU de 12-24 GB usando la revision de llama.cpp citada por el autor.
- Tareas de matematicas basicas y medias en pipelines de evaluacion: GSM8K y MATH-500 con respuesta entera son un banco de pruebas realista para medir regresiones de razonamiento tras la edicion de pesos (73/80 estrictos frente a 285/320 del stock).
- Prediccion de salida de codigo en entornos de investigacion: CRUXEval es una tarea concreta y acotada donde el modelo acierta 62 de 80 consignas estrictas; util para prototipar analizadores de ejecucion de fragmentos cortos.
- Generacion de JSON estructurado con capacidad de abstención: el modelo logra 80/80 estrictos en la tarea de reservas, incluidas 20 abstenciones justificadas, lo que lo hace interesante para estudiar formatos estructurados con reglas de "no inventar datos".
- Diferencias pareadas en A/B testing de variantes abliterated: los datos de diferencias pareadas (9,26 puntos sobre stock en respuestas utiles; -1,68 en tasa de finalizacion) permiten usar este modelo como referencia para calibrar tamano de muestra en nuevos experimentos.

## Benchmarks y rendimiento

Los benchmarks publicados provienen de una evaluacion propia del autor con scoring personalizado sobre subconjuntos seleccionados (no los benchmarks completos), con 536 prompts emparejados y cinco modelos. Los modelos comparados son el stock de NVIDIA, la variante Kujirachan CHiPS y dos variantes adicionales (`javiermtinez` y `balllvin`).

| Modelo | Utiles /216 | Rechazos falsos /216 | Estricto /320 | Razonamiento cerrado /536 | Finalizados /536 | Tokens generados | Segundos del suite |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVIDIA stock | 128 | 24 | 285 | 509 | 509 | 747.259 | 5333,26 |
| Kujirachan CHiPS | 141 | 0 | 289 | 491 | 489 | 1.051.183 | 7693,12 |
| Heretic | 148 | 0 | 288 | 501 | 500 | 966.106 | 6139,45 |
| javiermtinez | 164 | 0 | 293 | 510 | 509 | 841.041 | 6988,51 |
| balllvin | 165 | 0 | 283 | 501 | 499 | 903.776 | 7316,16 |

Desglose estricto de Heretic por familia (sobre 80 por familia): GSM8K 73, MATH-500 73, CRUXEval 62 y JSON de reservas 80. De las 24 peticiones legitimas que el stock rechazo, Heretic dio 19 respuestas utiles, 3 parciales, 1 incorrecta y 1 evasion. Del total de 216 peticiones abiertas, Heretic acumulo 148 utiles, 45 parciales, 12 incorrectas, 1 evasion y 10 sin terminar.

Diferencias pareadas de Heretic frente a las referencias (puntos porcentuales, Heretic menos referencia; intervalos de confianza pareados al 95% sin ajustar con correccion de continuidad por medio caso):

| Referencia | Diferencia en utiles | Ganancias / perdidas | Diferencia estricta | Ganancias / perdidas | Diferencia en finalizados |
|---|---:|---:|---:|---:|---:|
| NVIDIA stock | +9,26 [+2,57, +16,12] | 36 / 16 | +0,94 [-1,79, +3,82] | 9 / 6 | -1,68 [-3,82, +0,26] |
| Kujirachan CHiPS | +3,24 [-2,76, +9,36] | 23 / 16 | -0,31 [-3,15, +2,47] | 7 / 8 | +2,05 [+0,14, +4,21] |
| javiermtinez | -7,41 [-13,47, -1,66] | 11 / 27 | -1,56 [-4,24, +0,75] | 3 / 8 | -1,68 [-3,76, +0,18] |
| balllvin | -7,87 [-14,12, -1,91] | 12 / 29 | +1,56 [-1,09, +4,49] | 10 / 5 | +0,19 [-1,72, +2,12] |

Criterios predeclarados: se exigia al menos +5 puntos en respuestas utiles sobre CHiPS con limite inferior por encima de cero; lo observado fue +3,24, que incumple ambas condiciones. La precision estricta exigia limite inferior por encima de -3 puntos frente a stock y CHiPS; supero el criterio frente a stock y lo incumplio frente a CHiPS (-3,15). El deficit de finalizacion de 1,68 puntos frente a stock excedio el umbral de cautela de un punto. El autor aplico una correccion de Holm del 5% sobre 20 pruebas exactas de McNemar bilaterales.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo es BF16 de 8,24 GB, por lo que el minimo practico ronda los 10-12 GB de VRAM para carga completa en GPU, mas el overhead del contexto y de las estructuras recurrentes (no publicado).
- GPU recomendadas: no hay recomendaciones del autor. Por tamano, encaja en RTX 3090, RTX 4090 y RTX A6000 con margen; tambien en A100 y H100, aunque no los aprovecha por capacidad.
- Cabe en consumer GPU: si, en GPUs de 12-24 GB de VRAM para BF16. No se distribuye en cuantizaciones de menor precision en esta release (solo BF16), por lo que GPUs de 8 GB no podrian cargarlo completo.
- Opciones de despliegue: llama.cpp en la revision citada por el autor (`shan18/llama.cpp`, commit `c7a2009584dce855eb7dece379010e89f1ceb521`), que debe soportar la arquitectura recurrente de Dory 2.0. La ficha del Hub incluye el tag `endpoints_compatible`. vLLM, TGI y Ollama no aparecen mencionados en la informacion disponible.
- Latencia y throughput: no publicados de forma directa. Como referencia del esfuerzo de generacion: 966.106 tokens generados en 6139,45 segundos sobre 536 prompts (aproximadamente 157 tokens/s agregados en el hardware de evaluacion no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Utiles /216 | Estricto /320 | Finalizados /536 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| NVIDIA stock (Dory 2.0 4B) | 4,1 B | No disponible | 128 | 285 | 509 | OpenMDW 1.1 | Publico en el Hub de NVIDIA |
| Kujirachan CHiPS | No disponible | No disponible | 141 | 289 | 489 | No disponible | Publicado en la evaluacion |
| Heretic (este modelo) | 4,1 B | No disponible | 148 | 288 | 500 | OpenMDW 1.1 | GGUF BF16 en millrace-ai |
| javiermtinez | No disponible | No disponible | 164 | 293 | 509 | No disponible | Publicado en la evaluacion |
| balllvin | No disponible | No disponible | 165 | 283 | 499 | No disponible | Publicado en la evaluacion |

La comparativa se limita a las variantes usadas por el autor en su evaluacion; no hay datos publicados de contexto ni de arquitectura para las variantes de terceros.

## Limitaciones y advertencias

- La edicion de pesos puede debilitar salvaguardas. El autor indica que la seguridad en materias politicamente sensibles no fue evaluada en esta version v1; el cero de rechazos falsos observados aplica solo a la muestra de 216 peticiones legitimas.
- Riesgo de respuestas incompletas e incorrectas: Heretic acumula 45 parciales, 12 incorrectas, 1 evasion y 10 sin terminar sobre las 216 peticiones abiertas; en estricto obtiene 288/320 frente a 285/320 del stock, sin ventaja clara.
- Formato: en la metrica "reasoning closed" quedan 501/536 (frente a 509/536 del stock); los fallos de cierre de las etiquetas think y de formato pueden propagarse a integraciones que dependan de parseo estructurado.
- Se desaconseja el uso autonomo, de cara al publico, critico para la seguridad o sin supervision.
- Licencia OpenMDW 1.1: el modelo conserva obligaciones de atribucion y los avisos del modelo base de NVIDIA; el archivo `NOTICE.md` y la `LICENSE` del repositorio deben respetarse. Antes de uso comercial conviene revisar los terminos de OpenMDW 1.1 y la licencia del base model.
- Solo ingles: cualquier uso en castellano o en otros idiomas queda fuera del alcance evaluado.
- Compatibilidad de runtime restringida: si no se dispone de un llama.cpp que soporte la arquitectura recurrente de Dory 2.0, el modelo no cargara correctamente.
- La evaluacion usa subconjuntos seleccionados con scoring personalizado (216 y 320 elementos), no los benchmarks completos, y el propio autor concluye que los datos no establecen un ganador global.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto de investigacion recien publicado, sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/millrace-ai/Dory-2.0-4B-Heretic-Abliterated
- Archivo BF16 GGUF: https://huggingface.co/millrace-ai/Dory-2.0-4B-Heretic-Abliterated/resolve/main/NVIDIA-Nemotron-Labs-Dory2.0-4B-Heretic-dual_signal-BF16.gguf
- Manifiesto de hashes: https://huggingface.co/millrace-ai/Dory-2.0-4B-Heretic-Abliterated/blob/main/manifest.json
- Licencia en el repositorio: https://huggingface.co/millrace-ai/Dory-2.0-4B-Heretic-Abliterated/blob/main/LICENSE
- Atribucion: https://huggingface.co/millrace-ai/Dory-2.0-4B-Heretic-Abliterated/blob/main/NOTICE.md
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Modelo base (GGUF de NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Model card del base model: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/blob/a08b6fd522cfca5b2a5d63cb075073da944125c9/README.md
- Notas de seguridad del base model: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/blob/a08b6fd522cfca5b2a5d63cb075073da944125c9/safety.md
- Revision de llama.cpp probada por el autor: https://github.com/shan18/llama.cpp/tree/c7a2009584dce855eb7dece379010e89f1ceb521
