# CaptchaKraken/Twilight-v1.2-FP8

## Resumen

Twilight v1.2 FP8 es un modelo especializado en la resolución de captchas desarrollado por CaptchaKraken. Se construye fusionando el adaptador LoRA CaptchaKraken-Lora-v1.2 sobre el modelo base Qwen/Qwen3.5-9B y cuantizando la torre de lenguaje a FP8 dinámico, con el objetivo de ofrecer un único paquete de pesos listo para servir sin necesidad de gestionar adaptadores por separado.

El modelo cubre 44 tipos de puzzle repartidos entre 10 proveedores de captchas (reCAPTCHA, GeeTest, NetEase Yidun, BotDetect, Tencent, Prosopo, Yandex, Lemin, MTCaptcha y otros), e incorpora por primera vez en la familia soporte para desafíos animados y captchas de texto mecanografiado. Está pensado para integrarse mediante la librería cliente `captchakraken` (versión 2.5.0 o superior) y servirse con vLLM.

Con aproximadamente 9.400 millones de parámetros y un peso de repositorio de 13,5 GB, Twilight es la variante "pesada" de dos niveles de hardware; la alternativa Sunlight v1.2 AWQ 4-bit ofrece el mismo merge con menor consumo de VRAM. La relevancia actual radica en su enfoque vertical: en lugar de un modelo generalista, optimiza la lectura precisa de imágenes pequeñas mediante una configuración de cuantización selectiva y un presupuesto de píxeles medido empíricamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5) con torre de visión, proyecciones de atención lineal y cabeza de predicción multi-token |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (configuración de servicio recomendada con `--max-model-len 8192`) |
| Tipos de cuantizacion | FP8 dinámico (pesos channel-wise, activaciones per-token dinámicas) en las lineales del modelo de lenguaje; torre de visión, proyecciones de atención lineal y cabeza de predicción multi-token en bf16 |
| Idiomas soportados | no disponible |
| Licencia | LGPL-3.0-only |
| Formato de pesos | safetensors (compatible con compressed-tensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con torre de visión, y le incorpora un adaptador LoRA (CaptchaKraken-Lora-v1.2) fusionado en los pesos. La cuantización es selectiva: solo las capas lineales del modelo de lenguaje se convierten a FP8 dinámico, mientras que la torre de visión, las proyecciones de atención lineal y la cabeza de predicción multi-token permanecen en bf16. El autor justifica esta decisión indicando que la tarea consiste en leer con precisión una imagen pequeña y cuantizar la mitad que realiza esa lectura cuesta más de lo que ahorra. FP8 dinámico no requiere datos de calibración.

El entrenamiento se realizó en la ejecución `20260812-005302`, con veredicto `ready-to-deploy` tras superar las tres puertas de validación sin recorte. La evaluación se llevó a cabo sobre un conjunto de 1458 muestras reales etiquetadas a mano, sin datos de entrenamiento, empleando un grader de tolerancia suave: los puzzles de rejilla se puntúan por coincidencia exacta del conjunto de fichas con decaimiento por error, y los de clic/arrastre reciben crédito parcial por distancia normalizada. El autor advierte que las cifras corresponden al adaptador sin cuantizar y que el delta de cuantización de v1.2 aún no se ha medido de forma aislada.

Una innovación destacable es el ajuste del presupuesto de píxeles: el modelo se sirve con un área fija de 720² píxeles (`MIN_PIXELS=518400`, `MAX_PIXELS=518400`), un valor obtenido empíricamente tras barrer configuraciones entre 448² y 1024². El autor documenta que el plateau se sitúa entre 704² y 736² y que forzar la rejilla nativa del ViT (768²) rinde peor, porque las capturas reales son verticales (400×580) y la extrapolación leve de los embeddings posicionales junto con píxeles reales supera a mantenerse dentro de la rejilla.

## Capacidades

- Resolución de captchas de imagen: 44 tipos de puzzle en 10 proveedores, incluyendo rejillas, clic y arrastre.
- Desafíos animados y de vídeo: primera generación de la familia que los soporta.
- Captchas de texto mecanografiado: primera generación que los maneja.
- Salida de coordenadas normalizadas en rango 0–1000 (origen arriba a la izquierda), no en píxeles.
- Lectura de etiquetas numéricas dibujadas sobre capturas de rejilla para identificar celdas.
- Procesamiento image-text-to-text: recibe imagen y prompt de texto y genera la respuesta.
- Integración con tooling de servicio mediante vLLM y la librería cliente `captchakraken`.
- Modo thinking desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`; el autor recomienda desactivarlo porque, con thinking activo y un parser de razonamiento qwen3, la respuesta se dirige al campo `reasoning` y `content` vuelve vacío.
- Soporte de prompts de generación 2 (generation-2), con dos plantillas de generación de prompt distintas.

## Casos de uso

- Automatización de pruebas de extremo a extremo: el modelo puede resolver captchas en pipelines de QA que validan formularios y flujos de registro propios, evitando bloqueos manuales en suites de integración.
- Monitorización de disponibilidad de servicios: en entornos donde se verifica que los captchas de un proveedor siguen funcionando correctamente, el modelo actúa como cliente automatizado que completa el desafío y confirma que el flujo llega a término.
- Investigación en seguridad y accesibilidad: permite estudiar la robustez de distintos generadores de captchas (reCAPTCHA, GeeTest, Yidun, etc.) midiendo tasas de resolución por proveedor y tipo de puzzle con las métricas publicadas.
- Auditoría de proveedores de captcha: gracias a su cobertura de 10 proveedores y 44 tipos de puzzle, se puede comparar la dificultad relativa de cada solución y detectar configuraciones débiles antes de desplegarlas.
- Procesamiento de capturas con desafíos animados: los flujos que reciben retos de vídeo o animación pueden resolverse con el mismo modelo, sin necesidad de un componente separado para ese tipo.
- Integración en servicios propios de terceros: al estar licenciado bajo LGPL-3.0-only, se puede desplegar en servicios alojados y comerciales, siempre que se mantengan los avisos de licencia y copyright en las versiones modificadas.
- Extracción de texto en captchas mecanografiados: útil en tareas de digitalización controlada donde el captcha forma parte de una imagen que hay que transcribir.

## Benchmarks y rendimiento

Evaluación sobre el conjunto held-out real completo de 1458 muestras, con grader de tolerancia suave (puntuaciones graduadas, no porcentaje de resueltos):

| Proveedor | Tipos de puzzle | Muestras held-out | Puntuación |
|---|---|---|---|
| reCAPTCHA | 2 | 629 | 0.600 |
| GeeTest | 7 | 172 | 0.780 |
| NetEase Yidun | 3 | 37 | 0.775 |
| BotDetect | 1 | 28 | 0.929 |
| Tencent | 1 | 11 | 0.829 |
| Prosopo | 1 | 11 | 0.727 |
| Yandex | 1 | 11 | 0.364 |
| Lemin | 1 | 10 | 0.874 |
| MTCaptcha | 1 | 10 | 0.900 |
| Todos los 10 proveedores | 44 | 1458 | 0.6155 |

Barrido del presupuesto de píxeles en el conjunto completo de 1458 muestras (ruido entre ejecuciones de ±0,001):

| Área mínima | Rejilla de parches en captura 400×580 | Global | 4×4 exacto |
|---|---|---|---|
| 448² | 23×33 | 0.6115 | 0.390 |
| 640² | 33×48 | 0.6357 | 0.425 |
| 720² | 37×53 | 0.6412 | 0.406 |
| 768² | 39×57 | 0.6368 | 0.449 |
| 1024² | 53×77 | 0.6243 | 0.370 |

El autor indica que las cifras corresponden al adaptador sin cuantizar y que el delta de cuantización de v1.2 no se ha medido de forma aislada. Las cifras de v1.1 no son comparables porque se obtuvieron sobre una evaluación de 156 muestras anterior a la corrección del split del 2026-08-05.

## Requisitos de hardware

- VRAM mínima estimada: aproximadamente 22 GB según el autor.
- Peso de los pesos: 13 GB medidos.
- GPU recomendadas: no se especifican modelos concretos; por el mínimo de 22 GB, encajan GPUs de 24 GB o más (por ejemplo, A10G, L4 de 24 GB, RTX 4090 de 24 GB, A100, H100).
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más de VRAM, como la RTX 4090, siempre con el presupuesto de píxeles fijado y `--gpu-memory-utilization` ajustado.
- Despliegue: vLLM es la opción documentada, con el comando `vllm serve CaptchaKraken/Twilight-v1.2-FP8 --max-model-len 8192 --gpu-memory-utilization 0.85 --trust-remote-code --port 8000`. No requiere `--enable-lora` ni flags de adaptador. No se mencionan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Alternativa ligera: Sunlight v1.2 AWQ 4-bit, mismo merge, aproximadamente 5 GB menos y menor consumo de VRAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Enfoque |
|---|---|---|---|---|---|
| Twilight v1.2 FP8 | 9.409.813.744 | 8192 | FP8 dinámico + bf16 parcial | LGPL-3.0-only | Captchas, 10 proveedores, 44 tipos |
| Sunlight v1.2 AWQ 4-bit | mismo merge sobre Qwen3.5-9B | no disponible | AWQ 4-bit | no disponible | Captchas, mismo merge, menor VRAM (~5 GB menos) |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | bf16 original | no disponible | Modelo multimodal generalista |

No se dispone de datos de benchmarks de terceros ni de otros modelos especializados en captchas en la información proporcionada para establecer una comparación de rendimiento directa.

## Limitaciones y advertencias

- Requiere la librería cliente `captchakraken` 2.5.0 o superior. Los clientes anteriores fijan texto de generación 1 y no producen error al enviarlo: el modelo degrada silenciosamente en todos los puzzles.
- Es imprescindible enviar los prompts exactos de entrenamiento recogidos en `prompts.json` y el mapeo tipo de puzzle → plantilla. Un prompt distinto no genera error, pero colapsa la precisión.
- El modo thinking debe desactivarse; con thinking activo y un parser de razonamiento qwen3, el contenido de la respuesta vuelve vacío.
- La imagen debe servirse con un área fija de 720² píxeles (`MIN_PIXELS=518400`, `MAX_PIXELS=518400`). Otras áreas reducen la puntuación; el rendimiento se degrada a partir de aproximadamente 67 parches en el lado largo.
- Las coordenadas se devuelven normalizadas en rango 0–1000, no en píxeles; un consumidor que las interprete como píxeles obtendrá resultados incorrectos.
- Las capturas de rejilla deben enviarse con los números de celda dibujados; el modelo lee esas etiquetas y no fue entrenado para inventar una numeración.
- El delta de cuantización de v1.2 no se ha medido de forma aislada; las cifras publicadas corresponden al adaptador sin cuantizar.
- El rendimiento es muy desigual por proveedor: Yandex obtiene 0.364 frente a BotDetect 0.929 o MTCaptcha 0.900.
- Las puntuaciones son graduadas con tolerancia suave, no porcentaje de captchas resueltos; no deben interpretarse como tasas de éxito binarias.
- Licencia LGPL-3.0-only: permite uso, modificación y redistribución, incluidos servicios comerciales y alojados, pero si se distribuye una versión modificada deben mantenerse la licencia y los avisos de copyright y hacerse públicos los cambios.
- No se dispone de información sobre sesgos, riesgo de alucinación fuera del dominio de captchas ni cobertura de idiomas.
- Uso dual: la capacidad de resolver captchas puede emplearse para eludir controles de acceso de terceros; conviene evaluar implicaciones legales y de términos de servicio antes de desplegarlo contra sistemas ajenos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CaptchaKraken/Twilight-v1.2-FP8
- Adaptador LoRA base: https://huggingface.co/CaptchaKraken/CaptchaKraken-Lora-v1.2
- Variante ligera AWQ 4-bit: https://huggingface.co/CaptchaKraken/Sunlight-v1.2-AWQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
