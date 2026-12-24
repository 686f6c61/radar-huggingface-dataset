# fparodi/macaca3d-face-weights

## Resumen

Macaca3D-Face es un modelo 3D morfable de cara de macaco, junto con pesos de detección y registro facial, publicado por el autor `fparodi` (Felipe Parodi y coautores de la University of Pennsylvania, NIMH/NIH, Stanford, McGill y Mindspan Institute). El repositorio `fparodi/macaca3d-face-weights` reúne los checkpoints entrenados de `Macaca3D-Net`, los modelos articulados de cabeza 3D (`macaca3dmm`) y los verificadores de landmarks de PrimateFace, con el objetivo de permitir reconstrucción facial 3D y seguimiento end-to-end a partir de una sola cámara en vídeo o en imágenes.

El problema que resuelve es específico de la neurociencia y la etología: cuantificar la expresión facial y la pose tridimensional de primates no humanos (especialmente macacos rhesus y de otras especies silvestres) de forma automática, sin marcadores y con corrección de la perspectiva de la cámara. La versión actual del repositorio incluye un release unificado (`v8`, `macaca_pixel3dnet_v8.pt`, 361 MB) que reduce el error de landmarks (3,18 % NME en AFLW test300) y mejora la detección de parpadeo (ROC-AUC de 0,987).

Es relevante ahora porque publica la versión 8 como opción por defecto recomendada, con métricas de rendimiento en GPU RTX 4090 (111/82/430 FPS en recorte) y un modelo articulado de 49 controles de expresión y 6 articulaciones móviles, bajo licencia MIT y con pesos en PyTorch, ONNX y TorchScript. No es un modelo de lenguaje: es un pipeline de visión por computador para primates.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Macaca3D-Net: codificador DINOv2-Base de una sola imagen con puente de expresión acotado anatómicamente y máscara de 5 clases (cara, boca, pelaje, etc.) sobre un modelo 3D morfable articulado (MM) de macaco |
| Parametros totales | no disponible (repositorio de 1,5 GB con varios pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; ventana de una imagen o fotograma) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos en precisa: PyTorch (.pt), ONNX, TorchScript (.ts) y NumPy (.npz) |
| Idiomas soportados | no aplica (no es un modelo de texto; etiquetas y código en inglés) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch), `.onnx`, `.ts` (TorchScript), `.npz` (NumPy) |
| Tamaño de repositorio | 1,5 GB |
| Mesh de seguimiento | 6.195 vértices; malla CT completa de 24.679 vértices mediante matriz de sobremuestreo |
| Controles de expresión | 49 en `macaca3dmm_v1`; añade parpadeo y oreja bilateral en `macaca3dmm_v3`; control de boca/colmillos en `macaca3dmm_v5` |
| Puntos de referencia | 68 landmarks calibrados (PrimateFace) |

## Arquitectura y entrenamiento

El pipeline combina varias piezas. La principal es `Macaca3D-Net`, un regresor de una sola imagen que toma como entrada una imagen o fotograma y predice parámetros del modelo 3D morfable de macaco. El codificador es DINOv2-Base; sobre él se aplica un puente de expresión con restricciones anatómicas (para que las expresiones predichas caigan en un rango fisiológicamente plausible) y una máscara de 5 clases que cubre cara, boca y pelaje. La salida se acopla al modelo articulado 3D (MM), que en la versión `v1` tiene 6 articulaciones móviles y 49 controles de expresión; las versiones `v3` y `v5` añaden controles de oreja bilateral, párpados, boca con "bared-teeth" y parpadeo.

Junto a la red principal, el repositorio incluye un detector de cara Macaca `primateface_rfdetr_m_v21.onnx` (RF-DETR-Medium, 115 MB) y un verificador de 68 landmarks `primateface_rtmpose_m_v21.ts` (RTMPose-M, TorchScript, 60 MB). También se incluye un optimizador por imagen denominado `Macaca3D-Opt` (`--mode accurate`) que resuelve la perspectiva de cámara a partir de landmarks y del modelo 3D, y una matriz de sobremuestreo (`S_up_coarse_to_fine.npz`) que eleva la malla de 6.195 vértices a 24.679 con 0,14 mm de diferencia media de superficie.

