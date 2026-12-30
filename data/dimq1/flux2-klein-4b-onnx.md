# DimQ1/flux2-klein-4b-onnx

## Resumen

FLUX.2 klein 4B ONNX es una conversión a ONNX Runtime del modelo de generación y edición de imágenes FLUX.2 [klein] 4B de Black Forest Labs, publicada por el usuario DimQ1. El objetivo es ejecutar el modelo en equipos modestos: el repositorio ocupa 4,2 GB en disco y, según la model card, requiere aproximadamente 4 GB de memoria en CPU o 1,8 GB de memoria del sistema más 2,8 GB de VRAM en GPU para generar imágenes de 512x512 cargando las partes de una en una.

La conversión no es una release oficial del proyecto original, sino una versión modificada de exportaciones existentes (detallada en `NOTICE.md`). Incluye cuatro grafos ONNX (`text`, `draw`, `encoder`, `decoder`) más el tokenizador, con optimizaciones específicas de cuantización y tamaño que reducen el coste de inferencia en portátiles. Su relevancia actual radica en que permite usar un modelo de difusión de última generación en hardware de consumo mediante ONNX Runtime y el plugin WebGPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (familia FLUX.2) exportado a grafos ONNX: text encoder, encoder de imagen (VAE), denoiser (`draw`) y decoder |
| Parámetros totales | No disponible de forma explícita; el modelo base es FLUX.2-klein-4B (4B parámetros nominales) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; prompts de texto con `input_ids` de longitud variable, recomendado rellenar a 192 tokens |
| Tipos de cuantización | Pesos de `draw.onnx` en 4 bits con productos matriciales en 8 bits (`accuracy_level` 4); tabla de palabras de `text.onnx` en 8 bits con escala por palabra; `encoder.onnx` en float16; activaciones de `draw.onnx` en float16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`.onnx` + `.onnx.data`) y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo subyacente es FLUX.2 [klein] 4B de Black Forest Labs, un modelo de difusión texto-a-imagen y edición de imágenes por ejemplo. La exportación ONNX se divide en cuatro componentes: `text.onnx` (encoder de texto, salida `prompt_embeds` de dimensión 1xLx7680), `encoder.onnx` (codificador de imagen a latentes 1x128xH/16xW/16), `draw.onnx` (denoiser que opera sobre latentes, `x_ids`, `timesteps` y contexto) y `decoder.onnx` (decodificador de latentes a imagen en rango [-1, 1]).

Las modificaciones respecto a las exportaciones originales son: `draw.onnx` mantiene pesos en 4 bits con productos matriciales en 8 bits, reduciendo un paso a 512x512 de 15 s a 8 s en CPU de portátil y de 1,1 s a 0,6 s en GPU de portátil; `text.onnx` almacena la tabla de 1,56 GB en 8 bits con escala por palabra y admite cualquier longitud de prompt (coseno 1,000 frente a la salida original); `decoder.onnx` usa el FLUX.2 Small Decoder en un grafo corto de 56 MB frente a 199 MB, con diferencia media de 1,2 sobre 255; `encoder.onnx` guarda pesos en float16. El pipeline sigue la plantilla de prompt, position ids y el schedule de cuatro pasos de `Flux2KleinPipeline` en diffusers. No se dispone de detalles sobre el entrenamiento del modelo base (tokens, dataset, RLHF) en la información proporcionada.

## Capacidades

- Generación de imágenes texto-a-imagen a partir de descripciones en lenguaje natural.
- Edición de imágenes por ejemplo (image-to-image).
- Generación con 2 o 3 pasos ya produce un dibujo plano utilizable; el schedule de referencia es de 4 pasos.
- Prompts de longitud variable (cualquier longitud en `text.onnx`), con recomendación de rellenar a 192 tokens.
- Ejecución en CPU y en GPU mediante ONNX Runtime, incluido el plugin WebGPU (versión 0.6.0 con `disableFeatures=subgroupMatrix`).
- Integración en aplicaciones de escritorio que descargan los archivos bajo demanda del usuario.

## Casos de uso

