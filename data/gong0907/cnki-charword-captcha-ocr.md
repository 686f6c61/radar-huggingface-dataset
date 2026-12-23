# gong0907/cnki-charword-captcha-ocr

## Resumen

El modelo `cnki-charword-captcha-ocr`, desarrollado por el usuario gong0907, es un clasificador de imágenes especializado en el reconocimiento de los códigos CAPTCHA de cuatro dígitos del servicio `charWord` de CNKI (la plataforma de literatura académica china). No se trata de un OCR de propósito general, sino de un modelo de clasificación en conjunto cerrado: dada una imagen JPEG de 120×40 píxeles, predice una cadena de exactamente cuatro dígitos (0-9) junto con una puntuación de confianza por posición.

Técnicamente, el modelo se apoya en un backbone ResNet18 o ResNet34 preentrenado mediante `timm` (`resnet18.a1_in1k`, `resnet34.a1_in1k`), al que se añade un `AdaptiveAvgPool2d((1, 8))`, un `Dropout(0.2)` y una capa lineal que emite `4 × 10` logits. El repositorio distribuye 12 modelos (5 folds a 80×240, 5 folds a 64×192 y 2 modelos entrenados con el conjunto completo) en formato PyTorch `.pt` y ONNX opset 17, con un tamaño total de 1,2 GB.

Su relevancia radica en que demuestra que una arquitectura CNN clásica, entrenada sobre 5.071 imágenes reales y con una estrategia de integración multi-modelo y TTA, puede alcanzar un 100 % de precisión en un conjunto de test fijo de 761 imágenes, superando con claridad a un baseline zero-shot de PaddleOCR 3.8 (93,43 %). Es, por tanto, un caso de estudio útil sobre cuándo un modelo especializado y pequeño supera a un sistema OCR generalista en un dominio muy acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet18 / ResNet34 (backbone `timm` `resnet18.a1_in1k`, `resnet34.a1_in1k`) + `AdaptiveAvgPool2d((1, 8))` + `Dropout(0.2)` + capa lineal `4 × 10` logits |
| Parametros totales | No disponible de forma explícita; ResNet18 ≈ 11,7 M y ResNet34 ≈ 21,8 M (cifras estándar de la arquitectura, no confirmadas en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificación de imagen, no de texto) |
| Tipos de cuantizacion | No disponible; se distribuyen pesos en FP32 (PyTorch `.pt`) y ONNX FP32 (opset 17) |
| Idiomas soportados | `zh`, `en` (etiquetas de la model card; el modelo en sí solo reconoce dígitos 0-9) |
| Licencia | No disponible |
| Formato de pesos | PyTorch `.pt` (`{"cfg", "state_dict", "epoch"}`) y ONNX `.onnx` (opset 17, salida ya con softmax) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes de tipo CNN con backbone ResNet18 o ResNet34 preentrenado en ImageNet-1k vía `timm`. La cabeza de clasificación sustituye el pooling global por un `AdaptiveAvgPool2d((1, 8))`, de modo que la salida espacial conserva 8 posiciones horizontales que se mapean a las 4 posiciones de dígito mediante una capa lineal que produce `4 × 10` logits. Esta formulación evita por completo la detección de cajas de texto y la decodificación CTC: la longitud de salida es siempre 4 por construcción.

El entrenamiento se realizó sobre 5.071 imágenes JPEG reales de 120×40 píxeles procedentes del dataset `cnki-charword-captcha-dataset`. Las etiquetas se obtuvieron mediante preanotación con un modelo de visión de GPT, revisión humana y una pasada de verificación por OOF a 5 folds que corrigió 4 etiquetas erróneas (confusiones entre dígitos visualmente similares: 8/9, 1/7, 7/1 y 7/1). Se empleó `label smoothing = 0.1`. La estrategia de validación es un split fijo con `seed=42`: 761 imágenes de test (nunca vistas por los modelos de CV) y 4.310 para validación cruzada de 5 folds. Se entrenaron 10 modelos de CV (5 a 80×240 y 5 a 64×192) y 2 modelos con el conjunto completo. No se menciona RLHF, DPO ni fine-tuning por preferencias, algo esperable en un clasificador.

## Capacidades

