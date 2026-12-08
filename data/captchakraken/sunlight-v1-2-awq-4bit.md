# CaptchaKraken/Sunlight-v1.2-AWQ-4bit

## Resumen

Sunlight v1.2 AWQ 4-bit es un modelo especializado en la resolución de captchas, desarrollado por CaptchaKraken. Se construye fusionando el adaptador LoRA `CaptchaKraken-Lora-v1.2` sobre el modelo base Qwen/Qwen3.5-9B y cuantizando después las capas lineales del modelo de lenguaje a 4 bits con AWQ. El resultado es un artefacto autónomo de 11 GB que no requiere cargar adaptadores adicionales en el servidor de inferencia.

La relevancia de esta versión radica en la cobertura: frente a los dos proveedores de captchas cubiertos por v1.1, v1.2 aborda 44 tipos de puzle de 10 proveedores distintos (reCAPTCHA, GeeTest, Yidun, BotDetect, MTCaptcha, Yandex, Tencent, Lemin, Prosopo y NetEase), e incorpora por primera vez retos animados y captchas de texto mecanografiado. El modelo es multimodal (image-text-to-text) y mantiene la torre de visión en bf16 de forma deliberada, ya que cuantizarla degrada la lectura de imágenes pequeñas.

La arquitectura subyacente es la de Qwen3.5-9B, con 9.409.813.744 parámetros totales, atención lineal en parte de sus proyecciones y una cabeza de predicción multi-token. El modelo responde únicamente a los prompts de "generación 2" del cliente `captchakraken >= 2.5.0`; enviar prompts de generación 1 no produce error pero degrada silenciosamente la precisión en todos los puzles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5, con proyecciones de atención lineal y cabeza de predicción multi-token |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor de servicio recomendado con `--max-model-len 8192`) |
| Tipos de cuantizacion | AWQ 4-bit (grupo 128, asimétrica) en las lineales del modelo de lenguaje; torre de visión, proyecciones de atención lineal y cabeza de predicción multi-token en bf16 |
| Idiomas soportados | no disponible |
| Licencia | LGPL-3.0 |
| Formato de pesos | safetensors (compressed-tensors, compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal que procesa imagen y texto. Sobre él se aplicó el adaptador LoRA `CaptchaKraken-Lora-v1.2`, entrenado específicamente para resolución de captchas, y el resultado se fusionó en los pesos base. Posteriormente se cuantizaron a 4 bits AWQ únicamente las capas lineales del modelo de lenguaje, con calibración sobre 256 captchas sintéticos del dominio, repartidos entre tipos de puzle y excluyendo cualquier muestra del conjunto de evaluación reservado. La torre de visión, las proyecciones de atención lineal y la cabeza de predicción multi-token permanecen en bf16.

El entrenamiento corresponde a la ejecución `20260812-005302`, con veredicto `ready-to-deploy` tras superar las tres puertas de validación sin recorte. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es la decisión de no cuantizar la mitad visual del modelo: el autor argumenta explícitamente que cuantizar la parte que lee la imagen no compensa la reducción de tamaño, y de ahí que esta build de 4 bits (11 GB) sea mayor que la Sunlight de v1.1 (9,1 GB) pese al mismo esquema de cuantización.

## Capacidades

- Resolución de captchas visuales de 44 tipos de puzle distintos, repartidos entre 10 proveedores.
- Retos animados y de vídeo, soportados por primera vez en la generación v1.2.
- Captchas de texto mecanografiado, también nuevos en esta versión.
- Selección de fichas en puzles de rejilla, con coincidencia exacta del conjunto de fichas y decaimiento por error.
- Localización por clic y arrastre, con puntuación parcial según distancia normalizada.
- Devolución de coordenadas normalizadas en rango 0–1000 (origen arriba a la izquierda, extremo abajo a la derecha), no en píxeles.
- Lectura de etiquetas numéricas dibujadas sobre capturas de rejilla: el modelo interpreta la numeración existente, no la inventa.
- Modo de razonamiento desactivable mediante `enable_thinking: false`; con el razonamiento activo y un parser qwen3, la respuesta se dirige al campo `reasoning` y `content` queda vacío.
- Integración con vLLM como servidor compatible con la API de OpenAI (`endpoints_compatible`).
- Soporte de tool calling y de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües generales: no disponible en la información proporcionada.

## Casos de uso

- Automatización de pruebas de extremo a extremo sobre formularios protegidos por reCAPTCHA: el modelo resuelve los dos tipos de puzle de reCAPTCHA (629 muestras reservadas, puntuación 0,600) y permite que suites de QA internas atraviesen flujos con verificación visual sin intervención manual.
- Monitorización de disponibilidad de portales propios con GeeTest: con 7 tipos de puzle cubiertos y una puntuación de 0,780 sobre 172 muestras, encaja en tareas de comprobación periódica de que el reto se sirve y se resuelve correctamente.
- Procesamiento por lotes de captchas de texto mecanografiado: la incorporación de esta modalidad en v1.2 permite transcribir retos de texto en pipelines de digitalización o auditoría de formularios legacy.
- Integración en servicios de scraping autorizado con BotDetect y MTCaptcha: son los dos proveedores con mejor puntuación del conjunto (0,929 y 0,900 respectivamente), lo que los hace adecuados para volúmenes moderados donde la precisión por intento importa más que la latencia.
- Despliegue en infraestructura propia con una sola GPU de 24 GB: al requerir aproximadamente 14 GB de VRAM mínima, cabe en tarjetas consumer de gama alta y evita depender de la API alojada del proyecto.
- Evaluación comparativa de proveedores de captcha en entornos de investigación: al cubrir 10 proveedores con un mismo modelo y un mismo cliente, sirve para medir la robustez relativa de cada generador bajo condiciones controladas.
- Servicio interno de resolución con vLLM: el comando de servicio incluido (`--max-model-len 8192 --gpu-memory-utilization 0.85 --trust-remote-code`) permite levantar un endpoint compatible con OpenAI sin flags de LoRA, ya que el adaptador está fusionado.

## Benchmarks y rendimiento

Evaluación sobre el conjunto reservado completo de 1458 muestras reales etiquetadas a mano, con el grader de tolerancia suave del proyecto. Las puntuaciones de rejilla son coincidencia exacta del conjunto de fichas con decaimiento por error; clic y arrastre reciben crédito parcial por distancia normalizada. Son puntuaciones graduadas, no porcentaje de resueltos.

| Proveedor | Tipos de puzle | Muestras reservadas | Puntuacion |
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

Barrido del presupuesto de píxeles en servicio (evaluación completa de 1458 muestras por brazo, ruido entre ejecuciones de ±0,001):

| Suelo | Rejilla de parches en captura 400×580 | Global | Exactitud 4×4 |
|---|---|---|---|
| 448² | 23×33 | 0.6115 | 0.390 |
| 640² | 33×48 | 0.6357 | 0.425 |
| 720² | 37×53 | 0.6412 | 0.406 |
| 768² | 39×57 | 0.6368 | 0.449 |
| 1024² | 53×77 | 0.6243 | 0.370 |

Advertencia del autor: estas cifras corresponden al adaptador sin cuantizar y la build de 4 bits no las igualará. En v1.1, la build AWQ obtuvo 62,72 % frente al 66,87 % de la build FP8 sobre la evaluación de entonces, una diferencia de unos 4 puntos concentrada en los puzles de precisión de coordenadas (arrastre, trazado) más que en la selección de fichas. La delta propia de v1.2 aún no se ha medido. Las cifras de v1.1 no son comparables a estas, ya que se tomaron sobre una evaluación de 156 muestras anterior a la corrección del split del 2026-08-05.

## Requisitos de hardware

- VRAM mínima estimada: aproximadamente 14 GB según el autor.
- Peso de los pesos: 11 GB medidos (tamaño del repo: 11,0 GB).
- GPU recomendadas: cualquier GPU con 16 GB o más de VRAM para el despliegue AWQ 4-bit; el autor remite a la build FP8 Twilight v1.2 (22 GB) cuando se dispone de esa capacidad.
- Cabe en GPU consumer: sí, en tarjetas de 16 GB o superiores; en 24 GB (RTX 3090, RTX 4090) opera con holgura.
- Opciones de despliegue: vLLM es la vía documentada, con el comando `vllm serve CaptchaKraken/Sunlight-v1.2-AWQ-4bit --max-model-len 8192 --gpu-memory-utilization 0.85 --trust-remote-code --port 8000`. No requiere `--enable-lora` ni flags de adaptador. Compatibilidad con llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Variables de entorno del cliente: `VLLM_BASE_URL`, `CAPTCHA_KRAKEN_API_KEY` y `CAPTCHA_LORA_NAME`, esta última debe coincidir con el nombre servido.
- Presupuesto de píxeles en servicio: fijar `MIN_PIXELS=518400` y `MAX_PIXELS=518400`, es decir, 720² de área plana.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sunlight v1.2 AWQ 4-bit | 9,41 B | 8192 tokens | AWQ 4-bit (LM) + bf16 (vision) | 0.6155 global en 1458 muestras | LGPL-3.0 | Hugging Face, 11 GB, 32 descargas |
| Twilight v1.2 FP8 | no disponible | no disponible | FP8 | no medida de forma independiente para v1.2 | no disponible | Hugging Face, 22 GB; es la build de la API alojada |
| Sunlight v1.1 | no disponible | no disponible | 4-bit | 62,72 % sobre evaluación antigua de 156 muestras (no comparable) | no disponible | Hugging Face, 9,1 GB; cubre 2 proveedores |
| Qwen/Qwen3.5-9B (base) | 9,41 B | no disponible | bf16 original | no disponible | no disponible | Hugging Face |

La comparación directa con otros solucionadores de captchas de terceros no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La build de 4 bits rinde por debajo del adaptador sin cuantizar del que proceden las cifras publicadas; el autor estima una brecha de unos 4 puntos, concentrada en puzles de precisión de coordenadas.
- El modelo solo responde a prompts de generación 2. Enviar prompts de generación 1 no genera error, pero degrada silenciosamente la precisión en todos los puzles. Se exige `captchakraken >= 2.5.0`.
- Es obligatorio usar los prompts de `prompts.json` y el mapeo tipo de puzle a plantilla incluidos en el repo; un prompt desajustado colapsa la precisión sin avisar.
- Es obligatorio desactivar el razonamiento con `enable_thinking: false`; de lo contrario, con un parser qwen3 la respuesta se dirige a `reasoning` y `content` vuelve vacío.
- Es obligatorio servir con presupuesto de píxeles plano de 720² (`MIN_PIXELS` y `MAX_PIXELS` a 518400); otras bandas alteran el número de tokens visuales y reducen la puntuación.
- Las capturas de rejilla deben enviarse con los números de celda dibujados; el modelo lee esas etiquetas y no fue entrenado para inventar una numeración.
- Las coordenadas se devuelven normalizadas 0–1000, no en píxeles; un consumidor que espere píxeles obtendrá resultados incorrectos.
- Rendimiento muy desigual por proveedor: Yandex cae a 0,364 sobre 11 muestras, frente a BotDetect (0,929) o MTCaptcha (0,900). Los conjuntos de varios proveedores son de 10 a 11 muestras, por lo que su intervalo de confianza es amplio.
- El conjunto de evaluación de reCAPTCHA, con 629 muestras y 0,600 de puntuación, es el de mayor peso y el de menor rendimiento relativo entre los proveedores grandes.
- Licencia LGPL-3.0: impone obligaciones de copyleft sobre la biblioteca enlazada; conviene revisar con asesoría legal antes de integrarla en productos propietarios.
- No se han publicado datos sobre sesgos, tasas de alucinación en texto libre ni comportamiento fuera del dominio de captchas; el modelo está especializado y no debe emplearse como asistente general.
- El uso de solucionadores de captchas puede contravenir los términos de servicio de los sitios objetivo y la legislación aplicable en materia de acceso no autorizado a sistemas; el despliegue debe limitarse a entornos propios, pruebas autorizadas o investigación.
- Idiomas soportados no disponibles, lo que impide garantizar el comportamiento ante captchas con instrucciones en lenguas distintas de las vistas en entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CaptchaKraken/Sunlight-v1.2-AWQ-4bit
- Adaptador LoRA de origen: https://huggingface.co/CaptchaKraken/CaptchaKraken-Lora-v1.2
- Build FP8 Twilight v1.2: https://huggingface.co/CaptchaKraken/Twilight-v1.2-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del autor: https://huggingface.co/CaptchaKraken
