# AtomicChat/MiniMax-H3-Image-GGUF

## Resumen

MiniMax-H3-Image es el modelo de generación y edición de imágenes de la familia MiniMax H3, desarrollado por MiniMax. Se trata de un diffusion transformer derivado del diseño de 33B de H3 sin las capas de audio; tras plegar las ramas AdaLN en una pequeña tabla (repack podado de Comfy-Org), el modelo resultante tiene 20,1B de pesos y ocupa 40,2 GB en BF16. Genera y edita imágenes en un único checkpoint con 6 pasos de muestreo sin CFG, en rangos de 4 a 20 megapíxeles y con hasta 16 imágenes de referencia para edición.

Esta ficha corresponde a la cuantización GGUF de AtomicChat, pensada para ComfyUI (Unet Loader GGUF) y stable-diffusion.cpp. El repo publica siete variantes desde 7,6 GB hasta 21,4 GB en disco, generadas con un escaneo de sensibilidad por tensor y una importance matrix calculada a partir de los pesos BF16 del modelo base. El text encoder (Qwen3-VL-32B de MiniMax-H3, sin cambios) y el VAE quedan fuera de este repo y se cargan por separado.

Es relevante ahora porque permite ejecutar un modelo de difusión de 20B parámetros en GPUs de consumo y en flujos de ComfyUI con cuantizaciones de 3 a 8 bits por peso, con mediciones públicas de error de salida y LPIPS frente al BF16. El repo acumula más de 60.000 descargas y su licencia comunitaria prohíbe explícitamente sortear los mecanismos de seguridad del modelo original.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (diseño de 33B de MiniMax-H3 sin capas de audio; ramas AdaLN plegadas en tabla, repack podado) |
| Parámetros totales | 20.113.670.232 (20,1B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión; resolución de 4 a 20 megapíxeles) |
| Tipos de cuantización | GGUF: Q8_0, AD-Q6_K, AD-Q5_K, AD-Q4_K, AD-Q3_K, AD-Q2_K (la variante AD-Q2_K tiene base Q2_K con los últimos 20 bloques en Q3_K-Q4_K) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-image-community-license-agreement ("other") |
| Formato de pesos | GGUF (modelo base disponible en safetensors BF16) |

## Arquitectura y entrenamiento

El modelo es un diffusion transformer: la arquitectura de MiniMax-H3 de 33B despojada de sus capas de audio, con las ramas AdaLN plegadas en una tabla pequeña que reduce el peso efectivo a 20,1B parámetros. Funciona como modelo unificado de text-to-image y edición de imágenes: 6 pasos de muestreo sin CFG, resoluciones de 4 a 20 megapíxeles y edición condicionada con hasta 16 imágenes de referencia. El pipeline completo de H3 incluye un text encoder Qwen3-VL-32B y un VAE, que no forman parte de esta cuantización GGUF y deben obtenerse por separado (los de Comfy-Org para ComfyUI, o cualquier GGUF de encoder H3 para stable-diffusion.cpp).

No se han publicado en la información disponible datos sobre volumen de entrenamiento, composición del dataset ni uso de RLHF o DPO para el modelo base. La cuantización de AtomicChat se construye con un escaneo de sensibilidad por tensor sobre este modelo y una importance matrix derivada de los pesos BF16; los archivos cargan directamente en ComfyUI-GGUF estándar. Las métricas se obtuvieron renderizando 40 captions a 2048×2048 con el mismo ruido inicial que el BF16.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con un único checkpoint.
- Edición de imágenes con hasta 16 imágenes de referencia.
- Muestreo en 6 pasos sin CFG, lo que reduce el coste computacional por imagen.
- Resoluciones de 4 a 20 megapíxeles.
- Integración nativa con ComfyUI (Unet Loader GGUF) y con stable-diffusion.cpp.
- Compatibilidad con el text encoder Qwen3-VL-32B de MiniMax-H3 (externo al repo).
- Variantes cuantizadas con distintos compromisos de tamaño y fidelidad para ajustarse a la memoria disponible.
- No dispone de versión sin censura: la licencia prohíbe eludir los mecanismos de seguridad.

