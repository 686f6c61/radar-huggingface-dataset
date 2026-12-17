# jax-image-tools/microsam2-hvit-l-cells-onnx

## Resumen

`jax-image-tools/microsam2-hvit-l-cells-onnx` es una exportación a ONNX del modelo µSAM2 `hvit_l_cells` de micro-sam 2.0.2, un SAM 2.1 Hiera Large afinado para segmentación de células en imágenes de microscopía. Lo publica el usuario `jax-image-tools` con el objetivo explícito de ejecutarlo en navegador mediante `onnxruntime-web` y WebGPU, cubriendo segmentación 2-D interactiva, propagación de prompts a través de pilas z y series temporales, y segmentación automática de instancias con el decodificador UniSAM2 de micro-sam.

El modelo deriva de `facebook/sam2.1-hiera-large` y se distribuye como un conjunto de grafos ONNX separados (encoder de visión, decodificadores de máscara, memoria y UniSAM2) en tres precisiones: fp32, fp16 y fp16w (pesos en fp16 con aritmética fp32). El repo ocupa 1,9 GB e incluye ficheros de constantes con el preprocesado, los parámetros de postprocesado y los umbrales por defecto.

Su relevancia radica en que permite inferencia de segmentación celular de alta calidad íntegramente en cliente, sin servidor, con fidelidad verificada frente a PyTorch (IoU 1.000000 en propagación de vídeo y F1@0.5 1.0000 en segmentación automática 2-D y 3-D en fp32). No existe variante int8 porque el encoder cuantizado no superó la puerta de calidad definida por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SAM 2.1 Hiera Large (encoder jerárquico Hiera + decodificador de máscaras + memoria de vídeo) con decodificador UniSAM2 para instancias |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 1024x1024 y propagación con `num_maskmem` = 7 fotogramas) |
| Tipos de cuantización | fp32, fp16, fp16w (pesos fp16 con aritmética fp32); sin int8 (no superó la puerta de calidad) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (múltiples grafos: `vision_encoder`, `mask_decoder`, `mask_decoder_single`, `memory_encoder`, `memory_attention`, `unisam2_decoder`) |

## Arquitectura y entrenamiento

El modelo es un SAM 2.1 con backbone Hiera Large (`hvit_l`), afinado por el proyecto micro-sam para segmentación de células. La arquitectura se divide en un encoder de visión que procesa `pixel_values` de forma (1, 3, 1024, 1024) y produce características multiescala (`feats0` 1x32x256x256, `feats1` 1x64x128x128, `feats2` 1x256x64x64) más embeddings posicionales; un decodificador de máscara que acepta puntos y cajas como prompts y devuelve máscaras de baja y alta resolución, puntuaciones IoU y un `object_pointer`; un `memory_encoder` y un `memory_attention` que implementan la memoria de vídeo de SAM 2 para propagar máscaras entre fotogramas o cortes z; y un `unisam2_decoder` que convierte características (1, 256, Z, 64, 64) en predicciones de primer plano, distancias dirigidas (dz, dy, dx) y contorno para segmentación automática de instancias.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La model card indica que el modelo procede de micro-sam 2.0.2 y que la exportación a ONNX se validó contra PyTorch con datos de muestra (LIVECell y núcleos 3-D para los modelos de células, y el volumen EM del hipocampo de EPFL para los modelos EM). Los detalles de preprocesado (normalización por percentiles 2/98, redimensionado del lado mayor a 1024, padding inferior/derecho con ceros y normalización ImageNet) están en `constants.json` → `preprocessing`.

## Capacidades

- Segmentación 2-D interactiva con prompts de punto y caja sobre imágenes de microscopía.
- Propagación de prompts a través de pilas z y series temporales mediante el banco de memoria de SAM 2 (`memory_encoder` y `memory_attention`).
- Segmentación automática de instancias 2-D y 3-D con el decodificador UniSAM2 y postprocesado basado en flujo (modo "sparse" de micro-sam).
- Salida de máscaras de alta resolución (1024x1024) y puntuaciones de confianza (IoU scores, `object_score_logits`).
- Predicción de distancias dirigidas y contorno para separación de instancias solapadas.
- Ejecución en navegador con `onnxruntime-web` y WebGPU, con grafos separados por etapa para controlar el uso de memoria.
- No dispone de capacidades de texto, tool calling, agentes ni multilingües: es un modelo puramente visual.

