# dronefreak/co-dino-5scale-swin-l-3x-coco

## Resumen

Co-DINO (Swin-L, 3x, COCO) es un detector de objetos basado en la familia DETR, concretamente en la variante Co-DINO derivada del esquema de entrenamiento Co-DETR ("DETRs with Collaborative Hybrid Assignments Training"), publicado en ICCV 2023 por Zhuofan Zong, Guanglu Song y Yu Liu (SenseTime X-Lab). El modelo combina un backbone Swin Transformer Large con un decodificador DINO de correspondencia húngara uno-a-uno, y emplea cabezas auxiliares de asignación uno-a-muchos (ATSS y RoI estilo Faster R-CNN) únicamente durante el entrenamiento para mejorar la discriminación de las características del codificador y acelerar la convergencia.

Este checkpoint concreto corresponde a la configuración de 5 escalas de feature pyramid, backbone Swin-L y calendario de entrenamiento 3x (36 épocas) sobre COCO 2017. El autor declara un box AP de 60,0 en COCO val2017, una cifra alta para detección de objetos de propósito general. El repositorio es un espejo no oficial de los pesos originales publicados por los autores en Google Drive; el espejo lo mantiene el usuario dronefreak para ofrecer descarga versionada, checksum y acceso estable desde Hugging Face.

Es relevante para desarrolladores que necesitan un detector de alta precisión con pesos disponibles en el Hub y una configuración reproducible, aunque su integración exige el stack OpenMMLab 1.x (MMDetection 2.25.3, MMCV-full 1.5.0, PyTorch 1.11) y no es compatible con `transformers`. No es un modelo de lenguaje: no genera texto ni razona; su única tarea es la detección de objetos en imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Co-DINO (DETR con decodificador DINO y asignación colaborativa híbrida); backbone Swin Transformer Large; FPN de 5 escalas |
| Parametros totales | 235.969.427 (según safetensors); 219,2 M en inferencia según la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones oficiales; el checkpoint se distribuye en FP32) |
| Idiomas soportados | en (etiquetas de clase COCO en inglés) |
| Licencia | unknown (los pesos originales tienen licencia no determinada; el espejo declara "undetermined") |
| Formato de pesos | .pth (PyTorch); el repo incluye también safetensors según los tags, con un total de 3,8 GB |
| Framework | MMDetection 2.x (2.25.3), MMCV-full 1.5.0, PyTorch 1.11 |
| Tarea | object-detection |
| Dataset de entrenamiento | COCO 2017 (detection-datasets/coco) |
| Calendario | 3x (36 épocas) |

## Arquitectura y entrenamiento

Co-DETR no propone una arquitectura nueva, sino un esquema de entrenamiento. Sobre un detector DETR estándar (aquí Co-DINO, con decodificador DINO de matching húngaro uno-a-uno), se añaden cabezas auxiliares que usan asignación de etiquetas uno-a-muchos: una cabeza ATSS y una cabeza RoI al estilo Faster R-CNN. Las propuestas positivas generadas por estas cabezas se realimentan al decodificador como queries adicionales, lo que hace más discriminativas las características del codificador y acelera la convergencia del entrenamiento DETR, tradicionalmente lento.

En inferencia, la configuración de este checkpoint fija `eval_module='detr'`, de modo que las cabezas auxiliares (RPN, RoI y ATSS) se descartan y solo se ejecuta la cabeza de queries Co-DINO. El backbone es Swin Transformer Large con una pirámide de 5 escalas. El entrenamiento se realizó sobre COCO 2017 con calendario 3x (36 épocas). No se dispone en la información proporcionada de detalles sobre número de tokens de imagen, composición exacta del dataset más allá de COCO, ni sobre técnicas de aumento de datos o regularización empleadas.

El checkpoint se distribuye como espejo de los pesos originales de SenseTime X-Lab, con la configuración `co_dino_5scale_swin_large_3x_coco.py` idéntica a la del repositorio oficial. No es un modelo `transformers`: requiere el código del proyecto Co-DETR y el stack OpenMMLab 1.x para la inferencia.

## Capacidades

- Detección de objetos en imágenes con 80 clases COCO (persona, vehículo, animal, mobiliario, utensilios, etc.).
- Localización con cajas delimitadoras y puntuaciones de confianza por instancia.
- Detección en vídeo y webcam mediante el script `tools/inference.py` del fork mantenido.
- Exportación de resultados en JSON (`--save-json`) para pipelines automatizados.
- Procesamiento por lotes de imágenes o carpetas completas.
- Alta precisión en objetos de escalas variadas gracias a la pirámide de 5 escalas.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un detector visual.
- Capacidad multilingüe: no aplica; las etiquetas de clase están en inglés.

## Casos de uso

