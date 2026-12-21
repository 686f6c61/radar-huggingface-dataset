# balllvin/d1-omni-600M-MLX-499MB

## Resumen

`balllvin/d1-omni-600M-MLX-499MB` es una conversión a MLX del modelo multimodal `LiquidAI/d1-omni-600M`, publicada por el usuario `balllvin` en Hugging Face. Se trata de un modelo de tipo image-text-to-text (entrada de imagen y texto, salida de texto) con arquitectura `d1_omni` de LiquidAI, orientado a tareas de decisión y razonamiento multimodal, y empaquetado en precisión mixta de 6 bits para su ejecución en el framework MLX de Apple.

El modelo base pertenece a la familia `d1-omni` de LiquidAI, con 600 millones de parámetros nominales en su denominación, y esta variante cuantizada reduce el peso a aproximadamente 499 MB en formato safetensors compatible con MLX y `mlx-vlm`. El repositorio completo ocupa 1,3 GB. Su relevancia radica en que permite ejecutar un modelo multimodal de LiquidAI en hardware Apple Silicon con un consumo de memoria reducido, algo útil para prototipado local y despliegue en dispositivos.

El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es `lfm1.0` (etiquetada como `other` en los metadatos), y el único idioma soportado declarado es el inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `d1_omni` (custom_code, familia LiquidAI) |
| Parámetros totales | 600M (según denominación del modelo; recuento sin verificar) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 6-bit con precisión mixta; etiquetas adicionales de 4-bit |
| Idiomas soportados | inglés (`en`) |
| Licencia | `lfm1.0` (metadato `other`) |
| Formato de pesos | safetensors (MLX) |
| Pipeline | image-text-to-text |
| Librería | mlx (con soporte `mlx-vlm`) |
| Tamaño del repo | 1,3 GB |
| Tamaño de pesos declarado | ~499 MB |
| Modelo base | `LiquidAI/d1-omni-600M` |
| Acceso | restringido (gated) |
| Descargas / likes | 5 / 0 |

## Arquitectura y entrenamiento

La arquitectura declarada es `d1_omni`, con código personalizado (`custom_code`) y la etiqueta `liquid`, lo que indica que se trata de un modelo de la familia LiquidAI, conocida por sus modelos basados en redes neuronales líquidas y arquitecturas híbridas. Los metadatos incluyen la etiqueta `decision`, lo que sugiere que el modelo está orientado a tareas de decisión además de la generación de texto multimodal. No se dispone de información detallada sobre el número de capas, la dimensión de atención ni la composición exacta de la arquitectura en la información proporcionada.

No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) más allá de la propia arquitectura `d1_omni` y la cuantización en precisión mixta de 6 bits realizada para la conversión a MLX.

## Capacidades

- Generación de texto condicionada por imagen y texto (pipeline image-text-to-text).
- Razonamiento multimodal: el modelo recibe una imagen y una instrucción textual y produce una respuesta textual.
- Tareas de decisión, según la etiqueta `decision` del repositorio.
- Soporte de cuantización mixta de 6 bits para inferencia eficiente en MLX.
- Compatibilidad con `mlx-vlm`, lo que permite su uso en flujos de visión-lenguaje sobre Apple Silicon.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Descripción y etiquetado de imágenes en local: el modelo puede recibir una imagen y generar una descripción textual, ejecutándose íntegramente en un Mac con Apple Silicon gracias a su formato MLX de ~499 MB.
- Clasificación y decisión visual en prototipos: la etiqueta `decision` indica que el modelo puede emplearse para tareas de decisión basadas en imagen y texto, como la selección entre opciones o la evaluación de contenido visual.
- Asistente multimodal en aplicaciones de escritorio para macOS: integrado mediante `mlx-vlm`, puede añadir comprensión de imágenes a herramientas locales sin depender de servicios en la nube.
- Filtrado y moderación de contenido visual: el modelo puede analizar imágenes acompañadas de una instrucción para emitir una decisión textual, útil en pipelines de revisión de contenido.
- Extracción de información de documentos con imagen: para preguntas y respuestas sobre capturas, diagramas o documentos escaneados en inglés, siempre que la ventana de contexto del modelo lo permita (dato no disponible).
- Evaluación comparativa de modelos multimodales pequeños: por su tamaño reducido y su licencia específica, sirve como referencia en experimentos de benchmarking de modelos visión-lenguaje en hardware de consumo.
- Educación e investigación: permite estudiar el comportamiento de modelos LiquidAI multimodales en entornos con recursos limitados, sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 499 MB para los pesos en 6 bits, más el overhead de ejecución de MLX y del procesador de visión; el repositorio completo ocupa 1,3 GB.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4) con memoria unificada, al ser un formato MLX. No se indica compatibilidad con GPU NVIDIA en esta conversión.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; el tamaño de pesos es inferior a 1 GB.
- Opciones de despliegue: MLX y `mlx-vlm` (librería declarada). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| balllvin/d1-omni-600M-MLX-499MB | 600M (denominación) | no disponible | imagen-texto a texto | lfm1.0 | gated en Hugging Face |
| LiquidAI/d1-omni-600M (base) | 600M (denominación) | no disponible | imagen-texto a texto | lfm1.0 | Hugging Face (modelo base) |
| Otras conversiones MLX de modelos VLM pequeños | no disponible | no disponible | imagen-texto a texto | variable | no disponible |

No se dispone de datos de rendimiento comparativo ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo entrenado principalmente en inglés, es previsible un sesgo hacia contenidos y contextos anglosajones.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo de 600M, la probabilidad de respuestas incorrectas o inventadas es relevante y debe validarse en producción.
- Limitaciones de idioma: solo inglés declarado; no se garantiza un rendimiento adecuado en castellano.
- Limitaciones de contexto: la longitud de contexto no está documentada, lo que impide planificar usos con entradas largas.
- Restricciones de licencia: licencia `lfm1.0` (etiquetada como `other`); es necesario revisar los términos completos antes de cualquier uso comercial, y el acceso al repositorio está restringido (gated), requiriendo aceptar condiciones en Hugging Face.
- Caveat de producción: el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él; además, el modelo usa `custom_code`, lo que puede requerir versiones específicas de MLX y `mlx-vlm` para cargarse correctamente.
- La cuantización a 6 bits con precisión mixta puede degradar la calidad respecto al modelo base en tareas sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/d1-omni-600M-MLX-499MB
- Modelo base: https://huggingface.co/LiquidAI/d1-omni-600M
