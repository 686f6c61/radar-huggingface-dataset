# jax-image-tools/microsam2-hvit-l-cells-onnx

## Resumen

`microsam2-hvit-l-cells-onnx` es una exportación a ONNX del modelo µSAM2 `hvit_l_cells` de micro-sam 2.0.2, un SAM 2.1 Hiera `hvit_l` afinado específicamente para segmentación de células en imágenes de microscopía. Lo publica el usuario `jax-image-tools` y está orientado al uso en navegador mediante `onnxruntime-web`, con soporte para el backend WebGPU.

El paquete cubre tres flujos de trabajo: segmentación interactiva 2-D con puntos y cajas, propagación de prompts a lo largo de pilas z y series temporales con el banco de memoria de SAM 2, y segmentación automática de instancias mediante el decodificador UniSAM2 de micro-sam. Se distribuye en tres precisiones (fp32, fp16 y fp16w) y en grafos separados (codificador visual, decodificadores de máscara, atención y codificador de memoria, y decodificador UniSAM2).

Es relevante porque permite ejecutar en el navegador un pipeline de segmentación de células de microscopía con fidelidad verificada frente a PyTorch (IoU por fotograma de 1.000000 en las comprobaciones publicadas) sin depender de servidores ni GPUs dedicadas. El repositorio ocupa 2,0 GB e incluye una verificación explícita de una cuantización int8 dinámica que fue descartada por no superar el umbral de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 Hiera large (`hvit_l`) con decodificador UniSAM2 de micro-sam sobre pilas de memoria; exportado a grafos ONNX |
| Parametros totales | no disponible (el repositorio indica 2,0 GB de tamaño) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen fija `1x3x1024x1024`; pila z procesada en bloques de 4 cortes con halo de 2) |
| Tipos de cuantizacion | fp32, fp16 y fp16w (almacenamiento de pesos en fp16 con aritmética fp32); se probó int8 dinámico y se descartó |
| Idiomas soportados | no aplica (modelo de visión; no consume texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafos separados por componente) |

Grafos incluidos y tamaños:

| Grafo | fp32 | fp16 | fp16w |
|---|---|---|---|
| `vision_encoder` | 813,4 MB | 408,5 MB | 408,0 MB |
| `mask_decoder` | 17,0 MB | 8,7 MB | 8,7 MB |
| `mask_decoder_single` | 17,0 MB | 8,7 MB | 8,7 MB |
| `memory_attention` | 30,9 MB | 15,7 MB | 15,6 MB |
| `memory_encoder` | 5,3 MB | 2,7 MB | 2,7 MB |
| `unisam2_decoder` | 24,6 MB | no disponible | 12,4 MB |

## Arquitectura y entrenamiento

El modelo base es `facebook/sam2.1-hiera-large`, un ViT jerárquico Hiera con atención en ventanas y memoria temporal, afinado posteriormente por el proyecto micro-sam (versión 2.0.2) como `hvit_l_cells` para segmentación de células. La exportación mantiene la estructura de SAM 2 pero separa el pipeline en grafos independientes: `vision_encoder` (píxeles a mapas de características `feats0` 32×256×256, `feats1` 64×128×128 y `feats2` 256×64×64 más embeddings posicionales), `mask_decoder` y `mask_decoder_single` (vectores de prompt de puntos, etiquetas y cajas a máscaras de 256×256 y 1024×1024 con puntuaciones IoU y logits de puntuación de objeto), `memory_encoder` y `memory_attention` (banco de memoria temporal de SAM 2) y `unisam2_decoder` (decodificador de micro-sam que predice primer plano, distancias dirigidas `dz`, `dy`, `dx` y frontera).

En `unisam2_decoder` las capas Conv3d se exportan como Conv2d sobre los cortes; el tensor mayor para un bloque de 8 cortes ocupa 1,25 GiB, lo que obliga a usar WebGPU en el navegador (el backend WASM se queda sin memoria). El bloqueo en z (bloques de 4 cortes con halo de 2), el banco de memoria y el postprocesado de instancias se ejecutan en JavaScript, con los parámetros por defecto documentados en `constants.json`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. La materia prima experimental mencionada en las pruebas son LIVECell, núcleos 3-D y el volumen EM del hipocampo EPFL. La innovación técnica destacable es la verificación de fidelidad frente a PyTorch y el diseño para ejecución web: fp16w (pesos fp16, aritmética fp32) es la opción recomendada en WebGPU, y el codificador visual requiere `graphOptimizationLevel: 'disabled'` en onnxruntime-web 1.26 por un error de inferencia de formas en el optimizador.

## Capacidades

