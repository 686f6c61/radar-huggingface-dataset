# hieuhi/medischedule-derm-v4-convnext

## Resumen
`hieuhi/medischedule-derm-v4-convnext` es un modelo de clasificación de imágenes dermatológicas desarrollado por el usuario `hieuhi` como componente del proyecto MediSchedule (`ai-service`). Se trata de un fine-tune de `facebook/convnext-base-384-22k-1k` (ConvNeXt-base con entrada de 384x384 píxeles) entrenado para clasificar 14 enfermedades cutáneas comunes en un esquema de 14 clases.

El modelo resuelve el problema de triaje inicial de afecciones dermatológicas a partir de fotografías de piel, orientado a un servicio de orientación sanitaria especializada. Su relevancia radica en la exclusión explícita de imágenes de benchmarks del conjunto de entrenamiento (usando cinco fuentes: SCIN, Fitzpatrick17k, DermNet-86, DermNet-23 y SD-198), lo que busca reducir la contaminación de pruebas y mejorar la validez de la evaluación reportada.

El checkpoint tiene 87.580.814 parámetros y ocupa aproximadamente 0,4 GB en el repositorio del Hub, con pesos en formato safetensors y etiquetas para la librería `transformers`. La model card no publica información de licencia ni de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-base (384x384), red convolucional moderna tipo ConvNeXt para clasificación de imágenes |
| Parametros totales | 87.580.814 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen de 384x384 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de PyTorch/ONNX no documentada por el autor) |
| Idiomas soportados | no disponibles (las etiquetas de clase están en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,4 GB) |

## Arquitectura y entrenamiento
Se trata de un fine-tune de `facebook/convnext-base-384-22k-1k`. ConvNeXt-base es una CNN pura inspirada en el diseño de Transformers (bloques residuales con normalización LayerNorm, convoluciones 7x7 depthwise invertidas y estructura macro 4 etapas). La entrada de trabajo es de 384x384 píxeles, lo que implica un coste de inferencia superior al de variantes de 224x224.

El autor documenta que el entrenamiento se realizó sobre el conjunto `derm-v4`, compuesto por 5 fuentes limpias: SCIN, Fitzpatrick17k, DermNet-86, DermNet-23 y SD-198, con exclusión total de las imágenes usadas en benchmarks. El número exacto de imágenes, épocas, función de pérdida, hiperparámetros de optimización y si hubo aumento de datos o rebalanceo de clases no están disponibles en la model card. El autor menciona una temperatura de calibración de 1.2 que se carga automáticamente desde `ai-service` para ajustar la confianza de las probabilidades.

## Capacidades
- Clasificación de imágenes de piel en 14 clases diagnósticas: Acne, Cellulitis_Bacterial, Contact_Dermatitis, Eczema_Atopic, Folliculitis_Furuncle, Herpes_Zoster, Lichen_Prurigo, Nail_Fungus, Psoriasis, Scabies_Bites, Seborrheic_Dermatitis, Tinea_Fungal, Urticaria y Warts_Molluscum.
- Inferencia de imagen única mediante el pipeline `image-classification` de `transformers`.
- Etiquetas de clase en inglés, compatibles con `id2label`/`label2id` de la configuración de Hugging Face.
- Compatible con endpoints del Hub (`endpoints_compatible`).
- Calibración de temperatura configurable (1.2) para suavizar o afinar las probabilidades de salida.
- No se documentan capacidades de generación de texto, visión a lenguaje, tool calling, agentes, audio ni multilingüismo.

## Casos de uso
- Triaje inicial de afecciones cutáneas: el modelo asigna una de las 14 clases con una probabilidad calibrada, útil como primer filtro en servicios de teledermatología antes de derivar a consulta médica.
- Aplicación móvil de orientación sanitaria: integrado en el back-end de `ai-service`, permite al usuario subir una foto y recibir una categoría probable y una recomendación de especialista, siempre con aviso de que no sustituye al diagnóstico médico.
- Validación de modelos en conjunto real de teléfono: la métrica SCIN Real-Phone (Top-1 0.5091, Top-3 0.8152) sirve para evaluar su comportamiento fuera de las distribuciones clínicas controladas.
- Filtrado y enrutamiento en hospitales o clínicas: selección automática de la especialidad o del protocolo de gestión para casos como Psoriasis, Eczema_Atopic o Tinea_Fungal, reduciendo el tiempo de espera en recepción.
- Anotación asistida en investigación dermatológica: preetiquetado de grandes lotes de imágenes de piel para un posterior re-etiquetado por un dermatólogo, acelerando la curación de datasets.
- Monitorización de evolución de lesiones: con un histórico de fotos del mismo paciente, el modelo puede dar una señal de clase y confianza para alertar de cambios; siempre como apoyo, no como diagnóstico.
- Sistemas de alerta en Salud Pública o telemedicina rural: clasificación rápida de imágenes recibidas por mensajería en contextos con poco acceso a especialistas.

