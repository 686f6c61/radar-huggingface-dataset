# jax-image-tools/microsam2-hvit-s-em-mito-onnx

## Resumen

`jax-image-tools/microsam2-hvit-s-em-mito-onnx` es una exportación a ONNX de µSAM2 `hvit_s_em_mito`, un modelo de la familia micro-sam 2.0.2 basado en SAM 2.1 Hiera `hvit_s` y ajustado específicamente para segmentación de mitocondrias en imágenes de microscopía electrónica (EM). Lo publica el usuario `jax-image-tools` con licencia MIT y está orientado al uso en navegador mediante `onnxruntime-web` (WebGPU o WASM).

El modelo resuelve tres tareas: segmentación interactiva 2-D con cajas o puntos, propagación de prompts a través de z-stacks y series temporales, y segmentación automática de instancias con el decoder UniSAM2 de micro-sam. La relevancia práctica está en que ofrece el pipeline completo (encoder, decoders, memoria y cabeza UniSAM2) dividido en grafos ONNX con precisiones fp32, fp16 y fp16w, lo que permite ejecutar segmentación de volúmenes EM directamente en cliente sin servidor.

La arquitectura subyacente es la de SAM 2.1 con encoder Hiera small (`hvit_s`) y los grafos auxiliares de memoria de SAM 2 (memory encoder y memory attention) más el decoder UniSAM2 de 5 canales (foreground, distancias dirigidas dz/dy/dx y boundary). El repo pesa unos 0,6 GB y el mayor grafo individual (vision_encoder fp32) ocupa 131,7 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 Hiera small (vision encoder) + mask decoder + memory encoder/attention + UniSAM2 decoder |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión/segmentación; ventana de memoria limitada por `num_maskmem = 7` fotogramas) |
| Tipos de cuantizacion | fp32, fp16 (aritmética fp16), fp16w (pesos fp16 con aritmética fp32), int8 solo-pesos en el vision encoder (uint8 con escalas por canal, atención y normalización en fp32) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafos separados: vision_encoder, mask_decoder, mask_decoder_single, memory_attention, memory_encoder, unisam2_decoder) |
| Modelo base | facebook/sam2.1-hiera-small |
| Pipeline | mask-generation |
| Tamaño del repositorio | ~0,6 GB |
| Entrada del vision encoder | pixel_values (1, 3, 1024, 1024) |
| Resolución de máscaras | pred_masks 256×256, high_res_masks 1024×1024 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de micro-sam 2.0.2 sobre `facebook/sam2.1-hiera-small`, especializado en mitocondrias en microscopía electrónica. El vision encoder es una Hiera small que produce tres mapas de características (feats0 32×256×256, feats1 64×128×128 y feats2 256×64×64) junto con embeddings posicionales. El mask decoder consume esos mapas más puntos/cajas etiquetados (1 positivo, 0 negativo, 2/3 esquinas de caja, -1 padding) y devuelve máscaras de baja y alta resolución, IoU scores, object pointer y object score logits.

Para propagación en vídeo o z-stacks se usan el memory encoder (que convierte feats2, la máscara de alta resolución y los logits en tokens de memoria de forma (4096, 1, 64)) y el memory attention (que condiciona las características actuales con memoria espacial y de puntero). El banco de memoria se gestiona en JavaScript, con `num_maskmem = 7`. La segmentación automática de instancias usa `unisam2_decoder`, que recibe características (1, 256, Z, 64, 64) y predice 5 canales (foreground, dz, dy, dx y boundary); sus capas Conv3d se exportaron como Conv2d sobre los slices, con bloques de 4 slices y halo de 2.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO (no aplica en un modelo de segmentación supervisada). El proceso de exportación y validación frente a PyTorch de micro-sam 2.0.2 es explícito: en fp32 se obtuvo IoU 1.0000 en cajas y puntos sobre 8 objetos, coincidencia exacta 8 vs 8 objetos en segmentación automática 2-D (F1@0.5 1.0000) y acuerdo de foreground de 0,999989; en fp16 el peor IoU por fotograma en 8 frames encadenados fue 0,998785; en fp16w, 1.000000.

## Capacidades

