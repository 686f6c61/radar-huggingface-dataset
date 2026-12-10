# clickup/edgetam-video-onnx

## Resumen

`clickup/edgetam-video-onnx` es una exportación a ONNX del pipeline de vídeo de EdgeTAM (On-Device Track Anything Model) de Meta, publicada por ClickUp para uso interno en su producto Creative Studio. El modelo resuelve el problema de la segmentación y el seguimiento de objetos a lo largo de un vídeo: dado un clic sobre un objeto en un fotograma, el pipeline propaga esa máscara por el resto del clip. La arquitectura deriva de SAM 2 (Segment Anything Model 2) con optimizaciones de eficiencia orientadas a dispositivos de borde, presentadas en el artículo "EdgeTAM: On-Device Track Anything Model" (CVPR 2025).

El repositorio no contiene pesos nuevos ni un modelo entrenado por ClickUp: aloja los cuatro grafos ONNX en fp32 exportados por `jax-image-tools` a partir de `yonigozlan/EdgeTAM-hf` (encoder de visión, decoder de máscaras, atención de memoria y encoder de memoria), más un quinto grafo propio, `mask_decoder_tokens.onnx`, que expone los cuatro tokens de máscara del decoder. El tamaño total del repositorio es de aproximadamente 0,1 GB, lo que refleja un modelo compacto pensado para inferencia en navegador o en cliente.

Su relevancia es doble: por un lado, demuestra un patrón de despliegue de segmentación de vídeo totalmente en ONNX, sin dependencia de PyTorch en tiempo de ejecución; por otro, ilustra cómo un equipo de producto (ClickUp) fija una revisión concreta de una dependencia externa para garantizar la reproducibilidad de una función de producción (eliminación de fondo en vídeo). La licencia es Apache-2.0, la misma con la que Meta liberó EdgeTAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de SAM 2: encoder de visión tipo ViT, decoder de máscaras con tokens, atención de memoria y encoder de memoria (pipeline de seguimiento de vídeo) |
| Parametros totales | no disponible (el repositorio solo publica tamanos por fichero: vision_encoder 19,8 MB, mask_decoder 17,8 MB, memory_attention 20,9 MB, memory_encoder 6,7 MB, mask_decoder_tokens 21,9 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; la memoria se gestiona como banco de tokens en TypeScript, con geometría definida en `constants.json`) |
| Tipos de cuantizacion | solo fp32 en esta exportación; no se publican variantes int8/fp16 |
| Idiomas soportados | no aplica (modelo de segmentación visual, sin entrada de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (cinco grafos: `vision_encoder.onnx`, `mask_decoder.onnx`, `memory_attention.onnx`, `memory_encoder.onnx`, `mask_decoder_tokens.onnx`) más `constants.json` |

## Arquitectura y entrenamiento

El pipeline reproduce la arquitectura de SAM 2 adaptada por EdgeTAM para eficiencia en dispositivo. El encoder de visión recibe un fotograma reescalado a 1 × 3 × 1024 × 1024 y produce mapas de características con sus codificaciones posicionales. El decoder de máscaras combina esas características con prompts de punto para generar tres máscaras candidatas (`pred_masks`, logits de 256 × 256, y `high_res_masks`), junto con su IoU estimada, el puntero de objeto y la puntuación de objeto. La atención de memoria toma las características actuales y el banco de memoria para producir características condicionadas por memoria, y el encoder de memoria convierte las características y la máscara predicha en tokens de memoria. El banco de memoria no forma parte de ningún grafo: se ensambla en TypeScript en el cliente.

La variante `mask_decoder_tokens.onnx` es una exportación propia de ClickUp que conserva los cuatro tokens de máscara del decoder (en lugar de colapsarlos a la mejor de tres), de modo que el llamador decide qué token usar: el token de máscara única cuando hay dos o más puntos, y la mejor de tres en caso contrario. Dos tensores que ningún grafo transporta, la codificación temporal de la memoria y el embedding de "sin memoria", se leen del checkpoint `clickup/edgetam-hf`. No se publican en esta información datos sobre el conjunto de entrenamiento, número de tokens de vídeo, ni si hubo etapas de ajuste fino o RLHF; el modelo original se describe en el artículo de CVPR 2025 citado en la model card.

## Capacidades

- Segmentación de objetos en imagen a partir de prompts de punto (clic).
- Seguimiento de objetos a lo largo de un vídeo mediante banco de memoria y atención de memoria.
- Generación de máscaras de alta resolución (`high_res_masks`) además de las máscaras de baja resolución (256 × 256 logits).
- Estimación de calidad de máscara mediante IoU predicha y puntuación de objeto.
- Selección explícita entre los cuatro tokens de máscara del decoder (token de máscara única o mejor de tres) gracias a `mask_decoder_tokens.onnx`.
- Inferencia en ONNX Runtime, apta para ejecución en navegador o en cliente sin PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni audio: es un modelo puramente visual de segmentación y seguimiento.

## Casos de uso

- Eliminación de fondo en vídeo dentro de un editor creativo: es exactamente el caso para el que ClickUp publica este repositorio (plugin `@time-loop/scene-studio-plugin-erase` de Creative Studio); el pipeline sigue al sujeto seleccionado con un clic a lo largo del clip y genera máscaras por fotograma para recortarlo.
- Rotoscopia asistida en postproducción: un artista marca un objeto en el primer fotograma y el modelo propaga la máscara, reduciendo el trabajo manual fotograma a fotograma gracias a la memoria de vídeo.
- Seguimiento de sujetos en herramientas de vídeo colaborativo: integración en un editor web basado en ONNX Runtime Web, ya que los grafos están exportados para ejecución en navegador.
- Anonimización selectiva de vídeo: seguimiento de caras u objetos sensibles y aplicación de desenfoque por fotograma usando las máscaras de alta resolución.
- Análisis deportivo o de vigilancia a pequeña escala: seguimiento de un jugador o vehículo concreto a lo largo de una secuencia para extraer trayectorias y métricas de movimiento.
- Edición de vídeo para redes sociales: recorte y recolocación de sujetos sobre fondos nuevos en pipelines automatizados, aprovechando que el modelo es compacto (~0,1 GB) y puede ejecutarse en cliente.
- Prototipado de investigación en segmentación de vídeo: servir como referencia de exportación ONNX de SAM 2/EdgeTAM para comparar latencias en distintos backends sin reexportar desde PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de J&F, IoU ni latencias, y los resultados de búsqueda web no aportan datos del artículo original.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el conjunto de pesos fp32 ocupa aproximadamente 87 MB (suma de los cinco grafos), por lo que la huella de pesos es inferior a 0,1 GB y el consumo dominante será el de activaciones del encoder a 1024 × 1024.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT); para el encoder de visión a 1024 × 1024 se recomienda al menos 4-8 GB de VRAM libre, aunque el dato exacto no está publicado.
- GPU de consumo: cabe holgadamente en tarjetas como RTX 3060, RTX 4060 o RTX 4090; también es viable en CPU y en navegador mediante ONNX Runtime Web con WebGPU o WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, Web), TensorRT, OpenVINO; no se distribuyen pesos GGUF ni versiones para llama.cpp u Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. Al ser un modelo orientado a dispositivo (EdgeTAM, CVPR 2025), el diseño prioriza latencias interactivas, pero no se publican cifras concretas en esta ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `clickup/edgetam-video-onnx` | no disponible (repo ~0,1 GB) | vídeo, fotograma 1024 × 1024 | segmentación y seguimiento | Apache-2.0 | Hugging Face (ONNX) |
| SAM 2 (Meta) | no disponible en esta información | vídeo e imagen | segmentación y seguimiento | Apache-2.0 (variantes abiertas) | pesos PyTorch en Meta AI |
| `yonigozlan/EdgeTAM-hf` | no disponible | vídeo | segmentación y seguimiento | Apache-2.0 | Hugging Face (transformers) |
| SAM (Meta, original) | no disponible en esta información | imagen | segmentación | Apache-2.0 | pesos PyTorch |

