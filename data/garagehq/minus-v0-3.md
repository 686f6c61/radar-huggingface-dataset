# garagehq/Minus-v0.3

## Resumen

Minus-v0.3 es un modelo de visión especializado en la detección de publicidad televisiva, desarrollado por garagehq como componente del proyecto Minus, un dispositivo HDMI que bloquea anuncios analizando la imagen de la pantalla. Se trata de un ajuste fino del modelo de decisión LiquidAI/d1-omni-600M, al que se le ha entrenado para responder dos preguntas sobre un fotograma de televisión en un único forward pass, sin generar tokens: si el fotograma es un anuncio (sí/no) y en qué estado se encuentra la pantalla (PLAYING, PAUSED, DIALOG, MENU o SCREENSAVER).

La relevancia de esta versión radica en el cambio de hardware: mientras que la versión anterior (v0.2) requería una tarjeta NPU Axera AX650 adicional, Minus-v0.3 se ejecuta directamente en la NPU RK3588 integrada en el dispositivo Rock 5B+, liberando al usuario de hardware extra. El modelo tiene 587 millones de parámetros, procesa entradas de 320×320 píxeles y se distribuye tanto en formato transformers (safetensors) como en grafos RKNN en fp16 optimizados para el chip RK3588.

El modelo forma parte de un pipeline multimodal más amplio en el que convive con OCR (core 0 de la NPU) y reconocimiento de voz (core 1), ocupando el core 2. Está pensado exclusivamente para inferencia en el borde (edge), no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | d1-omni (modelo de decisión basado en transformer con encoder de visión; detalles internos no disponibles) |
| Parametros totales | 587.161.089 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (la pregunta y las posiciones van fijadas en los grafos decide_*) |
| Tipos de cuantizacion | fp16 (RKNN); int8 descartado porque colapsa el grafo de decisión |
| Idiomas soportados | no disponible (la tarea es de clasificación visual; el texto de las preguntas está en inglés) |
| Licencia | LFM Open License v1.0 (lfm1.0, license: other) |
| Formato de pesos | safetensors (transformers), RKNN fp16 (rknn/vision_fp16.rknn, rknn/decide_ad_fp16.rknn, rknn/decide_screen_fp16.rknn) |

## Arquitectura y entrenamiento

Minus-v0.3 parte del modelo de decisión LiquidAI/d1-omni-600M. La arquitectura concreta del backbone no se detalla en la información disponible, pero el flujo de inferencia sí: un encoder de visión convierte la imagen de 320×320 en parches de 16×16 (1, 400, 768) y produce un prefijo visual (1, 100, 1024); sobre ese prefijo, el tronco y la cabeza de decisión calculan logits sobre las opciones de cada pregunta (2 clases para la pregunta de anuncio, 5 para la de estado de pantalla). El texto de la pregunta, la máscara y las posiciones están fijados en los grafos `decide_*`, de modo que en el dispositivo solo se alimenta el prefijo visual.

El entrenamiento se realizó con el encoder de visión congelado y el tronco y la cabeza de decisión entrenados (lr 2e-5 para el tronco, 1e-4 para la cabeza) con entropía cruzada sobre las opciones de cada pregunta. Los datos son las mismas 101.080 filas que en v0.2 (capturas del dispositivo hasta el 26 de octubre de 2026, incluidas 5.670 de estado de pantalla) más los fotogramas de noviembre de 2026 en los que el dispositivo y v0.2 coinciden, repetidos dos veces. Se entrenó durante 1,5 épocas, con el mejor checkpoint en el paso 5.500 según el test de 800 imágenes. Los fotogramas se aplastan a 320×320 (bilineal, sin letterbox); se eligió 320 frente a 384 (98,75 % de precisión, 1,5 s) y 256 (98,4 %, 0,55 s) por conservar la precisión de 384 a la mitad de latencia.

## Capacidades

- Clasificación binaria de fotogramas de televisión como anuncio o no anuncio (sí/no) en un único forward pass, sin generación de tokens.
- Clasificación del estado de pantalla en cinco clases: PLAYING, PAUSED, DIALOG, MENU y SCREENSAVER.
- Procesamiento de imagen a 320×320 con preprocesado específico (aplastado bilineal, escala a [-1, 1], parches de 16×16 en orden fila, columna, canal).
- Inferencia en el borde sobre NPU RK3588 mediante rknn-toolkit-lite2, con grafos fp16 precompilados.
- Ejecución en paralelo con otros modelos en la misma NPU (OCR en el core 0, ASR en el core 1) sin timeouts ni fallos en pruebas en vivo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de generación: es un modelo de decisión cerrado.

## Casos de uso