- **Vigilancia y análisis de tráfico**: el modelo detecta vehículos, peatones y señales en flujos de vídeo o webcam con el script de inferencia incluido; su AP de 60,0 en COCO lo hace adecuado para conteo y seguimiento en escenas urbanas.
- **Anotación asistida de datasets**: generar preanotaciones con `--save-json` sobre imágenes nuevas y revisarlas manualmente, reduciendo el coste de etiquetado en proyectos de visión personalizados.
- **Automatización de inventario en retail**: detección de productos y estanterías en imágenes de tienda; las 80 clases COCO cubren categorías básicas y el modelo sirve como punto de partida para fine-tuning.
- **Análisis de imágenes médicas o industriales como base preentrenada**: el checkpoint COCO puede inicializar el entrenamiento de detectores específicos de dominio con el stack MMDetection, aprovechando las características de Swin-L.
- **Control de calidad en líneas de producción**: detección de defectos o piezas en imágenes de cámara industrial, integrada en un pipeline por lotes con salida JSON.
- **Moderación de contenido visual**: identificación de personas y objetos sensibles en imágenes subidas por usuarios, con umbrales de confianza configurables.
- **Investigación en detección de objetos**: reproducción de resultados Co-DETR y comparación de variantes (ResNet-50, Swin-L, ViT-L) con la misma configuración y checksum verificado.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (model-index de la model card, no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| COCO 2017 val2017 | box AP | 60,0 |

No se han publicado en la información disponible otros resultados (AP50, AP75, AP small/medium/large, latencia o throughput). No se inventan cifras adicionales.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma oficial; con 219,2 M de parámetros en inferencia y backbone Swin-L, se estima un consumo en FP32 de aproximadamente 1-2 GB solo para pesos, más activaciones y memoria del decodificador; el repo ocupa 3,8 GB.
- **GPU recomendadas**: no documentadas por el autor; por tamaño, una GPU con al menos 8-12 GB de VRAM es un punto de partida razonable, aunque no hay medición publicada.
- **¿Cabe en GPU consumer?**: previsiblemente sí en tarjetas de gama media-alta (RTX 3060 12 GB, RTX 4070, RTX 4090), aunque no hay confirmación en la información proporcionada.
- **Opciones de despliegue**: el stack requerido es MMDetection 2.25.3 + MMCV-full 1.5.0 + PyTorch 1.11; el fork `dronefreak/Co-DETR` incluye `tools/setup_codetr_env.sh` para crear el entorno conda `codetr`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de modelos comparables medidos en las mismas condiciones. La model card menciona que los autores publicaron checkpoints ViT-L en el Hub pero no los de ResNet-50 ni Swin, y que este espejo cubre la variante Swin-L. Comparativa cualitativa orientativa:

| Modelo | Backbone | Parámetros | Contexto/entrada | COCO box AP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Co-DINO 5scale Swin-L 3x (este) | Swin-L | 235,97 M (219,2 M inferencia) | imagen, FPN 5 escalas | 60,0 (declarado) | unknown | espejo en HF |
| Co-DETR ViT-L | ViT-L | no disponible | imagen | no disponible en esta ficha | no disponible | Hub oficial de los autores |
| Co-DETR ResNet-50 | ResNet-50 | no disponible | imagen | no disponible en esta ficha | no disponible | Google Drive de los autores |

No se aportan cifras de modelos alternativos porque no están en la información disponible; no se inventan.

## Limitaciones y advertencias

- **Licencia indeterminada**: la licencia de los pesos figura como "unknown"/"undetermined"; antes de un uso comercial es imprescindible aclarar los términos con los autores originales (SenseTime X-Lab).
- **Espejo no oficial**: el repositorio lo mantiene un tercero (dronefreak); no es una release oficial y podría retirarse a petición de los autores.
- **Dependencia del stack OpenMMLab 1.x**: requiere MMDetection 2.25.3, MMCV-full 1.5.0 y PyTorch 1.11; no funciona con `transformers` ni con versiones modernas de MMDetection sin adaptación.
- **Solo 80 clases COCO**: no detecta categorías fuera del vocabulario COCO sin fine-tuning.
- **Idioma**: etiquetas en inglés; no hay soporte multilingüe.
- **Riesgo de falsos positivos y negativos**: como todo detector, puede fallar en objetos ocluidos, de pequeño tamaño o en dominios distintos al de entrenamiento (COCO); no se documentan métricas de calibración.
- **Sin datos de sesgo**: no se publica análisis de sesgos por demografía, iluminación o geografía.
- **Inferencia no verificada**: el campo `inference: false` en la model card y la falta de métricas de latencia impiden garantizar rendimiento en producción sin pruebas propias.
- **Sin cuantizaciones oficiales**: no se ofrecen versiones GGUF, ONNX ni INT8; cualquier optimización corre a cargo del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/co-dino-5scale-swin-l-3x-coco
- Paper Co-DETR (ICCV 2023): https://arxiv.org/abs/2211.12860
- Paper COCO (arXiv:1405.0312): https://arxiv.org/abs/1405.0312
- Repositorio oficial Co-DETR: https://github.com/Sense-X/Co-DETR
- Fork mantenido por el autor del espejo: https://github.com/dronefreak/Co-DETR
- MMDetection 2.x: https://github.com/open-mmlab/mmdetection/tree/2.x
- Config del checkpoint en el repo: `projects/configs/co_dino/co_dino_5scale_swin_large_3x_coco.py`
- Dataset COCO en el Hub: https://huggingface.co/datasets/detection-datasets/coco
