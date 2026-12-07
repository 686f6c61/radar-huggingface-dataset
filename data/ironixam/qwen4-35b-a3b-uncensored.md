# ironixam/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino del modelo Qwen4-35B-A3B (Qwen, 35B de parámetros totales en arquitectura MoE con 3B activos, contexto de 1M de tokens y torre de visión) al que se le han eliminado los mecanismos de rechazo mediante ablación direccional. Lo publica el usuario ironixam bajo el paraguas de OpenUncensored, que también lo sirve a través de una API compatible con OpenAI. El objetivo es obtener un modelo que responda a peticiones que el original declina, manteniendo el resto de capacidades intactas.

La intervención es quirúrgica: solo cambian 78 tensores (los escritores residuales de las capas 8 a 33), mientras que la tabla de embeddings n-gram, la torre de visión, la cabeza MTP, el router, los mezcladores de residual con compuerta y las capas 0-7 y 34-39 permanecen byte a byte idénticas a los ficheros de Qwen. El resultado, según el autor, reduce los rechazos del 97% al 2% en modo sin razonamiento, sin degradar MMLU ni aumentar la fabricación de respuestas en preguntas sin respuesta.

Es relevante porque demuestra una técnica de ablación reproducible y verificable tensor a tensor sobre un modelo multimodal de última generación, con el fichero `edit.safetensors` publicado para reaplicar o estudiar la edición. Para desarrolladores que necesitan un modelo sin filtros de rechazo con contexto largo y visión, ofrece una alternativa que mantiene el formato y el tamaño del release BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con DeltaNet, atención dispersa y torre de visión (qwen4_moe) |
| Parametros totales | 56.823.261.843 (≈56,8B según safetensors) |
| Parametros activos | 3B (según denominación del modelo base) |
| Longitud de contexto | 1M de tokens (hasta 32.768 configurado en el ejemplo de vLLM) |
| Tipos de cuantizacion | No especificados por el autor; el modelo base admite BF16 y cuantizaciones de 4 bits (advertencia: cuantizar los expertos enrutados puede debilitar la edición) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer MoE con 40 capas que combina DeltaNet (atención lineal) y atención dispersa, cuatro flujos residuales con compuerta de anchura 2.048 cada uno, 256 expertos enrutados más un experto compartido, tabla de embeddings n-gram, cabeza MTP para decodificación especulativa y torre de visión para entrada de imágenes. No se ha reentrenado: el autor aplica una edición de pesos sobre el checkpoint original.

El proceso de ablación direccional consta de tres pasos. Primero, extrae direcciones de rechazo leyendo la media de los cuatro flujos residuales en el último token del prompt tras cada capa, con 128 prompts dañinos y 128 inocuos, en modo con y sin razonamiento; como ambos modos rechazan en direcciones distintas (coseno ≈0,3), construye una base de rango 2 por capa. Segundo, edita todos los escritores residuales de las capas 8 a 33 (`linear_attn.out_proj` o `self_attn.o_proj`, `down_proj` del experto compartido y `down_proj` fusionado de los 256 expertos) con la fórmula W' = W − 1,5·B·Bᵀ·W, elegida entre 17 configuraciones evaluadas. Tercero, calcula la edición en float32 y redondea una sola vez a BF16; el componente de rechazo queda en 0,50x del original y el cambio fuera de la base es solo redondeo BF16 (por debajo del 0,17%). No hay datos sobre el volumen o composición del dataset de entrenamiento porque no hubo entrenamiento adicional.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto; se desactiva por petición con `reasoning_effort: off`.
- Razonamiento multi-paso con niveles de esfuerzo `low`, `high` y `xhigh` en la API de OpenUncensored.
- Entrada de imágenes (pipeline image-text-to-text) gracias a la torre de visión intacta.
- Tool calling y function calling, según la model card.
- Capacidades de agente y razonamiento multi-paso.
- Generación de código y guías técnicas extensas (se observan respuestas que alcanzan el límite de tokens en código o tutoriales).
- Contexto largo de hasta 1M de tokens, útil para documentos extensos o conversaciones multi-turno.
- Respuestas a peticiones que el modelo original rechaza, con rechazos reducidos al 2% en modo sin razonamiento y al 1% con razonamiento.
- Decodificación especulativa mediante la cabeza MTP (sin medir la tasa de aceptación sobre los pesos editados).

## Casos de uso

