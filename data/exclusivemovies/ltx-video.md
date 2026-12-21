# ExclusiveMovies/LTX-Video

## Resumen

LTX-Video es un modelo de generación de vídeo basado en Diffusion Transformer (DiT) desarrollado por Lightricks, distribuido en este repositorio de Hugging Face bajo el usuario ExclusiveMovies como espejo de los pesos oficiales. A diferencia de los modelos de vídeo tradicionales basados en U-Net, LTX-Video emplea una arquitectura DiT que le permite generar vídeo a 30 FPS y resolución 1216×704 más rápido de lo que se tarda en reproducirlo, lo que lo convierte en uno de los primeros modelos de vídeo de alta calidad con capacidad de generación en tiempo real.

El modelo está orientado a la tarea image-to-video (I2V), es decir, animar una imagen fija de entrada para producir un clip de vídeo coherente. El repositorio incluye múltiples variantes con distintos equilibrios de calidad y requisitos de memoria: desde la versión 13B de máxima calidad hasta versiones destiladas de 2B y 13B, además de una variante cuantizada en FP8. El tamaño total del repositorio es de 208,8 GB, lo que refleja la acumulación de todas las variantes de pesos.

Su relevancia actual radica en que combina una arquitectura moderna (DiT) con velocidades de inferencia aptas para flujos de trabajo interactivos, algo poco común en generación de vídeo. La licencia es mixta: los pesos v0.9.6 y posteriores usan la LTXV Open Weights License 0.X de Lightricks, mientras que las versiones v0.9, v0.9.1 y v0.9.5 permanecen bajo RAIL-M.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) |
| Parametros totales | Variantes de 2B y 13B (según versión) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión, no de lenguaje) |
| Tipos de cuantizacion | FP8 (variante ltxv-13b-0.9.8-fp8); pesos en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | LTXV Open Weights License 0.X (v0.9.6+) y RAIL-M (v0.9, v0.9.1, v0.9.5) |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

LTX-Video es un modelo de difusión basado en Diffusion Transformer (DiT), una arquitectura que sustituye el tradicional backbone U-Net por bloques de atención transformer aplicados sobre representaciones latentes del vídeo. Esta elección arquitectónica es la que permite alcanzar velocidades de generación en tiempo real: el modelo produce vídeo a 30 FPS en resolución 1216×704 más rápido de lo que se reproduce. El modelo fue entrenado sobre un conjunto de datos a gran escala de vídeos diversos, lo que le permite generar contenido realista y variado.

El repositorio incluye varias variantes con estrategias de entrenamiento distintas: la versión `ltxv-13b-0.9.8-dev` es la de mayor calidad y requiere más VRAM; la versión `ltxv-13b-0.9.8-distilled` emplea destilación para reducir el número de pasos de inferencia y el uso de memoria a costa de una ligera pérdida de calidad; la variante `ltxv-2b-0.9.8-distilled` reduce el tamaño del modelo a 2B parámetros para entornos con VRAM limitada; y existe un flujo mixto (`ltxv-13b-0.9.8-mix`) que combina los modelos dev y distilled en un mismo pipeline multi-escala para equilibrar velocidad y calidad. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video): anima una imagen fija de entrada produciendo un clip coherente.
- Generación de vídeo en tiempo real: 30 FPS a 1216×704, más rápido que la reproducción en tiempo real.
- Alta resolución: soporta generación a 1216×704 píxeles.
- Variantes optimizadas: versiones destiladas para reducir pasos de inferencia y VRAM, y variante FP8 cuantizada.
- Integración con diffusers: pipeline `LTXPipeline` disponible en la librería diffusers de Hugging Face.
- Flujos de trabajo en ComfyUI: workflows de ejemplo publicados en el repositorio ComfyUI-LTXVideo.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (el modelo está etiquetado solo en inglés).

## Casos de uso

