# Bharath0209/jeveration-gguf

## Resumen

Jeveration GGUF es la versión cuantizada en formato GGUF del modelo Jeveration, un sistema generativo de imágenes desarrollado por el usuario linlinlinlinsdada y empaquetado para su uso con stable-diffusion.cpp por Bharath0209. El modelo genera imágenes de 512 x 512 píxeles en una sola pasada, tanto a partir de un prompt en inglés (text-to-image) como a partir de otra imagen para tareas de edición (image-to-image), incluyendo mapas de bordes, mapas de profundidad, colorización y transferencia de estilos como anime, Ghibli o acuarela.

La arquitectura combina un backbone derivado de Qwen3.5-4B con una torre de visión y decodificadores propios, además de una torre de texto CLIP ViT-L/14-336. El modelo cuenta con aproximadamente 5.770 millones de parámetros y se distribuye en dos cuantizaciones (Q8_0 y Q4_K_M), lo que lo hace accesible en hardware de consumo. Es relevante porque ofrece generación y edición de imágenes en un único modelo compacto, aunque requiere una compilación específica de stable-diffusion.cpp que todavía no está disponible en la versión upstream.

La licencia Apache 2.0 facilita su integración en proyectos comerciales, si bien el soporte limitado en herramientas estándar (llama.cpp, Ollama y LM Studio no pueden ejecutarlo) restringe su adopción práctica en este momento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone derivado de Qwen3.5-4B con torre de visión, decodificadores y torre de texto CLIP ViT-L/14-336 |
| Parámetros totales | 5.776.328.884 (≈5,77 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 y Q4_K_M (GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para stable-diffusion.cpp) |

## Arquitectura y entrenamiento

El modelo sigue un diseño híbrido multimodal que combina un backbone de lenguaje derivado de Qwen3.5-4B con una torre de visión y decodificadores específicos para la síntesis de imágenes. La torre de texto emplea CLIP ViT-L/14-336 para la codificación de prompts, mientras que el tokenizador visual se basa en TA-TiTok (bl128, VQ). El modelo genera imágenes de 512 x 512 en una sola pasada, sin proceso iterativo de difusión explícito en la descripción disponible.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que el modelo original presenta artefactos en el estilo anime (parches blocosos en algunas imágenes), comportamiento que se preserva en las versiones cuantizadas. Los pesos se derivan de los backbones de Meshwa/Jeveration-GGUF y del modelo base Jeveration. El paper asociado es arXiv:2611.24738.

## Capacidades

- Generación de imágenes text-to-image a 512 x 512 píxeles en una sola pasada a partir de prompts en inglés.
- Edición image-to-image: mapas de bordes (edge map), mapas de profundidad (depth map) y colorización.
- Transferencia de estilos: anime, Ghibli y acuarela.
- Procesamiento de instrucciones en inglés exclusivamente.
- Integración con stable-diffusion.cpp mediante una compilación con soporte específico para Jeveration.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo generativo de imágenes, no un LLM conversacional).
- No dispone de modo thinking, visión para comprensión ni audio.

## Casos de uso

- Prototipado rápido de ilustraciones: generar imágenes de 512 x 512 a partir de descripciones textuales en inglés para maquetas, storyboards o pruebas de concepto, aprovechando la generación en una sola pasada.
- Colorización de bocetos en blanco y negro: introducir un dibujo lineal y obtener una versión coloreada, útil en flujos de ilustración y cómic.
- Extracción de profundidad para pipelines 3D: usar la modalidad depth map para generar mapas de profundidad que alimenten herramientas de reconstrucción o composición.
- Transferencia de estilo artístico: aplicar estilos Ghibli o acuarela a fotografías o renders para proyectos creativos y marketing.
- Edición de imágenes guiada por bordes: refinar contornos y estructuras a partir de mapas de bordes en tareas de retoque o restauración.
- Generación de assets para videojuegos indie: crear sprites o fondos estilizados de 512 x 512 en un equipo con GPU de consumo, gracias a las cuantizaciones Q4_K_M (4,4 GB) y Q8_0 (6,5 GB).
- Investigación en modelos generativos compactos: servir como base para experimentos de cuantización y evaluación de calidad en stable-diffusion.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,5 GB para Q8_0 y 4,4 GB para Q4_K_M (tamaño de los ficheros GGUF; la VRAM real depende del runtime y del overhead).
- GPU recomendadas: tarjetas con al menos 8 GB de VRAM para Q8_0 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) y 6 GB para Q4_K_M (RTX 3060, RTX 2060).
- Cabe en GPU de consumo: sí, en modelos con 6-8 GB de VRAM o superiores.
- Opciones de despliegue: exclusivamente stable-diffusion.cpp con soporte para Jeveration (compilación específica). llama.cpp, Ollama y LM Studio no son compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Jeveration GGUF | ≈5,77 mil millones | No disponible | Apache 2.0 | GGUF para stable-diffusion.cpp (soporte no upstream) | Text-to-image e image-to-image 512x512 |
| Stable Diffusion 1.5 | ≈0,98 mil millones | No aplica | CreativeML OpenRAIL-M | Amplia (diffusers, A1111, ComfyUI) | Difusión, ecosistema maduro |
| Stable Diffusion XL | ≈2,6 mil millones | No aplica | CreativeML OpenRAIL++-M | Amplia | Mayor resolución y calidad, más VRAM |
| Qwen3.5-4B (base) | ≈4 mil millones | No disponible | Apache 2.0 | Amplia en llama.cpp/Ollama | LLM de texto, no genera imágenes |

La comparación con modelos de difusión es aproximada, ya que Jeveration emplea una arquitectura distinta (backbone tipo LLM con torre de visión) y no sigue el paradigma de difusión clásico. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Soporte limitado: requiere una compilación de stable-diffusion.cpp con soporte para Jeveration que no está en upstream; llama.cpp, Ollama y LM Studio no pueden ejecutarlo.
- Solo inglés: los prompts deben formularse en inglés.
- Artefactos en estilo anime: aparecen parches blocosos en algunas imágenes, comportamiento heredado del modelo original.
- Pérdida de calidad en Q4_K_M: la cuantización Q4_K_M se aleja más del original en tareas de edición, especialmente en transferencia de estilos; se recomienda Q8_0 para edición.
- Resolución fija de 512 x 512, sin soporte documentado para otras resoluciones.
- Riesgo de alucinación visual: al ser un modelo generativo, puede producir detalles inconsistentes con el prompt o la imagen de entrada.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse presumiblemente con datos web en inglés puede reflejar sesgos culturales y de representación.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre los datos de entrenamiento ni sobre posibles reclamaciones de terceros.
- El tokenizador debe tomarse de Qwen3.5-4B (`tokenizer.json`), lo que añade un paso de configuración adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Bharath0209/jeveration-gguf
- Modelo base Jeveration: https://huggingface.co/linlinlinlinsdada/Jeveration
- Backbones GGUF: https://huggingface.co/Meshwa/Jeveration-GGUF
- Tokenizador Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Tokenizador visual TA-TiTok: https://huggingface.co/turkeyju/tokenizer_tatitok_bl128_vq
- CLIP ViT-L/14-336: https://huggingface.co/timm/vit_large_patch14_clip_336.openai
- Paper: https://arxiv.org/abs/2611.24738
