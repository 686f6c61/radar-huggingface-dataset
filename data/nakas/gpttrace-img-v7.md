# nakas/gpttrace-img-v7

## Resumen

GPTTrace AI-image detector v7 es un clasificador binario de imágenes desarrollado por el usuario nakas. Su tarea es distinguir fotografías y obras reales de imágenes generadas o editadas por IA, con especial énfasis en generadores recientes (GPT Image, Nano Banana, FLUX.2, Qwen-Image, Z-Image, Midjourney, Reve, Ideogram) y en imágenes que han pasado por recompresión JPEG, redimensionado y recirculación en redes sociales. El modelo se publica con licencia CC BY-SA 4.0 y se distribuye en timm, safetensors y ONNX.

La arquitectura es un Vision Transformer: parte del backbone Perception Encoder PE-Core-L/14 de Meta (336 px, licencia Apache-2.0) y se afina en su totalidad a resolución de 448 px. El modelo tiene 316.580.871 parámetros y produce una única logit calibrada: valores positivos indican imagen IA, negativos imagen real. La calibración se fija para que, restando el offset de 1,699, el umbral 0 corresponda a un 3 % de falsos positivos sobre fotos reales.

La relevancia actual del modelo reside en su rendimiento y en su política de datos: según la model card, se entrena solo con imágenes cuyos permisos de licencia, generador y procedencia permiten uso comercial, y alcanza una tasa de detección del 94,9 % de imágenes IA con un 3 % de falsos positivos, frente al 76,9 % del detector abierto comparable (Smaug). El repositorio ocupa 3,1 GB e incluye pesos PyTorch, ONNX fp32, ONNX fp16 para navegador y el código de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (Perception Encoder PE-Core-L/14, patch 14, ajustado a 448 px) |
| Parametros totales | 316.580.871 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 448×448) |
| Tipos de cuantizacion | ONNX fp32 y ONNX fp16 (pesos a media precisión, ensanchados a fp32 al cargar); no se proporciona int8 |
| Idiomas soportados | no disponible (clasificador de imagen, independiente del idioma) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (PyTorch), ONNX (fp32 y fp16) |

## Arquitectura y entrenamiento

El modelo es un clasificador binario construido sobre el backbone Perception Encoder PE-Core-L/14, un ViT con parches de 14×14 que se afina de forma completa a 448 px de resolución. La salida es una única logit más una máscara auxiliar de "región editada" que se usa como señal de entrenamiento; esa máscara no ha sido evaluada y el autor advierte de que no debe usarse en producción. El preprocesado es específico: se puntúan dos vistas (centro a 448 px con recorte central, y vista completa aplastada a 448×448), se normaliza con media y desviación 0,5 por canal, se usa NCHW float32 y no se aplica rotación EXIF.

El entrenamiento se realizó exclusivamente con imágenes cuyo dataset, generador y procedencia permiten uso comercial, según las reglas declaradas por el autor. El repositorio incluye `training_config.json` con la configuración completa y la mezcla de datos, aunque el contenido no se detalla en la información disponible. La calibración del umbral se fijó antes de puntuar cualquier benchmark público, lo que evita el ajuste retrospectivo sobre las métricas reportadas. No se especifica en la información disponible el número de tokens ni el volumen exacto del dataset de entrenamiento.

## Capacidades

- Clasificación binaria de imágenes: distingue fotos y obras reales de imágenes generadas o editadas por IA.
- Detección sobre generadores de 2025-26: GPT Image, Nano Banana, FLUX.2, Qwen-Image, Z-Image, Midjourney, Reve e Ideogram.
- Robustez ante postprocesado: JPEG, redimensionado y recompresión de redes sociales.
- Puntuación calibrada: una logit con offset fijo que permite fijar un umbral de falsos positivos (3 % sobre fotos reales).
- Inferencia en navegador mediante ONNX Runtime Web con el archivo fp16 de 634 MB.
- Inferencia en servidor mediante ONNX Runtime o PyTorch con el código `detector.py`.
- Salida auxiliar de mapa de "región editada" (no evaluada, solo señal de entrenamiento).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador de imagen puro.

## Casos de uso

- Moderación de contenido en plataformas: filtrar imágenes sintéticas subidas por usuarios antes de publicación, usando el umbral calibrado al 3 % de falsos positivos para no penalizar en exceso a creadores reales.
- Verificación periodística: comprobar la autenticidad de imágenes recibidas en una redacción, con especial utilidad frente a generadores recientes y a imágenes recompresionadas en redes sociales.
- Detección de deepfakes y edición sintética en flujos de confianza y seguridad: puntuar imágenes de perfil o documentos antes de procesos de KYC.
- Cumplimiento normativo y trazabilidad: marcar o etiquetar imágenes generadas por IA en catálogos y marketplaces, apoyándose en la política de datos comercialmente permisibles del entrenamiento.
- Investigación en detección de imágenes sintéticas: usar el modelo como línea base reproducible con pesos abiertos, ONNX y código de inferencia incluidos.
- Despliegue en el navegador: integrar la comprobación en el cliente con el archivo ONNX fp16, de modo que la imagen no salga del dispositivo del usuario, como hace la demo Space.
- Auditoría de datasets: revisar corpus de imágenes para separar muestras reales de sintéticas antes de usarlos en entrenamiento.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (ejecuciones propias, umbral fijo):

