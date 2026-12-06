# krisfremen/DaisyRose-27B-oQ4h

## Resumen

DaisyRose-27B-oQ4h es una cuantización mixta del modelo RadixArk/DaisyRose-27B, publicada por el usuario krisfremen. El resultado se distribuye en formato MLX (Apple Silicon) y emplea la herramienta oQ de oMLX v0.8.0 para aplicar precisión mixta por tensor. A pesar de la nomenclatura "27B" y "4-bit" en el identificador, el checkpoint real contiene 6.788.059.888 parámetros lógicos y un promedio efectivo de 20,263 bits por peso, lo que refleja una estrategia de cuantización muy conservadora en la que la mitad de los pesos permanece en U32.

El modelo base es de tipo multimodal (Qwen 3.5 según el tag `qwen3_5`), con un submódulo de visión de 0,461B parámetros y un lenguaje de 6,327B. La ficha del checkpoint no documenta licencia, idiomas ni pipeline, y el autor no ha publicado resultados de evaluación. Su relevancia es fundamentalmente práctica: permite ejecutar un modelo multimodal de la familia Qwen 3.5 en hardware Apple Silicon mediante MLX, con un peso en disco de 17,2 GB.

La información disponible es escasa y proviene casi exclusivamente de la model card del cuantizador y de los metadatos de Hugging Face. Los datos sobre arquitectura, entrenamiento y capacidades del modelo base no se detallan en la documentación proporcionada, por lo que se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen 3.5), con submódulo de visión; detalles no disponibles |
| Parametros totales | 6.788.059.888 (6,788B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 5-bit grupo 64, affine 6-bit grupo 64, BF16 y U32; promedio efectivo 20,263 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización, no un modelo entrenado desde cero. La model card indica que se generó con oQ (oMLX v0.8.0) aplicando precisión mixta por tensor. La distribución es la siguiente: 1,271B parámetros en affine 5-bit (grupo 64, 0,814 GiB), 1,271B en affine 6-bit (grupo 64, 0,962 GiB), 0,847B en BF16 (1,578 GiB) y 3,398B en U32 (12,659 GiB). El desglose por componente muestra 6,327B parámetros de lenguaje (16,272 GB) y 0,461B de visión (0,921 GB), lo que confirma que el modelo base es multimodal.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas del modelo base. El tag `qwen3_5` sugiere que RadixArk/DaisyRose-27B deriva de la familia Qwen 3.5, pero la model card no lo confirma explícitamente ni aporta detalles arquitectónicos adicionales.

## Capacidades

- Generación de texto y razonamiento: capacidades inferidas de la familia Qwen 3.5; sin confirmación documental en la información disponible.
- Procesamiento de visión: el checkpoint incluye un submódulo de visión de 0,461B parámetros, por lo que se espera soporte de entrada de imágenes.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el peso de 17,2 GB permiten cargar el modelo en equipos Mac con memoria unificada suficiente (32 GB o más), sin necesidad de GPU dedicada.
- Prototipado de aplicaciones multimodales: al incluir un codificador de visión, sirve para experimentar con tareas imagen-texto en local antes de desplegar en infraestructura mayor.
- Evaluación de cuantizaciones: útil para comparar la calidad de oQ frente a otras técnicas (GPTQ, AWQ, GGUF) sobre el mismo modelo base.
- Investigación sobre precisión mixta: la distribución por capas (5-bit, 6-bit, BF16, U32) permite estudiar el impacto de la cuantización selectiva en la calidad de salida.
- Asistentes conversacionales de escritorio: integrable en aplicaciones macOS nativas mediante la librería MLX.
- Desarrollo y pruebas sin conexión: al ejecutarse en local, es adecuado para entornos con requisitos de privacidad o sin acceso a red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 17,2 GB en disco y 16,013 GiB en pesos; se recomienda al menos 24 GB de memoria unificada para inferencia con margen para el contexto y el estado de activaciones.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 Pro, Max o Ultra) por el formato MLX; no es compatible de forma nativa con CUDA.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada de 32 GB o superior; no aplica a GPU NVIDIA de consumo sin conversión previa.
- Opciones de despliegue: MLX (librería nativa), oMLX; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaisyRose-27B-oQ4h | 6,788B | no disponible | MLX safetensors | no disponible | Hugging Face |
| RadixArk/DaisyRose-27B (base) | no disponible | no disponible | safetensors | no disponible | Hugging Face |
| Alternativas de la familia Qwen 3.5 | no disponible | no disponible | varios | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- La nomenclatura "27B" y "4-bit" del identificador no refleja el contenido real: el checkpoint tiene 6,788B parámetros y 20,263 bits/peso efectivos, por lo que el tamaño nominal puede inducir a error.
- La licencia no está declarada; no se puede garantizar el uso comercial sin consultar la licencia del modelo base RadixArk/DaisyRose-27B.
- No se documentan idiomas soportados ni evaluación de sesgos.
- El riesgo de alucinación es inherente a los modelos generativos; no hay datos específicos de evaluación.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente portable a CUDA sin conversión.
- La model card no documenta el pipeline, los benchmarks ni las capacidades del modelo base, lo que dificulta validar su calidad en producción.
- El número de descargas (80) y de likes (0) es muy bajo, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- [Hugging Face: krisfremen/DaisyRose-27B-oQ4h](https://huggingface.co/krisfremen/DaisyRose-27B-oQ4h)
- [Modelo base: RadixArk/DaisyRose-27B](https://huggingface.co/RadixArk/DaisyRose-27B)
- [oQ / oMLX (herramienta de cuantización)](https://github.com/jundot/omlx)
