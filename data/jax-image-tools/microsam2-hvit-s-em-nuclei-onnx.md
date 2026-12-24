# jax-image-tools/microsam2-hvit-s-em-nuclei-onnx

## Resumen

microsam2-hvit-s-em-nuclei-onnx es una exportación a ONNX del modelo µSAM2 `hvit_s_em_nuclei` de micro-sam (versión 2.0.2), un SAM 2.1 Hiera de tamaño small ajustado específicamente para segmentación de núcleos en imágenes de microscopía electrónica. Lo publica el usuario `jax-image-tools` como conversión cuantizada del checkpoint original `facebook/sam2.1-hiera-small`, orientada a su ejecución en navegador mediante `onnxruntime-web` con backend WebGPU.

La relevancia práctica de esta ficha radica en que demuestra un flujo completo de segmentación interactiva y automática (prompts de puntos y cajas, propagación de memoria a través de volúmenes Z y series temporales, y segmentación automática de instancias con el decodificador UniSAM2 de micro-sam) empaquetado en grafos ONNX pequeños, con variantes fp32, fp16 y fp16w. El repositorio ocupa 0,5 GB y la versión más ligera del encoder de visión pesa 66,3 MB.

El modelo está pensado para investigadores que necesiten segmentar núcleos en volúmenes EM desde un entorno web sin infraestructura GPU dedicada, a cambio de asumir ciertas restricciones técnicas (por ejemplo, la ausencia de un encoder int8 viable y la necesidad de desactivar las optimizaciones de grafo de onnxruntime-web para el encoder).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer Hiera (SAM 2.1 `hvit_s`) con encoder de memoria y decodificador UniSAM2 para segmentación de instancias |
| Parametros totales | no disponible (tamaño del repositorio: 0,5 GB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de imagen 1024x1024 píxeles; bloques Z de 4 cortes con halo de 2 |
| Tipos de cuantizacion | fp32, fp16, fp16w (almacenamiento fp16 con aritmética fp32); int8 descartado por no superar el umbral de fidelidad |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | ONNX (con `onnxruntime-web`, backend WebGPU) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `facebook/sam2.1-hiera-small` llevado a cabo dentro del proyecto micro-sam (versión 2.0.2) para segmentar núcleos en imágenes de microscopía electrónica. La arquitectura sigue el diseño SAM 2: un encoder de visión Hiera (`hvit_s`) que produce cuatro escalas de características, un `mask_decoder` para prompts interactivos, un `mask_decoder_single` para salida de máscara única en modo 2-D, un `memory_encoder` y `memory_attention` para propagación a través de cortes y fotogramas, y el decodificador `unisam2_decoder` que genera predicciones de segmentación automática de instancias (foreground, distancias dirigidas dz/dy/dx y frontera).

La exportación divide el modelo en grafos ONNX independientes, cada uno con su variante fp32, fp16 y fp16w. Los decodificadores Conv3d del `unisam2_decoder` se han reescrito como Conv2d por cortes para poderse ejecutar sobre WebGPU, con bloques de 8 cortes y tensores intermedios de hasta 1,25 GiB. La preprocesación (normalización por percentiles 2 y 98, redimensionado a 1024 de lado mayor, relleno inferior/derecho y normalización ImageNet) y el post-procesado (modo «sparse» basado en flujos de micro-sam, umbrales y parámetros en `constants.json`) se ejecutan en JavaScript.

La fidelidad respecto a PyTorch está verificada y documentada en la model card: sobre cadenas de 4 grafos en 8 fotogramas, el peor error absoluto en logits va de 4,14e-02 (fp32) a 8,76e-02 (fp16), manteniendo IoU por fotograma de 1,000000; en modo automático 3-D la concordancia de foreground es de 0,999985 y el F1@0.5 de 1,0000. En el lado negativo, un encoder int8 dinámico no superó los umbrales de calidad (coseno feats2 de 0,9972, IoU de caja medio 0,9658 / mínimo 0,6889, F1@0,5 automático de 0,8000), por lo que el autor recomienda utilizarlo descartado.

## Capacidades

- Segmentación interactiva 2-D con prompts de puntos (valores 1 positivo, 0 negativo, -1 relleno) y cajas (marcadores 2 y 3 para las esquinas).
- Propagación de máscaras a través de apilamiento Z y series temporales mediante memoria (ventana de hasta 7 objetos `num_maskmem`).
- Segmentación automática de instancias con el decodificador UniSAM2, en 2-D y 3-D.
- Predicciones auxiliares 3-D: distances dirigidas (dz, dy, dx) y mapas de frontera.
- Ejecución en entorno web con `onnxruntime-web` sobre WebGPU.
- Inferencia con entrada de imagen fija de 1024x1024 píxeles y salida de máscaras alta resolución (hasta 1024x1024).
- No dispone de generación de texto, tool calling, agentes, capacidades multilingües ni razonamiento simbólico: es estrictamente un modelo de segmentación de imágenes.

## Casos de uso

- Segmentación de núcleos en volúmenes de microscopía electrónica: el modelo está ajustado para núcleos EM y permite propagar una máscara sembrada a lo largo de un volumen Z con memoria, ideal para análisis morfológico de tejidos.
- Anotación asistida en herramientas web: con WebGPU, un investigador puede trazar puntos y cajas sobre una imagen 1024x1024 y obtener máscaras de alta resolución sin instalar entorno de escritorio.
- Conteo y caracterización de células: el modo automático 2-D/3-D con decodificador UniSAM2 produce instancias listas para conteo, medición de área y análisis de densidad.
- Análisis de series temporales de microscopía: la propagación mediante memoria (`memory_attention`, `memory_encoder`) permite seguir objetos entre fotogramas con una ventana de memoria configurable.
- Detección de fronteras de membrana celular: los mapas de frontera y distancias dirigidas del `unisam2_decoder` permiten estudiar separaciones celulares en tejidos densos.
- Integración en un servidor Node.js con `onnxruntime-web`: el paquete de grafos ONNX se puede ejecutar en un backend Node con la misma API, útil para procesamiento por lotes de placas en un servicio interno.
- Segmentación interactiva con caja y múltiples puntos: `mask_decoder_single` simplifica el flujo de «pintar» objetos con caja y puntos en 2-D, que es el caso de uso más habitual en micro-sam.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). La model card únicamente documenta verificaciones de fidelidad frente a PyTorch y micro-sam 2.0.2:

