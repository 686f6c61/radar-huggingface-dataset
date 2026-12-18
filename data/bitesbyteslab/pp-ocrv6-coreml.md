# BitesBytesLab/PP-OCRv6-CoreML

## Resumen

PP-OCRv6-CoreML es una conversión nativa a CoreML del sistema OCR PP-OCRv6 de PaddlePaddle, publicada por BitesBytesLab. Empaqueta dos modelos complementarios: un detector de texto DBNet (`PP-OCRv6_small_det`, 5,36 MiB) y un reconocedor CTC (`PP-OCRv6_medium_rec`, 37,39 MiB), ambos en FP16 puro y ejecutados íntegramente en el Apple Neural Engine (ANE) de chips Apple Silicon y dispositivos iOS 18+ / macOS 15+.

El objetivo es ofrecer OCR multilingüe (50 idiomas, vocabulario CTC de 18.710 clases) de alta precisión totalmente en dispositivo, sin dependencias de red ni puentes ONNX. La revisión v2 sustituye una exportación dinámica W8A16 en CPU (CER de 0,50–0,54 %) por bundles MultiFunction FP16 en ANE con CER de 0,252 %, reduciendo a la mitad los errores de carácter y acelerando el detector 2,2× y el reconocedor 2–3× en iPhone 17 Pro.

La relevancia actual radica en su huella compacta (42,75 MiB compilados), su ejecución 100 % ANE con cero copias en las salidas (`outputBackings`) y su licencia Apache 2.0, que facilita su integración en aplicaciones móviles de digitalización de documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector DBNet (PP-OCRv6_small_det) + reconocedor CTC con LightSVTR y atención multi-cabeza (PP-OCRv6_medium_rec) |
| Parametros totales | No disponible en detalle; el reconocedor medium_rec declara 19,18 M de parámetros (de los cuales 3,59 M corresponden a la cabeza CTC) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 puro (sin cuantización); la versión anterior usaba W8A16 en CPU |
| Idiomas soportados | 50 idiomas (según la model card); vocabulario CTC de 18.710 clases |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML: `.mlmodelc` compilado y `.mlpackage` sin compilar, más diccionario `ppocrv6_dict.txt` |

## Arquitectura y entrenamiento

El detector `PP-OCRv6_small_det` es una red DBNet que produce un mapa de probabilidad de texto (`prob_map`). Se exportó desde el checkpoint oficial en safetensors mediante `coremltools` (iOS 18 / MIL spec v9), plegando en FP64 las 36 capas `BatchNorm2d` antes de la exportación a FP16. El cuello FPN de 4 vías se refactorizó en cuatro ramas `Conv2d(24→24, 3×3)` paralelas sumadas, y los dos upsamplers `ConvTranspose2d(k=2, s=2)` se sustituyeron por `1×1 Conv2d + PixelShuffle(2)` con paridad FP32 de 119,7 dB. El resultado son 509/509 operaciones en ANE y 3 buckets MultiFunction estáticos (retrato 960×1280, paisaje 1280×960 y un tercer bucket no detallado en la información disponible).

El reconocedor `PP-OCRv6_medium_rec` emplea LightSVTR con atención multi-cabeza de rango ≤4 y una cabeza CTC de 18.710 clases, dividida en `head_0` (9.344) y `head_1` (9.366) para respetar el límite de eje 16.384 del ANE y evitar el fallback de `reduce_argmax` en CPU. Se plegaron 39 capas `BatchNorm2d` en FP64, se mantuvo `Hardsigmoid` nativo (sin pérdida, ≤0,1 dB) y se conservó GELU/SiLU exactos, reduciendo las operaciones MIL de 519 a 404 (-22,2 %), con una mejora del 15–18 % en inferencia en A19 Pro y un SNR medio de 38,34 dB. No se dispone de información sobre el dataset de entrenamiento original de PP-OCRv6 ni sobre si hubo RLHF/DPO (no aplica a un modelo OCR).

## Capacidades

- Detección de texto en imágenes (DBNet) con mapa de probabilidad y post-procesado configurable (`thresh = 0.2`, `box_thresh = 0.45`, `unclip_ratio = 1.4`).
- Reconocimiento de texto con CTC sobre un vocabulario de 18.710 clases y 50 idiomas.
- OCR multilingüe de documentos, recibos, diapositivas y escaneos móviles.
- Ejecución 100 % en Apple Neural Engine, sin CPU ni GPU.
- Entradas y salidas en Float16 con orden de canales BGR y normalización ImageNet.
- Soporte de orientación retrato (960×1280) y paisaje (1280×960) mediante buckets MultiFunction estáticos.
- Salida de logits crudos divididos (`logits_0` / `logits_1`) para argmax en el llamador.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto libre (es un pipeline OCR, no un LLM).

## Casos de uso

