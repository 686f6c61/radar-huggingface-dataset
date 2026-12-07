# dima1810/BotPsy-0.8B-oQ8e-fp16

## Resumen

BotPsy-0.8B-oQ8e-fp16 es una versión cuantizada del modelo base qvac/BotPsy-0.8B, publicada por el usuario dima1810 en Hugging Face. Se trata de un checkpoint de aproximadamente 853 millones de parámetros (852.985.920 según los pesos en safetensors) convertido a formato MLX mediante la herramienta oQ (oMLX v0.8.0rc1) con una estrategia de cuantización mixta de precisión. El resultado es un modelo de 1,2 GB de tamaño de repositorio con un promedio efectivo de 11,276 bits por peso.

La relevancia de esta publicación es fundamentalmente práctica: permite ejecutar el modelo base en hardware Apple Silicon (M1/M2) con mayor throughput que la variante oQ8e estándar, según indica el propio autor. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución optimizada para inferencia local en Mac. El modelo base emplea la arquitectura qwen3_5 según las etiquetas de Hugging Face, e incluye componentes de lenguaje y de visión según el desglose de almacenamiento de la model card.

La información pública disponible es muy limitada: no se especifican licencia, idiomas soportados, pipeline ni detalles de entrenamiento del modelo base. Esta ficha recoge exclusivamente los datos verificables de la model card y de los metadatos de Hugging Face, indicando explícitamente "no disponible" en todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según tag de Hugging Face); transformer con componente de visión |
| Parametros totales | 852.985.920 (0,853B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 8-bit grupo 64 (88,149% de pesos), FP16 (0,058%), FP32 (11,793%); promedio efectivo 11,276 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, librería mlx (formato MLX) |
| Tamano del repositorio | 1,2 GB (1.120 GiB de pesos) |
| Modelo base | qvac/BotPsy-0.8B |
| Herramienta de cuantizacion | oQ (oMLX v0.8.0rc1) |
| Descargas | 62 |
| Fecha de creacion | 2026-11-17 |

## Arquitectura y entrenamiento

El modelo base qvac/BotPsy-0.8B emplea la arquitectura identificada como qwen3_5 en las etiquetas del repositorio, lo que sugiere una variante de la familia Qwen 3.5. El desglose de almacenamiento de la model card confirma que el checkpoint incluye dos componentes diferenciados: un modelo de lenguaje de 0,752B de pesos lógicos (0,800 GB) y un componente de visión de 0,101B de pesos lógicos (0,402 GB). Esto implica que el modelo base es multimodal, con capacidad de procesamiento de imágenes, aunque no se detallan las características específicas del encoder visual.

No se dispone de información sobre el entrenamiento del modelo base: no se indica el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste por instrucciones. La contribución de esta publicación concreta es exclusivamente la cuantización mediante oQ, que aplica precisión mixta: la mayor parte de los pesos (88,149%) se almacenan en affine 8-bit con grupo de 64, el componente de visión se mantiene en FP32 (11,793% de los pesos lógicos), y una fracción mínima en FP16. Esta distribución busca preservar la calidad del encoder visual mientras reduce el coste de almacenamiento del modelo de lenguaje.

## Capacidades

- Generación de texto y modelado de lenguaje, heredadas del modelo base qvac/BotPsy-0.8B.
- Procesamiento de visión: el checkpoint incluye un componente visual de 0,101B de pesos, lo que indica capacidad multimodal de entrada de imágenes.
- Ejecución optimizada en Apple Silicon mediante la librería MLX, con mayor throughput en M1/M2 según el autor.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking en la información disponible.
- No se documentan capacidades multilingües específicas.
- No se documentan capacidades de audio.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo está empaquetado en formato MLX y optimizado para M1/M2, por lo que se puede ejecutar en local sin GPU dedicada, con un peso de 1,2 GB que cabe holgadamente en memoria unificada.
- Prototipado rápido de aplicaciones multimodales: al incluir un componente de visión, permite experimentar con entrada de imágenes y texto en un entorno de desarrollo ligero antes de escalar a modelos mayores.
- Pruebas de cuantización y evaluación de precisión mixta: útil para investigadores que quieran medir el impacto de la estrategia oQ (8-bit affine + FP32 en visión) frente al checkpoint original en tareas concretas.
- Despliegue en entornos con memoria limitada: 1,2 GB de pesos permite cargar el modelo en dispositivos con 8 GB de RAM unificada, dejando margen para el contexto y el runtime.
- Evaluación comparativa de variantes cuantizadas: sirve como referencia para comparar throughput y calidad frente a la variante oQ8e estándar en hardware M1/M2.
- Educación y demostraciones: modelo pequeño y ligero adecuado para talleres o demos de inferencia local con MLX sin infraestructura de servidor.
- No se recomienda para producción de alta concurrencia ni para tareas que requieran contexto largo o tool calling, dado que no hay datos que lo respalden.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que en M1/M2 se obtiene mayor throughput que con la variante oQ8e estándar, sin cifras concretas de latencia ni tokens por segundo.

## Requisitos de hardware

- VRAM/RAM estimada: 1,2 GB de pesos; en Apple Silicon se usa memoria unificada, por lo que con 8 GB de RAM total debería ser suficiente para cargar el modelo con contexto moderado.
- GPU recomendadas: Apple Silicon M1/M2 (objetivo explícito del autor). No se documenta soporte para GPU NVIDIA ni CUDA.
- Cabe en GPU de consumo: sí, en cualquier Mac con M1 o superior; no se documenta compatibilidad con RTX 4090 u otras GPU discretas al estar empaquetado para MLX.
- Opciones de despliegue: librería MLX (mlx-lm / mlx-vlm según el componente). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta publicación.
- Latencia y throughput: no disponibles en cifras; el autor afirma mejora cualitativa frente a oQ8e en M1/M2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| BotPsy-0.8B-oQ8e-fp16 (este) | 0,853B | no disponible | no disponible | MLX safetensors | Cuantización mixta 11,276 bits/peso, optimizado M1/M2 |
| qvac/BotPsy-0.8B (base) | ~0,853B (estimado) | no disponible | no disponible | no disponible | Checkpoint original sin cuantizar |
| Variante oQ8e estándar | ~0,853B (estimado) | no disponible | no disponible | MLX | Referencia del autor; menor throughput en M1/M2 |

No se dispone de datos de benchmarks ni de otros modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base qvac/BotPsy-0.8B antes de cualquier despliegue en producción.
- Idiomas no documentados: se desconoce la cobertura lingüística real; no asumir soporte multilingüe.
- Contexto no documentado: se desconoce la longitud máxima de secuencia, lo que impide planificar tareas de contexto largo.
- Riesgo de alucinación: inherente a modelos de 0,8B; la capacidad de razonamiento y factualidad será limitada en comparación con modelos mayores.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad del modelo base.
- Cuantización agresiva: el 88% de los pesos en 8-bit puede degradar ligeramente la calidad frente al checkpoint original; no hay evaluación publicada del impacto.
- Compatibilidad restringida: al estar en formato MLX, no es directamente utilizable en ecosistemas CUDA/PyTorch sin conversión.
- Modelo de nicho con 62 descargas y 0 likes: escasa validación comunitaria; usar con cautela en entornos críticos.
- El componente de visión se mantiene en FP32, lo que explica el tamaño relativamente alto (0,402 GB) para solo 0,101B de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/dima1810/BotPsy-0.8B-oQ8e-fp16
- Modelo base: https://huggingface.co/qvac/BotPsy-0.8B
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