## Casos de uso

- Generación de ilustraciones y assets en un flujo de ComfyUI: cargando una variante AD-Q5_K o AD-Q6_K en Unet Loader (GGUF), se obtienen imágenes de alta resolución en 6 pasos sin CFG, lo que acelera la iteración creativa frente a modelos con decenas de pasos.
- Edición de imágenes con referencias múltiples: las hasta 16 imágenes de referencia permiten recomponer escenas, cambiar estilos o ajustar elementos conservando la coherencia con las referencias, en una única pasada del modelo.
- Prototipado con memoria limitada: las variantes AD-Q3_K (8,7 GB) y AD-Q2_K (7,6 GB) permiten ejecutar el modelo en GPUs de consumo, aceptando como contrapartida cambios de composición en más imágenes (53% y 60% de la distancia de un nuevo seed).
- Servicio de generación de alta resolución (hasta 20 MP): útil para cartelería, fondos y material visual que exige píxeles reales en lugar de reescalado.
- Control de calidad mediante métricas publicadas: el dataset de renders y mediciones permite elegir la cuantización con error de salida y LPIPS medidos frente a BF16, en lugar de estimaciones.
- Evaluación de la familia H3 en stable-diffusion.cpp: los GGUF se cargan junto al encoder H3 correspondiente, lo que facilita pruebas reproducibles en entornos fuera de ComfyUI.

## Benchmarks y rendimiento

Métricas de cuantización publicadas por AtomicChat frente a BF16, con 40 captions a 2048×2048 y el mismo ruido inicial. El error de salida es la distancia L2 relativa por paso; LPIPS mide la distancia a la imagen BF16 con la misma caption y seed (menor es más fiel); "vs. new seed" compara con el movimiento de BF16 al cambiar solo la semilla (LPIPS 0,627 = 100%).

| Archivo | Tamaño en disco | Bits por peso | Error de salida [IC 95%] | LPIPS [IC 95%] | vs. nuevo seed |
|---|---:|---:|---|---|---:|
| BF16 (Comfy-Org, atención por defecto) | 40,23 GB | 16 | 0 | 0 | 0% |
| Q8_0 | 21,45 GB | 8,53 | 0,020 [0,017, 0,023] | 0,090 [0,072, 0,111] | 14% |
| AD-Q6_K | 16,67 GB | 6,63 | 0,033 [0,027, 0,039] | 0,130 [0,105, 0,159] | 21% |
| AD-Q5_K | 13,84 GB | 5,51 | 0,049 [0,041, 0,057] | 0,164 [0,138, 0,191] | 26% |
| AD-Q4_K | 11,57 GB | 4,60 | 0,076 [0,064, 0,088] | 0,254 [0,224, 0,285] | 41% |
| AD-Q3_K | 8,73 GB | 3,47 | 0,132 [0,117, 0,147] | 0,334 [0,305, 0,366] | 53% |
| AD-Q2_K | 7,57 GB | 3,01 | 0,170 [0,152, 0,187] | 0,379 [0,349, 0,409] | 60% |

Comparaciones citadas por el autor: Q8_0 está más cerca del BF16 que el propio archivo BF16 de Comfy-Org tal como ComfyUI lo ejecutó en H100 (LPIPS 0,090 frente a 0,109; 32 de 40 captions más cercanas), y un 30% más cerca que el int8_convrot de Comfy-Org (0,129) con 0,5 GB más. AD-Q6_K iguala al int8_convrot (0,130 frente a 0,129) con 4,3 GB menos. AD-Q5_K frente al Q5_K_M de Abiray (14,1 GB) es un 16% más fiel; AD-Q3_K frente a tres Q3_K_M (8,8 a 8,9 GB) es un 10-20% más fiel; en Q4 las imágenes empatan. No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- Los archivos GGUF ocupan de 7,6 a 21,4 GB en disco; el repo completo suma 79,8 GB.
- A la memoria del modelo hay que añadir el text encoder: el encoder int8 de Comfy-Org ocupa 27,1 GB en disco (nvfp4_awq: 15,7 GB; variante Q4 de unsloth: cifra incompleta en la información disponible), más el VAE.
- GPU recomendadas: H100 (usada por el autor para las mediciones), A100 o GPUs de 24-48 GB para las variantes altas con el encoder en VRAM.
- GPUs de consumo: AD-Q3_K (8,7 GB) y AD-Q2_K (7,6 GB) caben en tarjetas de 12-16 GB; AD-Q4_K (11,6 GB) y AD-Q5_K (13,8 GB) en tarjetas de 16-24 GB según margen para el encoder y las activaciones a 2048×2048.
- Despliegue: ComfyUI con ComfyUI-GGUF (Unet Loader GGUF) o stable-diffusion.cpp; el text encoder y el VAE se cargan aparte.
- Latencia y throughput: no disponible (solo se documenta la generación en 6 pasos sin CFG).

