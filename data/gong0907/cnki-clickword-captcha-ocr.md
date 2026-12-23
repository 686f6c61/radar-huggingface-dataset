# gong0907/cnki-clickword-captcha-ocr

## Resumen

`cnki-clickword-captcha-ocr` es un conjunto de activos de inferencia desarrollado por el usuario gong0907 para resolver el CAPTCHA de tipo `clickWord` de CNKI (la plataforma China National Knowledge Infrastructure, conocida como 知网). El reto consiste en una imagen fija de 310×155 píxeles con cuatro caracteres chinos (tres objetivos y un distractor) y una lista `wordList` de tres caracteres que el usuario debe pulsar en orden. El repositorio empaqueta tres componentes: un clasificador cerrado de 487 clases basado en ResNet18 @ 64×64, un detector de glifos estilo CenterNet (ResNet18 + FPN, entrada 256×128) y una matriz de plantillas de fuente de 487 caracteres × 90 ángulos.

El sistema no es un modelo de lenguaje: es un pipeline de visión por computador especializado en un dominio muy acotado (las tres imágenes de fondo fijas `bg6.png`, `bg8.png` y `bg9.png`). Combina diferenciación de fondo, clasificación, coincidencia de plantillas y una búsqueda global sobre las 4P3 = 24 permutaciones posibles de los cuatro candidatos contra los tres caracteres objetivo. El autor reporta un 100 % (588/588) en su conjunto de test fijo y una precisión por carácter del 98,30 %.

