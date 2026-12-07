# arlenecc/karpo-decision-0.8B-mlx-int4

## Resumen

Karpo-decision-0.8B-mlx-int4 es un modelo multimodal de tipo image-text-to-text publicado por el usuario arlenecc en Hugging Face. Se distribuye en formato MLX cuantizado a 4 bits, lo que lo orienta a la inferencia en hardware Apple Silicon mediante el framework MLX. El modelo cuenta con 852.985.920 parametros totales (aproximadamente 0,85 mil millones) segun los pesos en safetensors, y su tag de arquitectura indica `qwen3_5`, lo que sugiere una base derivada de la familia Qwen 3.5.

La model card publicada es extremadamente escasa: unicamente declara el idioma ingles, la libreria MLX y el pipeline image-text-to-text, sin aportar informacion sobre datos de entrenamiento, contexto, benchmarks ni capacidades detalladas. El repositorio ocupa 0,7 GB y registra 62 descargas en el momento de la consulta, con fecha de creacion en noviembre de 2026.

Por su tamano y su naturaleza multimodal, el modelo encaja en el segmento de modelos pequenos para tareas de vision-lenguaje en dispositivo (edge), como descripcion de imagenes, respuesta a preguntas visuales o clasificacion guiada por imagen. La licencia MIT facilita su reutilizacion comercial, aunque la ausencia de documentacion tecnica obliga a validar su comportamiento empiricamente antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tag `qwen3_5`), no confirmado en detalle |
| Parametros totales | 852.985.920 (aprox. 0,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (int4) en formato MLX |
| Idiomas soportados | ingles (segun model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, cuantizacion 4-bit) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna. El tag `qwen3_5` apunta a una base de la familia Qwen 3.5, y el pipeline `image-text-to-text` confirma que el modelo incorpora un componente de vision acoplado a un decodificador de lenguaje. El unico dato estructural verificable es el recuento de parametros en safetensors: 852.985.920, lo que situa el modelo en la franja sub-1B.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica transformacion documentada es la cuantizacion a 4 bits para MLX, que reduce el peso del repositorio a 0,7 GB y habilita la ejecucion en memoria unificada de equipos Apple.

## Capacidades

- Procesamiento de imagen y texto de entrada con generacion de texto (image-text-to-text).
- Conversacion multi-turno (tag `conversational`).
- Generacion de texto en ingles.
- Inferencia en Apple Silicon mediante MLX con pesos cuantizados a 4 bits.
- Capacidades de razonamiento, codigo, matematicas, tool calling o modo thinking: no disponibles en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo se declara ingles.

## Casos de uso

- Descripcion automatica de imagenes en aplicaciones locales para macOS: el modelo puede generar pies de foto o resumenes de contenido visual ejecutandose en memoria unificada de un Mac, sin depender de la nube.
- Respuesta a preguntas visuales (VQA) en herramientas de accesibilidad: un usuario puede cargar una imagen y formular preguntas en lenguaje natural; el formato MLX permite integrarlo en apps de escritorio con latencia baja.
- Etiquetado y moderacion de contenido visual en pipelines internos: dado su tamano reducido, puede procesar lotes de imagenes en un equipo de sobremesa Apple para preclasificar o describir contenido antes de una revision humana.
- Asistente conversacional multimodal en prototipos: el tag `conversational` y el pipeline image-text-to-text permiten construir demos de chat que acepten capturas de pantalla o fotos como entrada.
- Extraccion de informacion de documentos escaneados en flujos locales: el modelo puede transcribir o resumir el contenido de una imagen de documento en ingles, adecuado para entornos con requisitos de privacidad que impidan enviar datos a la nube.
- Pruebas de concepto e investigacion en vision-lenguaje: su licencia MIT y su tamano sub-1B lo hacen util como baseline reproducible en experimentos academicos o comparativas de modelos pequenos en hardware Apple.
- Integracion en apps de iOS/iPadOS mediante MLX: al estar cuantizado a 4 bits y pesar 0,7 GB, es viable embarcarlo en aplicaciones moviles del ecosistema Apple para funciones de vision asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 0,7 GB en int4; la inferencia requerira aproximadamente 1-1,5 GB de memoria unificada incluyendo overhead de runtime.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y superiores), dado que el formato es MLX.
- GPU NVIDIA: no es el formato nativo; requeriria conversion a otro runtime, no documentada por el autor.
- Cabe en GPUs de consumo con memoria unificada de 8 GB o superior en equipos Apple.
- Opciones de despliegue: framework MLX (`mlx-lm`/`mlx-vlm` segun corresponda al pipeline multimodal); no se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/plataforma | Notas |
|---|---|---|---|---|---|
| karpo-decision-0.8B-mlx-int4 | 0,85B | no disponible | MIT | MLX int4 (Apple) | Documentacion minima; base `qwen3_5` |
| Qwen2.5-VL-3B | 3B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF, multiples runtimes | Mayor tamano y ecosistema mas amplio |
| SmolVLM-500M | 0,5B | no disponible en esta ficha | Apache 2.0 | safetensors, MLX, transformers | Alternativa pequena multimodal con documentacion publica |
| Moondream2 | 1,86B | no disponible en esta ficha | Apache 2.0 | safetensors | Enfocado a VQA ligera en dispositivo |

La comparativa se limita a categoria y tamano, ya que no hay benchmarks publicados del modelo evaluado que permitan contrastar rendimiento.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card no detalla entrenamiento, contexto, sesgos ni evaluaciones, lo que impide garantizar su comportamiento en produccion.
- Riesgo elevado de alucinacion no cuantificado: al no haber benchmarks ni evaluaciones publicadas, no se puede estimar la fiabilidad de sus respuestas.
- Idioma limitado al ingles segun la model card; el rendimiento en castellano es desconocido y probablemente deficiente.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas que requieran ventanas largas.
- Formato exclusivo MLX: no es directamente portable a ecosistemas NVIDIA o a runtimes como vLLM o llama.cpp sin conversion manual.
- Cuantizacion int4: puede degradar la calidad respecto a los pesos originales en tareas de vision o razonamiento fino.
- Licencia MIT: permite uso comercial, pero el usuario asume toda la responsabilidad sobre el cumplimiento y la calidad del modelo.
- Procedencia de la base `qwen3_5` no verificada: conviene confirmar los terminos de la licencia del modelo original si se redistribuye.

## Enlaces

- Hugging Face: https://huggingface.co/arlenecc/karpo-decision-0.8B-mlx-int4
- Framework MLX: https://github.com/ml-explore/mlx
- Documentacion MLX examples: https://github.com/ml-explore/mlx-examples
