# jax-image-tools/microsam2-hvit-t-cells-onnx

## Resumen
`jax-image-tools/microsam2-hvit-t-cells-onnx` es una exportación a ONNX del modelo µSAM2 `hvit_t_cells` de micro-sam 2.0.2, un SAM 2.1 Hiera `hvit_t` ajustado finamente para segmentación de células. Lo publica el usuario `jax-image-tools` y está pensado para su uso en el navegador mediante `onnxruntime-web` con los backends WebGPU y WASM. El pipeline declarado es `mask-generation` y el repositorio ocupa 0,5 GB con todos sus grafos.

El modelo resuelve las tareas típicas de segmentación interactiva 2-D, propagación de máscaras a través de pilas z y series temporales, y segmentación automática de instancias mediante el decodificador UniSAM2 de micro-sam. Su relevancia radica en que permite ejecutar sin servidor un segmentador de células derivado de SAM 2.1 directamente en el navegador, con una batería de variantes de precisión (fp32, fp16, fp16w e int8 solo para pesos) para adaptar el equilibrio entre tamaño de descarga y rendimiento en WebGPU o WASM.

No se dispone de datos públicos de descargas ni de interacciones (0 descargas, 0 likes en el momento de los datos) ni de ficha de idiomas; la licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 Hiera (`hvit_t`, Hierarchical Transformer) con decodificador de máscaras y módulos de memoria de vídeo; decodificador UniSAM2 para segmentación automática |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; contexto de imagen 1024x1024 píxeles de entrada) |
| Tipos de cuantizacion | fp32, fp16, fp16w (pesos fp16 con aritmética fp32) e int8 solo en pesos (uint8 con escalas por canal, solo codificador de visión, solo WASM) |
| Idiomas soportados | no disponible (modelo de visión, no textual) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafo plano; el conjunto completo ocupa 0,5 GB) |

Detalle de grafos y tamaños:

| Grafo | Variantes | Tamano |
|---|---|---|
| `vision_encoder` | fp32 / fp16 / fp16w / int8 | 104,5 / 52,7 / 52,6 / 27,2 MB |
| `mask_decoder` | fp32 / fp16 / fp16w | 17,0 / 8,7 / 8,7 MB |
| `mask_decoder_single` | fp32 / fp16 / fp16w | 17,0 / 8,7 / 8,7 MB |
| `memory_attention` | fp32 / fp16 / fp16w | 30,9 / 15,7 / 15,6 MB |
| `memory_encoder` | fp32 / fp16 / fp16w | 5,3 / 2,7 / 2,7 MB |
| `unisam2_decoder` | fp32 / fp16w | 24,6 / 12,4 MB |

## Arquitectura y entrenamiento
El modelo deriva de `facebook/sam2.1-hiera-tiny`, un SAM 2.1 con backbone Hiera de tres niveles de características (`feats0` 32x256x256, `feats1` 64x128x128, `feats2` 256x64x64). La exportación mantiene la estructura del pipeline SAM 2.1: codificador de visión, `mask_decoder` (en dos variantes, una de múltiples salidas y otra de máscara única), `memory_encoder` y `memory_attention` para propagación de memoria a lo largo de fotogramas o cortes. Además añade `unisam2_decoder`, la cabeza de segmentación automática de micro-sam, que predice cinco canales por corte (foreground, distancia dirigida dz/dy/dx y frontera).

En el lado técnico, el exportador convierte las capas Conv3d del decodificador UniSAM2 en Conv2d sobre cortes, porque onnxruntime-web no tiene un kernel Conv3d utilizable y devuelve resultados incorrectos con tensores de más de 2 GiB. La validación frente a PyTorch (micro-sam 2.0.2) se ha hecho sobre datos de LIVECell y núcleos 3-D en CPU: con fp32 se obtiene IoU medio de 1,0000 en máscaras 2-D con caja y punto, 110 frente a 110 objetos en segmentación automática con IoU emparejada 0,9999 y F1@0,5 de 1,0000; con fp16 y fp16w encadenados sobre 8 fotogramas el peor IoU por fotograma es 1,000000 y 0,999400 respectivamente.

