# hletrd/Qwen3.8-27B-Uncensored-MLX-8bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-8bit es una cuantizacion en 8 bits en formato MLX del modelo Qwen/Qwen3.8-27B, publicada por el usuario hletrd. El modelo resultante conserva la arquitectura multimodal de tipo image-text-to-text del modelo base (etiqueta qwen3_5, libreria mlx-vlm) y ha sido modificado mediante tecnicas de "abliteration" para reducir los rechazos de contenido, de modo que el modelo responde a peticiones que el modelo original filtraria por politicas de seguridad.

Su relevancia practica es acotada pero concreta: permite ejecutar un modelo de 27.000 millones de parametros en 8 bits sobre hardware Apple Silicon mediante el framework MLX, algo imposible en precision completa en equipos de consumo. El repositorio ocupa 29,5 GB y esta protegido con acceso restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de descargarlo. La licencia declarada es Apache 2.0 y el pipeline es image-text-to-text, lo que indica soporte de entrada de imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 segun etiquetas del repo; detalles internos no disponibles |
| Parametros totales | 27B (27.000 millones, segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en formato MLX (cuantizacion de pesos a 8 bits); no se detallan variantes adicionales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), repositorio de 29,5 GB |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna en la informacion disponible. Las etiquetas del repositorio indican que deriva de Qwen/Qwen3.8-27B, con arquitectura de la familia Qwen3.5 y capacidad de procesamiento image-text-to-text (libreria mlx-vlm), lo que implica un codificador visual acoplado a un modelo de lenguaje autorregresivo. Los parametros totales son 27.000 millones segun la denominacion del modelo.

El proceso de cuantizacion aplicado es convertible a 8 bits en formato MLX, pensado para inferencia en Apple Silicon. Ademas, la etiqueta "abliterated" y "uncensored" indica que se han aplicado tecnicas de abliteration sobre el modelo base para reducir el comportamiento de rechazo ante ciertas peticiones. No se dispone de informacion sobre el conjunto de datos de entrenamiento, el numero de tokens, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas del modelo base.

## Capacidades

- Generacion de texto conversacional en formato multi-turno, segun la etiqueta conversational.
- Procesamiento de entradas image-text-to-text: el modelo acepta imagenes junto con texto y genera respuestas sobre ellas.
- Capacidad multimodal heredada del modelo base Qwen3.8-27B y del runtime mlx-vlm.
- Comportamiento"uncensored"/abliterated: el modelo presenta un menor indice de rechazos ante peticiones que el modelo original filtraria.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (la ficha no lista idiomas soportados).
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un modelo con filtros de rechazo atenuados frente al original, util para analizar sesgos y derivar criterios de filtrado en capas superiores.
- Prototipado local en Apple Silicon: ejecucion de un modelo de 27B en 8 bits mediante MLX en Macs con memoria unificada amplia, adecuado para desarrolladores que no tienen acceso a GPU dedicadas.
- Analisis de imagenes con descripcion en texto: dado su pipeline image-text-to-text, puede usarse para describir, etiquetar o razonar sobre imagenes en flujos internos.
- Asistentes conversacionales experimentales: la etiqueta conversational y el contexto multilingue no verificado permiten integrarlo en prototipos de chat, siempre que la aplicacion añada su propia capa de moderacion.
- Generacion de contenido editorial sin restricciones: util para tareas creativas o de ficcion donde los filtros estandar limitala produccion, con revision humana posterior.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de la cuantizacion a 8 bits frente al modelo base en tareas de generacion y vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales para este modelo cuantizado en 8 bits, ni comparativas con el modelo base Qwen/Qwen3.8-27B.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 29,5 GB, por lo que se recomienda al menos ~30-32 GB de memoria unificada para cargar los pesos, y mas para contexto y KV cache (valor no confirmado).
- Hardware recomendado: Macs con Apple Silicon y memoria unificada de 32 GB o superior (M-series Pro/Max/Ultra), al ser un modelo en formato MLX que aprovecha Metal y la memoria unificada.
- GPU de consumo: no esta pensado para GPU NVIDIA; el formato MLX es especifico de Apple Silicon. No se dispone de informacion sobre ejecucion en CUDA.
- Opciones de despliegue: MLX y mlx-vlm (libreria indicada en el repo). No se indica soporte de GGUF, llama.cpp, vLLM u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Acceso: descarga mediante Hugging Face CLI tras aceptar las condiciones (gated model).

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-MLX-8bit (este) | 27B | MLX safetensors 8 bits | no disponible | Apache 2.0 | Gated | Abliterated, solo Apple Silicon |
| Qwen/Qwen3.8-27B (base) | 27B | safetensors | no disponible | Apache 2.0 | Publico | Sin cuantizar; filtros de seguridad estandar |
| Otras cuantizaciones del mismo base (GGUF 8 bits) | 27B | GGUF | no disponible | Apache 2.0 | no disponible en esta busqueda | Compatible con llama.cpp/Ollama; no verificado |

No se dispone de datos de benchmarks que permitan comparar rendimiento numerico entre estas variantes; la comparativa se limita a formato, acceso y licencia.

## Limitaciones y advertencias

- Riesgo de alucinacion: no hay datos especificos; los modelos de lenguaje de esta escala siguen siendo propensos a fabricar informacion, especialmente tras la cuantizacion.
- Sesgos: al tratarse de un modelo abliterated, se reduce la capacidad de rechazo ante contenido sensible, lo que aumenta el riesgo de generar contenido inapropiado, sesgado o dañino si no se aplican capas de moderacion.
- Calidad de cuantizacion: la cuantizacion a 8 bits reduce precision frente al modelo base; no hay datos publicados del impacto exacto en tareas de lenguaje o vision.
- Idiomas: la informacion proporcionada no lista idiomas soportados, por lo que no se puede garantizar cobertura multilingue.
- Restricciones de licencia: licencia Apache 2.0; permite uso comercial con atribucion y sin garantia, pero el modelo modificado no esta respaldado por el autor original de Qwen.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad de despliegues automatizados.
- Entorno de ejecucion: dependencia exclusiva de MLX (Apple Silicon); no es portable a infraestructura CUDA sin reconvertir pesos.
- Fecha y autor: modelo publicado por hletrd el 2026-11-26, con 655 descargas y 0 likes; la ausencia de adopcion publica puede indicar escasa validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios o demos adicionales.
