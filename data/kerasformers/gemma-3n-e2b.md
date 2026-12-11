# kerasformers/gemma-3n-e2b

## Resumen

Gemma 3n E2B es un modelo multimodal de Google que procesa imagen, audio y texto para generar texto. Esta ficha describe la conversión a Keras 3 publicada por el usuario `kerasformers` (repositorio ZeroModels), que reempaqueta los pesos originales de `google/gemma-3n-E2B` para que una única implementación se ejecute sin cambios sobre TensorFlow, PyTorch o JAX mediante la variable de entorno `KERAS_BACKEND`. No se trata de un modelo nuevo ni de un fine-tuning: es un checkpoint base (pretrained) redistribuido en formato Keras.

La relevancia de esta conversión es de portabilidad: permite cargar el modelo con `from_weights()` y elegir backend en tiempo de ejecución, lo que simplifica la experimentación en entornos donde el stack nativo de PyTorch no está disponible. El repositorio ocupa 23,5 GB y almacena los pesos en bfloat16. El modelo subyacente conserva la licencia Gemma, con acceso restringido (gated) que exige aceptar los términos de Google en el Hub original antes de la descarga.

La información publicada en esta model card es muy limitada: no se detallan el número de parámetros, la longitud de contexto ni los datos de entrenamiento. Los apartados correspondientes indican "no disponible" cuando el dato no aparece en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 3n; implementación Keras 3 con `Gemma3nConditionalGenerate` / `Gemma3nTextGenerate`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 por defecto; `float32` (precisión completa) e `int8` vía `quantization="int8"` |
| Idiomas soportados | en (inglés) |
| Licencia | Gemma (gated; requiere aceptar los términos en el Hub de Google) |
| Formato de pesos | pesos Keras (`from_weights`), bfloat16; compatible con TensorFlow, PyTorch y JAX |
| Modalidades de entrada | imagen, audio y texto |
| Modalidad de salida | texto |
| Tamaño del repositorio | 23,5 GB |
| Librería | zeromodels (Keras 3) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-3n-E2B`, un modelo multimodal de la familia Gemma 3n de Google. La model card de esta conversión no documenta la arquitectura interna (tipo de transformer, mecanismos de atención, número de capas o dimensión oculta), ni el volumen o composición de los datos de entrenamiento, ni si hubo etapas de RLHF o DPO. Tampoco se especifica la resolución de imagen ni la frecuencia de muestreo de audio admitidas.

La aportación técnica de esta publicación es la reimplementación en Keras 3: una sola base de código con clases `Gemma3nTextGenerate` (texto) y `Gemma3nConditionalGenerate` (imagen + audio + texto), más `Gemma3nTokenizer` y `Gemma3nProcessor` para el preprocesado. El backend se selecciona con `KERAS_BACKEND` (`torch`, `jax` o `tensorflow`) antes de importar la librería. Los pesos se cargan en bfloat16 por defecto y se puede forzar `float32` o cuantización `int8`. También se pueden cargar los pesos originales de Google mediante el prefijo `hf:` (`Gemma3nConditionalGenerate.from_weights("hf:google/gemma-3n-E2B")`).

## Capacidades

- Generación de texto a partir de prompts conversacionales con formato de roles (`user`, `assistant`).
- Comprensión de imagen: descripción y respuesta a preguntas sobre imágenes (pipeline `image-text-to-text`).
- Comprensión de audio: el tag `audio-text-to-text` indica entrada de audio junto con texto.
- Procesamiento multimodal combinado: la conversación puede mezclar bloques de imagen y texto en un mismo turno.
- Ejecución multiplataforma: mismo código sobre TensorFlow, PyTorch y JAX.
- Control de precisión en carga: bfloat16, float32 o int8.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: la model card declara únicamente inglés (`en`).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Descripción automática de imágenes en pipelines de catalogación: se carga `Gemma3nConditionalGenerate`, se envía la URL o ruta de la imagen junto con un prompt de texto y se obtiene una descripción en una sola llamada, sin necesidad de un stack PyTorch dedicado.
- Transcripción y resumen de audio con contexto textual: el soporte de audio-text-to-text permite adjuntar un clip y pedir un resumen; útil en herramientas internas de documentación de reuniones.
- Prototipado rápido de asistentes multimodales en equipos con infraestructura TensorFlow: al elegir `KERAS_BACKEND=tensorflow` se evita introducir dependencias de PyTorch en el entorno de producción.
- Evaluación comparativa de backends: al ser la misma implementación sobre TF, Torch y JAX, sirve para medir latencia y throughput relativos de cada backend con los mismos pesos, algo difícil de hacer con implementaciones nativas distintas.
- Investigación en cuantización: la opción `quantization="int8"` y `load_dtype="float32"` permiten estudiar el impacto de la precisión en las salidas multimodales con un único punto de entrada.
- Generación de texto asistida por imagen en documentación técnica: adjuntar capturas de pantalla o diagramas y pedir explicaciones textuales dentro de una herramienta de autoría.
- Despliegue en entornos con requisitos de licencia controlados: al ser un modelo gated con licencia Gemma, encaja en organizaciones que ya han aceptado los términos de Google y necesitan trazabilidad del origen de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia de orden de magnitud, el repositorio ocupa 23,5 GB en bfloat16, por lo que la carga completa requiere al menos esa cantidad de memoria más el overhead de activaciones y del procesador multimodal; la opción `int8` reduce la huella de pesos aproximadamente a la mitad.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de pesos, un checkpoint de ~23,5 GB en bf16 no cabe en GPUs de consumo de 24 GB sin cuantización.
- GPU de consumo: no confirmado. Con `quantization="int8"` podría encajar en tarjetas de 24 GB, pero el dato no está verificado en la documentación.
- Opciones de despliegue: la vía documentada es la librería `zeromodels` sobre Keras 3 con backend TensorFlow, PyTorch o JAX. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kerasformers/gemma-3n-e2b (esta ficha) | no disponible | no disponible | imagen + audio + texto | Gemma (gated) | Hugging Face, vía `zeromodels` |
| google/gemma-3n-E2B | no disponible | no disponible | imagen + audio + texto | Gemma (gated) | Hugging Face, pesos originales |
| zeromodels/gemma-3n-e2b-it | no disponible | no disponible | imagen + audio + texto | Gemma (gated) | Hugging Face, variante instruida |
| zeromodels/gemma-3n-e4b | no disponible | no disponible | imagen + audio + texto | Gemma (gated) | Hugging Face, variante de mayor tamaño |

La comparación relevante es entre variantes del mismo modelo base: esta publicación es el checkpoint pretrained E2B, mientras que `gemma-3n-e2b-it` es la versión ajustada para instrucciones y `gemma-3n-e4b` / `gemma-3n-e4b-it` son las variantes de mayor tamaño. No se dispone de datos de benchmarks que permitan comparar rendimiento entre ellas.

## Limitaciones y advertencias

- Es un checkpoint base (pretrained), no ajustado para seguir instrucciones: para uso conversacional se debe emplear la variante `-it`.
- Idiomas: la model card declara solo inglés; el rendimiento en castellano no está garantizado ni documentado.
- Licencia Gemma con acceso restringido: es obligatorio aceptar los términos en la página de Google antes de descargar, y el uso comercial está sujeto a dichos términos.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad para esta conversión.
- No se especifican la longitud de contexto ni el comportamiento en conversaciones largas.
- La implementación depende de la librería `zeromodels` y de Keras 3; no es un formato estándar de `transformers`, lo que limita la integración con herramientas del ecosistema Hugging Face.
- El orden de configuración importa: `KERAS_BACKEND` debe fijarse antes de importar Keras o `zeromodels`, o se usará el backend por defecto.
- El repositorio tiene muy poca tracción (3 descargas, 0 likes en el momento de la consulta): conviene validar la fidelidad de los pesos frente al original de Google antes de usarlo en producción.
- No se documentan requisitos de memoria ni latencias, por lo que el dimensionamiento de infraestructura debe hacerse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kerasformers/gemma-3n-e2b
- Modelo base original: https://huggingface.co/google/gemma-3n-E2B
- Colección ZeroModels en Hugging Face: https://huggingface.co/zeromodels
- Repositorio ZeroModels en GitHub: https://github.com/IMvision12/ZeroModels
- Documentación de Gemma 3n en ZeroModels: https://imvision12.github.io/ZeroModels/gemma3n/
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
