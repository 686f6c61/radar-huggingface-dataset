# JiaZL/STAMP-2B-uni

## Resumen

STAMP-2B-uni es un modelo de lenguaje multimodal (MLLM) de 2.208 millones de parámetros desarrollado por JiaZL y asociado al grupo HKUST-LongGroup, presentado en el paper de CVPR 2026 "STAMP: Simultaneous Textual All-Mask Prediction" (arXiv:2512.00395). Su objetivo es resolver el conflicto entre la generación de texto autoregresiva y la predicción de máscaras de segmentación, permitiendo realizar diálogo y segmentación de forma simultánea con una latencia de inferencia reducida.

El modelo se construye sobre la arquitectura Qwen2-VL (tag `qwen2_vl`) y añade una cabeza de predicción de máscaras que predice primer plano y fondo para un objetivo descrito en lenguaje natural. La variante "uni" corresponde al diseño STAMP base (una clase objetivo); la extensión STAMPlus soporta listas estructuradas con múltiples clases de salida. Los pesos se distribuyen en formato safetensors con un tamaño de repositorio de 4.4 GB y licencia Apache 2.0.

Es relevante ahora porque propone un enfoque de predicción "all-mask" en paralelo a la generación textual, evitando la penalización de latencia que supone generar secuencias de texto largas para tareas de segmentación referida. La inferencia requiere clonar el repositorio de código del proyecto y, opcionalmente, refinar las máscaras con SAM-H (Segment Anything Model ViT-H).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en Qwen2-VL con cabeza de segmentación (all-mask prediction) |
| Parámetros totales | 2.208.564.737 (≈2,2 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

STAMP se basa en un modelo de lenguaje multimodal de la familia Qwen2-VL, al que se incorpora un mecanismo de predicción simultánea de máscaras ("Simultaneous Textual All-Mask Prediction"). En lugar de generar secuencias de tokens que codifiquen la máscara, el modelo predice de forma paralela los logits de primer plano y fondo para el objetivo indicado en la consulta, reduciendo la latencia asociada a la generación de texto. La variante STAMPlus generaliza el diseño a listas estructuradas con múltiples clases de salida.

El pipeline de inferencia combina el modelo con SAM-H (ViT-H) como refinador opcional: STAMP genera una máscara gruesa que se interpola al tamaño original y se pasa a SAM mediante puntos de muestreo y logits, con dos iteraciones de refinamiento en cascada. El repositorio de código define clases propias (`GenerativeSegmenter`, `segment_predictor_cache`, utilidades `compute_logits_from_mask` y `masks_sample_points`) necesarias para ejecutar el modelo. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Segmentación referida por lenguaje natural: genera máscaras de primer plano/fondo a partir de una consulta textual sobre una imagen.
- Diálogo multimodal simultáneo: produce una respuesta textual junto con la máscara en la misma pasada.
- Soporte multi-clase en la variante STAMPlus (listas estructuradas de objetivos).
- Refinamiento de máscaras mediante integración con SAM-H (ViT-H) en cascada iterativa.
- Procesamiento de imágenes con control de resolución mediante `min_pixels` y `max_pixels` (valores de ejemplo en la model card: 1024·28·28 y 1280·28·28).
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Segmentación referida en herramientas de edición de imagen: el usuario describe un objeto ("el caballo blanco") y el modelo devuelve la máscara correspondiente, que puede refinarse con SAM-H para obtener bordes precisos.
- Anotación automática de datasets de visión por computador: generación de máscaras de instancias a partir de descripciones textuales para acelerar el etiquetado en pipelines de entrenamiento.
- Robótica y manipulación guiada por lenguaje: localización de objetos descritos verbalmente en la escena para generar máscaras que alimenten módulos de agarre o navegación.
- Análisis de imágenes médicas o industriales con consultas en lenguaje natural: identificación de regiones de interés descritas por el operador, con la máscara gruesa de STAMP refinada por SAM.
- Sistemas de asistencia visual interactiva: diálogo con el usuario sobre una imagen mientras se resaltan simultáneamente los objetos mencionados, gracias a la generación conjunta de texto y máscara.
- Automatización de flujos de recorte y sustitución de fondos: integración en pipelines de postproducción donde la consulta textual define el sujeto a aislar.
- Evaluación e investigación en segmentación referida: el modelo sirve como referencia para estudiar el compromiso entre latencia de generación textual y calidad de máscara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,2 B de parámetros en precisión completa (fp32) se requieren aproximadamente 8,8 GB solo para pesos, y en bf16/fp16 aproximadamente 4,4 GB, más el consumo de activaciones y del procesador de visión.
- Refinamiento con SAM-H (ViT-H): añade aproximadamente 2,4 GB de pesos en fp32 (el ejemplo de la model card carga SAM en `torch.float32`), además de las activaciones de imagen.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cabría en GPUs consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) y en GPUs de datacenter (A100, H100).
- Cabe en GPU consumer: previsiblemente sí en GPUs con 16-24 GB de VRAM al ejecutar en bf16/fp16 y con SAM-H; no confirmado por el autor.
- Opciones de despliegue: la model card indica `inference: false` y exige clonar el repositorio de GitHub (`HKUST-LongGroup/STAMP`) y ejecutar `run_seg_ref.py` o el código Python con `GenerativeSegmenter`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card destaca que el diseño all-mask reduce la latencia frente a la generación textual de máscaras, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STAMP-2B-uni | ≈2,2 B | no disponible | Segmentación referida + diálogo multimodal | Apache 2.0 | Hugging Face + repo GitHub |
| SAM-H (ViT-H) | ≈636 M (ViT-H) | no aplica | Segmentación de imágenes (prompt-based) | Apache 2.0 | Meta AI / Hugging Face |
| Qwen2-VL (base) | 2 B / 7 B / 72 B | hasta 128K en variantes superiores | Vision-language general | Apache 2.0 (variantes 2B/7B) | Hugging Face |

Nota: la comparación con Qwen2-VL es estructural (STAMP se construye sobre esa familia), no de rendimiento; no se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- La model card marca `inference: false`: el modelo no es ejecutable directamente con los pipelines estándar de Transformers y requiere el código personalizado del repositorio de GitHub.
- Dependencia de SAM-H para el refinamiento de máscaras: sin SAM, la máscara gruesa de STAMP puede ser imprecisa en bordes.
- El diseño STAMP-2B-uni predice una única clase objetivo (primer plano/fondo); la segmentación multi-clase requiere la variante STAMPlus.
- No se han publicado datos sobre sesgos, idiomas soportados ni comportamiento fuera de dominio.
- Riesgo de alucinación en la respuesta textual del componente Qwen2-VL no evaluado en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; revisar los términos del repositorio de código asociado, que puede tener condiciones adicionales.
- Los metadatos del Hub indican 36 descargas y 1 like, lo que sugiere un modelo reciente y con poca validación comunitaria.
- No se especifican requisitos mínimos de hardware ni latencias medidas, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/JiaZL/STAMP-2B-uni
- Paper (arXiv): https://arxiv.org/abs/2512.00395
- Código (GitHub): https://github.com/HKUST-LongGroup/STAMP
- Pesos SAM-H (ViT-H): https://dl.fbaipublicfiles.com/segment_anything/sam_vit_h_4b8939.pth
- SAM-H en Hugging Face: https://huggingface.co/HCMUE-Research/SAM-vit-h