| Variante | Prueba | Resultado |
|---|---|---|
| fp16 | 4 grafos de vídeo encadenados en 8 fotogramas vs HTTPS PyTorch | peor IoU por fotograma 1,000000; error absoluto máximo 8,76e-02 |
| fp16w | ídem vs HTTPS PyTorch | peor IoU por fotograma 1,000000; error absoluto máximo 5,10e-02 |
| fp32 | ídem vs HTTPS PyTorch | peor IoU por fotograma 1,000000; error absoluto máximo 4,14e-02 |
| fp32 | embedding de imagen vs micro-sam | coseno 1,000000 (feats0 y feats1 a 1,000000) |
| fp32 | máscaras 2-D por caja y punto vs micro-sam (5 objetos) | IoU medio 1,0000 (mín 1,0000) |
| fp32 | automático 2-D (UniSAM2 + post-procesado JS) vs micro-sam AIS | 5 vs 5 objetos, IoU 1,0000, F1@0,5 1,0000; concordancia de foreground 0,999989 |
| fp32 | automático 3-D (UniSAM2 + post-procesado JS) vs micro-sam AIS | 0 vs 0 objetos, IoU 1,0000, F1@0,5 1,0000; concordancia de foreground 0,999985 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato oficial. La memoria determinada se puede aproximar: el encoder fp16 ocupa 66,5 MB de pesos, el decodificador 8,7 MB y el bloque 3-D del `unisam2_decoder` puede generar tensores intermedios de hasta 1,25 GiB con bloques de 8 cortes, por lo que conviene reservar al menos 2-3 GB de memoria en el backend WebGPU.
- GPU recomendada: solo se especifica WebGPU; cualquier GPU con soporte WebGPU (integrada o dedicada) es candidata. No se aportan modelos de GPU concretos (A100, H100, RTX 4090, etc.).
- Integración en GPU consumer: sí, siempre que el navegador o runtime tenga WebGPU habilitado y la memoria disponible supere los tensores intermédios del decodificador 3-D.
- Despliegue: `onnxruntime-web` (versión 1.26 documentada) con WebGPU. En WASM el bloque 3-D de 8 cortes se queda sin memoria, por lo que el flujo 3-D exige WebGPU. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI (son irrelevantes para un modelo de visión).
- Restricción importante: en `onnxruntime-web` 1.26, las sesiones del `vision_encoder` deben crearse con `graphOptimizationLevel: 'disabled'`; con `'basic'` o superiores el optimizador rechaza el encoder Hiera con un error de inferencia de formas (`Inferred=4 Declared=5`). El resto de grafos sí cargan con `'all'`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microsam2-hvit-s-em-nuclei-onnx | no disponible (repo 0,5 GB) | imágenes 1024x1024 | fidelidad verificada frente a micro-sam 2.0.2 (IoU 1,0 en pruebas internas) | MIT | Hugging Face (onnx) |
| facebook/sam2.1-hiera-small | no disponible | imágenes 1024x1024 | modelo base de SAM 2.1, sin ajuste a microscopía | no disponible | Hugging Face |
| micro-sam 2.0.2 µSAM2 `hvit_s_em_nuclei` | no disponible | imágenes 1024x1024 | referencia PyTorch del modelo exportado | no disponible | paquete micro-sam |
| SAM 2.1 Hiera Large | no disponible | imágenes 1024x1024 | mayor capacidad, sin ajuste específico a EM | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo está especializado en núcleos en microscopía electrónica; su uso en imágenes de fluorescencia u otros dominios no está respaldado por la model card.
- No se ha exportado encoder en int8: un int8 dinámico redujo la fidelidad por debajo de los umbrales exigidos (box IoU mínimo 0,6889, F1@0,5 0,8000). Las opciones de reducción de tamaño pasan por fp16 o fp16w.
- El `unisam2_decoder` 3-D con bloques de 8 cortes puede consumir hasta 1,25 GiB en un tensor intermedio; en WASM el bloque se queda sin memoria.
- `vision_encoder` en `onnxruntime-web` 1.26 falla con optimización de grafo `'basic'` o superior; hay que fijar `'disabled'`.
- Para propagar la máscara como micro-sam, es necesario pasar `is_mask_from_pts = false` en todos los fotogramas y descartar las memorias rastreadas dentro de `num_maskmem` (7) fotogramas antes de propagar hacia atrás.
- Los procesos de memoria (banco de memoria, z-blocking y post-procesado de instancias) se ejecutan en JavaScript, no en el grafo ONNX, lo que añade latencia y complejidad a la integración.
- El repositorio tiene 0 descargas y 0 «likes» en el momento de la ficha (creado el 2026-12-16), por lo que el ecosistema de usuarios es mínimo.
- No se facilitan datos sobre sesgos ni tasas de alucinación, ya que es un modelo de segmentación y no de generación de lenguaje.
- No se declaran restricciones de licencia comercial: la licencia MIT permite uso comercial, pero conviene verificar la licencia del checkpoint base (`facebook/sam2.1-hiera-small`) y de micro-sam antes de redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/jax-image-tools/microsam2-hvit-s-em-nuclei-onnx
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-small
- micro-sam (proyecto): no disponible
- onnxruntime-web: no disponible
- SAM 2 (paper): no disponible
- LIVECell y volum de hipocampo EPFL EM (datos de evaluación citados en la model card): no disponibles como enlaces directos en la información proporcionada