## Benchmarks y rendimiento
Datos publicados por el autor en la model card. No se han publicado resultados de benchmarks públicos adicionales (MMLU, HumanEval, GSM8K, ImageNet u otros) en la información disponible.

| Metrica | Valor |
|---|---|
| Val Top-1 | 0.6916 |
| Val Top-3 | 0.8943 |
| Val Macro-F1 | 0.6986 |
| SCIN Real-Phone Val Top-1 | 0.5091 |
| SCIN Real-Phone Val Top-3 | 0.8152 |

## Requisitos de hardware
- VRAM estimada para inferencia en FP32: en torno a 0,35 GB para los pesos, más activaciones; con lotes pequeños no supera 1-2 GB.
- VRAM en FP16/BF16: aproximadamente 0,2 GB de pesos, con margen amplio para batch.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 2 GB o más (por ejemplo, GTX 1650, RTX 3050, RTX 4060, RTX 4090). También es viable en CPU para lotes pequeños, aunque con mayor latencia.
- GPU recomendadas para producción con tráfico alto: A10, L4, A100, H100 si se requiere throughput elevado; para desarrollo, RTX 3060/4070/4090 son suficientes.
- Opciones de despliegue: `transformers` en Python (pipeline `image-classification`), servidor de inferencia tipo `torchserve`, ONNX Runtime (exportación manual), Hugging Face Inference Endpoints (`endpoints_compatible`) y `text-embeddings-inference` no aplica; vLLM/llama.cpp/Ollama no son aplicables por ser un modelo de visión CNN. También es posible exportar a Core ML o TFLite para móvil.
- Latencia y throughput: no disponibles; dependerán del hardware y del tamaño de lote. La entrada de 384x384 implica más operaciones que variantes de 224x224.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hieuhi/medischedule-derm-v4-convnext | 87,6 M | 384x384 px | Val Top-1 0.6916, Macro-F1 0.6986 | no disponible | Hugging Face |
| facebook/convnext-base-384-22k-1k (base) | ~88 M | 384x384 px | ImageNet-1k Top-1 ~85,8 % (referencia pública del base) | no disponible en la info | Hugging Face |
| Modelos dermatológicos basados en ViT (p. ej. variantes DINOv2/ViT fine-tuneadas para piel) | 80-300 M | 224x224 px | no disponible en la info | variable | variable |

La comparación con alternativas concretas (por ejemplo, otros fine-tunes dermatológicos en el Hub) no está disponible en la información proporcionada; los datos de la fila del base corresponden a la ficha pública del modelo original y se incluyen solo como referencia de la arquitectura.

## Limitaciones y advertencias
- Aviso médico explícito del autor: el modelo solo sirve como apoyo para el triaje inicial y no sustituye el diagnóstico de un médico. No debe usarse como dispositivo médico sin las certificaciones oportunas.
- Sesgos: el conjunto de entrenamiento proviene de 5 fuentes con distribuciones demográficas y de tono de piel distintas; los datos de Fitzpatrick17k sugieren cobertura limitada en fototipos altos, pero el autor no publica métricas por subgrupo.
- Rendimiento en fotos de móvil reales: el propio autor reporta una caída notable frente al val set (Top-1 0.5091 en SCIN Real-Phone frente a 0.6916 en val), lo que advierte de un dominio de aplicación más difícil del que sugiere la métrica principal.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede asignar una clase con alta confianza a imágenes fuera de las 14 categorías (out-of-distribution), sin mecanismo de rechazo documentado.
- Limitación de idioma: las etiquetas de clase están en inglés; cualquier interfaz en castellano requiere mapeo manual.
- Licencia: no disponible, por lo que no se puede confirmar si el uso comercial está permitido. Es un bloqueante para producción comercial hasta que el autor lo aclare.
- El modificador de temperatura (1.2) se aplica por parte de `ai-service`; si se usa el modelo de forma aislada, las probabilidades no estarán calibradas.
- No hay información de versiones, cambios ni mantenimiento más allá de las fechas del Hub (creado y actualizado el 2026-12-28).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hieuhi/medischedule-derm-v4-convnext
- Modelo base: https://huggingface.co/facebook/convnext-base-384-22k-1k
- Paper de ConvNeXt (referencia de arquitectura): https://arxiv.org/abs/2201.03545
- Dataset SCIN: https://github.com/google-research-datasets/scin
- Dataset Fitzpatrick17k: https://github.com/mattgroh/fitzpatrick17k
- Dataset DermNet (referencia general): https://dermnetnz.org/
- Dataset SD-198: no disponible en la información proporcionada
- Repositorio o demo de MediSchedule: no disponible en la información proporcionada
