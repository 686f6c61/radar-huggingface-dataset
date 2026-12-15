# iMedoV8/Zen

## Resumen

Zen (`zen-ft`) es un modelo de extracción de características de imagen basado en DINOv3, desarrollado por iMedoV8 como parte del proyecto de curso Zen Glasses (CS366 Introduction to Artificial Intelligence). Su propósito es generar embeddings de 128 dimensiones L2-normalizados a partir de recortes de imágenes de objetos personales, permitiendo distinguir una botella, taza o cargador propios de objetos visualmente casi idénticos, y aprender un objeto nuevo a partir de unas 10 fotos sin reentrenamiento.

El modelo parte del backbone `vit_small_patch16_dinov3.lvd1689m` de Facebook (DINOv3) y afina únicamente los dos últimos bloques transformer, la LayerNorm final y una cabeza de proyección de 128 dimensiones. Se entrenó con una receta en dos fases (Rung 7 con SOP y aumentos de cámara de cabeza, y Rung 8 con ajuste fino sobre las 7 sesiones de entrenamiento de CORe50) usando triplet loss con minería batch-hard.

Es relevante porque demuestra un caso práctico de metric learning para reconocimiento de instancias en un dispositivo vestible, con un checkpoint pequeño (21,8 millones de parámetros, 0,1 GB) y umbral de decisión calibrado para alta precisión. Su uso está restringido a investigación y fines no comerciales por la licencia DINOv3 y las condiciones de los datasets de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Small, patch 16) DINOv3 con pooling de token CLS y cabeza de proyección de 128 dimensiones |
| Parametros totales | 21.785.600 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen 224 × 224 RGB) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | DINOv3 License (dinov3-license), uso previsto de investigación y no comercial |
| Formato de pesos | safetensors (`model.safetensors`, SHA-256: `295a211d1be32cd0a979d4be1071e160a5710208bdb9f63d9690f3fb8f950108`) |

## Arquitectura y entrenamiento

El modelo es un ViT-Small de DINOv3 (`vit_small_patch16_dinov3.lvd1689m`) con pooling del token CLS. Durante el ajuste fino se entrenaron solo los dos últimos bloques transformer, la LayerNorm final y una cabeza de proyección que produce un embedding de 128 dimensiones L2-normalizado. La entrada es una imagen RGB de 224 × 224 píxeles y la salida es un vector de 128 floats.

El entrenamiento se organizó en dos fases. La Rung 7 combinó Stanford Online Products (SOP) con aumentos de cámara de cabeza, fondos de habitación y colores de lámpara, usando triplet loss con minería batch-hard. La Rung 8 añadió un ajuste fino de segunda etapa sobre las 7 sesiones de entrenamiento de CORe50. El checkpoint exportado corresponde a la semilla 0. El umbral por defecto del paquete es 0,6734 (`max_f1_precision_0.95` en validación), aunque la aplicación en vivo lo sobrescribe a 0,78 en `configs/app.yaml`.

## Capacidades

- Extracción de características de imagen: genera embeddings de 128 dimensiones L2-normalizados para recortes de objetos.
- Reconocimiento de instancias (instance retrieval): distingue objetos concretos frente a réplicas visualmente similares.
- Aprendizaje de objetos nuevos sin reentrenamiento: basta con unas 10 fotos para registrar un objeto nuevo.
- Recuperación por similitud: los embeddings permiten búsqueda y comparación mediante distancia coseno o producto escalar.
- Robustez a cambios de punto de vista y fondo: entrenado con aumentos de cámara de cabeza, fondos de habitación y colores de iluminación.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni multilingüismo.

## Casos de uso

- Reconocimiento de objetos personales en gafas inteligentes: el modelo permite que las Zen Glasses identifiquen si una botella o taza pertenece al usuario comparando el embedding de 128 dimensiones con los registrados previamente, usando el umbral de 0,78 configurado en la aplicación.
- Registro rápido de objetos nuevos: con unas 10 fotos del objeto se generan embeddings de referencia sin reentrenar el modelo, lo que facilita añadir pertenencias sobre la marcha.
- Recuperación de instancias en catálogos: el modelo está entrenado con SOP y puede usarse para recuperar el objeto exacto dentro de un catálogo de productos similares mediante búsqueda por similitud.
- Seguimiento de objetos en entornos domésticos: los aumentos con fondos de habitación y colores de lámpara lo hacen adecuado para localizar pertenencias en escenas interiores con iluminación variable.
- Control de pérdidas de objetos: integrado en un pipeline que capture recortes periódicos, el modelo compara embeddings para detectar si un objeto registrado sigue presente en la escena.
- Evaluación de técnicas de metric learning: sirve como referencia reproducible (receta en dos fases, triplet loss con minería batch-hard) para experimentos académicos de reconocimiento de instancias.
- Prototipado de aplicaciones de visión en dispositivos con recursos limitados: con 21,8 millones de parámetros y 0,1 GB de pesos, el modelo cabe en hardware modesto y puede ejecutarse en CPU según el ejemplo de carga del paquete.