No se documenta en la información disponible el número de imágenes o fotogramas de entrenamiento, la composición exacta de los datos, ni si se usaron técnicas de RLHF o DPO (no procede en este tipo de modelo). Sí se mencionan datos de evaluación: el conjunto `test300` de AFLW (para landmarks), el conjunto `QC`, vídeos de macacos rhesus, imágenes de cuatro especies de macacos silvestres y pruebas de parpadeo y de boca cerrada.

## Capacidades

- Reconstrucción facial 3D de una sola imagen a partir de una foto del rostro de un macaco.
- Seguimiento 3D de cabeza end-to-end a partir de vídeo de una sola cámara, con suavidad temporal en la pose de la cabeza y sesgo reducido por ángulo de visión en la apertura de la boca.
- Predicción de 68 landmarks faciales calibrados de primates.
- Detección automática de la cara del macaco con RF-DETR-Medium y verificación de visibilidad de puntos clave con RTMPose-M.
- Modelado de expresiones articuladas: 49 controles de expresión, 6 articulaciones, apertura y cierre de boca, colmillos, párpados y parpadeo, y colocación bilateral de orejas.
- Estimación de distancia focal teleobjetivo en el modo extendido (`v6`).
- Filtrado de vistas traseras de la cabeza (`--min-eye-vis 0,30`) y clasificación de visibilidad anatómica en 6 partes.
- Optimización de perspectiva por imagen (`Macaca3D-Opt`) para pruebas de hipótesis entre grupos filmados con ángulos de cámara distintos: 4,2 % de tasa de contraste nulo y 5,0 % en conjunto held-out, frente a 99,4–99,9 % para ratios 2D sin procesar.
- No se documentan capacidades de generación de texto, tool calling, agentes ni audio.

## Casos de uso

- Cuantificación de expresiones faciales en estudios de etología y neurociencia: el modelo convierte vídeos de primates en series temporales de apertura de boca, parpadeo y pose 3D, sustituyendo el etiquetado manual de fotogramas.
- Seguimiento de primates en libertad con una sola cámara: el pipeline integra detección (RF-DETR), verificación de landmarks (RTMPose-M) y reconstrucción 3D, sin calibración previa, útil para censos y estudios de comportamiento.
- Análisis de vídeos históricos o de campo con ángulos de cámara heterogéneos: el modo `accurate` (`Macaca3D-Opt`) corrige la perspectiva por imagen y reduce la tasa de falsos positivos en comparación con ratios 2D sin corregir.
- Detección de parpadeo y de amenazas con dientes descubiertos: la versión `v8` alcanza ROC-AUC de 0,987 para parpadeo y una mejora sustancial en boca cerrada (30,5 % de nulo frente al 96,2 % de `v6`), adecuado para estudios de respuesta emocional.
- Reconstrucción 3D de cara de macacos a partir de archivos fotográficos: `macaca3d-face fit foto.jpg --mode accurate --high-res` produce mallas 3D listas para visualización o comparación morfométrica entre individuos y especies.
- Docencia y divulgación sobre morfología facial de primates: el modelo articulado y la wrapper Python permiten generar visualizaciones e interactuar con parámetros anatómicos en un cuaderno de Python.
- Integración en pipelines de investigación reproducibles: los pesos se descargan automáticamente mediante `huggingface_hub` y el paquete `macaca3d-face` ofrece comandos de línea de órdenes para procesamiento por lotes de sesiones de vídeo.

## Benchmarks y rendimiento

Los resultados que aparecen en la información disponible son los siguientes (no se incluyen comparaciones con modelos externos porque no se han publicado en la información):

| Metrica | Valor | Modelo / configuracion |
|---|---|---|
| Error NME en landmarks (AFLW test300) | 3,18 % (3,15 % QC) | `v8` |
| ROC-AUC de parpadeo | 0,987 (`r_EAR = 0,873`) | `v8` |
| Nulo de apertura cerrada con Δ=60 % | 30,5 % (vs 96,2 % de `v6`) | `v8` |
| ROC-AUC adversarial de apertura pequeña | 0,655 / 0,819 | `v8` |
| Proxy de identidad en vídeo entre poses | 0,701 | `v8` |
| FPS de recorte (RTX 4090) | 111 / 82 / 430 | `v8` |
| ROC-AUC de parpadeo (ojo cerrado) | 0,965 | `v6` |
| Error mediano en oreja visible bilateral | 8,5 px (-65,5 %) | `v6` |
| Tasa de contraste nulo (Macaca3D-Opt) | 4,2 % (5,0 % held-out) | `accurate` |
| Diferencia media de superficie en malla 24.679 vértices | 0,14 mm | `S_up_coarse_to_fine.npz` |