- Digitalización de documentos en iOS: la app captura una foto A4 en retrato (bucket 960×1280), ejecuta el detector y el reconocedor en ANE y extrae el texto sin conexión, con CER de 0,252 % y latencia de milisegundos por línea.
- Escaneo de recibos y tickets: el bucket paisaje 1280×960 cubre páginas anchas y recibos; el reconocedor multilingüe (50 idiomas) permite procesar comercios internacionales sin cambiar de modelo.
- Extracción de texto en macOS para herramientas de productividad: integración en apps de Apple Silicon (macOS 15+) para indexar PDFs escaneados o capturas de pantalla localmente, sin enviar datos a la nube.
- Procesamiento de formularios y documentos administrativos: el detector DBNet con `unclip_ratio = 1.4` separa líneas de texto en formularios densos; el reconocedor CTC extrae campos para validación posterior en el cliente.
- OCR en dispositivos con recursos limitados: la huella compilada de 42,75 MiB y la ejecución 100 % ANE permiten desplegar en iPhone sin cargar la GPU ni la CPU, preservando batería y memoria.
- Traducción o búsqueda offline sobre texto capturado: el pipeline OCR alimenta un índice local o un traductor en dispositivo; los 50 idiomas del vocabulario facilitan el preprocesado multilingüe.
- Digitalización de diapositivas y pizarras: el bucket paisaje y el detector refactorizado (2,2× más rápido en iPhone 17 Pro) hacen viable el escaneo en tiempo real de presentaciones.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| CER (v2 FP16 ANE) | 0,252 % | Reconocedor medium_rec en A19 Pro |
| CER (v1 W8A16 CPU) | 0,50–0,54 % | Exportación anterior dinámica |
| SNR medio | 38,34 dB | Reconocedor v2 |
| SNR con LUT8 en cabeza CTC | 37,15 dB | Alternativa descartada |
| Operaciones MIL (rec) | 404 (antes 519, -22,2 %) | Tras ablaciones de activaciones |
| Aceleración detector | 2,2× | iPhone 17 Pro, v2 vs v1 |
| Aceleración reconocedor | 2–3× | iPhone 17 Pro, v2 vs v1 |
| Mejora inferencia A19 Pro | 15–18 % | Por reducción de ops MIL |
| Paridad FP32 PixelShuffle | 119,7 dB | Sustitución de ConvTranspose2d |
| Latencia por línea (tier Small) | 0,94–3,09 ms | PP-OCRv6-Small-CoreML en ANE |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es un LLM; las métricas disponibles son específicas de OCR (CER, SNR y latencias).

## Requisitos de hardware

- VRAM/RAM: huella compilada de 42,75 MiB (detector 5,36 MiB + reconocedor 37,39 MiB); requiere memoria unificada de Apple Silicon, no VRAM dedicada.
- GPU recomendadas: no aplica GPU; el modelo está optimizado para Apple Neural Engine (ANE) en chips A17 Pro/A18/A19 Pro y series M de Apple Silicon.
- Compatibilidad consumer: funciona en iPhone y Mac con iOS 18+ / macOS 15+; no está pensado para GPU NVIDIA ni AMD.
- Opciones de despliegue: CoreML nativo con `MLModelConfiguration.computeUnits = .cpuAndNeuralEngine` y selección de `functionName` para los buckets MultiFunction; no hay soporte de vLLM, llama.cpp, Ollama ni TGI (no es un LLM).
- Latencia y throughput: en iPhone 17 Pro, detector 2,2× más rápido y reconocedor 2–3× más rápido que la versión v1; el tier Small alcanza 0,94–3,09 ms por línea en ANE. No se detalla throughput del tier medium en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-OCRv6-CoreML (este) | 19,18 M (rec) + detector small | No aplica (OCR) | CER 0,252 %, 100 % ANE | Apache 2.0 | Hugging Face, CoreML |
| PP-OCRv6-Small-CoreML | Menor (small_det + small_rec) | No aplica (OCR) | 0,94–3,09 ms/línea, 14,52 MiB | Apache 2.0 | Hugging Face, CoreML |
| PP-OCRv6 original (PaddlePaddle) | No disponible | No aplica (OCR) | No disponible | Apache 2.0 (según base) | Hugging Face, safetensors |
| Versión v1 W8A16 CPU (misma familia) | Igual | No aplica (OCR) | CER 0,50–0,54 %, 7–34 ms/línea | Apache 2.0 | Reemplazada por v2 |

La comparativa se limita a la familia PP-OCRv6 porque no hay datos de otros motores OCR (Tesseract, EasyOCR, TrOCR) en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en el ecosistema Apple (CoreML, ANE, iOS 18+ / macOS 15+); no es portable a Linux, Windows ni GPU NVIDIA.
- El modelo es un pipeline OCR, no un LLM: no genera texto libre, no razona ni soporta tool calling.
- La cabeza CTC de 18.710 clases obliga a dividir la salida en `logits_0` y `logits_1`; el llamador debe aplicar argmax sobre ambos y gestionar el índice 0 (blank CTC) y el 18.709 (espacio).
- El detector solo expone tres buckets estáticos (retrato 960×1280, paisaje 1280×960 y uno no detallado); imágenes con otras resoluciones requieren redimensionado previo.
- La lista exacta de los 50 idiomas no se detalla en la información disponible; el diccionario `ppocrv6_dict.txt` (18.708 entradas) define el vocabulario real.
- Riesgo de alucinación bajo en sentido estricto (es OCR), pero el reconocedor puede producir caracteres erróneos en texto degradado; el CER de 0,252 % es una media y no garantiza precisión en dominios difíciles.
- Requiere normalización ImageNet y orden BGR en la entrada; un preprocesado incorrecto degrada la precisión sin aviso.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia de los checkpoints base de PaddlePaddle antes de redistribuir.
- El repositorio tiene 21 descargas y 0 likes; es un proyecto reciente (creado en diciembre de 2026) sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/BitesBytesLab/PP-OCRv6-CoreML
- Tier Small: https://huggingface.co/BitesBytesLab/PP-OCRv6-Small-CoreML
- Checkpoint detector base: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_safetensors
- Checkpoint reconocedor base: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec_safetensors