- Generación de ilustraciones en aplicaciones de escritorio: una app local descarga los grafos ONNX y dibuja imágenes 512x512 en el propio equipo del usuario con 1,8 GB de RAM y 2,8 GB de VRAM, sin depender de servicios en la nube.
- Edición rápida de imágenes en portátiles sin GPU dedicada: con ~4 GB de memoria en CPU y 2-3 pasos de denoising se obtienen resultados utilizables en cuestión de segundos por paso (8 s por paso a 512x512 en CPU de portátil según la model card).
- Prototipado de pipelines de difusión en navegador o entorno web: el plugin WebGPU de ONNX Runtime permite ejecutar los grafos con la configuración indicada (`disableFeatures=subgroupMatrix`), útil para demos interactivas.
- Herramientas de diseño asistido por descripción: integrar el modelo en un editor para generar variaciones de bocetos a partir de prompts de texto con latencia baja (0,6 s por paso en GPU de portátil).
- Automatización de assets en pipelines locales: generación por lotes de imágenes de 512x512 en máquinas de desarrollo o CI con memoria limitada, aprovechando la carga secuencial de partes del modelo.
- Investigación sobre cuantización y despliegue de modelos de difusión: el repositorio documenta el script `small_klein.py` que reproduce los archivos byte a byte, útil para estudiar técnicas de cuantización 4/8 bits y comparar fidelidad (coseno 1,000 en texto, diferencia media 1,2/255 en decoder).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de eficiencia y fidelidad de la conversión:

| Métrica | Valor |
|---|---|
| Paso a 512x512 en CPU de portátil (`draw.onnx`) | 8 s (frente a 15 s del original) |
| Paso a 512x512 en GPU de portátil (`draw.onnx`) | 0,6 s (frente a 1,1 s del original) |
| Coseno de salida de `text.onnx` frente al original | 1,000 |
| Diferencia media del `decoder.onnx` frente al decoder completo | 1,2 sobre 255 |
| Tamaño del decoder | 56 MB frente a 199 MB |
| Tamaño total del repositorio | 4,2 GB |

## Requisitos de hardware

- Disco: 4,2 GB para los archivos del repositorio.
- Memoria en CPU: aproximadamente 4 GB para generar a 512x512 cargando las partes de una en una.
- GPU: aproximadamente 1,8 GB de memoria del sistema y 2,8 GB de VRAM para 512x512 con carga secuencial.
- Cabe en GPU de consumo con al menos 3 GB de VRAM dedicada; no se especifican modelos concretos de GPU en la información disponible.
- Despliegue: ONNX Runtime (CPU y GPU), ONNX Runtime WebGPU plugin 0.6.0 con `disableFeatures=subgroupMatrix`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión ONNX).
- Latencia estimada: 8 s por paso a 512x512 en CPU de portátil y 0,6 s por paso en GPU de portátil; el schedule de referencia es de 4 pasos, con 2-3 pasos suficientes para un resultado utilizable.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| FLUX.2 klein 4B ONNX (este) | Difusión texto-a-imagen y edición | 4,2 GB en disco; base 4B | Apache-2.0 | ONNX, ONNX Runtime CPU/WebGPU | Cuantización 4/8 bits, decoder reducido, carga secuencial |
| black-forest-labs/FLUX.2-klein-4B | Difusión texto-a-imagen y edición | Modelo base 4B | No disponible en la información proporcionada | Pesos originales (formato no disponible) | Release oficial del upstream; referencia de calidad |
| Otras exportaciones ONNX de modelos de difusión | Difusión | Variable | Variable | ONNX | No disponible en la información proporcionada |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas concretas.

## Limitaciones y advertencias

- No es una release oficial de Black Forest Labs: son copias modificadas de exportaciones existentes; los autores y fuentes se detallan en `NOTICE.md`.
- La model card indica que 2-3 pasos producen un dibujo plano ("flat drawing"); para mayor calidad se recomienda el schedule de 4 pasos de `Flux2KleinPipeline`.
- Los prompts cortos deben rellenarse a 192 tokens; no se documenta el comportamiento con prompts muy largos más allá de admitir longitud variable.
- Las dimensiones de imagen de entrada de `encoder.onnx` deben ser múltiplos de 16.
- Con el plugin WebGPU 0.6.0 es necesario configurar `disableFeatures=subgroupMatrix`.
- No se dispone de información sobre sesgos, tasas de alucinación visual, idiomas soportados ni evaluación cualitativa de calidad de imagen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente (creada el 2026-12-30) sin validación comunitaria.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las atribuciones de `NOTICE.md` y las condiciones del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/DimQ1/flux2-klein-4b-onnx
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