- Segmentación interactiva 2-D con puntos y cajas mediante `mask_decoder` y `mask_decoder_single`.
- Propagación de prompts sobre z-stacks y series temporales con `memory_encoder` y `memory_attention`.
- Segmentación automática de instancias (AIS) 2-D mediante `unisam2_decoder` y post-procesado en JavaScript con el modo "sparse" basado en flujo de micro-sam.
- Predicción de distancias dirigidas (dz, dy, dx) y mapas de frontera, útiles para separar instancias adyacentes en 3-D.
- Ejecución en navegador con `onnxruntime-web` (WebGPU o WASM) sin backend Python.
- Normalización de preprocesado incluida en `constants.json`: percentiles 2/98, resize del lado largo a 1024, padding inferior/derecho y normalización ImageNet.
- Etiquetado de prompts con convenciones fijas: 1 positivo, 0 negativo, 2/3 esquinas de caja, -1 padding.
- Sin capacidades de texto, tool calling, agentes ni multilingües: es un modelo puramente visual de segmentación.

## Casos de uso

- Análisis de volúmenes de microscopía electrónica en el navegador: el pipeline completo en ONNX permite segmentar mitocondrias en un z-stack EM sin GPU servidor, usando WebGPU para el decoder UniSAM2 y los grafos de memoria.
- Anotación interactiva asistida: un investigador marca un punto o caja sobre una mitocondria y el modelo devuelve la máscara 1024×1024, acelerando la generación de ground truth para nuevos datasets.
- Propagación de anotaciones en series temporales: dada una máscara semilla en el primer fotograma, el banco de memoria (7 fotogramas) mantiene el seguimiento de la mitocondria a lo largo del tiempo con `memory_encoder` y `memory_attention`.
- Segmentación automática de instancias en 2-D: con `unisam2_decoder` y el post-procesado "sparse" (umbral foreground 0,3, densidad 60, tamaño mínimo 500, sigma 1,0, 100 iteraciones, dt 2,0) se obtienen instancias separadas sin intervención manual.
- Integración en visores web de datos científicos: al estar exportado para `onnxruntime-web` con grafos de 34-132 MB, se puede embeber en una aplicación web para previsualizar y segmentar cortes EM sin subir los datos a un servidor.
- Segmentación 3-D por bloques: el z-blocking documentado (bloques de 4 slices con halo de 2) permite procesar volúmenes grandes por partes, con la cabeza UniSAM2 ejecutándose en WebGPU (un bloque de 8 slices ocupa 1,25 GiB de tensor máximo).
- Generación de datasets para entrenamiento: las máscaras y los mapas de distancia dirigida (dz, dy, dx) y de frontera sirven como pseudoetiquetas para entrenar modelos de segmentación de mitocondrias más ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión estándar (MMLU, HumanEval, etc.) en la información disponible; el modelo es de segmentación de imagen, no de texto. La model card publica comprobaciones de fidelidad frente a PyTorch de micro-sam 2.0.2:

| Variante | Comprobación | Resultado |
|---|---|---|
| fp16 | 4 grafos de vídeo encadenados sobre 8 fotogramas vs HF PyTorch | peor IoU por fotograma 0,998785; peor error máximo absoluto de logit 4,04e-01 |
| fp16w | 4 grafos de vídeo encadenados sobre 8 fotogramas vs HF PyTorch | peor IoU por fotograma 1,000000; peor error máximo absoluto de logit 2,84e-02 |
| fp32 | 4 grafos de vídeo encadenados sobre 8 fotogramas vs HF PyTorch | peor IoU por fotograma 1,000000; peor error máximo absoluto de logit 1,48e-02 |
| fp32 | embedding de imagen vs micro-sam | coseno 1,000000 (feats0 1,000000, feats1 1,000000) |
| fp32 | máscaras 2-D por caja y por punto vs micro-sam (8 objetos) | IoU medio caja 1,0000 (mín. 1,0000); punto medio 1,0000 (mín. 1,0000) |
| fp32 | segmentación automática 2-D (UniSAM2 + post-procesado JS) vs micro-sam AIS | 8 vs 8 objetos, IoU emparejado 1,0000, F1@0.5 1,0000; acuerdo de foreground 0,999989 |