| Benchmark (imágenes puntuadas) | Métrica | v7 | Mejor publicado |
|---|---|---|---|
| Community Forensics eval (51.836) | exactitud media | 0,974 | 0,892 (CommFor) |
| | mAP | 0,985 | 0,987 (CommFor) |
| MIRAGE (12.073) | exactitud media por fuente | 0,861 | 0,728 (Mirage-R1) |
| | exactitud en fotos reales | 0,729 | no disponible |
| NTIRE 2026 robust detection, test público (2.500) | AUC, mitad limpia | 0,9969 | 0,9978 (1.º puesto) |
| | AUC, mitad distorsionada | 0,851 | 0,974 (1.º puesto) |
| WasItAI, split público (2.948) | AUC, imágenes originales | 0,998 | 1,000 (WasItAI V3, split oculto) |
| | detección a 1 % FPR | 0,973 | 0,995 (WasItAI V3, split oculto) |
| AIGIBench (98.000) | exactitud | 0,885 | 0,949 (PE-518, lista de test mayor) |
| | AP, media sobre subconjuntos | 0,963 | 0,902 (DDA) |
| DailyBench (41.274) | exactitud balanceada FakeBench | 0,986 | 0,960 (entrenado en DailyBench) |
| | exactitud balanceada ManipulationBench | 0,923 | 0,708 (PROBE) |
| OpenFake core test (91.397) | F1 | 0,976 | 0,992 (entrenado en OpenFake) |
| | AUC | 0,998 | 1,000 (entrenado en OpenFake) |

Comparación en imágenes idénticas (5.723 imágenes del suite propio, 1.436 reales, limpias, cada detector a su propio 3 % de FPR):

| Detector | Licencia de pesos | Tasa de detección | AUC |
|---|---|---|---|
| GPTTrace v7 | CC BY-SA 4.0 | 0,949 | 0,990 |
| Smaug | Apache-2.0 | 0,769 | 0,955 |

## Requisitos de hardware

- VRAM estimada: el modelo tiene 316,6 M de parámetros; en fp32 ocupa aproximadamente 1,27 GB de pesos y en fp16 unos 0,63 GB, más activaciones de las dos vistas a 448 px.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32; H100, A100 o RTX 4090 quedan sobredimensionadas para un modelo de este tamaño.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 3060 y similares; el archivo ONNX fp16 de 634 MB está pensado para ejecutarse en navegador.
- Opciones de despliegue: ONNX Runtime (servidor y navegador), PyTorch con timm y safetensors; el repositorio no menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen de este tipo.
- Latencia: aproximadamente 8 s por imagen (dos vistas) en CPU con 8 hilos; en GPU, por debajo de 100 ms por imagen según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Detección (3 % FPR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPTTrace v7 | 316,6 M | imagen 448×448, dos vistas | 0,949 (AUC 0,990) | CC BY-SA 4.0 | Hugging Face, ONNX y PyTorch |
| Smaug | no disponible | no disponible | 0,769 (AUC 0,955) | Apache-2.0 | Hugging Face |
| WasItAI V3 | no disponible | no disponible | 0,995 a 1 % FPR (split oculto) | no disponible | servicio propietario |
| CommFor | no disponible | no disponible | 0,892 de exactitud media (CommFor eval) | no disponible | no disponible |

## Limitaciones y advertencias

- La máscara auxiliar de "región editada" no ha sido evaluada; el autor desaconseja usarla en producción.
- El rendimiento cae en imágenes distorsionadas: AUC de 0,851 en la mitad distorsionada de NTIRE 2026 frente a 0,974 del primer clasificado.
- La exactitud sobre fotos reales en MIRAGE es de 0,729, inferior a la de imágenes IA, lo que implica falsos positivos sobre fotos reales en algunos dominios.
- Algunos benchmarks usados para medir forman parte del suite interno de selección de modelos (marcados con asterisco en la model card), lo que puede inflar ligeramente las cifras.
- DailyBench no es zero-shot: se entrenó con otras imágenes de la misma publicación y solo se puntúan las retenidas.
- No se proporciona versión int8 porque falló la comprobación de precisión en la generación anterior.
- La licencia CC BY-SA 4.0 impone compartir bajo la misma licencia las obras derivadas y exige atribución; conviene revisar las implicaciones para uso comercial de adaptaciones.
- El modelo no genera texto ni razona: es un clasificador binario y no debe usarse como sistema de verificación definitivo sin revisión humana.
- No se dispone de información sobre sesgos por demografía, tipo de imagen o dominio en la documentación proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nakas/gpttrace-img-v7
- Demo Space: https://huggingface.co/spaces/nakas/gpttrace-ai-image-detector
- Comprobación en la nube: https://gpttrace.com/ai-image-detector/
- Backbone Perception Encoder PE-Core-L/14: https://huggingface.co/timm/vit_pe_core_large_patch14_336.fb
- Detector comparable Smaug: https://huggingface.co/abacusai/Smaug-AI-Image-Detector
