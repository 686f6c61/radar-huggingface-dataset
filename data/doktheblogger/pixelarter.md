# DOKtheblogger/Pixelarter

## Resumen

Pixelarter es un modelo de restauración de pixel art desarrollado por el usuario DOKtheblogger y publicado en Hugging Face bajo licencia MIT. No se trata de un modelo de lenguaje, sino de una cascada de dos redes convolucionales diseñadas específicamente para reconstruir imágenes de pixel art de baja resolución, eliminando artefactos de compresión, ruido y suavizado, y devolviendo una imagen nítida con paleta controlada.

El sistema se compone de dos pasadas secuenciales: una primera red generativa (`polished_gated_cnn`, 128 canales base y 16 bloques) que produce un lienzo RGB en coma flotante a resolución completa, y una segunda red refinadora (`palette_refiner_cnn`, 64 canales base y 8 bloques) que ajusta cada tesela de 16x16 a una paleta candidata de 48 colores extraída por ventana. Ambas pasadas usan tiling 64x64 con halo reflectante de 24 píxeles para evitar costuras.

Su relevancia práctica radica en que está empaquetado en ONNX con verificación de compatibilidad WebGPU (sin operadores prohibidos, con paridad numérica frente a CPU del orden de 1e-7), lo que permite ejecutarlo directamente en el navegador del cliente. Es un modelo pequeño (unos 34 MB en total entre ambas pasadas) orientado a un caso de uso muy concreto: pipelines de restauración de sprites y assets de pixel art.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada de dos CNN convolucionales (pass 1: `polished_gated_cnn`; pass 2: `palette_refiner_cnn`) |
| Parametros totales | No disponible (no se indica el recuento; el tamaño de pesos es de ~31,3 MB + ~2,8 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible (se publican pesos ONNX y safetensors en precision original) |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model_pass1.onnx`, `model_pass2.onnx`) y safetensors (`model_pass1.safetensors`, `model_pass2.safetensors`) |

## Arquitectura y entrenamiento

Pixelarter es una cascada de dos redes convolucionales. La primera pasada, `stage7-attractor-gated128x16`, es una `polished_gated_cnn` con `base_channels=128` y `num_blocks=16`, entrenada durante 32 épocas, que se aplica sobre la imagen completa con relleno reflectante de 24 píxeles para generar un lienzo RGB en coma flotante. La segunda pasada, `stage81-pass2-refiner64x8`, es una `palette_refiner_cnn` con `base_channels=64`, `num_blocks=8` y `palette_size=48`, entrenada 40 épocas, que recibe tres entradas externas: la imagen `[1,3,64,64]`, una paleta candidata `[1,48,3]` (paleta de 6 bits + OKLab FPS) y un escalar `polish [1,1,1,1]` fijado a 1.0.

El pipeline aplica primero la pasada 1 sobre la imagen completa (con halo de 24 px) para obtener el lienzo float, y después la pasada 2 con relleno reflectante de 24 px sobre ese lienzo, extrayendo la paleta de 48 colores por cada ventana de 64x64 y refinando cada tesela central de 16x16. Opcionalmente se aplica una proyección de paleta en el cliente con `rescue1px=true`. No se especifican en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF/DPO (no aplica en un modelo de visión). Las verificaciones de grafo WebGPU reportan `max_concat_inputs` de 0 y 3, sin operadores prohibidos, y paridad CPU con `max_abs_error` de 3.28e-7 y 4.47e-7 respectivamente.

## Capacidades

- Restauración de pixel art de baja resolución con reconstrucción de detalle y eliminación de artefactos de compresión.
- Control de paleta mediante extracción de una paleta candidata de 48 colores (6 bits + OKLab FPS) por ventana y refinado por tesela.
- Procesamiento por tiling 64x64 con halo reflectante de 24 px, lo que evita costuras entre teselas.
- Ejecución en navegador vía ONNX + WebGPU (grafo verificado sin operadores incompatibles).
- Proyección opcional de paleta en el cliente (`rescue1px=true`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la restauración de imagen.

## Casos de uso

- Restauración de sprites de videojuegos retro: se introduce un sprite comprimido o reescalado con artefactos y la cascada devuelve una versión nítida con paleta coherente, adecuada para su reutilización en remakes o ports.
- Limpieza de assets de pixel art en pipelines de producción: integrable como paso previo a la publicación de packs de assets, ya que la salida pasa por una paleta controlada de 48 colores que evita degradados indeseados.
- Herramienta web interactiva para artistas: al ejecutarse en WebGPU en el navegador, permite previsualizar la restauración sin subir la imagen a un servidor, útil para flujos de trabajo con material sensible o propietario.
- Recuperación de capturas de pantalla de juegos antiguos: aplica la pasada 1 sobre la imagen completa con halo reflectante para reconstruir detalles perdidos por escalado bilineal o compresión JPEG.
- Preprocesado para datasets de entrenamiento de modelos de pixel art: normaliza imágenes ruidosas a una paleta consistente antes de alimentar otros modelos o de etiquetar datos.
- Corrección de paleta en assets generados por IA: la segunda pasada con `palette_refiner_cnn` puede ajustar imágenes generadas a una paleta de 48 colores concreta, útil para mantener consistencia visual en un conjunto de sprites.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; los pesos suman aproximadamente 34 MB (31,3 MB de la pasada 1 y 2,8 MB de la pasada 2), por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte WebGPU para ejecución en navegador; para inferencia nativa, tarjetas integradas o dedicadas de gama baja son suficientes.
- Cabe en GPU consumer: sí, en cualquier GPU moderna, incluidas integradas, dado el reducido tamaño del modelo.
- Opciones de despliegue: ONNX Runtime (con backend WebGPU o CPU), y los pesos safetensors para frameworks nativos. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: no disponibles en la información proporcionada; la verificación de paridad CPU-WebGPU sugiere ejecución viable en cliente, pero no se aportan cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de restauración de pixel art ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Modelo de nicho: solo realiza restauración de pixel art; no es un modelo de propósito general ni de lenguaje.
- Dependencia de la paleta candidata: la segunda pasada requiere una paleta de 48 colores extraída por ventana; resultados fuera de ese rango cromático pueden no ser fieles.
- Escala fija de trabajo: el pipeline está diseñado para tiling 64x64 con halo de 24 px y `polish = 1.0` fijo; no se documentan otros parámetros.
- Sin datos de sesgos, alucinación o robustez fuera del dominio de pixel art.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright original.
- Sin información sobre idiomas ni capacidades multilingües (no aplica).
- Repositorio con muy pocas descargas (10) y sin likes, lo que sugiere escasa validación por parte de la comunidad; conviene validar en el propio caso de uso antes de producción.
- No se documentan límites de resolución de entrada más allá del esquema de tiling descrito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DOKtheblogger/Pixelarter
- Demo en navegador (Space): https://huggingface.co/spaces/DOKtheblogger/Pixelarter
- Repositorio fuente: `dok-the-blogger/pixelarter`, commit `ca5eb5304d1033fa084c0b7960b28d4be25c28e9` (PR #41)