- Segmentación interactiva 2-D con prompts de puntos, cajas y etiquetas (1 positivo, 0 negativo, 2/3 esquinas de caja, -1 relleno).
- Propagación de prompts a través de pilas z y series temporales mediante el banco de memoria de SAM 2 (`memory_encoder` y `memory_attention`).
- Segmentación automática de instancias 2-D y 3-D con el decodificador UniSAM2 y postprocesado basado en flujo (modo "sparse" de micro-sam).
- Predicción de distancias dirigidas en z, y y x, útil para separación de instancias y reconstrucción 3-D.
- Ejecución en navegador con `onnxruntime-web`, con backend WebGPU obligatorio para el decodificador UniSAM2.
- Preprocesado y postprocesado documentados de forma explícita (`constants.json`), reproducibles sin PyTorch.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo exclusivamente de visión.

## Casos de uso

- Anotación interactiva en navegador para investigación biomédica: un investigador abre una imagen de microscopía en una aplicación web, hace clic en una célula y obtiene la máscara sin instalar Python ni CUDA, gracias a los grafos ONNX y a `onnxruntime-web` con WebGPU.
- Segmentación automática de células en placas de microscopía: el decodificador UniSAM2 predice primer plano, distancias y frontera en un solo paso; con el postprocesado "sparse" documentado se obtienen instancias sin intervención manual.
- Seguimiento de células en series temporales de microscopía en vivo: el banco de memoria de SAM 2 propaga la máscara seed fotograma a fotograma; la guía indica pasar `is_mask_from_pts = false` y descartar las memorias dentro de `num_maskmem` (7) fotogramas al propagar hacia atrás.
- Reconstrucción y segmentación 3-D de pilas z: el bloqueo en z de 4 cortes con halo de 2 y las distancias dirigidas permiten separar núcleos solapados en volumen, con postprocesado 3-D (`min_size` 500, `density_threshold` 80,0).
- Punto de entrada educativo o de demostración en un blog de microscopía computacional: el repositorio incluye las comprobaciones numéricas frente a PyTorch (IoU, F1, acuerdo de primer plano) para que un tercero pueda reproducir la validación en CPU con numpy y onnxruntime.
- Integración en visores de imágenes científicas basados en web (por ejemplo, visores de OME-Zarr o de imágenes de laboratorio): el módulo JS de memoria y z-blocking es portable y no requiere backend adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K: el modelo no es de lenguaje. La model card sí publica comprobaciones de fidelidad frente a PyTorch y micro-sam 2.0.2:

| Variante | Comprobación | Resultado |
|---|---|---|
| fp16 | 4 grafos de vídeo encadenados sobre 8 fotogramas vs HF PyTorch | peor IoU por fotograma 1,000000; peor error máx. abs. de logit 4,11e-01 |
| fp16w | 4 grafos de vídeo encadenados sobre 8 fotogramas vs HF PyTorch | peor IoU por fotograma 1,000000; peor error máx. abs. de logit 8,89e-02 |
| fp32 | 4 grafos de vídeo encadenados sobre 8 fotogramas vs HF PyTorch | peor IoU por fotograma 1,000000; peor error máx. abs. de logit 1,55e-02 |
| fp32 | embedding de imagen vs micro-sam | coseno 1,000000 (`feats0` y `feats1` a 1,000000) |
| fp32 | máscaras 2-D por caja y punto vs micro-sam (8 objetos) | IoU caja media 1,0000 (mín. 1,0000); punto media 1,0000 (mín. 1,0000) |
| fp32 | automático 2-D (UniSAM2 + postprocesado equivalente en JS) vs micro-sam AIS | 121 vs 121 objetos, IoU emparejada 0,9999, F1@0.5 1,0000; acuerdo de primer plano 0,999978 |
| fp32 | automático 2-D con el postprocesado propio de micro-sam sobre la predicción ONNX | IoU emparejada 0,9999, F1@0.5 1,0000 |
| fp32 | automático 3-D (UniSAM2 + postprocesado equivalente en JS) vs micro-sam AIS | 5 vs 5 objetos, IoU emparejada 0,9999, F1@0.5 1,0000; acuerdo de primer plano 0,999992 |

Además, la cuantización int8 dinámica se descartó explícitamente: coseno de `feats2` de 0,9542, IoU de caja media 0,9779 (mín. 0,9323) y F1 automático a 0,5 de 0,9339, por debajo de los umbrales de admisión (coseno >= 0,99, caja media >= 0,97 y mín. >= 0,90, F1 >= 0,95). No se han publicado métricas de latencia ni de throughput.

## Requisitos de hardware