- Reconocimiento de CAPTCHAs de CNKI `charWord`: imágenes JPEG de 120×40 píxeles con exactamente 4 dígitos (0-9).
- Clasificación en conjunto cerrado con salida de 4 posiciones × 10 clases y probabilidades softmax por posición.
- Cálculo de confianza conjunta como producto de las probabilidades máximas por posición (valor típico ≈ 0,69 por el `label smoothing`).
- Inferencia en CPU mediante `onnxruntime` con dependencias mínimas (`numpy`, `Pillow`, `onnxruntime`).
- Integración multi-modelo: los 12 modelos pueden promediarse a nivel de probabilidades para mejorar la precisión.
- Test-Time Augmentation (TTA) opcional con 9 transformaciones geométricas ligeras (escalado 0,93/1,07, desplazamiento x ±2 px, y ±1 px, rotación ±1,5°).
- No soporta tool calling, agentes, razonamiento multi-paso, visión general, audio ni generación de texto libre.
- Capacidad multilingüe: no aplica; el dominio de salida son únicamente los dígitos 0-9.

## Casos de uso

- Automatización de acceso a CNKI en flujos internos de investigación: el modelo resuelve el CAPTCHA `charWord` de 4 dígitos con una precisión del 100 % en el conjunto de test fijo, lo que permite automatizar la descarga masiva de metadatos o artículos en entornos donde se dispone de autorización para ello.
- Integración en pipelines de scraping académico con control de calidad: la confianza conjunta (producto de las probabilidades por posición) permite fijar un umbral (por ejemplo, 0,40 en FeishuAgent) y descartar automáticamente las imágenes dudosas para reintento o revisión humana.
- Verificación de la robustez de un sistema anti-bot: equipos de seguridad pueden usar este modelo como referencia para medir si su esquema de CAPTCHA es vulnerable a un ataque de clasificación supervisada con pocos miles de ejemplos.
- Benchmark de modelos OCR especializados frente a generalistas: sirve como baseline reproducible para comparar PaddleOCR u otros OCR de propósito general contra un clasificador entrenado específicamente para el dominio (93,43 % frente al 100 % reportado).
- Despliegue en entornos con recursos limitados: al pesar unos 43 MB por modelo ONNX y ejecutarse en CPU con `onnxruntime`, es adecuado para contenedores pequeños, funciones serverless o dispositivos sin GPU.
- Investigación en ensembles y TTA: el repositorio incluye 12 checkpoints con distintos backbones (ResNet18/34), resoluciones (80×240, 64×192) y semillas, lo que lo convierte en un banco de pruebas para estudiar el efecto de la diversidad de modelos en la precisión final.
- Auditoría de datasets de CAPTCHA: el flujo de preanotación con GPT + revisión humana + corrección por OOF (4 etiquetas corregidas) es replicable para construir datasets etiquetados de forma fiable en dominios similares.

## Benchmarks y rendimiento

| Esquema | Test 761 imágenes (exactitud de cadena completa) | 5-fold OOF 4.310 imágenes |
|---|---:|---:|
| PaddleOCR 3.8 (PP-OCRv6 medium), zero-shot | 93,43 % (711/761; carácter 95,66 %) | — |
| ResNet18 single model (10 modelos CV, sin TTA) | Media 99,934 %, mínimo 99,737 % | — |
| ResNet18 single model + 9 TTA | 100 % en los 10 modelos | — |
| ResNet18@80×240, ensemble 5 folds (promedio de probabilidades) | 100 % (761/761) | 100 % (4.310/4.310) |
| Ensemble de los 10 modelos CV (con y sin TTA) | 100 % (761/761) | 100 % (4.310/4.310) |
| Ensemble de 12 modelos (incluye 2 full_data, sin TTA) | 100 % (761/761)* | — |

\* Los 2 modelos `full_data` vieron el conjunto de test durante el entrenamiento, por lo que no deben usarse para reportar precisión de generalización. El autor indica que la métrica honesta es la de los 10 modelos de CV. Antes de la corrección de etiquetas, el OOF era 99,907 % (4 errores, todos entre dígitos visualmente similares).

## Requisitos de hardware