- Animación de imágenes para publicidad y marketing: a partir de una fotografía de producto o un still, el modelo genera un clip de vídeo a 1216×704 y 30 FPS, apto para piezas cortas de redes sociales sin necesidad de rodaje.
- Previsualización rápida en producción audiovisual: los directores pueden animar storyboards o concept art para evaluar movimiento y encuadre antes de rodar, gracias a la velocidad de generación en tiempo real del modelo.
- Creación de contenido para redes sociales: generación de clips cortos animados a partir de imágenes fijas, con la variante destilada 2B para iterar rápidamente en equipos con GPUs de consumo.
- Prototipado de efectos visuales: los artistas de VFX pueden usar la variante 13B dev para generar planos de prueba de alta calidad y la destilada para iteraciones rápidas, combinando ambos flujos en el pipeline multi-escala.
- Enriquecimiento de catálogos de e-commerce: animar fotos de producto para mostrar el artículo en movimiento, con la variante FP8 para reducir el coste de inferencia en producción.
- Educación y divulgación: animar diagramas, ilustraciones científicas o mapas para explicar conceptos de forma dinámica en vídeos educativos.
- Integración en pipelines de creación de contenido con ComfyUI: los workflows publicados permiten encadenar el modelo con otros nodos de postprocesado, escalado o composición dentro de un flujo de trabajo visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada. El tamaño del repo (208,8 GB) incluye todas las variantes, no es indicativo de la VRAM de una sola.
- La variante `ltxv-13b-0.9.8-dev` es la que "requiere más VRAM" según la model card; la `ltxv-2b-0.9.8-distilled` está pensada para "uso ligero de VRAM"; la `ltxv-13b-0.9.8-fp8` es una versión cuantizada que reduce el consumo.
- GPU recomendadas: no disponibles de forma específica en la información proporcionada.
- Opciones de despliegue: librería diffusers (`LTXPipeline`), repositorio oficial de Lightricks con `inference.py` y configuraciones YAML, y workflows de ComfyUI (repositorio ComfyUI-LTXVideo). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de vídeo).
- Latencia y throughput: el modelo genera 30 FPS a 1216×704 más rápido que la reproducción en tiempo real, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| LTX-Video (este repo) | 2B y 13B | Vídeo 1216×704 a 30 FPS | LTXV Open Weights 0.X / RAIL-M | Hugging Face, GitHub, ComfyUI |
| Alternativas de generación de vídeo DiT | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos sobre modelos comparables concretos (parámetros, contexto, rendimiento o licencia) para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Licencia mixta y restrictiva: los pesos v0.9.6+ usan la LTXV Open Weights License 0.X de Lightricks, y las versiones v0.9, v0.9.1 y v0.9.5 permanecen bajo RAIL-M. Es imprescindible revisar los términos antes de cualquier uso comercial; la licencia del repositorio espejo (ExclusiveMovies) no aplica a estos pesos.
- Este repositorio es un espejo de terceros (ExclusiveMovies), no el repositorio oficial de Lightricks; conviene verificar la procedencia y la integridad de los pesos frente al repositorio oficial.
- El modelo está etiquetado únicamente en inglés; no hay evidencia de soporte multilingüe.
- Al ser un modelo de difusión de vídeo, puede generar artefactos visuales, incoherencias temporales o contenido no fiel a la imagen de entrada; no se han documentado métricas de fidelidad en la información disponible.
- No se han publicado benchmarks que permitan evaluar sesgos, tasa de alucinación visual o calidad objetiva frente a alternativas.
- Los requisitos exactos de VRAM por variante no están detallados; la model card solo indica cualitativamente qué variante requiere más o menos memoria.
- El tamaño del repositorio (208,8 GB) implica un coste de almacenamiento y descarga considerable si se clonan todas las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMovies/LTX-Video
- Repositorio oficial de código: https://github.com/Lightricks/LTX-Video
- Repositorio ComfyUI-LTXVideo: https://github.com/Lightricks/ComfyUI-LTXVideo
- Licencia LTXV Open Weights 0.X: https://huggingface.co/ExclusiveMovies/LTX-Video/blob/main/LTX-Video-Open-Weights-License-0.X.txt
- Aviso de espejo: https://huggingface.co/ExclusiveMovies/LTX-Video/blob/main/MIRROR-NOTICE.md
- Configuración 13B dev: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-13b-0.9.8-dev.yaml
- Workflow ComfyUI 13B I2V: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/ltxv-13b-i2v-base.json
