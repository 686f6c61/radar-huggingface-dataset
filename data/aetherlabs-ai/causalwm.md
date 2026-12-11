# AetherLabs-AI/CausalWM

## Resumen

CausalWM es un modelo de generación de vídeo a partir de imagen (image-to-video) desarrollado por AetherLabs-AI. Se distribuye a través de Hugging Face con acceso restringido y licencia `ltx-2-community`, y su pipeline declarado es `image-to-video`, lo que lo sitúa en la categoría de modelos generativos de vídeo condicionados por una imagen inicial. El repositorio ocupa 38,0 GB, un tamaño coherente con pesos de un modelo de difusión de vídeo de gran escala.

La información pública disponible en la ficha de Hugging Face es escasa: no se detallan el número de parámetros, la longitud de contexto, los idiomas soportados ni los formatos de cuantización. La model card referencia el preprint arXiv:2609.23184, que constituye la fuente técnica principal para entender la arquitectura y el entrenamiento, aunque sus contenidos no se han incluido en la información proporcionada para esta ficha.

El interés del modelo radica en su enfoque "causal" para la generación de vídeo, sugerido por su propio nombre, y en su publicación reciente (septiembre de 2026) con acceso controlado. Al tratarse de un modelo gated, cualquier uso requiere aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo generativo de vídeo, pipeline image-to-video; detalles en arXiv:2609.23184) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (etiqueta de idioma: en) |
| Licencia | ltx-2-community (license:other) |
| Formato de pesos | no disponible (repo de 38,0 GB; probablemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

No se dispone de detalles verificables sobre la arquitectura interna en la información proporcionada. El pipeline declarado es `image-to-video`, lo que implica un modelo generativo condicionado por una imagen de entrada que produce una secuencia de vídeo. El nombre "CausalWM" sugiere un diseño basado en modelado causal o world models, pero esta interpretación no está confirmada por los datos disponibles.

Tampoco se especifican el volumen de datos de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. La referencia arXiv:2609.23184 es el documento donde presumiblemente se detallan estos aspectos. Cualquier afirmación adicional sobre innovaciones técnicas (atención lineal, decodificación especulativa, etc.) sería especulativa y no se incluye.

## Capacidades

- Generación de vídeo a partir de una imagen de entrada (image-to-video).
- Etiqueta de idioma `en`, lo que sugiere orientación al inglés en prompts y metadatos, aunque no se confirma el soporte multilingüe.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades de visión más allá de la imagen de condicionamiento de entrada.
- No se documentan modos especiales (thinking mode, audio, etc.).

## Casos de uso

- Prototipado de animaciones a partir de storyboards: el modelo toma una imagen fija (por ejemplo, un fotograma clave) y genera una secuencia de vídeo, útil para previsualizar animaciones antes de producir el render final.
- Generación de contenido para redes sociales: a partir de una imagen de producto o ilustración se puede generar un clip breve, reduciendo el coste frente a producción audiovisual tradicional.
- Enriquecimiento de catálogos de e-commerce: animar imágenes de producto para fichas interactivas, siempre que la licencia `ltx-2-community` lo permita para uso comercial.
- Creación de material educativo: animar diagramas o ilustraciones estáticas para explicar procesos, con revisión humana posterior.
- Previsualización en pipelines de VFX: generar versiones preliminares de planos a partir de concept art para validar dirección de arte.
- Investigación en generación de vídeo: servir como baseline o componente en estudios sobre modelado causal de vídeo, dado su carácter reciente y su referencia a un preprint.

En todos los casos, el acceso gated obliga a aceptar las condiciones de Hugging Face y a verificar los términos de la licencia `ltx-2-community` antes de cualquier uso en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo de 38,0 GB sugiere que los pesos en precisión completa o media superan con holgura la VRAM de GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible. Por el tamaño del repo, es razonable esperar necesidad de GPUs de centro de datos (A100, H100) o configuraciones multi-GPU, aunque no está verificado.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de 38,0 GB hace improbable que quepa en una sola GPU de consumo sin cuantización, y no se documentan opciones de cuantización.
- Opciones de despliegue: no disponible (no se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni Diffusers).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de image-to-video, por lo que no es posible establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Licencia `ltx-2-community` (license:other): deben revisarse los términos exactos para uso comercial, redistribución y obras derivadas; no se detallan en la información disponible.
- Ausencia de datos técnicos públicos en la ficha: parámetros, contexto, cuantizaciones e idiomas no están documentados, lo que dificulta la planificación de despliegue.
- Riesgo de alucinación visual y artefactos temporales inherente a los modelos generativos de vídeo; no se dispone de evaluaciones publicadas que lo cuantifiquen.
- Sesgos: no documentados en la información disponible.
- Idiomas: la etiqueta `en` sugiere orientación al inglés; el soporte de otros idiomas no está confirmado.
- Sin benchmarks publicados en la información disponible: no es posible validar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/AetherLabs-AI/CausalWM
- Preprint referenciado: arXiv:2609.23184 (https://arxiv.org/abs/2609.23184)