- Bloqueo automático de publicidad en televisión en directo: el modelo clasifica cada fotograma como anuncio o contenido y permite al dispositivo Minus sustituir o silenciar la señal publicitaria; su latencia de ~0,8 s por decisión y su recall de anuncios del 99,5 % lo hacen adecuado para este flujo continuo.
- Automatización del estado del televisor: la clasificación de estado (PLAYING, PAUSED, DIALOG, MENU, SCREENSAVER) permite a un modo autónomo saber si debe pausar, reanudar o cambiar de entrada sin intervención del usuario.
- Procesamiento en el borde sin nube: al ejecutarse en la NPU RK3588 del propio dispositivo, ningún fotograma sale del hogar, lo que resulta adecuado para aplicaciones con requisitos de privacidad.
- Integración en pipelines de visión con otros modelos: el modelo comparte NPU con OCR y ASR, por lo que sirve como componente de decisión rápida dentro de un sistema multimodal que necesita señales visuales de bajo coste.
- Detección de fotogramas problemáticos en herramientas de monitorización de emisiones: la salida de confianza por clase permite registrar y auditar decisiones de bloqueo en un entorno de pruebas o de análisis de calidad de emisión.
- Prototipado de bloqueadores de anuncios sobre hardware de bajo consumo: los grafos RKNN fp16 y el script `conversion/d1_decider.py` permiten reproducir el runtime en un Rock 5B+ sin tarjeta NPU adicional.
- Investigación sobre modelos de decisión sin generación: sirve como ejemplo práctico de ajuste fino de un modelo de decisión para preguntas cerradas sobre imágenes, con cuantización fp16 y despliegue en NPU.

## Benchmarks y rendimiento

| Metrica | Minus-v0.2 | Minus-v0.3 |
|---|---|---|
| Precisión en test de 800 imágenes | 99,1 % | 98,6 % |
| Recall de anuncios | 99,8 % | 99,5 % |
| Recall de no anuncios | 98,5 % | 97,75 % |
| Verificación de estado de pantalla (193 fotogramas) | 95,9 % | 93,8 % |
| Fotogramas de noviembre de 2026 (3.185, etiquetas donde dispositivo y v0.2 coinciden) | referencia | 99,65 % |
| Tiempo por decisión en el dispositivo | ~0,37 s | ~0,8 s (visión 320 ms + decisión 448 ms) |
| RAM del dispositivo para el modelo | no disponible | 2,8 GB |
| Entrada | 512×512 | 320×320 |
| Hardware | tarjeta Axera AX650 | NPU RK3588 core 2 integrada |

Las cifras de precisión proceden de los pesos PyTorch. Los grafos RKNN fp16 coinciden con PyTorch en la llamada sí/no en 40 de 40 fotogramas de control, con una diferencia máxima de probabilidad de 0,04. En ejecución en vivo con OCR y ASR ocupando los otros cores, v0.3 funcionó a 0,8 s por decisión sin timeouts ni fallos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para GPU; en el dispositivo RK3588 el modelo ocupa 2,8 GB de RAM.
- GPU recomendadas: no disponibles; el modelo está pensado para NPU RK3588.
- Cabe en GPU de consumo: no se proporcionan datos; el repo pesa 5,1 GB y los pesos son de 587 M de parámetros, por lo que en fp16 cabría en GPUs de consumo con suficiente memoria, pero no hay cifras publicadas.
- Opciones de despliegue: rknn-toolkit-lite2 sobre RK3588 (runtime `conversion/d1_decider.py`) y transformers con `trust_remote_code=True` y `dtype=torch.float16` sobre CUDA.
- Latencia y throughput: ~0,8 s por decisión en el dispositivo (320 ms de visión + 448 ms de decisión); ~0,37 s en la versión anterior con tarjeta Axera AX650.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Precisión (test 800) | Hardware | Licencia |
|---|---|---|---|---|---|
| Minus-v0.3 | 587 M | 320×320 | 98,6 % | NPU RK3588 integrada | LFM 1.0 |
| Minus-v0.2 | no disponible (LFM2.5-VL-450M) | 512×512 | 99,1 % | Tarjeta Axera AX650 | no disponible |
| LiquidAI/d1-omni-600M (base) | ~600 M | no disponible | no disponible | no disponible | LFM 1.0 |

No se dispone de datos de otros modelos comparables de detección de anuncios en el borde en la información proporcionada.

## Limitaciones y advertencias

- El estado de pantalla es la métrica más débil (93,8 % frente al 95,9 % de v0.2); los fotogramas PAUSED, DIALOG y SCREENSAVER son escasos en los datos de entrenamiento.
- Los distintivos pequeños de "Advertisement" son difíciles de leer a 320×320; el dispositivo compensa con OCR en paralelo.
- Algunos fotogramas de vídeos musicales (tarjetas de título brillantes) se clasifican erróneamente como anuncios; el dispositivo mitiga estos casos con comprobaciones de audio y de pantalla estática.
- Es un modelo de decisión cerrado: no genera texto, no soporta tool calling, agentes ni razonamiento multi-paso, y las preguntas deben formularse exactamente como se entrenaron.
- La licencia LFM Open License v1.0 impone restricciones que deben revisarse antes de un uso comercial; los pesos son un ajuste fino de LiquidAI/d1-omni-600M.
- El modelo está diseñado para fotogramas de televisión en el dominio de captura del dispositivo; su comportamiento fuera de ese dominio no está documentado.
- No hay información publicada sobre sesgos, idiomas soportados ni rendimiento en otros dominios visuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/garagehq/Minus-v0.3
- Modelo base: https://huggingface.co/LiquidAI/d1-omni-600M
- Versión anterior: https://huggingface.co/TheGarageDev/Minus-v0.2
- Repositorio del proyecto Minus: https://github.com/garagehq/Minus-streaming-stick
