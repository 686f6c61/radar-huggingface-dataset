# fhi/weld-seam-polar-rgb-mask2former

## Resumen

`fhi/weld-seam-polar-rgb-mask2former` es un checkpoint de segmentación de instancias basado en Mask2Former con backbone Swin-Small, afinado por el instituto Fraunhofer Italia (usuario `fhi`) para la detección y segmentación de cordones de soldadura en imágenes industriales. El modelo forma parte de un conjunto de nueve checkpoints publicados junto al artículo *Polarimetric versus RGB imaging for weld seam segmentation*, que compara el rendimiento de la segmentación cuando la entrada es una imagen RGB convencional frente a imágenes polarimétricas.

La arquitectura es la de Mask2Former universal para segmentación, con un transformer decoder que predice máscaras y clases mediante consultas de máscara, inicializado desde `facebook/mask2former-swin-small-coco-instance`. El modelo está especializado en una única clase (`Weld`), por lo que su salida es sustancialmente más simple que la de un segmentador generalista.

Su relevancia radica en que aplica modelos de segmentación de propósito general al control de calidad en soldadura, un caso de uso industrial donde la precisión de la máscara condiciona la inspección automática. La publicación incluye el dataset, el código de entrenamiento y los umbrales operativos por checkpoint en `runs.csv`, lo que facilita la reproducibilidad y la comparación entre variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mask2Former (transformer decoder con consultas de máscara) con backbone Swin-Small |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada configurable en el `Mask2FormerImageProcessor`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de PyTorch) |
| Idiomas soportados | no aplica (modelo de imagen; sin capacidades de texto) |
| Licencia | `other`, `same-as-base-model` (los términos de `facebook/mask2former-swin-small-coco-instance`) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Mask2Former: un backbone Swin-Small extrae características multi-escala y un transformer decoder con consultas aprendidas genera máscaras binarias y predicciones de clase. Se inicializa desde el checkpoint `facebook/mask2former-swin-small-coco-instance`, preentrenado en COCO, y se afina sobre el dataset `fhi/weld-seam-polar-rgb` con una única clase (`Weld`).

El artículo asociado compara imágenes RGB con imágenes polarimétricas para la segmentación de cordones de soldadura, y el repositorio publica nueve checkpoints (Swin-S) correspondientes a distintos experimentos y pliegues de validación. El archivo `runs.csv` del repositorio lista cada checkpoint junto con su experimento, umbral operativo y métricas de test. No se dispone en la información proporcionada del número de tokens, composición exacta del dataset, ni de si se aplicó RLHF/DPO (no aplicable en un modelo de segmentación).

## Capacidades

- Segmentación de instancias de imágenes con una única clase: `Weld` (cordón de soldadura).
- Procesamiento de imágenes RGB y, según la variante del checkpoint, de entradas polarimétricas (el conjunto de nueve checkpoints cubre ambos tipos de imagen).
- Integración directa con `transformers` mediante `Mask2FormerForUniversalSegmentation` y `Mask2FormerImageProcessor`.
- Inferencia por lotes y en GPU estándar de PyTorch.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión generalista ni audio.

## Casos de uso

- Inspección automática de soldadura en línea de producción: el modelo segmenta el cordón de soldadura en cada imagen capturada por la cámara industrial y permite medir ancho, longitud y continuidad del cordón para detectar defectos geométricos.
- Control de calidad en fabricación de estructuras metálicas: integrado en un pipeline de visión que compara la máscara predicha con la máscara de referencia CAD para validar la posición y forma del cordón.
- Sistemas de visión con iluminación polarimétrica: las variantes entrenadas con imágenes polarimétricas permiten reducir el impacto de reflejos especulares en superficies metálicas, un problema habitual en la inspección de soldadura.
- Robótica de soldadura: la máscara segmentada puede alimentar un lazo de control que ajuste la trayectoria del robot o la potencia del arco según la geometría detectada.
- Investigación en visión industrial: el conjunto de nueve checkpoints y `runs.csv` permiten reproducir la comparativa RGB frente a polarimétrico del artículo y servir de línea base para nuevos métodos.
- Etiquetado asistido de datasets: el modelo puede preanotar máscaras de cordón de soldadura en imágenes nuevas y reducir el coste de anotación manual, con revisión humana posterior.
- Detección de discontinuidades: combinado con post-procesado morfológico sobre la máscara, permite localizar interrupciones o estrechamientos del cordón que indiquen defectos de soldadura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio del autor indica que `runs.csv` contiene las métricas de test de cada checkpoint, pero los valores concretos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,5 GB, por lo que la inferencia en precisión completa requiere del orden de 3-4 GB de VRAM, y en fp16 aproximadamente 2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son adecuadas según el volumen de inferencia.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 3060, RTX 4060).
- Opciones de despliegue: `transformers` (PyTorch), exportación a ONNX o TensorRT para producción, y despliegue en servidores de inferencia compatibles con `transformers`. No se menciona soporte de llama.cpp, Ollama ni vLLM (no aplicables a un modelo de segmentación de imagen).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fhi/weld-seam-polar-rgb-mask2former` | no disponible (Swin-S) | imagen RGB o polarimétrica | Segmentación de instancias, 1 clase (`Weld`) | same-as-base-model | Hugging Face |
| `facebook/mask2former-swin-small-coco-instance` | no disponible (Swin-S) | imagen RGB | Segmentación de instancias, 80 clases COCO | Licencia de Meta (ver model card) | Hugging Face |
| Otros checkpoints del mismo autor (`runs.csv`) | no disponible (Swin-S) | RGB o polarimétrico según variante | Segmentación de instancias, 1 clase (`Weld`) | same-as-base-model | Hugging Face |

La comparativa con modelos de segmentación genéricos (por ejemplo, Mask2Former COCO o Mask R-CNN) no es directa porque este checkpoint está especializado en una única clase industrial y no se han publicado métricas comparativas en la información disponible.

## Limitaciones y advertencias

- El modelo está entrenado para una sola clase (`Weld`); no detecta otros objetos ni clases genéricas.
- No se han publicado métricas de rendimiento en la información disponible, por lo que no es posible evaluar su precisión sin consultar `runs.csv` en el repositorio del autor.
- La licencia es `same-as-base-model`, heredada de `facebook/mask2former-swin-small-coco-instance`; es necesario revisar los términos de la licencia base antes de un uso comercial.
- El dominio de aplicación es específico (imágenes de soldadura, posiblemente con condiciones de iluminación y cámara concretas); el rendimiento puede degradarse fuera de ese dominio.
- Riesgo de alucinación de máscaras en imágenes sin cordón de soldadura: al estar entrenado con una única clase, puede predecir máscaras `Weld` espurias en imágenes fuera de distribución.
- No dispone de capacidades de texto, razonamiento ni multilingües; no debe usarse como modelo de lenguaje.
- El checkpoint concreto `fhi/weld-seam-polar-rgb-mask2former` corresponde a una de las nueve variantes del estudio; es necesario identificar en `runs.csv` a qué experimento y umbral operativo corresponde antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fhi/weld-seam-polar-rgb-mask2former
- Modelo base: https://huggingface.co/facebook/mask2former-swin-small-coco-instance
- Dataset: https://huggingface.co/datasets/fhi/weld-seam-polar-rgb
- Código: https://github.com/fraunhofer-italia/weld-seam-polar-rgb
