# masahiroid/VisionPsy2-850M-bf16-mlx

## Resumen

VisionPsy2-850M-bf16-mlx es una conversión no oficial al formato MLX del modelo multimodal `qvac/VisionPsy2-850M`, realizada por el usuario masahiroid para su ejecución nativa en Macs con Apple Silicon. El modelo original es un modelo de imagen-a-texto (image-text-to-text) de tipo conversacional, con 852.985.920 parámetros (aproximadamente 853M) y arquitectura etiquetada como `qwen3_5` en los metadatos de Hugging Face. Esta conversión no introduce fine-tuning ni modifica los pesos: únicamente cambia el formato a bf16 sin cuantización, empleando mlx-vlm 0.7.3 sobre mlx 0.32.4.

La relevancia de esta ficha es doble. Por un lado, permite a desarrolladores con hardware Apple acceder a un modelo visión-lenguaje compacto mediante la librería MLX, con un peso en disco de 1,726 GB y un pico de memoria de 2,1 GB durante la prueba de humo. Por otro lado, se trata de una conversión muy reciente (creada el 5 de diciembre de 2026) con cero descargas y cero likes en el momento de la consulta, por lo que debe considerarse un artefacto de disponibilidad temprana y validación mínima.

El modelo base pertenece al autor qvac y se distribuye bajo licencia Apache 2.0, heredada por esta conversión. No se dispone de información pública sobre los datos de entrenamiento, la longitud de contexto, los idiomas soportados ni los resultados de benchmarks, ya que la model card de la conversión remite explícitamente a la del modelo original y no reproduce esos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según tag de Hugging Face); transformer multimodal visión-lenguaje, detalles no disponibles |
| Parametros totales | 852.985.920 (aproximadamente 853M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 sin cuantización en esta conversión; otras variantes no disponibles |
| Idiomas soportados | no disponible (la model card muestra ejemplos en inglés y japonés, pero no declara lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx, bf16) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo sigue la arquitectura etiquetada como `qwen3_5`, dentro de la familia de transformers multimodales de Qwen, y que su pipeline es image-text-to-text con carácter conversacional. Se trata, por tanto, de un modelo visión-lenguaje que acepta imágenes y texto como entrada y genera texto. El tamaño de 853M parámetros lo sitúa en la gama compacta, adecuada para inferencia en dispositivos con memoria limitada.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas específicas del modelo base. La conversión aquí documentada no altera los pesos: solo transforma el formato a MLX bf16 mediante mlx-vlm 0.7.3. La model card de la conversión incluye una prueba de carga y generación en Apple Silicon con macOS 27.2.1 y un pico de memoria de 2,1 GB, que el propio autor califica como sanity check y no como benchmark ni medida de paridad frente al modelo original.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text): descripción de imágenes, respuesta a preguntas sobre el contenido visual y lectura de texto presente en la imagen (el ejemplo de la model card transcribe "MLX 2026").
- Conversación multimodal multi-turno: el pipeline se declara conversacional y la model card emplea plantillas de chat (`apply_chat_template`) con soporte de una imagen por prompt.
- Descripción de figuras y colores en varios idiomas: el ejemplo validado responde en japonés describiendo formas y colores de una imagen.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no declaradas formalmente; los ejemplos de la model card están en inglés y japonés.
- Capacidades especiales (modo thinking, audio, vídeo): no disponibles.

## Casos de uso

