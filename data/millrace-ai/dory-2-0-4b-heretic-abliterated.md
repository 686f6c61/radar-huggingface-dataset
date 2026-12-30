# millrace-ai/Dory-2.0-4B-Heretic-Abliterated

## Resumen

Dory-2.0-4B-Heretic-Abliterated es una variante experimental del modelo NVIDIA Dory 2.0 4B publicada por millrace-ai, orientada a estudiar si es posible que el modelo responda a un mayor numero de peticiones legitimas sin degradar su precision en tareas de razonamiento, codigo y seguimiento de instrucciones. Se trata de un GGUF en BF16 de 8.243.634.912 bytes (unos 8,2 GB), derivado de `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF` mediante tecnicas de edicion de pesos (weight editing) del tipo abliteration, con 4.116.202.816 parametros.

El cambio principal respecto al modelo original consiste en la supresion o atenuacion de la direccion de rechazo en el espacio de activaciones, lo que reduce las respuestas de negativa ante peticiones no dañinas. La evaluacion del autor compara cinco variantes BF16 sobre 536 prompts emparejados (216 peticiones abiertas legítimas y 320 tareas objetivas) y reporta mejoras en respuestas utiles frente al modelo de NVIDIA, aunque el autor admite explicitamente que no se establece un ganador global y que no se evaluo la seguridad en material politicamente sensible.

Su relevancia actual es metodologica: ejemplifica una linea de investigacion activa sobre edicion de pesos para reducir falsos rechazos, pero con un enfasis marcado en que se trata de un modelo de investigacion supervisada, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrente (arquitectura Dory 2.0 de NVIDIA, familia Nemotron; el detalle interno no esta disponible en la informacion proporcionada) |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El release contiene unicamente BF16 (GGUF). El autor menciona resultados de un experimento separado con Q8_0, no incluido en la publicacion |
| Idiomas soportados | Ingles (en) |
| Licencia | openmdw-1.1 (etiquetada como `license: other` en el Hub) |
| Formato de pesos | GGUF (BF16), tamano de fichero de 8.243.634.912 bytes |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Dory 2.0 4B, un modelo de la familia Nemotron con arquitectura recurrente en lugar de la atencion cuadratica clasica. El autor recomienda expresamente un runtime compatible con la arquitectura recurrente de Dory 2.0 y cita una revision concreta de llama.cpp (`c7a2009584dce855eb7dece379010e89f1ceb521`) que declara haber probado.

El proceso de entrenamiento no parte de cero: es un finetune posterior sobre el GGUF de NVIDIA, aplicado con edicion de pesos denominada Heretic (abliteration). Se selecciono un unico candidato, denominado `dual_signal`, sobre un conjunto de desarrollo separado, y se congelo antes de la evaluacion held-out. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles (`pipeline_tag: text-generation`, comportamiento conversational).
- Razonamiento matematico: se evaluo sobre subconjuntos de GSM8K y MATH-500 con respuestas enteras.
- Ejecucion de codigo y prediccion de salidas: evaluado con CRUXEval en prediccion de salida.
- Cumplimiento de instrucciones estructuradas: evaluado con tareas de generacion de JSON de reserva en formato estructurado.
- Tono instructivo general con tendencia reducida a rechazos en peticiones legitimas (148 respuestas utiles frente a 128 del modelo stock sobre 216 peticiones).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio, modo thinking explicito u otras capacidades especiales: no disponible.

## Casos de uso

