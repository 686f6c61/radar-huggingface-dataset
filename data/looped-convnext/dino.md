# Looped-ConvNeXt/DINO

## Resumen

Looped ConvNeXt — DINO es un repositorio de pesos publicado por el autor `Looped-ConvNeXt` que contiene cuatro checkpoints de ImageNet-1K asociados al trabajo "ConvNets Beat Transformers in Parameter-Matched Looped Vision Models". El modelo emplea una arquitectura ConvNeXt con mecanismo de bucle (looping) de parámetros, orientada a la extracción de características en imagen, y se distribuye en formato `safetensors` en FP32 junto con ficheros `config.json` de inferencia por variante.

El repositorio incluye backbones de tipo profesor EMA (EMA teacher) y variantes con una sonda lineal (linear probe) para clasificación. El tamaño total del repo es de 0,1 GB, lo que sitúa a las variantes en un rango compacto dentro de la familia "Atto" (una de las variantes se nombra explícitamente como `DINO-ConvNeXtV2-Atto-r6-e300`). La relevancia inmediata es alta para investigadores que quieran reproducir o evaluar comparativas ConvNeXt frente a Vision Transformers en regímenes con igualdad de parámetros.

La información pública disponible es muy limitada: no se indica licencia, ni idiomas, ni métricas de validación en la propia card. La card remite a `inventory.csv` para conocer rutas, longitudes de entrenamiento, selección de pesos y puntuaciones de validación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvNeXt con mecanismo de bucle de parámetros (looped ConvNet); variante "DINO" con backbone profesor EMA |
| Parámetros totales | no disponible (repositorio de 0,1 GB con 4 checkpoints; variante "Atto" incluida) |
| Parámetros activos | no disponible (no es MoE declarado) |
| Longitud de contexto | no aplica (modelo de visión, extracción de características de imagen) |
| Tipos de cuantización | no disponible (pesos en FP32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32) + config.json por checkpoint |

## Arquitectura y entrenamiento

La familia combina bloques ConvNeXt con un esquema de "looping", en el que los mismos parámetros se aplican repetidamente a lo largo de la profundidad (se observa un factor `r6` en el nombre `DINO-ConvNeXtV2-Atto-r6-e300`, que sugiere 6 iteraciones de bucle y 300 épocas de entrenamiento). El entrenamiento utiliza un profesor EMA (exponential moving average), típico de esquemas tipo DINO / self-distillation, y se publican variantes con sonda lineal para clasificación ImageNet-1K.

El repositorio solo incluye pesos y configuración; las implementaciones PyTorch personalizadas viven en un repositorio separado. La card indica usar imágenes RGB, respetar las preprocesing settings del `config.json` de cada carpeta y normalizar las características del profesor para calcular similitud coseno.

No se han publicado en la información disponible detalles sobre número de tokens/datos, composición del dataset, técnicas de RLHF/DPO ni innovaciones adicionales (decodificación especulativa, attention lineal, etc.).

## Capacidades

- Extracción de características de imagen (pipeline declarado: `image-feature-extraction`).
- Soporte de embeddings por imagen, adecuados para similitud coseno (con normalización previa de características del profesor).
- Modelo profesor EMA para entrenamiento/distilación tipo DINO.
- Variantes con sonda lineal para clasificación ImageNet-1K.
- No soporta generación de texto, código, matemáticas ni visión-lenguaje.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no aplicables / no disponibles.

## Casos de uso

- Recuperación de imágenes por similitud (image retrieval): usar el backbone profesor para generar embeddings normalizados por imagen y realizar búsqueda por coseno en un índice vectorial (FAISS, Qdrant). Adecuado por su tamaño compacto (repo de 0,1 GB) y formato safetensors fácilmente desplegable en CPU.
- Clasificación con sonda lineal congelada: extraer características con el backbone y entrenar una regresión logística o MLP ligera sobre un dataset propio, aprovechando las variantes "linear probe" ya publicadas.
- Distilación self-supervised: usar el modelo como profesor EMA para entrenar modelos más pequeños con esquema tipo DINO en datos propios.
- Baseline de investigación en comparativas ConvNet vs. ViT: evaluar el efecto del "looping" de parámetros frente a Transformers con el mismo número de parámetros en ImageNet-1K.
- Extracción de features para pipelines de clasificación low-cost: integrar el modelo en un servicio de inferencia (TorchServe, FastAPI) como extractor de características previo a un clasificador específico de dominio.
- Filtrado y clustering de datasets de imagen: agrupar imágenes por embeddings para depurar datasets o detectar duplicados antes de entrenamientos mayores.
- Preprocesado para búsqueda visual en catálogos de producto: indexar embeddings de un catálogo y permitir consultas por imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La card menciona que existe un fichero `inventory.csv` con puntuaciones de validación disponibles, pero no se han incluido en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo completo ocupa 0,1 GB en FP32, por lo que cada checkpoint cabe holgadamente en cualquier GPU consumer; estimación orientativa de menos de 1 GB de VRAM para un único checkpoint.
- GPU recomendadas: cualquier GPU con soporte CUDA (RTX 3060, RTX 4090, A100, H100); también viable en CPU por su tamaño reducido.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: PyTorch (cargando `model.safetensors` con la librería `safetensors`), TorchServe, FastAPI; no se declara soporte para vLLM, llama.cpp u Ollama (son orientados a LLM).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| Looped ConvNeXt — DINO | no disponible (variante Atto en repo de 0,1 GB) | Extracción de características de imagen | no disponible | Hugging Face, safetensors FP32 |
| ConvNeXt (original, Liu et al. 2022) | 28M (Atto) / 89M (Base) etc. | Extracción de características / clasificación | MIT / CC BY 4.0 (según versión) | Hugging Face, timm |
| DINOv2 (Meta) | 21M (Small) a 1.1B (Giant) | Extracción de características self-supervised | Apache 2.0 (uso comercial permitido con condiciones) | Hugging Face, PyTorch Hub |
| DeiT (Facebook) | 5M (Tiny) a 87M (Base) | Clasificación y extracción de características | Apache 2.0 | Hugging Face, timm |

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar con el autor.
- Idioma y dominio: el modelo está entrenado en ImageNet-1K; no hay evidencia de generalización fuera de dominio.
- No hay métricas publicadas en la card; las puntuaciones de validación están en `inventory.csv`, no incluidas en los datos proporcionados.
- Es un repositorio de pesos, no un paquete de inferencia listo: requiere las implementaciones PyTorch del autor en un repositorio separado.
- Riesgo de alucinación: no aplica (no es un modelo generativo de texto); sí existe riesgo de sobreajuste a ImageNet-1K para clasificación fuera de dominio.
- El modelo es experimental (paper de investigación sobre parameter-matched looped vision models); no hay garantías de mantenimiento ni soporte oficial.
- La extracción de features requiere respetar la configuración del `config.json` por carpeta y normalizar las características para similitud coseno; ignorarlo produce resultados incorrectos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; disponibilidad y mantenimiento a largo plazo no garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/Looped-ConvNeXt/DINO
- Repositorio de pesos con `inventory.csv` y `SHA256SUMS`: dentro del propio repo (citado en la card)
- Paper de referencia: "ConvNets Beat Transformers in Parameter-Matched Looped Vision Models" (citado por el autor, sin enlace directo en la información proporcionada)