Su relevancia es práctica: demuestra que un CAPTCHA aparentemente complejo puede resolverse con modelos pequeños (ResNet18) y lógica determinista cuando el espacio de fondo y el vocabulario están cerrados. Todo el pipeline corre en CPU con ONNX Runtime, sin necesidad de GPU ni de PyTorch en tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador ResNet18 (timm) @ 64×64 + detector CenterNet (ResNet18 + FPN) @ 256×128 + matriz de plantillas de fuente |
| Parametros totales | no disponible (pesos en repo de 0,3 GB; no se desglosa el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en FP32 PyTorch y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | zh, en (etiquetas del repo; el vocabulario real son 487 caracteres chinos) |
| Licencia | no disponible |
| Formato de pesos | PyTorch checkpoint (`.pt`) y ONNX (`.onnx`); assets en `.json`, `.png` y `.npy` |

## Arquitectura y entrenamiento

El clasificador es un ResNet18 de `timm` con 487 clases de salida, entrenado sobre recortes cuadrados de 64×64 obtenidos al expandir un 15 % el marco de cada glifo. El conjunto de entrenamiento combina 18 772 recortes reales de las 4 708 imágenes de train (14 124 marcos de caracteres objetivo más 4 648 pseudoetiquetas de distractor con puntuación de plantilla ≥ 0,90) y un pool sintético de 60 000 recortes del que se muestrean 24 000 por época. Se entrenó 10 épocas con autocast bf16, EMA de 0,998 y label smoothing de 0,1 sobre MPS (Apple Silicon).

El detector es un CenterNet con backbone ResNet18 y FPN, entrada 256×128, mapa de calor con stride 4 y regresión de ancho/alto y desplazamiento. Se entrenó con las 4 708 imágenes reales de train (cuatro marcos exactos por imagen) más 10 000 imágenes sintéticas generadas por una réplica inversa del generador de AJ-Captcha (487 caracteres, fuente `WenQuanZhengHei.ttf`, tres fondos, cuatro ranuras, rotación y color aleatorios). Se detuvo tras 2 épocas por early stopping. Los datos sintéticos se calibraron para igualar la distribución real: ancho y alto medios de 28,07×28,29 frente a 27,56×27,76 en datos reales.

La tercera pieza es `template_matrix.npy`, una matriz float32 de forma (43 830, 784) que contiene 487 caracteres × 90 ángulos (−45° a 44°) en plantillas de 28×28 normalizadas L2. Se usa como puntuación auxiliar de verificación mediante similitud coseno contra la máscara alfa del glifo, con peso 1,0 sumado al log-probabilidad del clasificador. La coincidencia global con `wordList` enumera las 24 permutaciones 4P3 y maximiza la suma de puntuaciones.

## Capacidades

- Detección y clasificación de caracteres chinos en imágenes de CAPTCHA CNKI `clickWord` de 310×155 píxeles.
- Vocabulario cerrado de 487 caracteres chinos, alineado con la lista `HAN_ZI` de AJ-Captcha.
- Localización de glifos mediante dos vías: diferenciación de fondo (principal) y detector CenterNet (respaldo cuando el fondo no coincide).
- Coincidencia de plantillas de fuente con invariancia a rotación (90 ángulos) para verificación cruzada.
- Resolución global del reto: emparejamiento de los tres caracteres de `wordList` con los cuatro candidatos y devolución de tres puntos de clic en coordenadas originales.
- Estimación de confianza posterior y margen entre la mejor y la segunda mejor asignación; el pipeline devuelve fallo si `conf < 0,60` o `margin < 0,50`.
- Inferencia pura en CPU con ONNX Runtime, sin dependencia de PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües generales.

## Casos de uso

- Automatización de pruebas de integración contra portales que sirvan CAPTCHA CNKI: el pipeline devuelve los tres puntos de clic en coordenadas originales, lo que permite encadenarlo a un driver de navegador sin intervención humana.
- Investigación sobre seguridad de CAPTCHAs: sirve como referencia reproducible para medir la robustez de un esquema `clickWord` con fondo y vocabulario cerrados, con un conjunto de test fijo de 588 imágenes.
- Evaluación de pipelines híbridos de visión determinista más red neuronal: el repositorio documenta cómo combinar diferenciación de fondo, un clasificador pequeño y una matriz de plantillas para superar la precisión de cada componente por separado (94,90 % del clasificador solo frente al 100 % del sistema completo).
- Extracción de glifos como caso de estudio de detección de objetos de dominio estrecho: el detector CenterNet con 4 marcos por imagen y IoU medio de 0,9117 sirve de ejemplo de entrenamiento con datos sintéticos ajustados a la distribución real.
- Despliegue en entornos sin GPU: al correr con ONNX Runtime en CPU y un repo de 0,3 GB, puede empaquetarse en contenedores ligeros o en máquinas de borde para tareas de verificación de capturas.
- Generación de datos sintéticos y aumento de vocabulario: el generador inverso descrito (487 caracteres, `WenQuanZhengHei.ttf`, tres fondos, rotación aleatoria) es reutilizable para ampliar el conjunto de entrenamiento si CNKI cambia de fuente o de fondo.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un conjunto de test fijo de 588 imágenes (partición seed=42: train 4 708 / val 588 / test 588). La métrica de éxito exige que los tres puntos de clic caigan dentro del marco exacto del glifo objetivo, criterio más estricto que la tolerancia de ±25 px del servidor.

| Esquema | Test 588 imágenes (3/3) | Métrica clave |
|---|---|---|
| Diferencia de fondo + ResNet18 + emparejamiento con `wordList` | 100 % (588/588) | Error de centro 0 px; confianza mínima 0,9434 |
| Detector CenterNet + clasificador + emparejamiento | 100 % (588/588) | Error de centro medio 0,67 px; detector sample_all4 IoU≥0,5 99,49 % |
| Clasificador + fusión con plantilla (w=2) | 100 % (588/588) | Confianza mínima 0,9656 |
| Solo plantillas de fuente (487 caracteres × 90°) | 99,83 % (587/588) | Único fallo: carácter «河» recortado por arriba |
| Solo clasificador (recortes 64×64, 487 clases) | 94,90 % (3/3) | Precisión por carácter 98,30 % (val 98,53 %) |

Métricas adicionales del detector: recall@IoU0,5 de 99,87 % en test, 100 % de centros dentro del marco objetivo, IoU medio 0,9117 y error de centro medio 0,68 px. Diferencia máxima entre ONNX y PyTorch: 1,3e-7 en el clasificador y 1,1e-5 en el detector.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Por el tamaño del repo (0,3 GB) y las arquitecturas (dos ResNet18), el consumo en memoria es del orden de centenares de megabytes, ejecutable en CPU.
- GPU recomendadas: no se documentan; el autor ejecuta la inferencia con `CPUExecutionProvider` de ONNX Runtime.
- GPU de consumo: el modelo cabe sobradamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.), aunque no es necesario.
- Despliegue: ONNX Runtime en CPU; el módulo de integración `cnki_local_models.py` solo requiere `numpy`, `Pillow`, `onnxruntime` y `python-dotenv`. Las versiones PyTorch (`cls_00_cls3_r18_64.pt`, `det_best.pt`) se cargan con `torch.load(..., weights_only=False)`.
- Latencia y throughput: no disponibles. El pipeline incluye diferenciación de fondo, clasificación de cuatro recortes, producto matricial contra 43 830 plantillas y enumeración de 24 permutaciones, pero no se publican tiempos por imagen.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencias cualitativas del mismo dominio, el autor cita AJ-Captcha (cuyo generador se replicó inversamente para producir datos sintéticos y cuya lista `HAN_ZI` define el vocabulario de 487 caracteres) y el propio esquema `clickWord` de CNKI como objetivo. No se ofrecen parámetros, contexto ni rendimiento de esas alternativas, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- El 100 % reportado corresponde exclusivamente al conjunto de test fijo de 588 imágenes del propio dataset; no hay validación externa.
- La ruta principal de localización depende de que el fondo sea una de las tres imágenes fijas (`bg6.png`, `bg8.png`, `bg9.png`). Si CNKI cambia el fondo, esa vía falla y el sistema recurre al detector CenterNet, con precisión no garantizada en ese escenario.
- Si cambian la fuente o el vocabulario, tanto la matriz de plantillas como el clasificador de 487 clases quedan inservibles y requieren recolección de datos y reentrenamiento.
- La licencia no está disponible, por lo que no puede asumirse uso comercial sin consultar al autor.
- El uso previsto es la resolución automatizada de CAPTCHAs, lo que puede contravenir los términos de servicio de CNKI y la legislación aplicable en materia de acceso automatizado; debe evaluarse antes de cualquier despliegue en producción.
- El pipeline devuelve fallo explícito cuando la confianza posterior es inferior a 0,60 o el margen inferior a 0,50, lo que traslada la decisión a un sistema de respaldo (visión o intervención humana); no es un resolvedor autónomo garantizado.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera del dominio de las imágenes CNKI de 310×155; el modelo no generaliza a otros CAPTCHAs ni a OCR de texto libre.
- El vocabulario está limitado a 487 caracteres chinos; no cubre el rango completo de hanzi ni otros alfabetos, pese a la etiqueta `en` del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gong0907/cnki-clickword-captcha-ocr
- Modelo en ModelScope: https://www.modelscope.cn/models/gongfan990/cnki-clickword-captcha-ocr
- Código y reporte en GitHub: https://github.com/VanGong1999/zhiwang-captcha-ocr-funetune
- Código de entrenamiento y evaluación: https://github.com/VanGong1999/zhiwang-captcha-ocr-funetune/tree/main/finetune/clickword-dataset/finetune
- Dataset en Hugging Face: https://huggingface.co/datasets/gong0907/cnki-clickword-captcha-dataset
- Dataset en ModelScope: https://www.modelscope.cn/datasets/gongfan990/cnki-clickword-captcha-dataset