## Casos de uso

- Segmentación celular interactiva en el navegador: un investigador carga una imagen de microscopía y hace clic sobre una célula; el modelo devuelve la máscara en 1024x1024 sin enviar datos a un servidor, lo que resulta adecuado para datos clínicos o no publicables.
- Análisis de pilas z en 3-D: el `memory_encoder` y `memory_attention` propagan una máscara semilla a través de los cortes z, permitiendo reconstruir volúmenes celulares con el bloqueo z de UniSAM2 (bloques de 4 cortes con halo de 2).
- Seguimiento de células en series temporales de vídeo: la memoria de SAM 2 con `num_maskmem` = 7 fotogramas mantiene la identidad de la célula entre fotogramas, útil para estudios de migración o división celular.
- Segmentación automática de instancias (AIS): el `unisam2_decoder` genera predicciones de primer plano, distancias dirigidas y contorno que, tras el postprocesado en JS, producen instancias separadas sin intervención manual; en las pruebas del autor produjo 121 objetos con F1@0.5 de 1.0000 frente a micro-sam.
- Integración en aplicaciones web de imagen médica o biológica: al ejecutarse con `onnxruntime-web` y WebGPU, puede incrustarse en visores o cuadernos web sin infraestructura de servidor GPU.
- Validación de pipelines de análisis de imagen: los grafos ONNX permiten comparar resultados con la implementación de referencia de micro-sam en PyTorch, ya que el autor documenta IoU y F1 de fidelidad.
- Prototipado de flujos de anotación asistida: la combinación de prompts de caja y punto con `mask_decoder_single` (salida de máscara única) acelera la creación de conjuntos de datos etiquetados para entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye, en cambio, una tabla de fidelidad frente a PyTorch/micro-sam:

| Variante | Comprobación | Resultado |
|---|---|---|
| fp16 | 4 grafos de vídeo encadenados sobre 8 fotogramas vs PyTorch | peor IoU por fotograma 1.000000, peor error absoluto máximo de logit 4.11e-01 |
| fp16w | 4 grafos de vídeo encadenados sobre 8 fotogramas vs PyTorch | peor IoU por fotograma 1.000000, peor error absoluto máximo de logit 8.89e-02 |
| fp32 | 4 grafos de vídeo encadenados sobre 8 fotogramas vs PyTorch | peor IoU por fotograma 1.000000, peor error absoluto máximo de logit 1.55e-02 |
| fp32 | embedding de imagen vs micro-sam | coseno 1.000000 (feats0 1.000000, feats1 1.000000) |
| fp32 | máscaras 2-D de caja/punto vs micro-sam (8 objetos) | IoU caja media 1.0000 (mín 1.0000), punto media 1.0000 (mín 1.0000) |
| fp32 | automático 2-D (UniSAM2 + postprocesado JS) vs micro-sam AIS | 121 vs 121 objetos, IoU emparejado 0.9999, F1@0.5 1.0000; acuerdo de primer plano 0.999978 |
| fp32 | automático 3-D vs micro-sam AIS | 5 vs 5 objetos, IoU emparejado 0.9999, F1@0.5 1.0000; acuerdo de primer plano 0.999992 |
| fp32 | propagación 3-D de una caja (3 objetos, 8 cortes) vs micro-sam | IoU media 0.9991, mín 0.9984 |
| fp16w | máscaras 2-D de caja/punto vs micro-sam (8 objetos) | IoU caja media 1.0000 (mín 1.0000), punto media 0.9999 (mín 0.9995) |

## Requisitos de hardware