## Benchmarks y rendimiento

Resultados de validación publicados en `results/ladder_validation.csv` (media de 3 semillas salvo indicación). Los conjuntos de test finales no se han evaluado.

| Modelo | SOP val (Catalogue, Recall@1) | CORe50 val (Moved items, Recall@1) | Notas |
|---|---:|---:|---|
| Rung 1: `dinov3_small` congelado (línea base preentrenada) | 0.762 | 0.818 | Sin entrenamiento |
| Rung 6: mejor estilo de ajuste fino + mezcla WiSE-FT al 50% | 0.892 | 0.596 | Las ganancias en catálogo degradan la puntuación en objetos movidos |
| Rung 7: + aumentos de cámara de cabeza y fondos de habitación | 0.870 | 0.761 | Recupera robustez en objetos movidos |
| Rung 8: + etapa 2 sobre CORe50 (`zen-ft`, este modelo) | 0.817 | 0.959 | Checkpoint exportado semilla 0 (0.9632 Recall@1, 0.9966 Recall@5 en CORe50 val) |

Advertencia del autor: son puntuaciones de validación usadas también para selección de modelo, y la Rung 8 se entrenó con los mismos 50 objetos de CORe50 filmados en otras sesiones, por lo que el 0,959 en objetos movidos es optimista respecto a objetos completamente nuevos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 21,8 millones de parámetros en precisión completa el modelo ocupa menos de 0,1 GB en pesos, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna; el ejemplo de carga del paquete usa CPU (`device=torch.device("cpu")`).
- Opciones de despliegue: paquete `zen-glasses` (`zen_glasses.models.package.load_package`), librería `timm`, y descarga mediante `huggingface_hub` (`hf download iMedoV8/Zen`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen (`zen-ft`, este modelo) | 21.785.600 | Imagen 224 × 224 RGB, embedding de 128 dim | SOP val R@1 0.817; CORe50 val R@1 0.959 | DINOv3 License (no comercial) | Hugging Face `iMedoV8/Zen` |
| `facebook/dinov3-vits16-pretrain-lvd1689m` (modelo base) | No disponible en la información proporcionada | Imagen; backbone ViT-Small patch 16 | Línea base congelada en la escalera: SOP val R@1 0.762; CORe50 val R@1 0.818 | DINOv3 License | Hugging Face (modelo base) |
| Otros modelos de metric learning para reconocimiento de instancias | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos es frente al backbone DINOv3 preentrenado congelado, que es el punto de partida de la escalera de entrenamiento del propio autor. No se han proporcionado datos de otros modelos comparables.

## Limitaciones y advertencias

- Las puntuaciones publicadas son de validación y se usaron para selección de modelo; los conjuntos de test finales no se han evaluado.
- El 0,959 de Recall@1 en objetos movidos de CORe50 es optimista: la Rung 8 se entrenó con los mismos 50 objetos filmados en otras sesiones, no con objetos completamente nuevos.
- La licencia DINOv3 y las condiciones de los datasets (SOP para uso en investigación, ARKitScenes con licencia no comercial de Apple, Hypersim CC BY-SA 3.0) restringen los pesos a investigación y uso no comercial.
- El modelo está especializado en recortes de objetos personales en entornos domésticos; su comportamiento fuera de ese dominio no está documentado.
- El umbral de decisión por defecto (0,6734) se calibró para `max_f1_precision_0.95` en validación y la aplicación en vivo lo sobrescribe a 0,78; usar otro umbral puede alterar la precisión.
- No se documentan sesgos conocidos ni tasas de error específicas por tipo de objeto o condición de iluminación.
- No dispone de capacidades lingüísticas, de razonamiento ni de generación; no debe emplearse fuera de tareas de extracción de características y recuperación de instancias.

## Enlaces

- Hugging Face: https://huggingface.co/iMedoV8/Zen
- Repositorio del proyecto: https://github.com/iMedoV8/Zen-Glasses
- Configuración de entrenamiento (Rung 8): https://github.com/iMedoV8/Zen-Glasses/blob/main/configs/rung8.yaml
- Resultados de validación: https://github.com/iMedoV8/Zen-Glasses/blob/main/results/ladder_validation.csv
- Presentación interactiva: https://zen-glasses-deck.vercel.app
- Stanford Online Products (SOP): https://cvgl.stanford.edu/projects/lifted_struct/
- CORe50: https://vlomonaco.github.io/core50/
- ARKitScenes: https://github.com/apple/ARKitScenes
- Hypersim: https://github.com/apple/ml-hypersim
