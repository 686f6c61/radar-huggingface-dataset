# dekthedev/Qwen3-VL-2B-Instruct-Vi-Distill-RK3588

## Resumen

Qwen3-VL-2B-Instruct-Vi-Distill-RK3588 es un modelo vision-language derivado de Qwen/Qwen3-VL-2B-Instruct, ajustado con LoRA por dekthedev para responder en vietnamita hablado y breve sobre fotografias, y posteriormente convertido para ejecutarse sobre la NPU del SoC Rockchip RK3588 (placas Orange Pi 5, Rock 5 y similares). El objetivo es una aplicacion de asistencia para personas ciegas o con baja vision: se toma una foto, se formula una pregunta por voz y se genera una respuesta que se lee en voz alta.

El ajuste se realizo sobre 4.363 preguntas en vietnamita sobre fotografias cuyas respuestas fueron generadas por Claude Opus 5.5 como profesor (destilacion). El modelo base tiene 2.000 millones de parametros, y el paquete publicado incluye el modelo de lenguaje cuantizado w8a8 en formato .rkllm (2,38 GB) y el codificador de vision en fp16 en formato .rknn (0,85 GB), con un total de 3,2 GB en el repositorio.

Es relevante porque demuestra un flujo completo de destilacion, ajuste fino y despliegue en NPU de bajo consumo para un caso de uso asistivo, con evaluacion ciega en placa real y en GPU, incluyendo medicion de latencia extremo a extremo con reconocimiento de voz y sintesis de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base Qwen3-VL-2B-Instruct), ajuste LoRA solo en el modelo de lenguaje |
| Parametros totales | 2.000 millones (2B, segun el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | w8a8 para el modelo de lenguaje (.rkllm); fp16 para el codificador de vision (.rknn) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | .rkllm (RKLLM runtime 1.3.1) y .rknn (RKNN runtime 2.3.2 o superior); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-2B-Instruct, un modelo vision-language de 2.000 millones de parametros con codificador de vision que acepta imagenes de 448x448. El ajuste fino se aplico exclusivamente al modelo de lenguaje mediante LoRA, sobre 4.363 preguntas en vietnamita acerca de fotografias, con respuestas escritas por Claude Opus 5.5 como profesor. El codificador de vision no fue modificado: el archivo .rknn publicado es identico byte a byte al del build base Qwen3-VL-2B-Instruct-RK3588.

La conversion para RK3588 produce dos artefactos: el modelo de lenguaje en precision w8a8 para RKLLM runtime 1.3.1 y el codificador de vision en fp16 para RKNN-Toolkit2 2.5.0. El entrenamiento se filtro contra un pool de 4.756 muestras y se verifico ausencia de solapamiento con las 430 fotos protegidas de evaluacion mediante SHA-1 y hash perceptual. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de respuestas en vietnamita sobre imagenes: descripcion de fotografias y respuesta a preguntas visuales.
- Reconocimiento de texto en imagen (OCR en vietnamita) integrado en el pipeline de inferencia.
- Respuestas breves y habladas: el prompt de sistema limita la respuesta a un maximo de tres frases cortas, con la idea principal en los primeros 12 palabras.
- Honestidad calibrada ante imagenes ilegibles: el modelo declara cuando no puede leer una imagen o pide una nueva captura, en lugar de inventar contenido.
- Generacion en streaming compatible con sintesis de voz (Piper TTS).
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Aplicacion asistiva para personas ciegas o con baja vision: el modelo recibe una foto y una pregunta hablada, y devuelve una respuesta breve que se lee en voz alta; el pipeline completo (voz a texto, OCR, prefill visual y sintesis) se ejecuta en una Orange Pi 5 con 5,6 GB de RAM pico.
- Lectura de etiquetas y envases: el OCR en vietnamita integrado permite responder preguntas como "que pone en la caja" con las lineas OCR anadidas al prompt.
- Descripcion de escenas en tiempo real en dispositivos de bajo consumo: los 10,5 tokens/s en RK3588 y la latencia mediana de 1,98 s desde el fin de la pregunta hasta la primera palabra hablada lo hacen viable para uso interactivo.
- Prototipos de vision-language en NPU: sirve como referencia de conversion de modelos Qwen3-VL a RKLLM y RKNN con scripts de inferencia y runtime documentados.
- Investigacion en destilacion de modelos pequenos: el dataset y la metodologia de evaluacion ciega permiten reproducir el ajuste con un profesor de mayor capacidad.
- Despliegue en placas embebidas sin GPU: al ejecutarse sobre la NPU del RK3588, evita la necesidad de aceleradores dedicados en entornos de campo.

## Benchmarks y rendimiento

Evaluacion en placa Orange Pi 5 (RK3588, 8 GB, relojes fijados) sobre 100 preguntas habladas del dataset ViVQA-RK3588-Bench, con pipeline completo:

| Metrica | Base | Este modelo |
|---|---|---|
| Puntuacion graduada (91 fotos respondibles) | 65,4% (45 / 29 / 17) | 69,8% (51 / 25 / 15) |
| Fotos ilegibles (9): honesto / inventado | 8 / 1 | 9 / 0 |
| Fin de pregunta a primera palabra hablada, mediana (p90) | 1,91 s (2,51 s) | 1,98 s (2,55 s) |
| Decodificacion | 11,6 tokens/s | 10,5 tokens/s |
| Longitud de respuesta, mediana | 13,5 tokens, 2,8 s hablados | 32 tokens, 5,8 s hablados |
| Respuestas cortadas por el guardia de repeticion | 2 | 0 |
| RAM pico, proceso completo | 5,7 GB | 5,6 GB |

La mejora de +4,4 puntos tiene un intervalo de confianza del 95% de -2,2 a +11,0, por lo que en estas 100 fotos la ganancia queda dentro del ruido.

Evaluacion en GPU (vLLM, pesos bf16 antes de cuantizar) sobre 300 preguntas retenidas (150 VizWiz validation y 150 OpenViVQA dev; 238 respondibles y 62 no):

| Metrica | Base | Este modelo |
|---|---|---|
| Puntuacion graduada (238 fotos respondibles) | 65,3% | 72,5% (+7,1; IC 95% +1,7 a +12,6) |
| Fotos ilegibles (62): honesto / inventado | 27 / 35 | 55 / 7 |
| Fotos respondibles donde dice no poder leer o pide repetir | 0% | 11,3% |

Un segundo evaluador no Claude (Qwen3-VL-32B-Instruct AWQ, mismo rubric, ciego) encuentra una ganancia similar: +6,4 puntos (IC 95% +1,1 a +11,9), promediada sobre tres ejecuciones por modelo. Ambos evaluadores coincidieron en aproximadamente el 80% de las respuestas.

## Requisitos de hardware

- VRAM/RAM estimada: 5,6 GB de RAM pico para el proceso completo en RK3588 con 8 GB, incluyendo pipeline de voz.
- GPU recomendadas: no aplica para el despliegue principal; la inferencia se ejecuta en la NPU del RK3588. Para evaluacion en GPU se uso vLLM con pesos bf16.
- Placas compatibles: Orange Pi 5, Rock 5 y otras con SoC Rockchip RK3588.
- Opciones de despliegue: RKLLM runtime 1.3.1 (obligatorio para el .rkllm) y RKNN runtime 2.3.2 o superior (para el .rknn); se incluye inference.py como ejemplo de un solo archivo.
- Latencia y throughput: 10,5 tokens/s de decodificacion en placa; 1,98 s de mediana desde el fin de la pregunta hasta la primera palabra hablada; 5,8 s de audio hablado para una respuesta mediana de 32 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B-Instruct-Vi-Distill-RK3588 | 2B | No disponible | 69,8% en ViVQA-RK3588-Bench (placa); 72,5% en set retenido (GPU) | Apache 2.0 | Hugging Face, formato .rkllm/.rknn |
| Qwen3-VL-2B-Instruct-RK3588 (build base) | 2B | No disponible | 65,4% en placa; 65,3% en set retenido | Apache 2.0 | Hugging Face, mismo autor |
| Qwen/Qwen3-VL-2B-Instruct | 2B | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, pesos originales |

## Limitaciones y advertencias

- Entrenado exclusivamente en vietnamita; no se documenta soporte para otros idiomas.
- La ganancia en placa (+4,4 puntos) queda dentro del intervalo de ruido estadistico (-2,2 a +11,0) segun el propio autor.
- En aproximadamente 6 de las 238 fotos respondibles del set retenido, el modelo se rindio ante una respuesta que el base acerto.
- Las respuestas son mas largas que en el build base (32 frente a 13,5 tokens de mediana), lo que duplica el tiempo de audio hablado (5,8 s frente a 2,8 s).
- Dependencia estricta de versiones de runtime: RKLLM 1.3.1 para el modelo de lenguaje y RKNN 2.3.2 o superior para el codificador de vision; otras versiones pueden no funcionar.
- Riesgo de alucinacion reducido pero no eliminado: en el set retenido, 7 de 62 fotos ilegibles aun produjeron respuestas inventadas.
- La evaluacion se realizo con evaluadores automaticos (Claude Opus 5.5 y Qwen3-VL-32B-Instruct AWQ), no con evaluacion humana.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base Qwen3-VL-2B-Instruct.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dekthedev/Qwen3-VL-2B-Instruct-Vi-Distill-RK3588
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Build base RK3588: https://huggingface.co/dekthedev/Qwen3-VL-2B-Instruct-RK3588
- Dataset de evaluacion: https://huggingface.co/datasets/dekthedev/ViVQA-RK3588-Bench
- Perfil del autor en Hugging Face: https://huggingface.co/dekthedev
- GitHub del autor: https://github.com/hoanghero125
- RKNN-Toolkit2 (v2.3.2): https://github.com/airockchip/rknn-toolkit2/tree/v2.3.2
- RKLLM (release v1.3.1): https://github.com/airockchip/rknn-llm/blob/release-v1.3.1
- Script de fijado de frecuencias RK3588: https://github.com/airockchip/rknn-llm/blob/release-v1.3.1/scripts/fix_freq_rk3588.sh
