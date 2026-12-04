# Chungulus/Qwen4-35B-A3B-MLX-8bit-Group32

## Resumen

Qwen4-35B-A3B-MLX-8bit-Group32 es una conversión cuantizada a 8 bits en formato MLX del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Chungulus. Se trata de un empaquetado orientado a la inferencia en hardware Apple Silicon mediante la librería MLX y la herramienta MLX-VLM, que permite ejecutar un modelo de mezcla de expertos (MoE) con capacidades de imagen y texto en equipos con memoria unificada. El paquete conserva el codificador visual original y el borrador MTP (multi-token prediction) nativo para decodificación especulativa, incluido en el directorio `mtp-drafter/`.

El modelo base Qwen4-35B-A3B pertenece a la familia Qwen4 de Alibaba, con una arquitectura MoE que activa aproximadamente 3.000 millones de parámetros por token sobre un total declarado de 35.000 millones en el nombre comercial. Sin embargo, el inventario real de safetensors de esta conversión registra 55.964.637.075 parámetros, cifra que incluye el codificador visual y componentes adicionales del paquete. La cuantización a 8 bits con tamaño de grupo 32 reduce el peso en disco hasta los 65,1 GB del repositorio, manteniendo una fidelidad numérica alta respecto al checkpoint original.

La relevancia de esta ficha radica en que ejemplifica el ecosistema de conversiones comunitarias para MLX: permite evaluar un modelo multimodal de gran tamaño en Macs con memoria unificada suficiente, sin necesidad de GPUs dedicadas. No obstante, la información publicada por el autor es mínima: no hay datos de benchmarks, idiomas soportados ni detalles de entrenamiento más allá de la referencia al modelo base. Esta ficha refleja esa escasez de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer multimodal con codificador visual y borrador MTP; etiqueta `qwen4_moe` |
| Parametros totales | 55.964.637.075 (inventario real de safetensors, incluye visión y componentes del paquete) |
| Parametros activos | aproximadamente 3.000 millones por token segun la denominacion A3B del modelo base; no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits con grupo de 32 (MLX-8bit-Group32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`), con directorio `mtp-drafter/` separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) de tipo transformer, según la etiqueta `qwen4_moe` del repositorio. La nomenclatura A3B indica activación de aproximadamente 3.000 millones de parámetros por token, aunque el inventario real de esta conversión asciende a 55.964.637.075 parámetros al incluir el codificador visual y los componentes del paquete MTP. El paquete conserva el codificador de visión original, lo que habilita la modalidad image-text-to-text declarada en el pipeline.

La conversión aplica cuantización de 8 bits con tamaño de grupo 32, un esquema que agrupa 32 pesos por bloque para compartir escala, lo que reduce el error de cuantización respecto a esquemas por tensor completo. El autor indica que los ajustes de cuantización de cada tensor quedan registrados en `config.json` y que se verificaron el inventario de parámetros y las sumas de comprobación de los ficheros subidos. El paquete incluye además el borrador MTP nativo en `mtp-drafter/`, pensado para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en formato chat, según la etiqueta `conversational`.
- Procesamiento de imagen y texto de forma conjunta (pipeline `image-text-to-text`), gracias al codificador visual conservado en el paquete.
- Decodificación especulativa mediante el borrador MTP incluido en `mtp-drafter/`.
- Razonamiento de múltiples pasos y agentes: no confirmado en la información disponible.
- Tool calling / function calling: no confirmado en la información disponible.
- Capacidades multilingües: no disponible; el autor no declara idiomas.
- Modo de razonamiento extendido (etiquetas think): no confirmado en la información disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente multimodal local en Mac: un desarrollador puede ejecutar el modelo con MLX-VLM en un Apple Silicon con memoria unificada suficiente para describir imágenes, responder preguntas sobre capturas o extraer información de documentos escaneados sin enviar datos a la nube.
- Prototipado de aplicaciones de visión-lenguaje: el paquete conserva el codificador visual, lo que permite construir demos de image-text-to-text en local antes de migrar a un despliegue en servidor con el checkpoint original.
- Evaluación comparativa de cuantizaciones: al ser una conversión 8-bit con grupo 32, sirve para medir la pérdida de calidad frente al modelo base en tareas de descripción de imágenes y diálogo, usando el mismo prompt y comparando salidas.
- Investigación en decodificación especulativa: el borrador MTP incluido permite experimentar con técnicas de aceleración de inferencia y medir el impacto en latencia y throughput en hardware Apple.
- Generación de descripciones y alt-text accesible: el modelo puede redactar descripciones de imágenes para catálogos, repositorios de contenido o herramientas de accesibilidad, ejecutándose en local por privacidad.
- Desarrollo de asistentes conversacionales con entrada visual: integrable en aplicaciones de escritorio para Mac que necesiten un chat que acepte imágenes pegadas o arrastradas, con la ventaja de no requerir GPU dedicada.
- Docencia y experimentación: útil en entornos académicos con equipos Apple para ilustrar el funcionamiento de modelos MoE multimodales cuantizados sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 65,1 GB en disco; la inferencia en MLX requiere cargar los pesos en memoria unificada, por lo que se recomienda un equipo con al menos 96 GB de memoria unificada para dejar margen a la caché KV y al codificador visual. Con 64 GB el margen es muy ajustado y puede provocar swapping.
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada amplia (M2 Ultra, M3 Ultra, M4 Max con 128 GB o superior). No está pensado para GPUs NVIDIA ni AMD, ya que MLX es un framework específico de Apple.
- ¿Cabe en GPU consumer? En el sentido estricto de GPU dedicada de consumo, no: MLX no soporta CUDA. En equipos Apple de consumo (MacBook Pro, Mac Studio) solo cabe si la configuración de memoria unificada es suficientemente alta.
- Opciones de despliegue: MLX y MLX-VLM (comando `python -m mlx_vlm.generate`), con `--trust-remote-code`. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que esperan formatos distintos (GGUF, safetensors estándar, etc.).
- Latencia y throughput: no disponibles; el autor no publica mediciones. La inclusión del borrador MTP sugiere que la decodificación especulativa puede mejorar el throughput, pero no hay cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-8bit-Group32 (esta ficha) | 55.964.637.075 reales en safetensors; ~3B activos | no disponible | Imagen y texto | Apache 2.0 | MLX safetensors 8-bit |
| Qwen/Qwen4-35B-A3B (modelo base) | ~35B nominales; ~3B activos | no disponible | Imagen y texto | Apache 2.0 | safetensors originales |
| Conversiones MLX de otras familias MoE (por ejemplo, variantes Qwen3 MoE en MLX) | variable | variable | Texto o multimodal | variable | MLX safetensors |

La comparación cuantitativa con alternativas concretas no está disponible en la información proporcionada: no hay benchmarks ni mediciones de latencia del modelo base ni de esta conversión. La principal diferencia frente al checkpoint original es el formato (MLX frente a safetensors estándar) y la cuantización 8-bit con grupo 32, que reduce el tamaño a costa de una pérdida de precisión no cuantificada públicamente.

## Limitaciones y advertencias

- Información muy escasa: el autor no publica benchmarks, idiomas soportados ni detalles de entrenamiento; cualquier evaluación de calidad debe hacerse empíricamente.
- Riesgo de alucinación: inherente a los modelos generativos; no hay datos específicos de esta conversión sobre tasas de alucinación.
- Sesgos: no documentados por el autor; se heredan del modelo base Qwen4, cuyos sesgos no se detallan en la información disponible.
- Cuantización con pérdida: el esquema 8-bit con grupo 32 introduce error numérico respecto al checkpoint original; el impacto en tareas de visión o razonamiento fino no está medido.
- Compatibilidad limitada: solo funciona con MLX y MLX-VLM; no es desplegable en vLLM, llama.cpp, Ollama ni TGI sin reconversión.
- Requiere `--trust-remote-code`, lo que implica ejecutar código del repositorio; conviene auditar los ficheros antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial y redistribución con atribución y aviso de licencia, pero el autor remite a `LICENSE` para los términos de redistribución; conviene verificar también la licencia del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria, lo que aumenta el riesgo de errores no detectados en la conversión.
- Fecha de creación futura (2026-12-04) en los metadatos: posible inconsistencia que conviene verificar antes de confiar en el paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-MLX-8bit-Group32
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión concreta del modelo base referenciada por el autor: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- MLX-VLM con soporte Qwen4 (revisión referenciada): https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
- Repositorio principal de MLX-VLM: https://github.com/Blaizzy/mlx-vlm
- Framework MLX de Apple: https://github.com/ml-explore/mlx