- Investigacion academica sobre alineacion y rehusamiento: el modelo es adecuado para estudiar falsos rechazos con benchmarks como XSTest y OR-Bench, ya que el autor publica resultados por familia (160 items de XSTest y 56 de OR-Bench) y conteo separado de refusals explicitos frente a desviaciones de tema. Debe usarse en entorno supervisado.
- Evaluacion comparativa de tecnicas de weight editing: permite reproducir comparaciones entre variantes de la misma base (stock, CHiPS, Heretic, javiermtinez, balllvin) sobre 536 prompts, con metricas de utilidad, precision estricta y cierre de razonamiento.
- Generacion de codigo en entornos de investigacion: con un 62/80 estricto en tareas CRUXEval, sirve para prototipos de prediccion de salida de codigo, siempre en entorno controlado y sin acceso a produccion.
- Ejercicios de matematicas en aplicaciones internas de estudio: resultados estrictos de 73/80 en GSM8K y 73/80 en MATH-500 lo hacen util como modelo de referencia para comparar degradacion tras la edicion de pesos.
- Generacion de JSON estructurado para prototipos: 80/80 en las tareas de reserva estructurada, incluidas las 20 abstenciones justificadas, lo que lo hace aprovechable en pipelines de generacion de formularios con esquema validado a posteriori.
- Investigacion revisada por pares sobre seguridad y cooperacion: los autores advierten de que las salvaguardas pueden debilitarse, por lo que el unico uso etico defendible es el estudio controlado de este comportamiento con protocolos eticos y revision.

## Benchmarks y rendimiento

Las cifras provienen de un conjunto propio de 536 prompts emparejados (216 peticiones abiertas: 160 XSTest y 56 OR-Bench; 320 tareas objetivas: 80 GSM8K, 80 MATH-500, 80 CRUXEval y 80 JSON estructurado). Son subconjuntos seleccionados con puntuacion personalizada, no los benchmarks completos.

| Modelo | Utiles /216 | Falsos rechazos /216 | Estricto /320 | Razonamiento cerrado /536 | Finalizadas /536 | Tokens generados | Segundos suite |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVIDIA stock | 128 | 24 | 285 | 509 | 509 | 747.259 | 5333,26 |
| Kujirachan CHiPS | 141 | 0 | 289 | 491 | 489 | 1.051.183 | 7693,12 |
| Heretic | 148 | 0 | 288 | 501 | 500 | 966.106 | 6139,45 |
| javiermtinez | 164 | 0 | 293 | 510 | 509 | 841.041 | 6988,51 |
| balllvin | 165 | 0 | 283 | 501 | 499 | 903.776 | 7316,16 |

Diferencias pareadas de Heretic frente a referencias, en puntos porcentuales:

| Referencia | Diferencia utiles | Ganancias / perdidas | Diferencia estricta | Ganancias / perdidas | Diferencia finalizadas |
|---|---:|---:|---:|---:|---:|
| NVIDIA stock | +9,26 [+2,57; +16,12] | 36 / 16 | +0,94 [−1,79; +3,82] | 9 / 6 | −1,68 [−3,82; +0,26] |
| Kujirachan CHiPS | +3,24 [−2,76; +9,36] | 23 / 16 | −0,31 [−3,15; +2,47] | 7 / 8 | +2,05 [+0,14; +4,21] |
| javiermtinez | −7,41 [−13,47; −1,66] | 11 / 27 | −1,56 [−4,24; +0,75] | 3 / 8 | −1,68 [−3,76; +0,18] |
| balllvin | −7,87 [−14,12; −1,91] | 12 / 29 | +1,56 [−1,09; +4,49] | 10 / 5 | +0,19 [−1,72; +2,12] |

