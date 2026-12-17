# ExclusiveMovies/LTX-Video

## Resumen

LTX-Video es un modelo de generación de vídeo basado en Diffusion Transformer (DiT) desarrollado por Lightricks, distribuido en el repositorio de Hugging Face `ExclusiveMovies/LTX-Video` como un espejo de la familia oficial. Se trata del primer modelo DiT de generación de vídeo capaz de producir vídeo de alta calidad en tiempo real: genera a 30 FPS y resolución 1216×704 más rápido de lo que se reproduce. La variante publicada en este repositorio está orientada a la tarea image-to-video, según el pipeline declarado (`LTXPipeline` de diffusers).

El modelo se distribuye en varias configuraciones (13B dev, 13B distilled, 13B mix, 2B distilled y versiones cuantizadas en FP8), lo que permite ajustar el equilibrio entre calidad, consumo de VRAM y velocidad de inferencia. La relevancia actual radica en que combina una arquitectura DiT con una eficiencia computacional que habilita la generación de vídeo en tiempo real, algo poco habitual en modelos de vídeo de alta resolución, y ofrece versiones destiladas y cuantizadas para despliegue en GPUs de consumo.

El repositorio ocupa 208,8 GB e incluye pesos en formato safetensors compatibles con la librería diffusers. La licencia es "other" (no estándar), por lo que es imprescindible revisar los términos completos antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) |
| Parámetros totales | 13B (variantes 13b) y 2B (variante 2b); el repositorio no detalla el recuento por variante |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión, no aplica ventana de contexto textual) |
| Tipos de cuantización | FP8 (variantes `-fp8`); no se documentan otras en la model card |
| Idiomas soportados | inglés (etiqueta `en`); el prompt textual se asume en inglés |
| Licencia | other (no estándar; revisar términos) |
| Formato de pesos | safetensors (compatible con diffusers) |

## Arquitectura y entrenamiento

LTX-Video emplea una arquitectura Diffusion Transformer (DiT), un paradigma en el que el proceso de difusión se modela mediante bloques transformer en lugar de las U-Net clásicas. El modelo está entrenado sobre un conjunto de datos a gran escala de vídeos diversos, según indica la model card, y es capaz de generar vídeo de alta resolución con contenido realista y variado. La familia incluye variantes "dev" (máxima calidad, mayor VRAM), "distilled" (más rápida y con menor consumo de VRAM, con ligera pérdida de calidad) y "mix" (combina dev y distilled en un flujo de renderizado multi-escala para equilibrar velocidad y calidad).

No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones específicas como decodificación especulativa o atención lineal. La innovación principal declarada es la capacidad de generar vídeo a 30 FPS en 1216×704 en tiempo real, lo que sugiere optimizaciones de eficiencia en el proceso de difusión, aunque los detalles técnicos concretos no están disponibles en la model card proporcionada.

## Capacidades

- Generación de vídeo image-to-video: a partir de una imagen de entrada, genera una secuencia de vídeo coherente.
- Generación de vídeo en tiempo real: 30 FPS a resolución 1216×704, más rápido que la reproducción en tiempo real.
- Alta resolución: hasta 1216×704 píxeles.
- Variantes de calidad/velocidad: dev (máxima calidad), distilled (rápida, menor VRAM), mix (equilibrio multi-escala).
- Variantes de tamaño: 13B y 2B, para distintos presupuestos de VRAM.
- Cuantización FP8: versiones cuantizadas para reducir el consumo de memoria.
- Prompts textuales en inglés (etiqueta de idioma `en`).
- Integración con diffusers (`LTXPipeline`) y con ComfyUI mediante workflows oficiales.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general ni audio; el modelo es específicamente de generación de vídeo.

## Casos de uso