## Requisitos de hardware

- Inferencia en GPU NVIDIA: el modelo `Macaca3D-Net` (361 MB en `v8`) y la malla 3D (`macaca3dmm_v5.npz`, 52 MB) caben con holgura en GPUs de consumo. Los 3,18 GB de pesos combinados permiten cargar el detector ONNX, el verificador RTMPose y la red principal en una GPU de 8–12 GB.
- GPU recomendadas: la documentación cita mediciones en RTX 4090 (111, 82 y 430 FPS en recorte para `v8`). Cualquier GPU con soporte CUDA y al menos 8 GB es suficiente; en CPU la ejecución es posible pero más lenta.
- GPU de consumo: compatible con tarjetas RTX 3060, 4060, 4070, 4080 y 4090, así como con Apple Silicon mediante MPS, aunque no hay latencias documentadas en estas plataformas.
- Opciones de despliegue: paquete Python `macaca3d-face` con descarga automática de pesos vía `huggingface_hub`; ejecución directa de PyTorch (`.pt`), ONNX Runtime para el detector y TorchScript para RTMPose-M. No se documenta integración con vLLM, llama.cpp ni Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: 111 / 82 / 430 FPS en recorte (`v8`, RTX 4090). No se documentan latencias de extremo a extremo del pipeline completo ni throughput en otros tamaños de entrada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos equivalentes de reconstrucción 3D de cara de primates en la información disponible. Como referencia de la categoría general de modelos 3D morfables empleados en seguimiento facial, se listan alternativas habituales, pero los datos comparativos para primates no están disponibles.

| Modelo | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Macaca3D-Face (`v8`) | Modelo 3D morfable + red de regresión de imagen | Macacos, articulado, 6 articulaciones, 49 controles | MIT | Hugging Face y paquete Python |
| DECA / EMOCA | Modelo 3D morfable facial humano | Caras humanas, con expresiones | Licencias académicas propias | Pesos públicos bajo condiciones |
| FLAME | Modelo paramétrico facial humano | Cara humana 3D | Licencia de uso restringido | Público con registro |
| BFM / Basel Face Model | Modelo 3D facial humano | Caras humanas | Licencia BFM | Registro |

La comparación directa con estas alternativas no está disponible, ya que ninguna modeliza primates no humanos. La ventaja documentada de Macaca3D-Face frente a otros enfoques es su licencia MIT y la disponibilidad de un modelo articulado abierto para macacos.

## Limitaciones y advertencias

- Es un modelo para primates no humanos; no es una herramienta para rostros humanos, text-to-image ni texto.
- La etiqueta `3d-face-reconstruction` del repositorio puede llevar a confusión con modelos de cara humana.
- El número de imágenes y vídeos de entrenamiento no está documentado; no es posible evaluar la cobertura por especie, iluminación o tipo de cámara.
- La utilización de modo `accurate` (`Macaca3D-Opt`) puede ser computacionalmente más costosa por imagen al resolver la perspectiva; no hay estimación de latencia publicada.
- La detección de mặt con RF-DETR y RTMPose tiene una clase de visibilidad anatómica en 6 partes; las oclusiones fuertes o los ángulos traseros requieren activar `--min-eye-vis` para evitar falsos positivos.
- La licencia MIT permite uso comercial y modificación, con atribución del aviso de copyright. Conviene revisar el archivo de licencia del repositorio al redistribuir.
- Existen varias versiones de checkpoint (`v3`, `v6`, `v8`, `accurate`) con diferencias sustanciales en el comportamiento (por ejemplo, nulo de boca cerrada de 30,5 % en `v8` frente a 96,2 % en `v6`); elegir mal el checkpoint puede sesgar los resultados.
- Es un proyecto de investigación académica (preprint o artículo en eLife, 2026) y no se han documentado pruebas en producción a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fparodi/macaca3d-face-weights
- Página del proyecto y documentación: https://pipeparodi.com/macaca3d-face/
- Demo interactiva en Hugging Face Spaces: https://huggingface.co/spaces/fparodi/macaca3d-face
- Cita: Parodi, F. et al. "Macaca3D-Face: an open 3D face model and end-to-end single-camera tracker for macaques", eLife, 2026.
