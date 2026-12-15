# mobilint/hgnetv2_b0_ssld_stage2_ft_in1k

## Resumen

`hgnetv2_b0_ssld_stage2_ft_in1k` es una conversión y publicación del checkpoint de clasificación de imágenes `timm/hgnetv2_b0.ssld_stage2_ft_in1k`, redistribuido por Mobilint en formato MXQv7 para su cadena de herramientas (toolchain) y para su ecosistema de despliegue en NPU (aceleradores de IA de Mobilint). El modelo original es una red convolucional de la familia HGNetV2 (variante B0), preentrenada con el esquema SSLD (Self-Supervised Learning Distillation) sobre ImageNet-22k y ajustada fina sobre ImageNet-1k.

El problema que resuelve es la clasificación de imágenes a nivel de imagen (image classification) con un coste computacional bajo: la variante B0 es la más pequeña de la familia HGNetV2, orientada a entornos con recursos limitados. La publicación de Mobilint añade artefactos compilados (`aries-rb/`) y una evaluación reproducible sobre el conjunto de validación de ImageNet (50.000 muestras) con una precisión top-1 de 0,77644.

Es relevante para desarrolladores que necesitan un clasificador ligero, con licencia permisiva (Apache-2.0) y artefactos listos para inferencia en hardware de borde, así como para quienes quieren reproducir la evaluación y comparar contra el checkpoint original de timm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGNetV2 (red convolucional, variante B0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible explícitamente; el artefacto publicado es MXQv7 (formato propietario de Mobilint) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto `aries-rb/`); el checkpoint original de timm está en formato PyTorch/safetensors, no disponible en este repo |

## Arquitectura y entrenamiento

El modelo es una red convolucional de la familia HGNetV2, concretamente la variante B0. La arquitectura HGNetV2 está diseñada para ser eficiente en parámetros y operaciones, con bloques de convolución optimizados para hardware. El checkpoint original se entrena en dos fases: preentrenamiento con el esquema SSLD sobre ImageNet-22k (destilación con aprendizaje autosupervisado) y ajuste fino posterior sobre ImageNet-1k. La información disponible no detalla el número exacto de tokens, épocas, composición del dataset ni si hubo técnicas de regularización específicas más allá de lo indicado en la model card.

La publicación de Mobilint no modifica la arquitectura: compila el modelo a MXQv7 y lo empaqueta en el directorio `aries-rb/`, con soporte para los modos de ejecución `single`, `multi`, `global4` y `global8`. El artefacto tiene un tamaño de 7.225.945 bytes y un SHA-256 `7b4546d2752f7520bc8e857804e73ce433393681328bda727a4f29a119ed6108`. La evaluación se realizó con la release check 1.5.1 (run `20261205T111608Z-8566170b`, toolchain `2ce0bc8a4676`) sobre el conjunto de validación completo de ImageNet (50.000 muestras).

## Capacidades

- Clasificación de imágenes a nivel de imagen (image classification) sobre las 1.000 clases de ImageNet.
- Inferencia optimizada para hardware de Mobilint mediante el formato MXQv7 y los modos `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (es un modelo de visión sin componente textual).
- No dispone de modo de razonamiento (thinking mode), audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo B0 es la variante más ligera de HGNetV2, adecuada para ejecutarse en NPU de Mobilint con los modos `single`/`multi`/`global4`/`global8`, permitiendo clasificar imágenes en tiempo real en hardware con recursos limitados.
- Filtrado y etiquetado automático de imágenes en pipelines de datos: se puede usar para preetiquetar grandes volúmenes de imágenes con las 1.000 clases de ImageNet antes de un proceso de revisión humana o de un entrenamiento posterior.
- Moderación de contenido basada en categorías visuales: clasificar imágenes entrantes en categorías conocidas para aplicar reglas de negocio o disparar revisiones, aprovechando la precisión top-1 de 0,77644 sobre ImageNet.
- Sistema de búsqueda visual por categoría: indexar imágenes por su clase predicha para facilitar búsquedas y organización de catálogos.
- Benchmark y validación de la cadena de herramientas de Mobilint: el artefacto incluye una evaluación reproducible (release check 1.5.1) que permite verificar la fidelidad de la compilación MXQv7 frente al checkpoint original de timm (retención top-1 del 98,80 %).
- Prototipado de clasificadores con licencia permisiva: al estar bajo Apache-2.0, se puede integrar en productos comerciales sin restricciones de licencia, usando el checkpoint como base para fine-tuning en dominios específicos.
- Control de calidad en líneas de producción: clasificar piezas o productos en categorías visuales predefinidas en entornos industriales con hardware de borde.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet | top-1 accuracy | 0,77644 | ImageNet val (50.000 muestras) | Release check 1.5.1, run `20261205T111608Z-8566170b` |
| ImageNet | retención top-1 | 98,80 % | ImageNet val | Respecto al checkpoint original de timm |

No se han publicado resultados de benchmarks adicionales (por ejemplo, throughput o latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El artefacto MXQv7 ocupa 7.225.945 bytes (aproximadamente 6,9 MiB), lo que sugiere un modelo muy ligero, pero no se especifica el consumo de memoria en ejecución.
- GPU recomendadas: no disponible. El artefacto está orientado a NPU de Mobilint (modos `aries-rb`), no a GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible. Al ser un formato propietario MXQv7, no se indica soporte en GPUs consumer (RTX 4090, etc.).
- Opciones de despliegue: cadena de herramientas de Mobilint (toolchain `2ce0bc8a4676`, release 1.5.1) con modos `single`, `multi`, `global4` y `global8`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM y no aplican a este clasificador).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hgnetv2_b0_ssld_stage2_ft_in1k (este) | no disponible | no aplica | top-1 0,77644 en ImageNet | Apache-2.0 | Hugging Face (mobilint), MXQv7 |
| timm/hgnetv2_b0.ssld_stage2_ft_in1k | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm) |
| Otras variantes HGNetV2 (B1, B2, etc.) | no disponible | no aplica | no disponible | Apache-2.0 (timm) | Hugging Face (timm) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse sobre ImageNet, hereda los sesgos de dicha base de datos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea en imágenes fuera de la distribución de ImageNet.
- Limitaciones de contexto o idioma: no aplica (modelo de visión sin componente textual). La clasificación se limita a las 1.000 clases de ImageNet.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia. La model card indica que la licencia del código de timm es Apache-2.0 y que el checkpoint declara Apache-2.0; no se registraron términos específicos del dataset de entrenamiento (ImageNet-1k, ImageNet-22k) en el onboarding, por lo que conviene verificar los términos de uso de ImageNet si se usa comercialmente.
- Caveats para producción: el artefacto publicado está en formato propietario MXQv7 y depende de la cadena de herramientas de Mobilint; no se garantiza compatibilidad con frameworks estándar (PyTorch, ONNX Runtime) sin conversión. El repositorio tiene 0 descargas y 0 likes, y el tamaño del repo es 0,0 GB, lo que sugiere una publicación reciente o poco validada por la comunidad. La fecha de creación (2026-12-15) y la release check asociada deben considerarse al evaluar su madurez.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/hgnetv2_b0_ssld_stage2_ft_in1k
- Checkpoint original de timm: https://huggingface.co/timm/hgnetv2_b0.ssld_stage2_ft_in1k/blob/9e0a904b210d65e4fcd6582f8ca6e0921fac2650/README.md
- Repositorio de timm (pytorch-image-models): https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/hgnetv2_b0_ssld_stage2_ft_in1k
