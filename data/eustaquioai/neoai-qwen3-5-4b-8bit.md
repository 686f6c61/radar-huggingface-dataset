# EustaquioAI/neoai-qwen3.5-4b-8bit

## Resumen

neoai-qwen3.5-4b-8bit es una conversión a 8 bits del modelo Qwen3.5 de 4B de parámetros, publicada por el usuario EustaquioAI en Hugging Face. Se distribuye en formato MLX, el framework de Apple para ejecutar modelos de aprendizaje automático de forma nativa en chips de la serie M (M1, M2, M3, M4), lo que la orienta a inferencia local en equipos macOS con memoria unificada. El repositorio contiene pesos en safetensors cuantizados a 8 bits y ocupa 4,5 GB.

La model card publicada es prácticamente vacía: solo declara el idioma inglés, la librería MLX y la tarea de generación de texto. No incluye información sobre la arquitectura interna, los datos de entrenamiento, el proceso de cuantización ni los resultados de evaluación. El identificador sugiere que se trata de una variante de la familia Qwen, pero no hay confirmación oficial en el repositorio de que exista un modelo base llamado "Qwen3.5" ni de sus características.

Por tanto, esta ficha debe leerse con cautela: los datos verificables son el número de parámetros (4.205.751.296), el tamaño del repositorio (4,5 GB), el formato (MLX + safetensors, 8 bits) y el idioma declarado (inglés). Todo lo demás se marca como no disponible. Es relevante ahora únicamente como artefacto para pruebas de inferencia local en Apple Silicon, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag `qwen3_5` sugiere familia Qwen, sin confirmar) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (unica variante publicada en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors, libreria MLX |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura interna (transformer denso, MoE, hibrido, etc.), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El unico dato estructural verificable es el recuento de parametros (4.205.751.296) y el hecho de que los pesos estan cuantizados a 8 bits para su uso con MLX.

El tag `qwen3_5` y el nombre del repositorio apuntan a un posible derivado de la familia Qwen, pero no se aporta evidencia en el repositorio de que exista un modelo base oficial con esa denominacion ni de que la conversion haya sido validada. Tampoco se documenta el metodo de cuantizacion (por ejemplo, group size, bits por peso, calibracion) ni si se preservaron capas en precision completa. Cualquier afirmacion sobre innovaciones tecnicas (atencion lineal, decodificacion especulativa, modo thinking) seria especulativa y no se incluye.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (`text-generation`, `conversational`).
- Idiomas: unicamente ingles declarado; no se confirma soporte multilingue.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, modo thinking, etc.): no disponibles.
- Ejecucion nativa en Apple Silicon mediante MLX.

## Casos de uso

- Pruebas de inferencia local en macOS: el modelo puede cargarse con MLX en un Mac con chip de la serie M para validar pipelines de generacion de texto sin depender de la nube, aprovechando su tamano de 4,5 GB.
- Prototipado de chatbots en ingles: al estar etiquetado como `conversational`, sirve para experimentar con dialogos multi-turno en entornos de desarrollo locales antes de migrar a un modelo mayor.
- Evaluacion de cuantizacion a 8 bits: util para comparar la calidad de salida frente a los pesos originales (si se dispone de ellos) y medir la degradacion introducida por la cuantizacion.
- Desarrollo de aplicaciones de escritorio para macOS: integrable en apps nativas que usen el framework MLX para generacion de texto sin conexion.
- Educacion y experimentacion: permite a investigadores y estudiantes explorar el comportamiento de un modelo de ~4B en hardware de consumo Apple sin infraestructura GPU dedicada.
- Benchmarking de MLX frente a otros runtimes: sirve como punto de comparacion de latencia y throughput entre MLX, llama.cpp y vLLM sobre el mismo modelo base, si se consiguen los pesos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 4,5 GB en 8 bits, por lo que se recomienda al menos 8 GB de memoria unificada libre para cargar los pesos, y 12-16 GB para dejar margen a la cache KV y al contexto.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el uso de MLX. No es compatible de forma nativa con CUDA.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 16 GB o superior; no aplica a GPU NVIDIA/AMD de consumo sin conversion previa del formato.
- Opciones de despliegue: MLX (libreria `mlx` y `mlx-lm`). Para otros runtimes (llama.cpp, Ollama, vLLM, TGI) seria necesaria una conversion de pesos no incluida en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| neoai-qwen3.5-4b-8bit | 4.205.751.296 | no disponible | no disponible | MLX safetensors 8-bit | Hugging Face (0 descargas) |
| Qwen2.5-4B-Instruct | ~4B | 32.768 tokens (segun model card oficial) | Apache 2.0 (segun model card oficial) | safetensors, GGUF, MLX | Hugging Face |
| Llama 3.2 3B Instruct | ~3B | 131.072 tokens (segun model card oficial) | Llama 3.2 Community License | safetensors, GGUF | Hugging Face |
| Phi-3.5-mini-instruct | ~3,8B | 131.072 tokens (segun model card oficial) | MIT (segun model card oficial) | safetensors, GGUF | Hugging Face |

Nota: los datos de los modelos comparativos provienen de sus model cards oficiales; los del modelo evaluado, del repositorio de Hugging Face. No se dispone de benchmarks del modelo evaluado para comparar rendimiento.

## Limitaciones y advertencias

- La model card esta practicamente vacia: no hay informacion sobre arquitectura, entrenamiento, evaluacion ni limitaciones declaradas por el autor.
- Licencia no disponible: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de cualquier despliegue en produccion.
- Solo ingles declarado: no se confirma soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano; sin evaluacion publicada no se puede acotar.
- Cuantizacion a 8 bits: puede introducir degradacion en tareas de razonamiento y codigo frente a los pesos en precision completa.
- Formato MLX: limita el uso a hardware Apple Silicon; no es directamente desplegable en servidores con GPU NVIDIA.
- Repositorio sin descargas ni likes y con fecha de creacion futura (2026-11-07), lo que sugiere un artefacto no validado por la comunidad.
- No hay garantia de que el modelo base exista o coincida con lo que sugiere el nombre; verificar los pesos antes de usarlos.
- Ausencia de informacion sobre sesgos y datos de entrenamiento: no se puede evaluar su comportamiento en dominios sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/EustaquioAI/neoai-qwen3.5-4b-8bit
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo.