## Capacidades
- Segmentación interactiva 2-D con cajas y puntos (etiquetas 1 positiva, 0 negativa, 2/3 esquinas de caja, -1 de relleno).
- Propagación de máscaras a través de pilas z y series temporales mediante banco de memoria y `memory_attention`.
- Segmentación automática de instancias (AIS) con el decodificador UniSAM2 y post-procesado de flujo «sparse» de micro-sam.
- Generación de máscaras a dos resoluciones (`pred_masks` 256x256 y `high_res_masks` 1024x1024) junto con puntuación de IoU predicha y `object_pointer`.
- Preprocesado documentado en `constants.json`: normalización percentil 2/98, redimensionado del lado mayor a 1024, relleno inferior/derecho y normalización ImageNet.
- Soporte de segmentación 3-D con bloqueo z en bloques de 4 cortes con halo de 2.
- Ejecución en navegador con `onnxruntime-web` (WebGPU y WASM).
- Sin capacidades de lenguaje, tool calling, agentes, visión general ni audio: es exclusivamente un segmentador de imágenes.

## Casos de uso
- Segmentación interactiva de células en el navegador: un usuario con una imagen de microscopía de LIVECell puede trazar una caja o colocar un punto y obtener una máscara de 1024x1024 sin enviar la imagen a un servidor, usando los grafos `vision_encoder` y `mask_decoder_single` en WebGPU.
- Anotación asistida de conjuntos de datos de células: los grafos de decodificación permiten ofrecer máscaras candidatas por objeto para acelerar la etiquetación humana en herramientas web de imagen biomédica.
- Segmentación automática de instancias en imágenes de núcleos 2-D: con `vision_encoder` (fp16w o fp32), `unisam2_decoder` y el post-procesado equivalente documentado, se obtienen máscaras de instancias sin interacción manual con precisión cercana a micro-sam 2.0.2 en los datos de validación.
- Propagación a lo largo de series temporales de microscopía: combinando `memory_encoder` y `memory_attention` se pueden seguir células fotograma a fotograma partiendo de una máscara semilla; el modelo advierte de eliminar en memoria las entradas situadas a menos de `num_maskmem` (7) fotogramas antes de propagar hacia atrás desde la semilla.
- Segmentación 3-D de volúmenes de pilas z: se aplica el bloqueo z de 4 cortes con halo de 2 y el decodificador UniSAM2 convertido a Conv2d; el resultado es un volumen de predicción con canales de distancia dirigida y frontera para dividir instancias.
- Integración en extensiones de navegador y aplicaciones webGPU de código abierto: la licencia MIT y la escasez de grafos permiten empaquetar los modelos (el codificador int8 pesa 27,2 MB) en aplicaciones que deban funcionar bajo WASM sin GPU.
- Prototipado sin backend de Python: cualquier desarrollo que necesite generación de máscaras de células y no pueda desplegar micro-sam en servidor puede usar el conjunto de grafos ONNX en JavaScript con `onnxruntime-web`.

## Benchmarks y rendimiento
Se han publicado resultados de fidelidad frente a la implementación de referencia de micro-sam 2.0.2 y SSAM 2.1 de Hugging Face, no benchmarks académicos de segmentación (no se muestran MMLU, HumanEval, GSM8K ni similares):

| Variante | Prueba | Resultado |
|---|---|---|
| fp16 | 4 grafos de vídeo encadenados sobre 8 fotogramas vs PyTorch (mismos pesos) | peor IoU por fotograma 1,000000; peor error absoluto máximo en logits 9,39e-02 |
| fp16w | 4 grafos de vídeo encadenados sobre 8 fotogramas vs PyTorch | peor IoU por fotograma 0,999400; peor error absoluto máximo en logits 1,09e-01 |
| fp32 | 4 grafos de vídeo encadenados sobre 8 fotogramas vs PyTorch | peor IoU por fotograma 1,000000; peor error absoluto máximo en logits 2,71e-02 |
| fp32 | incorparación de imagen vs micro-sam | coseno 1,000000 (`feats0` y `feats1` a 1,000000) |
| fp32 | máscaras 2-D con caja / punto vs micro-sam (8 objetos) | IoU caja medio 1,0000 (mínimo 1,0000); punto medio 1,0000 (mínimo 1,0000) |
| fp32 | segmentación automática 2-D vs micro-sam AIS | 110 frente a 110 objetos; IoU emparejada 0,9999; F1@0,5 1,0000; acuerdo de primer plano 0,999975 |

El resto de filas de la tabla de fidelidad de la model card están cortadas en la información disponible.