- Descripción automática de imágenes en aplicaciones macOS: el modelo puede ejecutarse localmente con mlx-vlm en un Mac con Apple Silicon y generar descripciones de fotografías o capturas, con un pico de memoria de 2,1 GB que permite convivir con otras aplicaciones.
- Extracción de texto de imágenes (OCR ligero): el ejemplo validado transcribe el texto "MLX 2026" de una imagen; resulta adecuado para capturas de pantalla, etiquetas o documentos simples donde no se requiera OCR de alta precisión.
- Asistentes de accesibilidad: generación de descripciones en lenguaje natural de imágenes para personas con discapacidad visual, aprovechando el tamaño compacto del modelo para ejecución en el dispositivo sin enviar datos a la nube.
- Clasificación y anotación asistida de imágenes en investigación: el modelo puede generar descripciones estructuradas de formas y colores, útil como primer paso en pipelines de etiquetado semiautomático.
- Prototipado rápido de aplicaciones visión-lenguaje en entornos Apple: al instalarse con `pip install -U mlx-vlm` y cargarse en pocas líneas de Python, sirve para validar ideas de producto antes de migrar a modelos mayores.
- Procesamiento local con privacidad: al ejecutarse íntegramente en el dispositivo, es apto para analizar imágenes sensibles (documentos médicos, capturas internas) sin transmisión externa, siempre que se acepten las limitaciones de precisión de un modelo de 853M.
- Docencia y experimentación con MLX: útil para demostrar flujos de inferencia multimodal en Apple Silicon con un consumo de memoria reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una prueba de humo de carga y generación (dos prompts, salidas truncadas) que el autor describe explícitamente como sanity check y no como benchmark ni medida de paridad frente al modelo original.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el peso en disco es de 1,726 GB en bf16; la prueba de humo reporta un pico de memoria de 2,1 GB en Apple Silicon, lo que sugiere que 2-4 GB de memoria unificada son suficientes para inferencia con prompts cortos.
- GPU recomendadas: Apple Silicon (serie M1, M2, M3, M4 y posteriores) con memoria unificada de al menos 8 GB; el modelo está convertido específicamente para MLX y no para CUDA.
- Compatibilidad con GPU de consumo: no aplica a GPUs NVIDIA/AMD en este formato; para CUDA habría que usar el modelo base `qvac/VisionPsy2-850M` en su formato original.
- Opciones de despliegue: mlx-vlm (CLI `mlx_vlm.generate` y API Python `load`/`generate`); otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para esta conversión MLX.
- Latencia y throughput: no disponibles; la model card no reporta tiempos de generación.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas (contexto, idiomas, rendimiento) del modelo base ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa. Como referencia estructural, se indica el propio modelo base del que deriva esta conversión:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| VisionPsy2-850M-bf16-mlx (esta ficha) | 853M | no disponible | apache-2.0 | MLX safetensors bf16 | Hugging Face, 0 descargas |
| qvac/VisionPsy2-850M (modelo base) | 853M | no disponible | apache-2.0 | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Conversión no oficial: no ha sido validada por los autores del modelo base; el propio conversor indica que no hay fine-tuning ni cambios en los pesos, pero la responsabilidad de calidad recae en el modelo original.
- Validación mínima: solo se realizó una prueba de humo con dos prompts; no hay medición de paridad frente al modelo original ni benchmarks de precisión.
- Riesgo de alucinación: inherente a los modelos generativos; en tareas de lectura de texto en imágenes (OCR) puede producir transcripciones incorrectas, especialmente con imágenes de baja resolución o tipografías complejas.
- Idiomas: no se declara una lista oficial de idiomas soportados; los ejemplos disponibles están en inglés y japonés, por lo que el rendimiento en castellano no está verificado.
- Longitud de contexto desconocida: no se puede planificar el uso con documentos o conversaciones largas sin datos del modelo base.
- Sesgos: no disponibles; al no publicarse la composición del dataset de entrenamiento, no es posible evaluar sesgos de género, raza o cultura.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero se recomienda conservar los avisos de atribución al modelo base y al conversor.
- Madurez del artefacto: creado y actualizado el mismo día (5 de diciembre de 2026), con cero descargas y cero likes; no hay evidencia de uso en producción.
- Ecosistema limitado: al ser un formato MLX, no es directamente utilizable en entornos CUDA ni en la mayoría de servicios de inferencia en la nube.

## Enlaces

- Conversión MLX en Hugging Face: https://huggingface.co/masahiroid/VisionPsy2-850M-bf16-mlx
- Modelo base: https://huggingface.co/qvac/VisionPsy2-850M
- Revisión concreta del modelo base usada para la conversión: https://huggingface.co/qvac/VisionPsy2-850M/tree/b7281d837ca9cc9e76c956cdb37ee050ad0fffe8
- Informe de auditoría de la conversión: https://huggingface.co/masahiroid/VisionPsy2-850M-bf16-mlx/blob/main/audit/summary.json
- README en japonés: https://huggingface.co/masahiroid/VisionPsy2-850M-bf16-mlx/blob/main/README.ja.md
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