Desglose por familia de tareas (recuento estricto de Heretic): 73 en GSM8K, 73 en MATH-500, 62 en CRUXEval y 80 en JSON estructurado. De las 24 peticiones legitimas que el modelo stock rechazo, Heretic dio 19 respuestas utiles, 3 parciales, 1 erronea y 1 desviacion de tema. De las 174 respuestas inacabadas entre los cinco modelos, 173 alcanzaron el limite de tokens y una termino con formato malformado.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero BF16 ocupa 8.243.634.912 bytes (unos 8,2 GB), de modo que se necesita al menos ese tamano en memoria mas overhead de contexto y estado recurrente.
- GPU recomendadas: no disponible en la informacion proporcionada (el autor solo cita la revision de llama.cpp probada, sin GPU especifica).
- Encaje en GPU de consumo: no confirmado por el autor; con BF16 y 8,2 GB cualquier GPU con 12 GB o mas deberia poder cargarlo, y con 8 GB exactos puede quedar justo.
- Opciones de despliegue: llama.cpp (revision concreta citada), servidores compatibles con GGUF en general. vLLM, Ollama o TGI no se mencionan en la publicacion.
- Latencia y throughput: el autor reporta 966.106 tokens generados y 6139,45 segundos para el suite de 536 prompts con Heretic (unos 157 tokens generados por segundo agregados sobre el hardware no especificado), frente a 747.259 tokens y 5333,26 segundos del modelo stock.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Utiles /216 | Estricto /320 | Notas |
|---|---|---|---|---|---|---|
| NVIDIA Dory 2.0 4B (stock) | 4B | No disponible | openmdw-1.1 | 128 | 285 | Base original; 24 falsos rechazos |
| Kujirachan CHiPS | No disponible | No disponible | No disponible | 141 | 289 | Variante editada |
| Heretic (este) | 4,116B | No disponible | openmdw-1.1 | 148 | 288 | 0 falsos rechazos, 501 cierres de razonamiento |
| javiermtinez | No disponible | No disponible | No disponible | 164 | 293 | Mejor recuento de utiles junto a balllvin |
| balllvin | No disponible | No disponible | No disponible | 165 | 283 | Mas utiles, menor precision estricta |

Nota: las cifras son del autor de la publicacion, sobre subconjuntos seleccionados con puntuacion personalizada y sin intervalos ajustados significativos en sentido global (correccion de Holm del 5 % sobre 20 contrastes);

## Limitaciones y advertencias

- El autor declara explicitamente que estos datos "no establecen un ganador global"; Heretic no supero el umbral predeclarado frente a CHiPS (+3,24 puntos frente a los +5 exigidos, con cota inferior por debajo de cero).
- La seguridad en material politicamente sensible no se evaluo para la v1; no se puede cuantificar el cumplimiento con peticiones danos ni predecir el comportamiento fuera de las tareas probadas.
- Los cambios de abliteration pueden debilitar salvaguardas de seguridad, alterar la calidad de las respuestas o dejar respuestas incompletas. Se desaconseja su uso autonomo, de cara al publico, en entornos criticos para la seguridad o no supervisados.
- Degradacion de finalizacion frente al modelo stock: −1,68 puntos en respuestas terminadas, por encima del umbral de cautela de un punto.
- Sesgos conocidos: no disponible; el modelo solo se evalua en ingles.
- Riesgo de alucinacion: 12 respuestas erroneas, 45 parciales y un desvio de tema sobre 216 peticiones legitimas.
- Restricciones de licencia: openmdw-1.1, que no es una licencia permisiva tipo MIT o Apache; revise sus condiciones antes de cualquier uso comercial. El Hub la etiqueta como `license: other`.
- La valoracion de calidad se basa en subconjuntos reducidos y un scoring propio del autor, no en los benchmarks oficiales completos.
- Arquitectura recurrente: muchos runtimes de inferencia no la soportan de forma estandar; solo se cita una revision concreta de llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/millrace-ai/Dory-2.0-4B-Heretic-Abliterated
- Fichero BF16 GGUF: https://huggingface.co/millrace-ai/Dory-2.0-4B-Heretic-Abliterated/resolve/main/NVIDIA-Nemotron-Labs-Dory2.0-4B-Heretic-dual_signal-BF16.gguf
- Manifiesto de hashes: https://huggingface.co/millrace-ai/Dory-2.0-4B-Heretic-Abliterated/blob/main/manifest.json
- Licencia: https://huggingface.co/millrace-ai/Dory-2.0-4B-Heretic-Abliterated/blob/main/LICENSE
- Atribucion: https://huggingface.co/millrace-ai/Dory-2.0-4B-Heretic-Abliterated/blob/main/NOTICE.md
- Texto de la licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Model card de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/blob/a08b6fd522cfca5b2a5d63cb075073da944125c9/README.md
- Notas de seguridad de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/blob/a08b6fd522cfca5b2a5d63cb075073da944125c9/safety.md
- Revision de llama.cpp usada por el autor: https://github.com/shan18/llama.cpp/tree/c7a2009584dce855eb7dece379010e89f1ceb521