- El codificador visual en fp32 ocupa 813,4 MB de pesos y el decodificador UniSAM2 en fp32, 24,6 MB; con fp16w el codificador baja a 408,0 MB. El pico de memoria en el decodificador UniSAM2 para un bloque de 8 cortes es de 1,25 GiB, lo que exige WebGPU.
- En WASM (CPU del navegador) un bloque de 8 cortes del decodificador UniSAM2 agota la memoria; el resto de grafos pueden ejecutarse en WASM.
- GPU de consumo: el tamaño de los pesos sugiere que encaja en GPUs con 2-4 GB de VRAM en fp16w; los datos concretos de VRAM y de GPUs verificadas no están publicados en la información disponible.
- GPU de centro de datos (A100, H100) no son necesarias para la ruta del navegador, pero pueden usarse en otras configuraciones de onnxruntime; no hay datos publicados al respecto.
- Opciones de despliegue: `onnxruntime-web` con WebGPU (requerido para `unisam2_decoder`) y WASM para el resto; ONNX Runtime nativo con numpy para la implementación de referencia.
- Ajuste importante: en `onnxruntime-web` 1.26, todas las sesiones de `vision_encoder` deben crearse con `graphOptimizationLevel: 'disabled'`, por un error de inferencia de formas (`Inferred=4 Declared=5`) en el optimizador de la Hierarchical Encoder.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Base / origen | Formato | Licencia | Contexto / entrada | Disponibilidad |
|---|---|---|---|---|---|
| `microsam2-hvit-l-cells-onnx` (este) | micro-sam 2.0.2 sobre SAM 2.1 Hiera large | ONNX, fp32 / fp16 / fp16w | MIT | imagen `1x3x1024x1024`, pila z en bloques de 4 con halo 2 | Hugging Face (0 descargas, 0 likes) |
| `facebook/sam2.1-hiera-large` | SAM 2.1 original, sin finetuning en células | PyTorch (checkpoint original) | no disponible en la información proporcionada | imagen `1024x1024` | Hugging Face, ampliamente usado |
| micro-sam 2.0.2 (modelo `hvit_l_cells`) | Origen de la exportación; pipeline Python | PyTorch | MIT según la exportación | imagen 2-D y pilas 3-D | Repositorio del proyecto micro-sam |
| Otros modelos de segmentación de células (Cellpose, StarDist) | Familias distintas | PyTorch / ONNX | no disponible | 2-D y 3-D | no disponible en la información proporcionada |

La comparativa con modelos específicos de segmentación celular no está documentada en la información disponible; los datos de la fila de `facebook/sam2.1-hiera-large` y de micro-sam son los únicos respaldados por el repositorio.

## Limitaciones y advertencias

- El modelo está afinado para células y núcleos en imágenes de microscopía; no es un modelo general de segmentación de objetos ni de imágenes naturales.
- No admite texto, tool calling ni capacidades de lenguaje; cualquier integración conversacional debe ser externa.
- El decodificador UniSAM2 no funciona en WASM con bloques de 8 cortes (se queda sin memoria) y requiere WebGPU; además, onnxruntime-web no dispone de kernel Conv3d utilizable y devuelve resultados erróneos por encima de 2 GiB de tensor.
- En `onnxruntime-web` 1.26 el codificador visual falla con `graphOptimizationLevel` en `'basic'` o superior; hay que usar `'disabled'`.
- La cuantización int8 dinámica no cumple los umbrales de calidad establecidos; no se debe usar en producción.
- La versión fp16 tiene un error máximo absoluto de logit de 4,11e-01 frente a PyTorch, mayor que fp16w (8,89e-02) y fp32 (1,55e-02); para máxima fidelidad, usar fp32 en CPU o fp16w en WebGPU.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `facebook/sam2.1-hiera-large` puede tener condiciones adicionales que no se detallan en la información disponible; conviene verificarlo antes de un despliegue comercial.
- No hay datos publicados sobre sesgos, dominios de imagen fuera de microscopía (por ejemplo, tinción, resolución o modalidades distintas a LIVECell y EM) ni sobre comportamiento con imágenes fuera de distribución.
- El repositorio tiene 0 descargas y 0 likes y se creó el 16 de diciembre de 2026; no hay evidencia de adopción ni de soporte continuado.
- El proceso de propagación tiene reglas específicas que hay que respetar (por ejemplo, `is_mask_from_pts = false` y descartar las memorias dentro de 7 fotogramas al propagar hacia atrás); no seguirlas produce resultados distintos a micro-sam.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jax-image-tools/microsam2-hvit-l-cells-onnx
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-large
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código ni demos adicionales del proyecto micro-sam o de `jax-image-tools`.