- El encoder de visión es el componente dominante: 813,4 MB en fp32 y 408,5 MB en fp16/fp16w. Los decodificadores y módulos de memoria suman entre 2,7 y 30,9 MB cada uno según precisión.
- En fp16w, la descarga total ronda los 1,9 GB del repo si se incluyen todas las variantes; la ejecución en navegador requiere cargar solo los grafos necesarios.
- No se dispone de cifras de VRAM ni de latencia medidas en la información proporcionada.
- El destino declarado es `onnxruntime-web` con WebGPU, por lo que el hardware objetivo son GPU integradas o dedicadas con soporte WebGPU en el navegador; no se documentan GPU concretas.
- Para despliegue en servidor, los grafos ONNX son compatibles con cualquier runtime ONNX (CPU o GPU), aunque el autor no documenta configuraciones de vLLM, TGI, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Advertencia de ejecución: en `onnxruntime-web` 1.26, toda sesión de `vision_encoder` (en cualquier precisión) debe crearse con `graphOptimizationLevel: 'disabled'`, porque el optimizador rechaza el encoder Hiera de SAM 2 con un error de inferencia de formas (`Inferred=4 Declared=5`); los demás grafos cargan con `'all'`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microsam2-hvit-l-cells-onnx (este) | SAM 2.1 Hiera Large afinado para células, exportado a ONNX | repo 1,9 GB; encoder 408–813 MB | imagen 1024x1024, memoria de 7 fotogramas | MIT | Hugging Face, uso en navegador vía onnxruntime-web |
| `facebook/sam2.1-hiera-large` | SAM 2.1 Hiera Large genérico (modelo base) | no disponible | imagen 1024x1024 | no disponible en la información proporcionada | Hugging Face |
| micro-sam 2.0.2 (implementación de referencia) | Modelo µSAM2 en PyTorch | no disponible | imagen 1024x1024 | no disponible en la información proporcionada | Paquete de software micro-sam |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada; la única comparación documentada es la fidelidad de la exportación ONNX frente a micro-sam en PyTorch, con IoU y F1 cercanos a 1.

## Limitaciones y advertencias

- La variante int8 no está disponible: el encoder cuantizado dinámicamente no superó la puerta de calidad (coseno de feats2 0.9542, IoU de caja media 0.9779 / mín 0.9323, F1@0.5 automático 0.9339, frente a los umbrales coseno >= 0.99, caja media >= 0.97 / mín >= 0.90 y F1 >= 0.95).
- El modelo está afinado específicamente para células en microscopía; su comportamiento fuera de ese dominio no está documentado.
- En `onnxruntime-web` 1.26 el encoder de visión falla con optimización `'basic'` o superior; es obligatorio usar `graphOptimizationLevel: 'disabled'` para ese grafo.
- La propagación debe replicar el comportamiento de micro-sam: pasar `is_mask_from_pts = false` en todos los fotogramas y, antes de propagar hacia atrás desde la semilla, descartar las memorias rastreadas dentro de `num_maskmem` (7) fotogramas de la semilla.
- El banco de memoria, el bloqueo z de UniSAM2 y el postprocesado de instancias se ejecutan en JavaScript, no en los grafos ONNX; una implementación incorrecta de esos pasos degrada los resultados aunque los grafos sean fieles.
- El preprocesado (normalización por percentiles 2/98, redimensionado a 1024, padding y normalización ImageNet) debe seguirse exactamente según `constants.json`; desviaciones alteran las máscaras.
- No se documentan sesgos, riesgos de alucinación (no aplica a un modelo de segmentación) ni restricciones de licencia comercial: la licencia MIT permite uso comercial, pero el modelo base `facebook/sam2.1-hiera-large` tiene su propia licencia que debe verificarse antes de producción.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jax-image-tools/microsam2-hvit-l-cells-onnx
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-large
- Proyecto micro-sam (referencia citada en la model card): no se proporciona URL en la información disponible.
- Paper de SAM 2 / SAM 2.1: no se proporciona URL en la información disponible.
- Repositorio o demo de `jax-image-tools`: no se proporciona URL en la información disponible.