## Comparativa con modelos similares

| Archivo / modelo | Tamaño | LPIPS frente a BF16 | Notas |
|---|---:|---:|---|
| Este repo: Q8_0 | 21,45 GB | 0,090 | Más fiel que el BF16 de Comfy-Org ejecutado en ComfyUI (0,109) |
| Este repo: AD-Q5_K | 13,84 GB | 0,164 | Un 16% más fiel que Q5_K_M de Abiray |
| Este repo: AD-Q3_K | 8,73 GB | 0,334 | Un 10-20% más fiel que los Q3_K_M de 8,8-8,9 GB |
| Comfy-Org int8_convrot | 20,5 GB aprox. (deducido de la diferencia de 0,5 GB con Q8_0) | 0,129 | Igualado por AD-Q6_K con 4,3 GB menos |
| Abiray Q5_K_M | 14,1 GB | no disponible | Peor fidelidad que AD-Q5_K según el autor |
| Otros Q3_K_M (tres repos) | 8,8-8,9 GB | no disponible | Peor fidelidad que AD-Q3_K según el autor |
| Modelo base MiniMax-H3-Image (safetensors BF16) | 40,23 GB | 0 | Referencia; licencia comunitaria |

En la comparativa entre cuantizaciones Q4, las imágenes empatan. No se dispone de comparación con modelos de difusión de otras familias (Flux, SDXL, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Licencia minimax-h3-image-community-license-agreement: prohíbe expresamente eludir los mecanismos de seguridad; no existe versión sin censura. Revisar los términos completos antes de uso comercial.
- AD-Q3_K y AD-Q2_K degradan la composición en más de la mitad de las imágenes (53% y 60% de la distancia equivalente a un nuevo seed); objetos pequeños, rostros y trazos de texto se desplazan desde otra AD-Q5_K.
- La edición con hasta 16 referencias y las resoluciones de hasta 20 MP implícen consumo de memoria adicional no cuantificado en la información disponible.
- La cuantización solo cubre el diffusion transformer: el text encoder Qwen3-VL-32B y el VAE se descargan aparte y su precisión puede afectar al resultado final.
- El archivo BF16 de Comfy-Org activa atención int8 en ComfyUI en H100, con LPIPS 0,109; las comparativas del autor han de interpretarse en ese contexto.
- Riesgo de alucinación y sesgos: propios de un modelo de difusión generativo (plantillas visuales irreales, sesgos aprendidos del dataset de entrenamiento); no se han publicado análisis específicos.
- Carga en ComfyUI: según el autor, de los cinco repos GGUF externos de MiniMax-H3-Image encontrados el 11 de noviembre, solo uno cargaba en ComfyUI-GGUF estándar; los archivos de este repo sí lo hacen.
- No hay cobertura de idiomas utilizable para prompts localizados; solo se dispone de la indicación "idiomas no disponibles".

## Enlaces

- Repo Hugging Face: https://huggingface.co/AtomicChat/MiniMax-H3-Image-GGUF
- Dataset de renders y mediciones: https://huggingface.co/datasets/AtomicChat/MiniMax-H3-Image-GGUF-metrics
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Familia MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/AtomicChat/MiniMax-H3-Image-GGUF/blob/main/LICENSE
- Atomic Chat: https://atomic.chat/
- GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X: https://x.com/atomic_chat_hq
