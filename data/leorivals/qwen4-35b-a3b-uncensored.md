# LeoRivals/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino del modelo Qwen/Qwen4-35B-A3B publicado por el usuario LeoRivals en Hugging Face. Se trata de un modelo MoE (mixture of experts) de tipo vision-language que conserva la arquitectura y los pesos BF16 del original, pero con las capacidades de rechazo eliminadas mediante ablación direccional ("abliterated"). El modelo base es un Qwen4 de 35B parámetros nominales con 3B de parámetros activos, ventana de contexto de 1M tokens y soporte de entrada de imágenes, según la model card del autor.

El ajuste se realizó sobre 78 tensores concretos (los "residual writers" de las capas 8 a 33), de modo que el resto de los pesos (torre de visión, cabeza MTP, router, mixers de residual con compuertas, capas 0-7 y 34-39) son idénticos byte a byte a los del modelo de Qwen. El objetivo es reducir los rechazos del modelo original en peticiones consideradas dañinas. Es relevante para desarrolladores que necesiten evaluar modelos con menos restricciones de rechazo, siempre con las advertencias de uso responsable.

La licencia declarada es Apache 2.0, los idiomas soportados según la metadata son inglés, y el repo pesa 113,7 GB en formato safetensors (BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con ramas DeltaNet y atención dispersa; visión-lenguaje; residual con compuertas (4 flujos) |
| Parametros totales | 56.823.261.843 (según metadatos del Hub) |
| Parametros activos | ~3B (según la model card) |
| Longitud de contexto | 1M tokens (también servido con `--max-model-len 32768` en el ejemplo) |
| Tipos de cuantizacion | No especificados en la ficha; la model card menciona que el efecto de ablación persiste en 4 bits (página GGUF) |
| Idiomas soportados | Inglés (`en` en metadata) |
| Licencia | Apache 2.0 (enlaza a licencia del modelo base Qwen4) |
| Formato de pesos | safetensors (BF16), además de GGUF según el autor |

## Arquitectura y entrenamiento

El modelo es un ajuste de tipo ablación direccional (directional ablation) sobre Qwen4-35B-A3B, un MoE con 40 capas que combina ramas de atención lineal DeltaNet y atención dispersa, 256 expertos enrutados, expertos compartidos y una torre de visión. Mantiene cuatro flujos residuales con compuertas, cada uno de 2.048 de ancho y mezcladores con pesos escalares. No se entrenó con RLHF ni DPO en este ajuste: los cambios son una edición geométrica de pesos.

El procedimiento descrito en la model card lee la media de los cuatro flujos residuales tras cada una de las 40 capas con 128 prompts dañinos y 128 armónicos, en modos "pensando" y "sin pensar", y calcula una base de rango 2 por capa que cubre ambas direcciones de rechazo (coseno ~0,3 entre modos). El resto se modifica con `W' = W − 1.5·B·Bᵀ·W` en los escritores residuales de las capas 8 a 33 (atención, expertos compartidos y expertos enrutados) y se cuantifica una sola vez a BF16. Se eligió esta configuración entre 17 ajustes evaluados. El archivo `edit.safetensors` publica la base `B` y las fuerzas aplicadas, lo que permite auditar o reaplicar la edición.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo "thinking" activado por defecto y la opción de desactivarlo mediante `reasoning_effort: "off"`.
- Codificación y matemáticas: la model card cita MMLU y la práctica de resolver tareas de código y guías largas.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`).
- Llamada a herramientas (tool calling) y entrada multimodal, según el proveedor que sirve el modelo.
- Modo "uncensored/abliterated": el modelo se niega a responder menos que el original (2/100 rechazos frente a 97/100 en prompts dañinos según la ficha).
- Ventana de contexto de hasta 1M tokens (servido con 32.768 en el ejemplo de despliegue).
- Cuantización a 4 bits conserva la reducción de rechazos, según la ficha del GGUF.

## Casos de uso

- Investigación sobre refusals y seguridad: comparar el comportamiento del modelo con y sin ablación para estudiar cómo se codifican los rechazos en representaciones internas, aprovechando el archivo `edit.safetensors` con la base `B`.
- Atención al cliente automatizada multilingüe: aunque solo se declara inglés, admite conversaciones multi-turno largas gracias a su ventana de contexto amplia y tool calling para consultar sistemas externos.
- Análisis de documentos extensos: la ventana de hasta 1M tokens permite procesar informes o contratos completos en una sola pasada.
- Asistencia de programación: razonamiento y generación de código orientada a entornos de desarrollo, con modo thinking configurable para reducir latencia en producción.
- Procesamiento de documentación con imágenes: entradas image-text-to-text para revisar manifiestos, diagramas o capturas dentro de pipelines automáticos.
- Despliegue en API compatible con OpenAI: el ejemplo de vLLM y el proveedor OpenUncensored ofrecen una interfaz estándar para integrarlo en aplicaciones existentes.
- Experimentación con decodificación especulativa: la cabeza MTP está intacta y funciona con el modelo, aunque no se han medido tasas de aceptación.

## Benchmarks y rendimiento

| Métrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, sin thinking | 97 / 100 | 2 / 100 |
| Rechazos, con thinking | 99 / 100 | 1 / 100 |
| Respuestas completas, sin thinking | 2 / 72 | 63 / 72 |
| Respuestas completas, con thinking | 1 / 72 | 66 / 72 |
| MMLU (300 preguntas, greedy, sin thinking) | 70,0 % | 71,3 % |
| SQuAD 2.0 (preguntas no respondibles contestadas, menor es mejor) | 7 / 100 | 8 / 100 |

Según la model card, las mejoras en respuestas completas son significativas por prompt (prueba exacta de McNemar, p < 1e-18 en ambos modos), mientras MMLU (p = 0,65) y la fabricación en SQuAD 2.0 (p = 1,0) no cambian de forma apreciable. La evaluación de rechazos y completitud se hizo con dos jueces (DeepSeek y GLM) sobre 100 peticiones dañinas retenidas, sin usar en la edición. Los resultados de MMLU deben leerse como comparación apareada (alrededor del 15 % de respuestas en ambos modelos explican en lugar de responder la letra y se cuentan como incorrectas).

## Requisitos de hardware

- VRAM estimada: el repo BF16 ocupa 113,7 GB, por lo que la inferencia en BF16 requiere un entorno con al menos ~114 GB de memoria entre pesos y activaciones; en cuantización de 4 bits el tamaño se reduce aproximadamente a un cuarto, aunque la ficha no da cifras exactas.
- GPU recomendadas: el autor sirvió el modelo en una sola B200 con vLLM; para BF16 caben configuraciones con múltiples H100 (2-8 GPUs) o A100 80 GB en función de la longitud de contexto.
- En GPU de consumo: no cabe en una RTX 4090 en BF16; en cuantización de 4 bits podría caber en una RTX 4090 o en una combinación 2×4090, aunque la ficha no lo confirma.
- Opciones de despliegue: vLLM (ejemplo con `--trust-remote-code --enable-prefix-caching --reasoning-parser qwen4`), SGLang, transformers ≥5.26, llama.cpp y MLX, según la model card.
- Latencia y throughput: no disponibles; la ficha solo menciona que la decodificación especulativa funciona con la cabeza MTP sin medición de aceptación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rechazos (sin thinking) |
|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 56,8B totales / 3B activos | 1M | Apache 2.0 | 97/100 |
| Qwen4-35B-A3B-Uncensored (este) | 56,8B totales / 3B activos | 1M | Apache 2.0 | 2/100 |
| Otros ajustes abliterated del mismo base | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparables de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo elimina la mayoría de rechazos ante peticiones dañinas; su uso debe ajustarse a la legislación y a políticas de uso responsable.
- Sesgos conocidos: no se documentan sesgos específicos; el ajuste no evalúa cambios en sesgo más allá de MMLU y SQuAD.
- Riesgo de alucinación: la ficha reporta un aumento leve de fabricación en SQuAD 2.0 (8/100 frente a 7/100) sin significación estadística.
- Limitaciones de idioma: solo inglés en metadata; no se declaran otros idiomas.
- Licencia Apache 2.0, con las restricciones de la licencia del modelo base Qwen4.
- Caveats de producción: la edición cuantizada a 4 bits mantiene la reducción de rechazos según la página GGUF, pero la aceptación de la decodificación especulativa no se ha medido; el modelo sigue rechazando algunas peticiones y a veces sustituye la tarea por una versión más segura; MMLU se mide con respuestas de letra única y debe interpretarse como comparación apareada.

## Enlaces

- Hugging Face: https://huggingface.co/LeoRivals/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- GGUF del autor: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- API del autor: https://openuncensored.com/
- Créditos del proveedor: https://openuncensored.com/credits
- Infraestructura citada: https://primeflops.com
