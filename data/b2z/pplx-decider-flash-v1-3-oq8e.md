# b2z/pplx-decider-flash-v1.3-oQ8e

## Resumen

pplx-decider-flash-v1.3-oQ8e es una cuantización mixta del checkpoint pplx-decider-flash-v1.3, publicada por el usuario b2z en Hugging Face y generada con la herramienta oQ (oMLX v0.8.10.dev2). El modelo base pertenece a la familia Qwen 3.5 (según los tags del repositorio: `qwen3_5`) e incluye, además del modelo de lenguaje, un módulo de visión y un pequeño cabezal de decisión ("decision readout"), lo que apunta a un modelo multimodal orientado a tareas de decisión o enrutamiento.

La cuantización emplea precisión mixta: el 92,618 % de los pesos lógicos (4,205 B) se almacena en affine 8-bit con grupo de 64 (8,50 bits/peso efectivos) y el 7,382 % restante (0,335 B) se mantiene en BF16 (16,00 bits/peso). El resultado es un checkpoint de 4,540 B de pesos lógicos con un promedio efectivo de 9,054 bits/peso, que ocupa 4,785 GiB en disco (5,138 GB en el repositorio). Está pensado para ejecutarse en Apple Silicon mediante MLX.

El interés de esta ficha radica en que ilustra una práctica creciente: cuantizar selectivamente capas sensibles en BF16 y el resto en 8-bit para preservar calidad en modelos multimodales de aproximadamente 4,5 B, con un coste de memoria inferior a 5 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, segun tags); incluye modulo de vision y decision readout |
| Parametros totales | 4,540 B de pesos logicos (4,206 B lenguaje, 0,334 B vision, 0,001 B decision readout) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 8-bit grupo 64 (92,618 % de pesos), BF16 (7,382 %); promedio 9,054 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors MLX (5,138 GB / 4,785 GiB) |

## Arquitectura y entrenamiento

El checkpoint es una derivación cuantizada del modelo pplx-decider-flash-v1.3, etiquetado en Hugging Face bajo la familia `qwen3_5`. Según el desglose de almacenamiento de la model card, el modelo integra tres componentes: un modelo de lenguaje de 4,206 B de pesos lógicos, un módulo de visión de 0,334 B y un cabezal de decisión de 1 M de pesos. La presencia conjunta de visión y readout de decisión sugiere un modelo multimodal con una salida especializada para clasificación o selección.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo fases de RLHF, DPO o ajuste con refuerzo. La única innovación documentada es el propio proceso de cuantización: oQ (oMLX v0.8.10.dev2) aplica cuantización de precisión mixta, manteniendo en BF16 una fracción minoritaria de los pesos (los 0,335 B correspondientes a visión y capas sensibles) mientras el resto se codifica en affine 8-bit con grupos de 64, lo que eleva la media a 9,054 bits/peso.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen 3.5 (no documentadas explícitamente en la model card).
- Procesamiento de imágenes: el repositorio incluye un componente de visión de 0,334 B, por lo que cabe esperar entrada multimodal (imagen + texto).
- Salida de decisión: el "decision readout" de 0,001 B indica una capacidad especializada de clasificación o selección de opciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Otras capacidades especiales (modo thinking, audio): no disponibles.

## Casos de uso

- Inferencia local en Mac Apple Silicon: el checkpoint está en formato MLX y ocupa menos de 5 GiB, por lo que se puede cargar en un MacBook con 16 GB de memoria unificada para pruebas y prototipado de modelos multimodales sin GPU dedicada.
- Clasificación y enrutamiento de peticiones: el cabezal de decisión permite usar el modelo como clasificador de entrada para decidir a qué modelo o herramienta derivar una consulta en un sistema multi-modelo.
- Procesamiento de documentos con imagen y texto: el módulo de visión permite extraer información de capturas o documentos escaneados combinándola con texto en una única pasada.
- Evaluación de cuantizaciones: útil como referencia para estudiar el impacto de una cuantización 8-bit con precisión mixta frente al modelo original en tareas de visión y decisión.
- Integración en pipelines de MLX en macOS: al estar en librería `mlx`, se puede desplegar con `mlx-lm` o `mlx-vlm` (según el componente) para servicios locales con baja latencia.
- Filtro previo en sistemas RAG: usar el readout de decisión para descartar consultas irrelevantes antes de invocar un modelo mayor, reduciendo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el checkpoint ocupa 4,785 GiB en disco (5,138 GB); en inferencia, contando KV cache y overhead, se recomienda un mínimo de 8 GB de memoria unificada o VRAM.
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4) con memoria unificada ≥ 16 GB para margen cómodo, dado que el formato es MLX.
- ¿Cabe en GPU consumer? No aplica a GPU NVIDIA/AMD por el formato MLX; en Apple Silicon cabe incluso en configuraciones de 8-16 GB.
- Opciones de despliegue: librería `mlx` (Apple); con herramientas compatibles con MLX como `mlx-lm` o `mlx-vlm`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es safetensors MLX cuantizado con affine 8-bit grupo 64 y no se publica una versión GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se identifican en la información proporcionada modelos directamente comparables (mismo tamaño y tarea de decisión multimodal). Como referencia estructural, el propio modelo base pplx-decider-flash-v1.3 sin cuantizar sería el principal punto de comparación:

| Modelo | Parametros logicos | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| pplx-decider-flash-v1.3-oQ8e | 4,540 B | MLX affine 8-bit + BF16 mixto | no disponible | Hugging Face (b2z) |
| pplx-decider-flash-v1.3 (base) | no disponible | no disponible | no disponible | no disponible en la información |
| Qwen 3.5 (otros tamano) | no disponible | no disponible | no disponible | no disponible en la información |

## Limitaciones y advertencias

- Sesgos: no documentados; al desconocerse el dataset de entrenamiento no se pueden evaluar sesgos de género, idioma o dominio.
- Riesgo de alucinación: desconocido; no hay benchmarks publicados.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no figuran en la información disponible.
- Licencia: no disponible, por lo que no se puede confirmar si el uso comercial está permitido; conviene consultar al autor antes de producción.
- Formato exclusivo MLX: no es directamente portable a vLLM, llama.cpp ni Ollama sin reconversión previa.
- Repositorio sin descargas ni likes (0/0): no hay evidencia de uso ni validación comunitaria; el modelo se publicó el mismo día de su actualización.
- El recuento de parámetros no está verificado; no se debe inferir el tamaño real de pesos ni la VRAM a partir de él, salvo por el desglose explícito de storage de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/b2z/pplx-decider-flash-v1.3-oQ8e
- Herramienta de cuantización oQ: https://github.com/jundot/omlx
