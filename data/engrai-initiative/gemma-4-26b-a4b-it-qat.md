# engrai-initiative/gemma-4-26B-A4B-it-qat

## Resumen

`engrai-initiative/gemma-4-26B-A4B-it-qat` es un repositorio de pesos derivado de la familia Gemma 4 de Google, en su variante instruct de 26B de parámetros totales con 4B activos (configuración MoE, según la nomenclatura A4B) y cuantizada con QAT (quantization-aware training) a 4 bits. El repositorio está publicado por el usuario `engrai-initiative` y la model card hace referencia a los pesos originales de `mlx-community/gemma-4-26B-A4B-it-qat-4bit`, es decir, una conversión orientada a MLX para ejecución en Apple Silicon.

El modelo es multimodal de tipo image-text-to-text y conversacional, con etiquetas que indican soporte para inglés (`en`). Su relevancia práctica radica en que permite ejecutar un modelo de 26B parámetros con solo 4B activos por token en formato 4-bit sobre hardware Apple, reduciendo el coste de memoria y cómputo respecto a la versión en precisión completa, manteniendo el pipeline de visión y lenguaje.

No se dispone de licencia declarada en los metadatos del repositorio, ni de información detallada sobre datos de entrenamiento, longitud de contexto o benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), variante MoE segun nomenclatura A4B; detalles no disponibles |
| Parametros totales | 26B (segun el identificador del modelo) |
| Parametros activos | 4B (segun el identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit QAT (quantization-aware training); otros formatos no disponibles |
| Idiomas soportados | Ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX), tamano del repo 15.6 GB |

## Arquitectura y entrenamiento

La información disponible indica que el modelo pertenece a la familia Gemma 4 de Google, en su variante instruct (`it`) con arquitectura MoE de 26B parámetros totales y 4B activos, y que ha sido sometido a QAT para cuantización a 4 bits. El pipeline declarado es `image-text-to-text`, lo que confirma que el modelo procesa imagen y texto como entrada y genera texto como salida, con capacidad conversacional.

No se han publicado en la información proporcionada detalles sobre el número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO), ni innovaciones técnicas específicas más allá de la propia cuantización QAT a 4 bits. Los pesos están empaquetados en formato MLX (`safetensors`), orientado a ejecución en Apple Silicon mediante `mlx-vlm`.

## Capacidades

- Generación de texto conversacional en ingles.
- Procesamiento de imagen y texto (image-text-to-text): descripción de imágenes y respuestas condicionadas por imagen.
- Razonamiento multimodal básico a partir de la entrada visual y el prompt.
- Capacidad de instrucciones (`it`), orientada a uso conversacional.
- Ejecución optimizada en Apple Silicon mediante MLX y la librería `mlx-vlm`.
- No se dispone de información sobre tool calling, function calling, agentes, modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Descripción y etiquetado de imágenes en local: el modelo puede generar descripciones textuales de imágenes mediante `mlx_vlm.generate`, lo que resulta adecuado para prototipos y flujos de trabajo en equipos Apple sin depender de la nube.
- Asistentes conversacionales multimodales en escritorio: al ser un modelo instruct con entrada de imagen y texto, puede integrarse en aplicaciones de escritorio para Mac que requieran comprender capturas de pantalla o fotografías del usuario.
- Prototipado de pipelines de visión-lenguaje: la cuantización 4-bit QAT y el formato MLX permiten iterar rápidamente en investigación con modelos de 26B parámetros en hardware de consumo Apple.
- Extracción de información a partir de imágenes de documentos: el modelo puede recibir una imagen y un prompt para devolver texto estructurado, útil en tareas de extracción simple en entornos locales.
- Evaluación comparativa de cuantización: al ser una variante QAT 4-bit, es adecuado para medir el impacto de la cuantización frente a los pesos originales de Gemma 4 26B-A4B-it en tareas de visión y lenguaje.
- Aplicaciones de accesibilidad: generación de descripciones de imágenes para usuarios con discapacidad visual, ejecutándose localmente en Apple Silicon por privacidad.
- Educacion y demostraciones: ejecución de un modelo multimodal de gran tamano en portátiles Apple para fines formativos sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 15.6 GB en disco en formato MLX safetensors 4-bit; la VRAM/memoria unificada necesaria para inferencia será del orden de ese tamano más overhead, aunque no se ha publicado una cifra oficial.
- Orientado a Apple Silicon con soporte MLX (`mlx-vlm`); no se indica compatibilidad con CUDA.
- No se especifican GPU recomendadas (A100, H100, RTX 4090) en la información disponible.
- Opciones de despliegue: `mlx-vlm` (según la model card). No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| engrai-initiative/gemma-4-26B-A4B-it-qat | 26B totales / 4B activos | no disponible | no disponible | MLX safetensors 4-bit | Derivado de mlx-community/gemma-4-26B-A4B-it-qat-4bit |
| mlx-community/gemma-4-26B-A4B-it-qat-4bit | 26B totales / 4B activos | no disponible | no disponible | MLX 4-bit | Repositorio referenciado en la model card |
| Gemma 4 26B-A4B-it (pesos originales) | 26B totales / 4B activos | no disponible | no disponible | no disponible | Version sin cuantizar referida por la nomenclatura |

No se dispone de datos suficientes para una comparativa de rendimiento con modelos de otras familias.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes; no hay evidencia de validación comunitaria ni de mantenimiento activo.
- La licencia no está declarada en los metadatos, lo que impide confirmar si el uso comercial está permitido.
- Solo se declara soporte para inglés; el rendimiento en castellano u otros idiomas no está verificado.
- Al ser una cuantización 4-bit, es esperable cierta degradación de calidad frente a los pesos originales, aunque no se han publicado mediciones.
- No se dispone de longitud de contexto ni de datos de entrenamiento, lo que limita la evaluación de riesgos de alucinación y sesgos.
- El formato MLX restringe el despliegue a entornos Apple Silicon; no es directamente utilizable en GPUs NVIDIA sin conversión.
- La model card es mínima y no documenta limitaciones específicas del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/engrai-initiative/gemma-4-26B-A4B-it-qat
- Repositorio referenciado en la model card: https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit
- Librería de ejecución: `mlx-vlm` (instalable via `pip install -U mlx-vlm`)