La comparación cuantitativa de rendimiento entre estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni razonamiento, y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Depende de un clic o prompt de punto inicial; la calidad del seguimiento decae si el objeto se ocluye, sale del encuadre o cambia de apariencia de forma abrupta, como en cualquier tracker basado en memoria.
- El banco de memoria se gestiona fuera de los grafos (en TypeScript), por lo que la corrección del seguimiento depende también de la implementación del cliente.
- Solo se distribuye en fp32; no hay variantes cuantizadas oficiales, lo que puede limitar el despliegue en hardware muy restringido.
- No se publican métricas de sesgo, robustez ni evaluación cuantitativa en esta información; el modelo hereda los sesgos del dataset de entrenamiento de EdgeTAM/SAM 2, no documentados aquí.
- Licencia Apache-2.0 permite uso comercial, pero conviene conservar el aviso de atribución a Meta y a `jax-image-tools` que figura en la model card.
- El repositorio fija una revisión concreta de los ficheros de origen y declara que no se modificarán; cualquier actualización llegará como nueva revisión, no como cambio in-place.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/clickup/edgetam-video-onnx
- Modelo base en Hugging Face: https://huggingface.co/yonigozlan/EdgeTAM-hf
- Checkpoint con tensores auxiliares: https://huggingface.co/clickup/edgetam-hf
- Exportación ONNX de origen: https://huggingface.co/jax-image-tools/edgetam-video-onnx/tree/8ca3d3e4169938e65b552cdf14542fde25e8badb
- Repositorio de Meta EdgeTAM: https://github.com/facebookresearch/EdgeTAM
- Herramientas de exportación ONNX: https://github.com/TheJacksonLaboratory/browser-onnx-tools
- Artículo: C. Zhou et al., "EdgeTAM: On-Device Track Anything Model", CVPR 2025 (referenciado en la model card; sin URL directa en la información disponible)
- ClickUp (contexto del publicador): https://clickup.com/
