# dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp es una cuantización de 3 bits en formato oMLX (oQ3e) del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario dsif2012. Se trata de un modelo de tipo Mixture-of-Experts (MoE) con 95.000 millones de parámetros totales y aproximadamente 7.000 millones activos, orientado a tareas de imagen-texto (pipeline image-text-to-text) y equipado con un codificador de visión Pixtral de 30 capas y una cabeza nativa de decodificación especulativa Lightning MTP de profundidad 3.

El checkpoint está diseñado específicamente para Apple Silicon mediante la librería omlx, con un tamaño en disco de 46,6 GiB y un consumo de RAM activa de 49,98 GB (pico de 50,28 GB), lo que permite ejecutarlo en Macs de 64 GB. La cuantización se ha calibrado por capas con el conjunto oqe_code_multilingual (128 × 512 muestras) sobre los pesos originales y aplica refinamiento Gram sobre las capas MoE.

Su relevancia radica en que permite ejecutar localmente en hardware de consumo Apple un modelo multimodal de escala 95B-A7B con visión y decodificación especulativa, algo que sin cuantización agresiva resultaría inviable en máquinas de 64 GB. Hereda la licencia Mistral Research del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con vision encoder Pixtral de 30 capas y cabeza MTP de profundidad 3; tipo de modelo `mistral_large5` |
| Parametros totales | 95B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 7B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (oQ3e, calibración imatrix oQe con refinamiento Gram en 28 capas MoE) |
| Idiomas soportados | no disponible |
| Licencia | Mistral Research License (mistral-research) |
| Formato de pesos | safetensors (formato oMLX / MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 95B parámetros totales con aproximadamente 7B activos por token, según la nomenclatura del checkpoint. Integra un codificador de visión Pixtral de 30 capas que se omite por completo en prompts de solo texto sin coste computacional adicional, y una cabeza nativa de decodificación especulativa Lightning MTP (Multi-Token Prediction) de profundidad 3 identificada como `mtp.*`, que acelera la generación.

La cuantización oQ3e se ha calibrado capa por capa con el conjunto `oqe_code_multilingual` (128 × 512 muestras) sobre los pesos originales de mistralai/NemoChonk-Nano-95B-A7B-Preview, aplicando refinamiento Gram en 28 capas MoE. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento paso a paso en modo think (se ha verificado aritmética de varios pasos con la etiqueta think).
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante el codificador de visión Pixtral.
- Decodificación especulativa nativa mediante la cabeza MTP de profundidad 3, que acelera la generación.
- Procesamiento de prompts de solo texto sin coste del torre de visión.
- Capacidades multilingües: el conjunto de calibración se denomina `oqe_code_multilingual`, lo que sugiere soporte multilingüe y de código, aunque no se detallan los idiomas concretos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: ejecutar un modelo de 95B-A7B con visión en un Mac de 64 GB permite construir asistentes que analizan capturas de pantalla, documentos escaneados o diagramas sin enviar datos a la nube, gracias al codificador Pixtral y a los 50 GB de RAM activa.
- Procesamiento de documentos con imágenes: extracción y razonamiento sobre facturas, formularios o informes que combinan texto e imágenes, aprovechando la pipeline image-text-to-text y el modo think para verificaciones aritméticas.
- Generación de código asistida: el nombre del conjunto de calibración (`oqe_code_multilingual`) indica que el modelo está calibrado para código; puede usarse como asistente de programación local en entornos Apple Silicon.
- Razonamiento matemático verificado: el modo think con etiquetas think permite resolver problemas aritméticos de varios pasos y mostrar el razonamiento intermedio, útil en herramientas educativas o de auditoría de cálculos.
- Prototipado de agentes multimodales: la cabeza MTP acelera la decodificación, lo que resulta ventajoso en bucles de razonamiento multi-paso donde la latencia por token es crítica.
- Investigación y evaluación de cuantizaciones: este checkpoint sirve como referencia para estudiar el impacto de la cuantización oQ3e de 3 bits sobre un MoE multimodal de 95B, comparando con las variantes oQ4e y oQ2e de la misma familia.
- Despliegue local con privacidad: al ejecutarse íntegramente en Apple Silicon mediante omlx, es adecuado para escenarios con requisitos de confidencialidad donde no se permite salida de datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento medidos son de verificación en Apple M5 Max de 128 GB con omlx `main` (commit `89611ae`) y mlx 0.32.5:

| Metrica | Valor |
|---|---|
| Tamano en disco | 46,6 GiB |
| Tiempo de carga en frio | 8,10 s |
| RAM activa (VLM + MTP) | 49,98 GB |
| RAM pico (VLM + MTP) | 50,28 GB |
| Verificacion aritmetica (37 * 43 + 19 = 1610) | correcta (math_ok=True) |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 49,98 GB de RAM activa y 50,28 GB de pico con la torre de visión completa y la cabeza MTP nativa.
- Objetivo declarado: Mac de 64 GB.
- GPU recomendadas: Apple Silicon (verificado en Apple M5 Max de 128 GB); no se indican GPU NVIDIA compatibles con este formato oMLX/MLX.
- Cabe en GPU de consumo: sí, en Macs de 64 GB o superiores; las variantes oQ2e (36,1 GiB en disco, 38,7 GB de RAM activa) apuntan a Macs de 48/64 GB.
- Opciones de despliegue: omlx (`omlx serve --model-dir ./models --port 8000`), requiriendo `jundot/omlx` desde `main` (commit `89611ae` / PR `#6567` o posterior). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; solo se conoce el tiempo de carga en frío de 8,10 s en Apple M5 Max.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano en disco | RAM activa | Mac objetivo | Licencia |
|---|---|---:|---:|---|---|
| Preview-oQ3e-mtp (este) | oQ3e-mtp | 46,6 GiB | 50,0 GB | 64 GB | Mistral Research |
| Preview-oQ4e-mtp | oQ4e-mtp | 54,5 GiB | 58,4 GB | 96 / 128 GB | Mistral Research |
| Preview-oQ2e-mtp | oQ2e-mtp | 36,1 GiB | 38,7 GB | 48 / 64 GB | Mistral Research |
| Uncensored-oQ3e-mtp | oQ3e-mtp | 47,0 GiB | 50,0 GB | 64 GB | Mistral Research |

Todas las variantes pertenecen a la misma familia oMLX oQ del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview y comparten arquitectura 95B-A7B con visión Pixtral y MTP. No se dispone de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Licencia Mistral Research: restringe el uso comercial; es imprescindible revisar LICENSE.md antes de cualquier despliegue en producción.
- Cuantización de 3 bits: la compresión agresiva puede degradar la calidad respecto al modelo base en tareas sensibles, especialmente razonamiento complejo y visión.
- El recuento de parámetros (95B totales, 7B activos) proviene del nombre del modelo y no está verificado.
- No se dispone de información sobre longitud de contexto, idiomas soportados, sesgos conocidos ni benchmarks publicados.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Dependencia de una versión concreta de omlx (`main`, commit `89611ae` o posterior): versiones anteriores pueden no cargar el modelo.
- Formato oMLX/MLX específico para Apple Silicon: no es directamente utilizable en ecosistemas CUDA sin conversión.
- El modelo base es un checkpoint Preview, por lo que puede presentar inestabilidades propias de versiones preliminares.
- El autor del checkpoint (dsif2012) no es el desarrollador del modelo base (mistralai); la calidad de la cuantización no está avalada por Mistral.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Colección completa oMLX oQ: https://huggingface.co/collections/dsif2012/nemochonk-nano-95b-a7b-mlx-mtp-6b24355420354b8287418de9
- Variante Uncensored-oQ4e-mtp: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ4e-mtp
- Variante Uncensored-oQ3e-mtp: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ3e-mtp
- Variante Uncensored-oQ2e-mtp: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ2e-mtp
- Variante Preview-oQ4e-mtp: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Variante Preview-oQ2e-mtp: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp
- Checkpoints MLX MXFP4/MXFP8 (Preview): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-MXFP8-MTP
- Checkpoints MLX MXFP4/MXFP8 (Uncensored): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-MXFP8-MTP
- Repositorio oMLX: https://github.com/jundot/omlx
- PR de soporte mistral_large5 en omlx: https://github.com/jundot/omlx/pull/6567
- PR de soporte nemochonk en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2203
