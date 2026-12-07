# fastforks/efficientvit-b2-r288-in1k-fp16

## Resumen

EfficientViT-B2 (r288, in1k) es un modelo de clasificación de imágenes de la familia EfficientViT, una arquitectura de visión eficiente diseñada para ofrecer un buen equilibrio entre precisión y coste computacional. El modelo original fue publicado por Microsoft Research y distribuido a través de la librería `timm` (PyTorch Image Models) bajo el identificador `timm/efficientvit_b2.r288_in1k`, entrenado sobre ImageNet-1k con resolución de 288 píxeles.

La ficha que nos ocupa, `fastforks/efficientvit-b2-r288-in1k-fp16`, no es un modelo nuevo ni un reentrenamiento, sino una conversión de pesos de precisión: el autor (fastforks) ha transformado los tensores originales en float32 a float16 de forma selectiva, manteniendo en float32 aquellos tensores sensibles (estadísticas de normalización, embeddings, convoluciones del stem y de las primeras etapas) donde la cuantización a media precisión introduciría error numérico apreciable. El resultado es un archivo de 64,7 MB frente a los 97,5 MB del original.

Es relevante para desarrolladores que despliegan clasificadores de imagen en producción con restricciones de memoria o ancho de banda, ya que reduce el tamaño del checkpoint en aproximadamente un 34 % sin reentrenamiento, y el autor documenta una verificación de equivalencia numérica byte a byte en CUDA frente al original en float32. No obstante, se trata de un artefacto derivado de un modelo base de 2023-2024, no de un modelo de propósito general ni de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT (vision transformer eficiente con atención lineal por etapas) |
| Parametros totales | no disponible (checkpoint float16 de 64,7 MB; original float32 de 97,5 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen a 288x288 px) |
| Tipos de cuantizacion | float16 selectivo (42 de 318 tensores en float16; resto en float32) |
| Idiomas soportados | no aplica (clasificación de imágenes ImageNet-1k) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un EfficientViT de la variante B2 con resolución de entrenamiento/evaluación de 288 píxeles sobre ImageNet-1k. EfficientViT sustituye la atención softmax cuadrática por una atención lineal con funciones de similitud acotadas, lo que reduce el coste computacional y de memoria respecto a ViT estándar, y organiza la red en etapas con bloques que combinan módulos de contexto (atención) y módulos locales (convoluciones depthwise). El checkpoint distribuido por `timm` corresponde a los pesos entrenados por los autores originales; no se dispone en la información proporcionada del número exacto de tokens, composición del dataset ni detalles de RLHF/DPO (no aplica en clasificación supervisada).

La contribución de esta ficha es exclusivamente la conversión de precisión. El script `convert_fp16.py` redondea cada valor float32 a float16, pero conserva en float32: estadísticas de normalización, embeddings de posición/token, tensores 0-d y 1-d, matrices cuyo valor absoluto supere 65504 o cuya error relativo superase 1e-3, y todos los tensores bajo `stem.`, `head.in_conv.`, `stages.0.`, `stages.1.` y las convoluciones depthwise/pointwise y proyecciones de los bloques de las etapas 2 y 3. El autor documenta una verificación en la que, cargando el archivo en float16 sobre CUDA (RTX 5060 Ti, torch 2.14.1+cu130), cada tensor resultante es byte-idéntico al que produciría el original float32, y el test golden del modelo pasa.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k (predicción top-1/top-5).
- Extracción de características visuales intermedias (embeddings por etapa) para tareas downstream.
- Inferencia eficiente en términos de FLOPs y memoria gracias a la atención lineal de EfficientViT.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Clasificación de imágenes en producción con recursos limitados: el checkpoint float16 de 64,7 MB permite cargar el modelo en dispositivos con poca memoria (edge, móvil, contenedores pequeños) manteniendo la fidelidad numérica documentada por el autor.
- Etiquetado automático de datasets de imágenes: usar el modelo como clasificador de 1000 clases para preetiquetar corpus de entrenamiento y reducir el esfuerzo de anotación manual.
- Filtrado y moderación de contenido visual: clasificar imágenes entrantes en categorías ImageNet para descartar o enrutar contenido antes de un pipeline más costoso.
- Extracción de features para búsqueda por similitud: usar las activaciones intermedias como embeddings visuales en un sistema de recuperación de imágenes.
- Prototipado rápido en investigación: al ser un checkpoint pequeño y con licencia Apache-2.0, sirve como baseline reproducible en experimentos de visión eficiente.
- Despliegue en entornos de inferencia con FP16 (GPU consumer o servidores con tensor cores) donde el ahorro de memoria y ancho de banda frente al float32 es relevante.
- Integración en pipelines de `timm`: el modelo base es compatible con la API de `timm`, lo que facilita su uso en flujos existentes de clasificación y transfer learning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la verificación de equivalencia numérica (tensores byte-idénticos al original en CUDA y paso del test golden), no métricas de precisión top-1/top-5 ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint ocupa 64,7 MB y la inferencia a 288x288 px cabe holgadamente en cualquier GPU con al menos 1-2 GB de VRAM libre.
- GPU recomendadas: cualquier GPU moderna; se ha verificado en una NVIDIA GeForce RTX 5060 Ti. Funciona también en GPUs de gama baja y en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en iGPU y dispositivos edge.
- Opciones de despliegue: la librería `fastforks` (usada por el autor para la verificación) y `timm`/PyTorch para el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de visión de este tamaño).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| efficientvit-b2-r288-in1k-fp16 (esta ficha) | no disponible (checkpoint 64,7 MB) | imagen 288x288 | equivalencia numérica verificada frente al original; métricas no disponibles | Apache-2.0 | Hugging Face (fastforks) |
| timm/efficientvit_b2.r288_in1k (base) | no disponible (checkpoint 97,5 MB) | imagen 288x288 | no disponible | Apache-2.0 | Hugging Face (timm) |
| Otras variantes EfficientViT (B0, B1, B3) | no disponible | resoluciones variables | no disponible | Apache-2.0 | Hugging Face (timm) |

No se dispone de datos de rendimiento comparativo (top-1/top-5) en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un modelo de clasificación de imágenes, no un modelo de lenguaje: no genera texto ni razona.
- Solo reconoce las 1000 clases de ImageNet-1k; fuera de ese dominio su utilidad es limitada.
- La conversión a float16 es selectiva y el autor afirma equivalencia byte a byte en CUDA, pero no se documenta verificación en CPU ni en otras GPUs; conviene validar en el hardware objetivo.
- Riesgo de sesgos heredados del dataset ImageNet-1k (desequilibrios de clase, sesgos culturales y geográficos en las imágenes de entrenamiento).
- Riesgo de clasificación errónea en imágenes fuera de distribución o con clases ambiguas; no debe usarse como única salvaguarda en decisiones críticas.
- Licencia Apache-2.0 permite uso comercial, pero el autor de la conversión no está afiliado a los autores originales; conviene citar tanto el modelo base como la conversión.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de adopción en producción.
- No hay información sobre latencia, throughput ni consumo energético; deben medirse en el entorno de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/efficientvit-b2-r288-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/efficientvit_b2.r288_in1k
- Repositorio de la herramienta fastforks: https://github.com/kleinicke/fastforks
- Script de conversión (`tools/convert_fp16.py`, commit 858bf2383): https://github.com/kleinicke/fastforks/blob/858bf2383/tools/convert_fp16.py
- Verificación FP16 (`tools/fp16_autokeep.py`): https://github.com/kleinicke/fastforks/blob/858bf2383/tools/fp16_autokeep.py
