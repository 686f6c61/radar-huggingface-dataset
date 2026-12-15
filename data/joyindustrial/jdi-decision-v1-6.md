# JoyIndustrial/JDI-Decision-V1.6

## Resumen

JDI Decision V1.6 es un modelo multimodal de decisión de 27B parámetros desarrollado por JoyIndustrial. Su función no es generar texto libre, sino recibir texto, imágenes, una pregunta y un conjunto de respuestas candidatas, y devolver una elección junto con las probabilidades asociadas a cada candidata. Está construido sobre la arquitectura Qwen3.5 (tag `qwen3_5` en el Hub) y se distribuye en formato `safetensors` para la librería `transformers`.

El modelo integra OCR online (PP-OCRv6 medium) sobre cada imagen de entrada, lo que le permite operar sobre documentos, formularios o capturas sin un pipeline de preprocesado externo. En la suite pública Decision Index Vision 0.3 obtuvo una puntuación de 85,0962 sobre 12.210 peticiones, con una latencia media de 407,03 ms y P80 de 604,68 ms medida en dos H200 con una réplica por GPU y batch size 1.

Es relevante porque cubre un nicho concreto: tareas de selección entre opciones sobre entradas visuales y textuales (clasificación, verificación, respuesta a elección múltiple) con salida probabilística calibrada, en lugar de generación abierta. El repositorio ocupa 55,8 GB e incluye los modelos OCR, scripts de reproducción y trazas de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3.5 (tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

La model card identifica el modelo como un "27B multimodal decision model" con tag de arquitectura `qwen3_5`, pipeline `image-text-to-text` y soporte de OCR online mediante PP-OCRv6 medium aplicado a cada imagen. El flujo de inferencia combina codificación de imagen y OCR online de forma concurrente por defecto (`reproduction.vision_engine:JDIVision` y `python -m reproduction.infer`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras.

Como innovación operativa destacable, el motor de inferencia ejecuta OCR e image encoding en paralelo, y la model card reporta que los modos serial, paralelo previo y paralelo optimizado devolvieron elecciones y probabilidades idénticas en todas las peticiones evaluadas, con una reducción del 7,95% en latencia media respecto al baseline serial. No se mencionan técnicas como decodificación especulativa o attention linear.

## Capacidades

- Decisión multimodal: recibe texto, imágenes, una pregunta y respuestas candidatas, y devuelve una elección con probabilidades por candidata.
- OCR online integrado (PP-OCRv6 medium) sobre cada imagen de entrada.
- Procesamiento de entradas image-text-to-text (pipeline declarado en el Hub).
- Salida probabilística calibrada apta para umbralización y ranking de candidatas.
- Modo conversacional (tag `conversational` en el Hub).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de generación libre, tool calling, agentes, matemáticas avanzadas ni audio en la información disponible.

## Casos de uso

- Verificación documental con elección múltiple: dado un escaneo de factura o formulario y una pregunta con opciones, el modelo aplica OCR online y devuelve la opción correcta con probabilidad, útil en pipelines de auditoría donde se necesita confianza numérica por candidata.
- Clasificación de imágenes con opciones cerradas: sustituye a clasificadores dedicados cuando las categorías cambian con frecuencia, ya que las candidatas se pasan en la propia petición y no requieren reentrenamiento.
- Control de calidad en líneas de producción: comparar una captura de etiqueta o producto contra opciones predefinidas y usar la probabilidad devuelta como señal de aceptación o rechazo.
- Evaluación de exámenes tipo test con imágenes: procesar capturas de preguntas y opciones y obtener la respuesta seleccionada junto con la distribución de probabilidad, aprovechando el OCR integrado.
- Enrutado de tickets con adjuntos: elegir entre categorías predefinidas a partir de texto e imágenes del ticket, usando las probabilidades para derivar a revisión humana los casos de baja confianza.
- Moderación o cribado visual con opciones: decidir entre etiquetas discretas (por ejemplo, apto/no apto/dudoso) sobre contenido visual, con umbral configurable sobre la probabilidad de la opción elegida.
- Reproducción y benchmarking de pipelines de decisión: el repositorio incluye `reproduce.py`, trazas y checksums para replicar la evaluación sobre Vision 0.3, útil como referencia para comparar motores de inferencia.

## Benchmarks y rendimiento

| Metrica | Valor | Configuracion |
|---|---|---|
| Decision Index Vision 0.3 (score publico) | 85,0962 | 12.210 peticiones, OCR online PP-OCRv6 medium por imagen |
| Latencia media por peticion | 407,03 ms | 2x H200, una replica por GPU, batch size 1 |
| Latencia P80 | 604,68 ms | 2x H200, una replica por GPU, batch size 1 |
| Mejora de latencia media vs. baseline serial | -7,95% | Modo paralelo optimizado |

Las mediciones excluyen carga de modelo, warmup y overhead HTTP. La model card indica que el score público es una evaluación local y que los mantenedores del leaderboard ejecutan la suite privada por separado. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 27,8B parámetros en safetensors, la inferencia en precisión completa requiere del orden de 55-60 GB de VRAM, y el repositorio completo ocupa 55,8 GB.
- GPU de referencia en la evaluación publicada: 2x NVIDIA H200 (una réplica por GPU, batch size 1).
- Hardware objetivo del script de reproducción: una RTX PRO 6000 Blackwell o una H200; los resultados en RTX PRO 6000 no estaban verificados según la model card.
- Entorno requerido para reproducción: Linux, Python 3.12 y CUDA 13.0 development toolkit.
- No se indica compatibilidad con GPU de consumo (RTX 4090, etc.) ni cuantizaciones que la faciliten.
- Despliegue: servicio HTTP propio (`python inference/serve.py --model . --ocr-root ./ocr-models --port 8173`), `python -m reproduction.infer` y la clase `reproduction.vision_engine:JDIVision`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: no disponible; solo se reportan latencias medias y P80 con batch size 1.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con modelos alternativos de decisión multimodal. Como referencia estructural, el modelo se apoya en la familia Qwen3.5 y comparte pipeline `image-text-to-text` con modelos visión-lenguaje de tamaño comparable (~27-30B), pero no hay datos de rendimiento de esos modelos en la misma suite que permitan una comparación directa.

| Modelo | Parametros | Contexto | Licencia | Datos comparativos |
|---|---|---|---|---|
| JDI Decision V1.6 | ~27,8B | no disponible | no disponible | Score 85,0962 en Decision Index Vision 0.3 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Idiomas soportados no disponibles: no hay garantía documentada de cobertura multilingüe.
- Longitud de contexto no disponible: no se puede planificar el tamaño máximo de documento o conversación.
- El modelo está diseñado para elegir entre candidatas; no se documenta su comportamiento en generación libre y no debería usarse como modelo de chat general.
- Riesgo de alucinación no evaluado en la información disponible; la salida es una elección con probabilidades, pero no se documenta calibración fuera de la suite Vision 0.3.
- Dependencia de OCR online (PP-OCRv6 medium): la calidad en imágenes de baja resolución o dominios no cubiertos por el OCR puede degradar la decisión.
- Los resultados publicados corresponden a una evaluación local sobre suite pública; el score del leaderboard privado puede diferir.
- Las latencias reportadas excluyen carga de modelo, warmup y overhead HTTP, por lo que el rendimiento en producción será mayor.
- Los resultados en RTX PRO 6000 Blackwell no estaban verificados en el momento de publicar la model card.
- Repositorio de 55,8 GB: requiere descarga completa y escribible para ejecutar `reproduce.py`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JoyIndustrial/JDI-Decision-V1.6
- Evaluación original Vision 0.3: https://huggingface.co/JoyIndustrial/JDI-Decision-V1.6/tree/main/runs/vision-0.3-online-ocr
- Trazas detalladas con prompts y texto OCR: https://huggingface.co/JoyIndustrial/JDI-Decision-V1.6/tree/main/runs/vision-0.3-online-ocr-traces
- Comparativa de latencia por petición: https://huggingface.co/JoyIndustrial/JDI-Decision-V1.6/blob/main/runs/vision-0.3-online-ocr-latency/README.md
- Dataset de resultados Vision (PP-OCRv6): https://huggingface.co/datasets/JoyIndustrial/JDI-Decision-V1.6/tree/main/runs/vision-ppocrv6
- Archivos OCR incluidos: https://huggingface.co/JoyIndustrial/JDI-Decision-V1.6/tree/main/ocr-models
- Guía de reproducción: https://huggingface.co/JoyIndustrial/JDI-Decision-V1.6/blob/main/REPRODUCE.md
