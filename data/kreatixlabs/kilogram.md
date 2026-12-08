# KreatixLabs/kilogram

## Resumen

Kilogram es un modelo de clasificación de imágenes desarrollado por KreatixLabs, especializado en detección de imágenes generadas por IA y análisis forense de imágenes, incluyendo la localización de ediciones. Se construye mediante fine-tuning del modelo base facebook/dinov3-vitl16-pretrain-lvd1689m, un ViT-Large de DINOv3 con parches de 16x16, lo que le confiere una base de representaciones visuales auto-supervisadas de alta calidad sobre la que se ha entrenado la tarea específica de detección.

El modelo resuelve un problema creciente en el ecosistema de contenidos: distinguir imágenes sintéticas de imágenes reales y localizar regiones editadas dentro de una imagen. Con 304 millones de parámetros, se sitúa en el rango de los ViT-Large, un tamaño que permite un equilibrio razonable entre precisión y coste computacional para tareas de clasificación, frente a los enfoques generativos de mayor escala.

Es relevante ahora por la proliferación de generadores de imagen de alta fidelidad y por la necesidad de herramientas de verificación en medios, plataformas y flujos de moderación. Su pipeline de image-classification y su formato de pesos en safetensors lo hacen directamente integrable en stacks de PyTorch. El acceso está restringido en Hugging Face y requiere aceptar condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Large, parches 16x16) derivado de DINOv3 |
| Parametros totales | 304.238.722 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

Kilogram parte del checkpoint facebook/dinov3-vitl16-pretrain-lvd1689m, un ViT-Large de DINOv3 preentrenado de forma auto-supervisada sobre el corpus LVD-1689M. Sobre esa base se aplica un proceso de fine-tuning orientado a clasificación de imágenes, con cabecera de clasificación para la tarea de detección de imágenes IA y, según los tags del repositorio, capacidades de localización de ediciones (edit-localization) e imagen forense. El número de parámetros (304,2 M) es coherente con la variante ViT-Large del modelo base.

No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset de fine-tuning, el uso de RLHF/DPO (no aplicable a un clasificador de imagen) ni innovaciones técnicas específicas más allá de la herencia de DINOv3. Cualquier detalle adicional sobre la estrategia de entrenamiento debe consultarse en la model card del repositorio, actualmente con acceso restringido.

## Capacidades

- Clasificación de imágenes para detección de contenido generado por IA (ai-image-detection).
- Análisis forense de imágenes (image-forensics).
- Localización de ediciones dentro de una imagen (edit-localization), según los tags del repositorio.
- Extracción de representaciones visuales de alta calidad heredadas de DINOv3, potencialmente reutilizables para tareas downstream.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador de imagen, no un modelo generativo.
- Sin capacidades multilingües ni de generación de texto.
- Sin modo thinking, visión generativa, audio ni otras capacidades multimodales más allá del procesamiento de imagen.

## Casos de uso

- Moderación de contenido en plataformas: clasificar imágenes subidas por usuarios para marcar posibles generaciones sintéticas antes de su publicación, usando la salida del clasificador como señal de revisión.
- Verificación periodística: comprobar la autenticidad de imágenes recibidas en redacciones y señalar candidatas a verificación manual, apoyándose en la detección de imágenes IA.
- Análisis forense de documentos e imágenes: localizar regiones editadas en capturas, escaneos o fotografías para auditorías de integridad.
- Pipelines de cumplimiento normativo: integrar el clasificador en flujos que exijan etiquetar contenido sintético, usando la salida del modelo como paso previo a la decisión final.
- Investigación en detección de deepfakes y contenido sintético: emplear el modelo como baseline o componente de un ensemble para experimentos de detección.
- Filtrado en datasets de entrenamiento: detectar y descartar imágenes generadas por IA en corpus recopilados de la web antes de usarlos para entrenar otros modelos.
- Automatización de revisiones en marketplaces: marcar imágenes de producto potencialmente sintéticas o manipuladas para revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,6-0,8 GB solo para pesos, más memoria de activaciones según resolución de entrada; en la práctica, 2-4 GB suele ser suficiente para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en FP16; A100/H100 no son necesarias para un ViT-Large de 304 M de parámetros.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, e incluso en GPUs con 4 GB si se usa precisión reducida.
- Opciones de despliegue: PyTorch nativo, TorchScript/ONNX para exportación, y servidores de inferencia compatibles con modelos de visión (por ejemplo, TorchServe o FastAPI con PyTorch). No se documenta soporte específico para vLLM, llama.cpp u Ollama, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kilogram | 304,2 M | no aplica | Detección de imagen IA y forense | other (restringida) | Hugging Face, gated |
| facebook/dinov3-vitl16-pretrain-lvd1689m | ~300 M (ViT-L) | no aplica | Representaciones visuales auto-supervisadas | no disponible en la informacion | Hugging Face |
| Detectores de IA basados en CLIP/ViT | variable | no aplica | Detección de imágenes sintéticas | variable | Hugging Face |

La comparativa con alternativas específicas de detección de imágenes IA no está disponible en la información proporcionada; los modelos citados son referencias genéricas de la misma categoría.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Licencia "other": es imprescindible revisar los términos exactos antes de cualquier uso comercial; no se garantiza permiso de uso comercial por defecto.
- Sesgos conocidos: no disponibles; al ser un clasificador entrenado sobre un dataset no documentado públicamente, pueden existir sesgos hacia generadores, resoluciones o estilos concretos.
- Riesgo de falsos positivos y negativos: la detección de imágenes IA es inherentemente imperfecta y los generadores evolucionan; el modelo puede degradarse frente a generadores no vistos en entrenamiento.
- Sin información sobre idiomas ni texto: no procesa lenguaje, por lo que no debe usarse para tareas de NLP.
- Sin datos de benchmarks publicados: no es posible comparar su precisión de forma objetiva con alternativas.
- Para producción, conviene validar el modelo en el dominio concreto de uso y combinarlo con revisión humana, dado el impacto de los errores en moderación y forense.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KreatixLabs/kilogram
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