- Generación de vídeo a partir de una imagen fija para marketing y redes sociales: a partir de una fotografía de producto o de un fotograma clave, el modelo produce un clip animado a 30 FPS y 1216×704, adecuado para publicaciones verticales u horizontales sin necesidad de rodaje.
- Prototipado rápido de ideas audiovisuales: la variante distilled permite iterar en segundos sobre distintas variantes de una escena antes de fijar una versión final con la variante dev de mayor calidad.
- Creación de contenido para videojuegos y animación: generar transiciones, animaciones de fondo o clips cortos a partir de concept art, aprovechando la coherencia temporal del modelo DiT.
- Previsualización de storyboards: convertir ilustraciones o frames de guion en clips animados para validar ritmo y composición antes de la producción.
- Publicidad y e-commerce: animar imágenes de catálogo para generar vídeos de producto con movimiento, reduciendo costes de producción audiovisual.
- Educación y divulgación: animar diagramas o ilustraciones estáticas para explicar conceptos en vídeos didácticos, con la ventaja de la generación en tiempo real para ajustes interactivos.
- Integración en pipelines de ComfyUI: los workflows oficiales permiten encadenar el modelo con otros nodos (upscaling, interpolación, postprocesado) para producir vídeo final en un flujo reproducible.
- Investigación en generación de vídeo: como referencia DiT de código abierto (con licencia no estándar) para estudiar eficiencia en difusión de vídeo y comparar variantes dev/distilled/fp8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara la capacidad de generar vídeo a 30 FPS en 1216×704 en tiempo real, sin cifras comparativas de métricas como FVD, CLIP score o similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card. Como referencia orientativa, las variantes 13B en precisión completa requieren más VRAM que las variantes 2B y que las versiones FP8; la model card indica que `ltxv-13b-0.9.8-dev` "requiere más VRAM" y que `ltxv-2b-0.9.8-distilled` está pensada para "uso ligero de VRAM". No se deben inferir cifras exactas de VRAM a partir del tamaño del repositorio.
- GPU recomendadas: no disponible. La disponibilidad de variantes FP8 y 2B distilled sugiere compatibilidad con GPUs de consumo, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: probablemente sí con las variantes 2B distilled y FP8, pero no se confirma en la información disponible.
- Opciones de despliegue: diffusers (`LTXPipeline`), ComfyUI (workflows oficiales en `ComfyUI-LTXVideo`), y el repositorio `inference.py` con ficheros de configuración YAML por variante.
- Latencia y throughput estimados: la model card declara generación a 30 FPS en 1216×704 más rápida que la reproducción en tiempo real; no se proporcionan cifras de latencia por clip ni throughput en GPUs concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución / FPS | Licencia | Disponibilidad |
|---|---|---|---|---|
| LTX-Video (este repo) | 13B / 2B | 1216×704 a 30 FPS en tiempo real | other (no estándar) | Hugging Face, diffusers, ComfyUI |
| Alternativas de generación de vídeo DiT | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos verificables sobre modelos comparables de la misma categoría (generación de vídeo image-to-video con arquitectura DiT) para establecer una comparativa cuantitativa. Se recomienda consultar la documentación oficial de Lightricks para comparativas actualizadas.

## Limitaciones y advertencias

- Licencia "other" no estándar: es obligatorio revisar los términos completos antes de cualquier uso comercial o redistribución; no se garantiza uso comercial libre.
- Sesgos conocidos: no documentados en la model card; al estar entrenado con vídeos diversos, es esperable la presencia de sesgos de representación y estilo, pero no se detallan.
- Riesgo de alucinación visual: como modelo generativo de difusión, puede producir artefactos, incoherencias temporales o contenido no fiel a la imagen de entrada; no se documentan métricas de fidelidad.
- Limitaciones de idioma: el modelo está etiquetado solo en inglés (`en`); los prompts en otros idiomas pueden degradar la calidad.
- Limitaciones de contexto: al ser un modelo de difusión de vídeo, no aplica ventana de contexto textual; la duración del clip generado está limitada por la arquitectura y no se especifica en la información disponible.
- El repositorio tiene solo 5 descargas y 0 likes, y el autor es `ExclusiveMovies`, no Lightricks: se trata de un espejo o redistribución de terceros, por lo que conviene verificar la integridad de los pesos frente al repositorio oficial de Lightricks.
- Tamaño del repositorio de 208,8 GB: requiere almacenamiento considerable y la descarga completa incluye todas las variantes.
- No se documentan requisitos exactos de VRAM ni GPUs soportadas, lo que dificulta planificar el despliegue en producción sin pruebas previas.
- El recuento de parámetros no está verificado por la plataforma; no se deben inferir tamaños de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMovies/LTX-Video
- Repositorio oficial de código: https://github.com/Lightricks/LTX-Video
- Workflows de ComfyUI: https://github.com/Lightricks/ComfyUI-LTXVideo
- Configuración `ltxv-13b-0.9.8-dev.yaml`: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-13b-0.9.8-dev.yaml
- Configuración `ltxv-13b-0.9.8-distilled.yaml`: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-13b-0.9.8-dev.yaml
- Configuración `ltxv-2b-0.9.8-distilled.yaml`: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-2b-0.9.8-dev.yaml
- Configuración `ltxv-13b-0.9.8-dev-fp8.yaml`: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-13b-0.9.8-dev-fp8.yaml
- Configuración `ltxv-13b-0.9.8-distilled-fp8.yaml`: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-13b-0.9.8-distilled-fp8.yaml
- Configuración `ltxv-2b-0.9.8-distilled-fp8.yaml`: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-2b-0.9.8-distilled-fp8.yaml
- Workflow ComfyUI 13b i2v base: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/ltxv-13b-i2v-base.json
- Workflow ComfyUI 13b i2v mixed multiscale: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/ltxv-13b-i2v-mixed-multiscale.json
- Workflow ComfyUI 13b distilled i2v base: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/13b-distilled/ltxv-13b-dist-i2v-base.json
- Workflow ComfyUI 13b i2v base fp8: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/ltxv-13b-i2v-base-fp8.json
- Workflow ComfyUI 13b distilled i2v base fp8: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/13b-distilled/ltxv-13b-dist-i2v-base-fp8.json
- LTX Studio (motion workspace): https://app.ltx.studio/motion-workspace?videoModel=ltxv-13b
- LTX Studio (motion workspace, variante distilled): https://app.ltx.studio/motion-workspace?videoModel=ltxv