Datos validados sobre muestras de LIVECell / núcleo 3-D (modelos de células) y el volumen EM del hipocampo de EPFL (modelos EM), en CPU.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia de tamaño, los grafos individuales van de 2,7 MB (memory_encoder fp16w) a 131,7 MB (vision_encoder fp32); el vision encoder int8 son 34,4 MB. El tensor más grande de `unisam2_decoder` para un bloque de 8 slices es de 1,25 GiB, lo que condiciona la memoria necesaria en WebGPU.
- GPU recomendadas: no hay lista oficial en la información disponible. El soporte oficial es `onnxruntime-web` con WebGPU o WASM, por lo que basta una GPU con WebGPU habilitado o CPU con WASM.
- Cabe en GPU de consumo: sí, al ejecutarse en navegador con WebGPU; la cabeza UniSAM2 debe correr en WebGPU porque en WASM un bloque de 8 slices agota la memoria.
- Opciones de despliegue: `onnxruntime-web` (WebGPU y WASM) es la vía documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible. La model card solo indica que la variante int8 del vision encoder no es más rápida que fp32 en WASM y que solo funciona en WASM (el EP WebGPU de onnxruntime-web no tiene matmul int8).
- Nota de integración: en onnxruntime-web 1.26 las sesiones del vision_encoder deben crearse con `graphOptimizationLevel: 'disabled'`, porque con 'basic' o superior el optimizador falla con un error de inferencia de formas (`Inferred=4 Declared=5`). Los demás grafos cargan a 'all'.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microsam2-hvit-s-em-mito-onnx (este) | SAM 2.1 Hiera small fine-tune EM mito, ONNX | no disponible (base hvit_s) | ventana de memoria 7 fotogramas, entrada 1024×1024 | MIT | ONNX en HF |
| micro-sam 2.0.2 `hvit_s_em_mito` original | SAM 2.1 Hiera small fine-tune EM mito | no disponible | 7 fotogramas de memoria, entrada 1024×1024 | según micro-sam (no confirmada en la información disponible) | PyTorch / repo micro-sam |
| facebook/sam2.1-hiera-small | SAM 2.1 Hiera small generalista | no disponible | 7 fotogramas de memoria, entrada 1024×1024 | según SAM 2 (no confirmada en la información disponible) | HF / PyTorch |
| Segment Anything (SAM v1) Hiera small | SAM v1 generalista de imagen | no disponible | solo imagen, sin memoria temporal | Apache 2.0 (según SAM original; no confirmado en la información disponible) | ONNX/PyTorch |

La comparación cuantitativa de rendimiento entre estos modelos no está disponible en la información proporcionada. La principal ventaja frente al original es el formato ONNX multiplataforma y el empaquetado en precisiones ligeras (int8 de 34,4 MB, fp16w de 66,3 MB) para WebGPU/WASM.

## Limitaciones y advertencias

- Modelo especializado en mitocondrias en microscopía electrónica: su rendimiento fuera de ese dominio (otras estructuras, microscopía óptica, imágenes naturales) no está documentado y puede degradarse significativamente.
- Licencia MIT en esta exportación, pero la licencia del modelo base SAM 2.1 y de micro-sam no se confirma en la información disponible; conviene verificar antes de uso comercial.
- La variante `vision_encoder.int8.onnx` solo funciona en el backend WASM (CPU) de onnxruntime-web; el EP WebGPU no soporta matmul int8. Además, no es más rápida que fp32 en WASM.
- Con onnxruntime-web 1.26 el vision encoder debe cargarse con `graphOptimizationLevel: 'disabled'`; otros niveles fallan con un error de inferencia de formas.
- `unisam2_decoder` requiere WebGPU en la práctica: en WASM un bloque de 8 slices agota la memoria, y WebGPU devuelve resultados corruptos con tensores superiores a 2 GiB.
- Para replicar el comportamiento de micro-sam hay que pasar `is_mask_from_pts = false` en todos los fotogramas y, al propagar hacia atrás desde la semilla, descartar las memorias rastreadas dentro de los `num_maskmem = 7` fotogramas previos a la semilla.
- Riesgo de deriva en propagaciones largas: la memoria se limita a 7 fotogramas y las condiciones de contaminación de la memoria no están cuantificadas en la documentación.
- El repo no publica métricas de calidad sobre datasets externos al utilizado para validación (LIVECell, núcleo 3-D, EPFL hippocampus), por lo que la generalización a otros microscopios o protocolos de tinción no está garantizada.
- La variante fp16 muestra un error máximo absoluto de logit de 4,04e-01 frente a PyTorch, notablemente mayor que fp16w (2,84e-02) y fp32 (1,48e-02); la propia model card recomienda fp16w como opción segura en WebGPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jax-image-tools/microsam2-hvit-s-em-mito-onnx
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-small
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios ni demos adicionales.
