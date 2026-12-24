# jax-image-tools/microsam2-hvit-b-cells-onnx

## Resumen

`jax-image-tools/microsam2-hvit-b-cells-onnx` es una exportación a ONNX del modelo µSAM2 `hvit_b_cells` de micro-sam 2.0.2, que a su vez es un SAM 2.1 Hiera `hvit_b` afinado para segmentación de células en imágenes de microscopía. El paquete está pensado para ejecutarse íntegramente en el navegador mediante `onnxruntime-web` con backend WebGPU, cubriendo segmentación 2-D interactiva, propagación de prompts a través de stacks Z y series temporales, y segmentación automática de instancias con el decodificador UniSAM2.

El repositorio contiene doce grafos ONNX (seis módulos en fp32 y en fp16w) que suman unos 0,6 GB, sin encoder int8 disponible porque la cuantización dinámica no superó el gate de fidelidad frente al encoder fp32. El modelo hereda la licencia MIT del proyecto micro-sam y el modelo base es `facebook/sam2.1-hiera-base-plus`.

Su relevancia práctica radica en trasladar un pipeline de microscopía completo (preprocesado, banco de memoria, z-blocking y postprocesado de instancias) a un entorno cliente sin GPU dedicada, con fidelidad verificada frente a PyTorch y micro-sam 2.0.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder Hiera (SAM 2.1 `hvit_b`) + decoder de máscaras + módulos de memoria + decoder UniSAM2 con Conv3d reescritas como Conv2d |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de imagen fija a 1024×1024 píxeles; memoria gestionada con `num_maskmem` = 7 fotogramas) |
| Tipos de cuantizacion | fp32, fp16 (aritmética fp16), fp16w (pesos fp16 con aritmética fp32); int8 dinámico descartado por fallo de gate |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafos separados por módulo, sin safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/sam2.1-hiera-base-plus`, un transformer Hiera de SAM 2.1, y ha sido afinado por el proyecto micro-sam 2.0.2 específicamente sobre datos de células. La exportación divide el modelo en seis grafos: `vision_encoder` (pixel_values (1,3,1024,1024) → feats0 (1,32,256,256), feats1 (1,64,128,128), feats2 (1,256,64,64) y embeddings posicionales), `mask_decoder` y `mask_decoder_single` (salida multimáscara y monomáscara respectivamente, con `high_res_masks` de 1024×1024 e `iou_scores`), `memory_encoder`, `memory_attention` y `unisam2_decoder`.

Cada módulo se distribuye en tres variantes de precisión: sin sufijo (fp32), `.fp16` (aritmética fp16) y `.fp16w` (almacenamiento fp16 con aritmética fp32, la opción recomendada en WebGPU). Todos los grafos reciben y devuelven tensores float32. El decoder UniSAM2, que predice cinco canales (foreground, distancias dirigidas dz/dy/dx y boundary), exporta sus capas Conv3d como Conv2d sobre las rodajas del volumen; su mayor tensor para un bloque de 8 rodajas alcanza 1,25 GiB, por lo que requiere el backend WebGPU y un manejo cuidadoso de memoria.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset de afinado, ni si se empleó RLHF o DPO. La fidelidad de la exportación se validó frente a PyTorch en LIVECell (2-D y núcleos 3-D) y en el volumen de microscopía electrónica del hipocampo de EPFL, sobre CPU.

## Capacidades

- Segmentación interactiva 2-D a partir de puntos positivos/negativos y cajas, con etiquetas 1 (positivo), 0 (negativo), 2/3 (esquinas de caja) y -1 (relleno).
- Segmentación automática de instancias 2-D y 3-D mediante el decoder UniSAM2 y postprocesado basado en flujo ("sparse mode") con parámetros por defecto diferenciados para 2-D y 3-D.
- Propagación de máscaras a través de stacks Z y series temporales mediante el banco de memoria (memoria espacial y de puntero) con ventana de 7 fotogramas.
- Soporte de bloques Z con solapamiento (bloques de 4 rodajas con halo de 2) para volúmenes 3-D.
- Ejecución en navegador con `onnxruntime-web` y WebGPU; el postprocesado, el banco de memoria y el z-blocking se implementan en JavaScript.
- Inferencia en CPU vía WASM (con limitaciones de memoria en el decoder UniSAM2 para bloques grandes).
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingüismo: es un modelo exclusivamente de visión para segmentación.

## Casos de uso

- Anotación interactiva de células en el navegador: un investigador carga una imagen de microscopía y hace clic con puntos o cajas; el `mask_decoder_single` devuelve una máscara de hasta 1024×1024 con puntuación IoU, sin necesidad de instalar software ni enviar datos a un servidor.
- Segmentación automática de colonias o núcleos en placas de cultivo: el pipeline UniSAM2 con postprocesado por defecto (foreground_threshold 0,4 en 2-D, min_size 50) produce instancias etiquetadas directamente en cliente.
- Propagación de máscaras en time-lapse de células vivas: usando `memory_encoder` y `memory_attention` con ventana de 7 fotogramas, se sigue una célula marcada inicialmente a lo largo de una serie temporal.
- Segmentación 3-D de volúmenes confocales: los bloques de 4 rodajas con halo de 2 y el postprocesado 3-D (foreground_threshold 0,5, min_size 200) permiten reconstruir núcleos en stacks Z completos ejecutándose en WebGPU.
- Herramienta educativa o demo web de microscopía: al funcionar con `onnxruntime-web` y descargar solo los grafos `.fp16w` (por ejemplo, vision_encoder.fp16w de 133 MB), se puede ofrecer segmentación en una página estática sin backend.
- Preanotación en pipelines de etiquetado: el modelo genera máscaras candidatas que luego un revisor corrige con prompts de punto o caja, reduciendo el tiempo de anotación manual en datasets de células.
- Control de calidad en laboratorio: segmentación rápida de cultivos para contar células o estimar confluencia en un navegador conectado al microscopio, sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

Los datos disponibles no son benchmarks académicos estándar, sino verificaciones de fidelidad de la exportación ONNX frente a PyTorch y micro-sam 2.0.2.

| Variante | Comprobación | Resultado |
|---|---|---|
| fp16w | 4 grafos de vídeo encadenados sobre 8 fotogramas vs PyTorch | IoU por fotograma mínima 0,999398; error máximo absoluto de logit 7,26e-01 |
| fp32 | 4 grafos de vídeo encadenados sobre 8 fotogramas vs PyTorch | IoU por fotograma mínima 1,000000; error máximo absoluto de logit 1,53e-02 |
| fp32 | Embedding de imagen vs micro-sam | coseno 1,000000 (feats0 y feats1 1,000000) |
| fp32 | Máscaras 2-D por caja/punto vs micro-sam (8 objetos) | IoU caja media 1,0000 (mín. 1,0000); punto medio 0,9389 (mín. 0,5114) |
| fp32 | Automática 2-D (UniSAM2 + postprocesado JS) vs micro-sam AIS | 118 vs 118 objetos, IoU emparejada 1,0000, F1@0,5 1,0000; acuerdo de foreground 0,999992 |
| fp32 | Automática 3-D vs micro-sam AIS | 6 vs 6 objetos, IoU emparejada 0,9999, F1@0,5 1,0000; acuerdo de foreground 0,999985 |
| fp32 | Propagación 3-D de una caja (3 objetos, 8 rodajas) vs micro-sam | IoU media 0,9992, mín. 0,9982 |
| fp16w | Máscaras 2-D por caja/punto vs micro-sam (8 objetos) | IoU caja media 1,0000 (mín. 1,0000); punto medio 0,9389 (mín. 0,5114) |

Gate aplicado al encoder int8 dinámico (descartado): coseno ≥ 0,99, IoU de caja media ≥ 0,97 y mínima ≥ 0,90, F1 ≥ 0,95. El resultado obtenido fue coseno 0,9871, IoU de caja media 0,9906/mín. 0,9779 y F1 automático 0,9915, por lo que no se publicó.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el mayor tensor aislado conocido es de 1,25 GiB en el decoder UniSAM2 para bloques de 8 rodajas, y el conjunto de pesos en fp32 ronda los 364 MB (264,7 + 17 + 17 + 30,9 + 5,3 + 24,6 MB).
- En fp16w los pesos bajan a unos 182 MB, lo que facilita la descarga en navegador.
- GPU recomendadas: no disponible. El modelo está orientado a WebGPU en navegador; el backend WASM funciona pero agota memoria con bloques de 8 rodajas en el decoder UniSAM2.
- Compatibilidad con GPU de consumo: no se indica un modelo concreto; al requerir WebGPU, depende del navegador y del soporte WebGPU de la GPU (no se especifican modelos verificados).
- Opciones de despliegue: `onnxruntime-web` (WebGPU o WASM) es el entorno documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato y tarea).
- Nota de configuración: en `onnxruntime-web` 1.26, las sesiones del `vision_encoder` deben crearse con `graphOptimizationLevel: 'disabled'`, porque `'basic'` o superior provoca un error de inferencia de formas (`Inferred=4 Declared=5`); el resto de grafos cargan con `'all'`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| microsam2-hvit-b-cells-onnx (este) | no disponible | imagen 1024×1024; memoria de 7 fotogramas | MIT | ONNX, navegador vía onnxruntime-web |
| micro-sam 2.0.2 µSAM2 `hvit_b_cells` (PyTorch) | no disponible | pipeline completo con banco de memoria | MIT | Repositorio micro-sam; referencia de fidelidad de esta exportación |
| facebook/sam2.1-hiera-base-plus | no disponible | segmentación genérica de vídeo/imagen | no disponible | Hugging Face; modelo base sin afinado específico de células |

No se dispone de datos comparativos de benchmarks frente a otras alternativas de segmentación de células (por ejemplo, Cellpose o StarDist) en la información proporcionada.

## Limitaciones y advertencias

- El encoder int8 dinámico no está disponible: no cumple los umbrales de fidelidad exigidos (coseno 0,9871 frente al mínimo de 0,99), así que el tamaño mínimo viable es fp16w.
- En `onnxruntime-web` 1.26, el `vision_encoder` falla con `graphOptimizationLevel` igual a `'basic'` o superior; es obligatorio usar `'disabled'`.
- El decoder UniSAM2 emplea Conv3d reescritas como Conv2d y su mayor tensor para 8 rodajas es de 1,25 GiB: en WebGPU no hay kernel Conv3d utilizable y los tensores por encima de 2 GiB devuelven resultados incorrectos; en WASM, un bloque de 8 rodajas agota memoria. Es necesario usar WebGPU.
- El postprocesado, el banco de memoria y el z-blocking se ejecutan en JavaScript, por lo que la precisión numérica depende de esa implementación (los parámetros por defecto están en `constants.json`).
- Para propagar como micro-sam, hay que pasar `is_mask_from_pts = false` en todos los fotogramas y, antes de propagar hacia atrás desde la semilla, descartar las memorias rastreadas dentro de `num_maskmem` (7) fotogramas.
- La IoU de máscaras por punto en 2-D tiene un mínimo de 0,5114 frente a micro-sam en uno de los 8 objetos probados, aunque la media es 0,9389; conviene revisar los resultados con prompts de punto únicos.
- Al ser un modelo de visión, no tiene capacidades lingüísticas, de tool calling ni de agentes; el pipeline completo exige implementar en cliente el preprocesado (normalización por percentiles 2/98, redimensionado a 1024, relleno y normalización ImageNet) y el postprocesado.
- No se han publicado datos sobre sesgos, dominio de aplicación fuera de microscopía de células o riesgos de alucinación de máscaras.
- Licencia MIT: permite uso comercial con atribución, pero no se detallan los términos heredados de micro-sam o del modelo base en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jax-image-tools/microsam2-hvit-b-cells-onnx
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-base-plus
- Repositorio micro-sam: no disponible en la información proporcionada
- Paper o blog asociados: no disponible en la información proporcionada