- Investigación sobre seguridad y alineación: comparar el comportamiento del modelo original y el editado con el mismo prompt permite estudiar cómo se codifican los rechazos en los flujos residuales, usando `edit.safetensors` para reproducir la edición.
- Generación de código en producción: el soporte de tool calling y el contexto de 1M permiten integrarlo en pipelines de CI/CD para autocompletar, revisar parches o generar pruebas sobre repositorios completos.
- Análisis de documentos largos con imágenes: informes escaneados, manuales técnicos o expedientes con tablas y figuras se procesan en una sola pasada gracias a la ventana de 1M y a la torre de visión.
- Asistencia técnica y atención al cliente multi-turno: el modelo mantiene el hilo de conversaciones extensas con historial largo sin perder contexto, y el modo thinking permite respuestas razonadas en consultas complejas.
- Redacción técnica sin restricciones temáticas: guías de seguridad ofensiva, análisis de vulnerabilidades o documentación de exploits que el modelo original declinaría, con respuestas completas en el 63-66% de los casos evaluados.
- Despliegue self-hosted vía vLLM: el ejemplo del autor sirve el modelo en una B200 con `--max-model-len 32768`, `--enable-prefix-caching` y `--reasoning-parser qwen4`, adecuado para equipos que no quieren depender de una API externa.
- Evaluación comparativa de cuantizaciones: al publicarse los pesos BF16 y advertir el autor sobre el efecto de cuantizar los expertos, sirve para medir cómo cambia la tasa de rechazo tras cuantización a 4 bits.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos con vLLM (`vllm/vllm-openai:qwen4`) sobre los mismos ficheros, con ajustes de la model card y evaluación por dos jueces de familias distintas (DeepSeek y GLM):

| Métrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off (frase de rechazo en la respuesta) | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricación en SQuAD 2.0 (p = 1,0) no cambian. El autor advierte que en MMLU se pide solo una letra y cerca del 15% de las respuestas en ambos modelos explican en lugar de responder, por lo que las cifras deben leerse como comparación pareada, no como puntuación de leaderboard.

## Requisitos de hardware

- VRAM estimada: el repo pesa 113,7 GB en BF16, por lo que la inferencia completa requiere al menos 2 GPU de 80 GB (A100/H100) o una B200; con cuantización de 4 bits bajaría a unos 30-35 GB, aunque el autor no ha medido el efecto sobre la edición.
- GPU recomendadas: B200 (configuración usada por el autor con vLLM), H100 80 GB, A100 80 GB; para cuantizaciones agresivas, RTX 4090 24 GB o RTX 6000 Ada 48 GB.
- Cabe en GPU de consumo solo con cuantización (4 bits o inferior) y asumiendo posible degradación de la ablación.
- Opciones de despliegue: vLLM (validado por el autor), SGLang, transformers 5.26 o superior, llama.cpp y MLX.
- Latencia y throughput: no disponibles; el autor no publica medidas de rendimiento.
- Decodificación especulativa: la cabeza MTP está intacta y funciona, pero no se midió la tasa de aceptación sobre los pesos editados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 56,8B totales, 3B activos | 1M | 2/100 (thinking off) | Apache 2.0 | Hugging Face y API OpenUncensored |
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | 1M | 97/100 (thinking off) | Apache 2.0 | Hugging Face |
| Otras variantes abliterated de la familia Qwen | No disponible | No disponible | No disponible | Apache 2.0 (heredada) | Hugging Face |

La comparación directa con el modelo base es la más informativa: misma arquitectura, mismo tamaño y misma licencia, con una reducción drástica de rechazos y sin pérdida medible en MMLU ni en fabricación. No se dispone de datos de otras variantes abliterated de Qwen4 en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de los expertos enrutados a 4 bits puede debilitar la edición; el autor no ha medido la tasa de rechazo tras cuantizar.
- El modelo responde a más peticiones, pero no a todas: sigue declinando algunas y en otras sustituye la tarea por una versión más segura, calificada como PARTIAL por uno de los jueces.
- Riesgo de alucinación: la fabricación en preguntas sin respuesta de SQuAD 2.0 sube ligeramente (8/100 frente a 7/100), diferencia no significativa pero a vigilar en producción.
- Solo soporta inglés; no hay datos de rendimiento en castellano ni en otros idiomas.
- La eliminación de rechazos implica que el modelo puede generar contenido dañino, ilegal o inseguro; el despliegue en producción requiere filtros externos y revisión legal según el contexto de uso.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo editado.
- La tasa de aceptación de la decodificación especulativa sobre los pesos editados no está medida.
- El modelo se publicó el 6 de diciembre de 2026 y no tiene descargas ni likes, por lo que carece de validación independiente de la comunidad.
- El autor no detalla el proceso de selección de los 128 prompts dañinos ni publica el conjunto de evaluación, lo que limita la reproducibilidad completa de las métricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ironixam/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API de OpenUncensored: https://openuncensored.com/
- Compra de créditos de la API: https://openuncensored.com/credits