## Requisitos de hardware
- VRAM o memoria estimada: no hay cifras específicas de VRAM en la información; el repositorio completo ocupa 0,5 GB y las variantes individuales van de 2,7 MB (`memory_encoder.fp16`) a 104,5 MB (`vision_encoder` fp32). La cabeza `unisam2_decoder` requiere hasta 1,25 GiB en el tensor más grande con bloques de 8 cortes, por lo que conviene bloques de 4 cortes con halo de 2.
- GPU recomendadas: no hay guía oficial de modelos; por la arquitectura y el uso de WebGPU, el destino principal son navegadores con WebGPU. Las GPUs de servidor (A100, H100) o de consumo (RTX 4090) no se mencionan en la documentación.
- Consumo: el uso en consumer GPU no se documenta, aunque el peso del codificador int8 (27,2 MB) permite ejecutarlo en cualquier entorno WASM (CPU).
- Opciones de despliegue: `onnxruntime-web` 1.26 con WebGPU o WASM. El codificador int8 solo funciona en WASM (WebGPU EP no tiene matmul int8); la cabeza `unisam2_decoder` solo funciona de forma viable en WebGPU (en WASM un bloque de 8 cortes agota la memoria). En `onnxruntime-web 1.26`, los grafos `vision_encoder` deben crearse con `graphOptimizationLevel: 'disabled'` por un error de inferencia de formas del optimizador; el resto de grafos carga con `'all'`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jax-image-tools/microsam2-hvit-t-cells-onnx` | no disponible | imagen 1024x1024 | fidelidad frente a micro-sam 2.0.2: IoU ~1,0000 en validación, sin benchmarks públicos | MIT | Hugging Face, ONNX |
| micro-sam 2.0.2 (`hvit_t_cells` en PyTorch) | no disponible | imagen 1024x1024 | referencia de la validación | MIT (según la model card del exportado) | código y pesos de micro-sam |
| `facebook/sam2.1-hiera-tiny` | no disponible | imagen 1024x1024 | no disponible | no disponible en la información | Hugging Face |
| UniSAM2 (dentro de micro-sam) | no disponible | volumen z | no disponible | MIT (según la model card del exportado) | código y pesos de micro-sam |

No hay más datos de comparativas en la información proporcionada.

## Limitaciones y advertencias
- Modelo específico de segmentación de células y núcleos; no debe usarse como segmentador general ni como modelo de lenguaje.
- No hay datos de benchmarks generales ni de idiomas; las métricas publicadas son únicamente de fidelidad frente a PyTorch en datos de LIVECell y núcleos 3-D.
- El exportador documenta problemas concretos de backend: `vision_encoder` int8 no funciona en WebGPU; `unisam2_decoder` devuelve resultados incorrectos con tensores de más de 2 GiB y el kernel Conv3d no está soportado; en WASM un bloque de 8 cortes agota la memoria.
- Con `onnxruntime-web` 1.26 el optimizador rechaza el codificador Hiera (`Inferred=4 Declared=5`) si no se desactiva la optimización; integrar esto correctamente es obligatorio para que arranque.
- El post-procesado y la construcción del banco de memoria se ejecutan en JavaScript; hay que replicar los parámetros por defecto de `constants.json` (por ejemplo, umbral de primer plano 0,5, `min_size` 50 en 2-D y 500 en 3-D, `density_threshold` 30 y 80) para obtener la precisión esperada.
- En la propagación hacia atrás desde la semilla hay que descartar las memorias dentro de `num_maskmem` (7) fotogramas, y usar `is_mask_from_pts = false` en todos los fotogramas para reproducir el comportamiento de micro-sam.
- Las puntuaciones de IoU y los logits pueden variar ligeramente según la precisión (fp16 y fp16w presentan errores máximos de hasta 0,109 en logits frente a PyTorch).
- No se especifican sesgos ni riesgos de alucinación propios de modelos de lenguaje; al ser un modelo de segmentación, los fallos se manifiestan como máscaras mal ajustadas o instancias perdidas.
- Licencia MIT declarada por el autor de la exportación; conviene verificar las licencias del modelo base y de los datos con los que se entrenó antes de un uso comercial.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jax-image-tools/microsam2-hvit-t-cells-onnx
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-tiny
- Repositorio de micro-sam: no disponible en la información
- Repositorio de SAM 2.1: no disponible en la información
- Documentación de `onnxruntime-web`: no disponible en la información