- VRAM estimada: muy reducida; cada modelo ONNX ocupa unos 43 MB y procesa una imagen de 120×40 (redimensionada a 80×240 o 64×192) con un backbone ResNet18/34, por lo que la inferencia en CPU es viable.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) es sobrada. El caso de uso principal documentado es CPU con `onnxruntime`.
- Cabe en GPU consumer: sí, con enorme margen; también en CPU y en entornos sin acelerador.
- Opciones de despliegue: `onnxruntime` (CPU o GPU) con dependencias `numpy + Pillow + onnxruntime`; PyTorch con `torch.load(..., weights_only=False)` y la clase `DigitNet` del repositorio de GitHub. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput: no disponibles de forma explícita; el autor indica que la inferencia en CPU es ligera y que el ensemble con TTA implica 9 pases por modelo, lo que multiplica el coste.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `cnki-charword-captcha-ocr` (gong0907) | Clasificador CNN especializado (ResNet18/34) | No disponible (≈ 11,7 M / 21,8 M según arquitectura) | Entrada 120×40 px, salida 4 dígitos | 100 % en test fijo de 761 imágenes (ensemble) | No disponible | Hugging Face y ModelScope |
| PaddleOCR 3.8 (PP-OCRv6 medium) | OCR generalista | No disponible | Texto en imágenes arbitrarias | 93,43 % en el mismo test (zero-shot) | Apache 2.0 (según proyecto PaddleOCR, no confirmado en la model card) | GitHub / PaddlePaddle |
| ResNet18 single model (mismo repo, sin ensemble) | Clasificador CNN especializado | ≈ 11,7 M | 120×40 px | Media 99,934 %, mínimo 99,737 % (sin TTA) | No disponible | Incluido en el mismo repositorio |

No se han identificado en la información disponible otros modelos comparables específicos para CAPTCHAs de CNKI `charWord`.

## Limitaciones y advertencias

- El 100 % de precisión se ha medido únicamente sobre el conjunto de test fijo de 761 imágenes del propio dataset; si cambian la fuente, las líneas de interferencia, los colores o la longitud del CAPTCHA, la precisión puede degradarse y debe revalidarse en el dominio objetivo.
- Es un clasificador de conjunto cerrado: no reconoce letras, otros alfabetos, longitudes distintas de 4 ni CAPTCHAs de otros servicios. No debe presentarse como un OCR genérico.
- La licencia no está especificada en la model card ni en los metadatos de Hugging Face, por lo que el uso comercial queda sin cobertura legal clara hasta que el autor la defina.
- Los dos modelos `full_data` (`r18_80x240_full_s1`, `r34_64x192_full_s2`) han visto el conjunto de test durante el entrenamiento y no deben usarse para reportar métricas de generalización.
- El uso de `label smoothing = 0.1` hace que la confianza conjunta típica sea ≈ 0,69, no cercana a 1; los umbrales de decisión deben calibrarse (el autor sugiere 0,40 en FeishuAgent).
- La corrección de 4 etiquetas erróneas tras el análisis OOF indica que el dataset original contenía ruido de etiquetado; en dominios nuevos conviene replicar ese proceso de verificación.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto libre), pero sí existe riesgo de predicción errónea con alta confianza en imágenes fuera de distribución.
- Uso ético y legal: el modelo está orientado a resolver CAPTCHAs, lo que puede vulnerar los términos de servicio de CNKI u otros sitios; su uso debe limitarse a entornos autorizados (investigación, pruebas de seguridad, automatización con permiso explícito).
- No se documentan sesgos demográficos ni de otro tipo, pero el modelo se ha entrenado con un único estilo visual de CAPTCHA, lo que introduce un sesgo de dominio muy marcado.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/gong0907/cnki-charword-captcha-ocr
- ModelScope (modelo): https://www.modelscope.cn/models/gongfan990/cnki-charword-captcha-ocr
- Hugging Face (dataset): https://huggingface.co/datasets/gong0907/cnki-charword-captcha-dataset
- ModelScope (dataset): https://www.modelscope.cn/datasets/gongfan990/cnki-charword-captcha-dataset
- GitHub (código y reporte): https://github.com/VanGong1999/zhiwang-captcha-ocr-funetune
- GitHub (código de fine-tuning): https://github.com/VanGong1999/zhiwang-captcha-ocr-funetune/tree/main/finetune/charword-dataset/ocr-finetune
- GitHub (integración FeishuAgent): https://github.com/VanGong1999/zhiwang-ca (enlace truncado en la model card original)
