# jax-image-tools/microsam2-hvit-b-cells-onnx

## Resumen

`microsam2-hvit-b-cells-onnx` es una exportación a ONNX del modelo µSAM2 `hvit_b_cells` de micro-sam 2.0.2, un SAM 2.1 con backbone Hiera `hvit_b` afinado específicamente para segmentación de células en imágenes de microscopía. Lo publica el usuario `jax-image-tools` con licencia MIT y está pensado para ejecutarse íntegramente en el navegador mediante `onnxruntime-web` con backend WebGPU, lo que permite segmentación interactiva 2-D, propagación de prompts a través de stacks z y series temporales, y segmentación automática de instancias con el decoder UniSAM2 de micro-sam.

El repositorio pesa 0,6 GB e incluye grafos separados para el codificador de visión, los decodificadores de máscara, la atención y codificación de memoria y el decoder UniSAM2, en variantes fp32 y fp16w (almacenamiento de pesos en fp16 con aritmética fp32). La relevancia actual radica en que traslada un pipeline de segmentación microscópica de nivel investigación a un entorno web sin servidor, con fidelidad verificada frente a PyTorch (IoU por frame de hasta 0,999398 en fp16w y 1,000000 en fp32).

No es un modelo de lenguaje: no genera texto ni tiene parámetros de contexto conversacional. Su "contexto" es espacial (ventana de 1024×1024 píxeles) y temporal (banco de memoria de 7 frames).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 con backbone Hiera `hvit_b` (vision transformer jerárquico), exportado a grafos ONNX separados |
| Parametros totales | no disponible (el repo ocupa 0,6 GB en pesos fp32/fp16w) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen 1024×1024 píxeles, banco de memoria de 7 frames (`num_maskmem`) |
| Tipos de cuantizacion | fp32 y fp16w (pesos fp16, aritmética fp32); la variante fp16 pura no se publicó por fallar el gate de fidelidad |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafos `.onnx` con sufijo `.fp16w` opcional) |

## Arquitectura y entrenamiento

El modelo deriva de `facebook/sam2.1-hiera-base-plus`, un SAM 2.1 con codificador de imagen Hiera. micro-sam lo afina para células y lo dota de un decoder UniSAM2 que predice cinco canales por vóxel: foreground, distancias dirigidas `dz`, `dy`, `dx` y boundary. La exportación divide el pipeline en grafos independientes: `vision_encoder` (pixel_values 1×3×1024×1024 a features multiescala), `mask_decoder` y `mask_decoder_single` (prompts de punto y caja a máscaras e IoU), `memory_encoder` y `memory_attention` (propagación temporal), y `unisam2_decoder` (features 1×256×Z×64×64 a predicción 1×5×Z×1024×1024).

El entrenamiento original de micro-sam 2.0.2 no se detalla en la información disponible (número de tokens, composición del dataset, RLHF/DPO no aplican a un modelo de segmentación). Sí se documenta el pipeline de inferencia: normalización por percentiles 2/98, redimensionado del lado mayor a 1024, padding inferior/derecho a cero y normalización ImageNet; el banco de memoria, el z-blocking de UniSAM2 (bloques de 4 cortes con halo de 2) y el postprocesado de instancias basado en flujo se ejecutan en JavaScript. La fidelidad se validó contra micro-sam 2.0.2 en LIVECell y núcleos 3-D para los modelos de células, y en el volumen EM del hipocampo de EPFL para los de EM.

## Capacidades

- Segmentación interactiva 2-D a partir de puntos positivos/negativos y cajas (etiquetas 1, 0, 2/3 y -1 para padding).
- Segmentación automática de instancias (AIS) 2-D y 3-D mediante el decoder UniSAM2 y postprocesado de flujo.
- Propagación de prompts a través de stacks z y series temporales con banco de memoria de 7 frames.
- Generación de máscaras de alta resolución (1024×1024) y puntuaciones de IoU por máscara.
- Predicción de distancias dirigidas y mapas de frontera para separar instancias adyacentes.
- Ejecución en navegador con `onnxruntime-web` y WebGPU, sin servidor.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Anotación interactiva en el navegador: un investigador carga una imagen de microscopía y hace clic en una célula; el modelo devuelve la máscara en el cliente gracias a los grafos ONNX y WebGPU, sin subir datos a un servidor.
- Segmentación automática de colonias celulares en placas de cultivo: el pipeline UniSAM2 con postprocesado de flujo separa instancias adyacentes usando los umbrales 2-D por defecto (`foreground_threshold` 0,4, `min_size` 50).
- Seguimiento de células en time-lapse: la propagación con `memory_encoder` y `memory_attention` mantiene la identidad de cada objeto a lo largo de frames, útil para análisis de migración o división.
- Segmentación 3-D de núcleos en stacks confocales: el z-blocking de bloques de 4 cortes con halo de 2 y los umbrales 3-D (`foreground_threshold` 0,5, `min_size` 200) permiten reconstruir volúmenes sin infraestructura GPU dedicada.
- Herramienta educativa o demo web: al pesar 0,6 GB y ejecutarse en WebGPU, se puede integrar en una aplicación estática para enseñar segmentación de células sin backend.
- Preprocesado en pipelines de análisis de imagen: las máscaras y mapas de distancia dirigida alimentan recuento celular, morfometría o medición de densidad en herramientas de análisis posteriores.
- Validación cruzada de anotaciones: comparar las máscaras automáticas con anotaciones manuales usando las puntuaciones de IoU que devuelve el decoder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente comprobaciones de fidelidad frente a micro-sam 2.0.2:

| Variante | Comprobación | Resultado |
|---|---|---|
| fp16w | 4 grafos de vídeo encadenados sobre 8 frames vs PyTorch | peor IoU por frame 0,999398; peor error absoluto de logit 7,26e-01 |
| fp32 | 4 grafos de vídeo encadenados sobre 8 frames vs PyTorch | peor IoU por frame 1,000000; peor error absoluto de logit 1,53e-02 |
| fp32 | embedding de imagen vs micro-sam | coseno 1,000000 |
| fp32 | máscaras 2-D por caja/punto vs micro-sam (8 objetos) | IoU caja media 1,0000; punto media 0,9389 (mín. 0,5114) |
| fp32 | AIS 2-D vs micro-sam | 118 vs 118 objetos, IoU emparejada 1,0000, F1@0,5 1,0000 |
| fp32 | AIS 3-D vs micro-sam | 6 vs 6 objetos, IoU emparejada 0,9999, F1@0,5 1,0000 |
| fp32 | propagación 3-D de caja (3 objetos, 8 cortes) | IoU media 0,9992 (mín. 0,9982) |
| fp16w | AIS 2-D vs micro-sam | 118 vs 118 objetos, IoU emparejada 0,9999, F1@0,5 1,0000 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 0,6 GB y el grafo mayor (`vision_encoder.fp16w.onnx`) pesa 133 MB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con WebGPU para el modo navegador; en servidor, GPU con soporte ONNX Runtime (no se especifican modelos concretos).
- Cabe en GPU de consumo: sí, dado el tamaño reducido de los grafos.
- Opciones de despliegue: `onnxruntime-web` con WebGPU (objetivo principal), ONNX Runtime en CPU o GPU, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles. La model card advierte que el backend CPU de onnxruntime calcula grafos fp16 en fp32, por lo que fp16w solo aporta ventaja real en WebGPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microsam2-hvit-b-cells-onnx | no disponible (repo 0,6 GB) | imagen 1024×1024, memoria 7 frames | fidelidad ~1,0 IoU vs micro-sam 2.0.2 | MIT | ONNX en Hugging Face |
| facebook/sam2.1-hiera-base-plus | no disponible | imagen 1024×1024, memoria temporal | referencia base de SAM 2.1 | no disponible en la información | Hugging Face |
| micro-sam 2.0.2 (PyTorch) | no disponible | imagen 1024×1024, memoria 7 frames | referencia de fidelidad de esta exportación | no disponible en la información | paquete Python |

## Limitaciones y advertencias

- Un prompt de un solo punto puede elegir una máscara distinta a la de micro-sam aunque las cajas coincidan exactamente: SAM 2 predice tres máscaras y aplica un umbral de estabilidad de 0,98, por lo que un objeto justo en ese umbral puede cambiar por diferencias de redondeo. No es un defecto de exportación.
- La variante fp16 pura no se publicó porque falló el gate de fidelidad (peor IoU por frame por debajo de 0,99 en los grafos de vídeo).
- En CPU, onnxruntime calcula grafos fp16 en fp32; el beneficio de fp16w solo se materializa en WebGPU.
- El banco de memoria, el z-blocking y el postprocesado se implementan en JavaScript; una implementación incorrecta degrada los resultados aunque los grafos ONNX sean fieles.
- Para propagar hacia atrás desde el frame semilla hay que descartar las memorias dentro de `num_maskmem` (7) frames de la semilla.
- Es un modelo de visión especializado en microscopía celular; no sirve para tareas de lenguaje, agentes ni razonamiento textual.
- No se documentan sesgos ni riesgos de alucinación en el sentido de modelos generativos; el riesgo principal es de segmentación errónea en imágenes fuera de dominio.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base `facebook/sam2.1-hiera-base-plus` y de micro-sam.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jax-image-tools/microsam2-hvit-b-cells-onnx
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-base-plus
- Proyecto micro-sam: no disponible en la información proporcionada
- Paper de SAM 2: no disponible en la información proporcionada
