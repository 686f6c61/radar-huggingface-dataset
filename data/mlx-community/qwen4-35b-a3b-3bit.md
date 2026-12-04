# mlx-community/Qwen4-35B-A3B-3bit

## Resumen

Qwen4-35B-A3B-3bit es una cuantización en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, preparada por la comunidad mlx-community para su ejecución en hardware Apple Silicon mediante el framework MLX. Se trata de una conversión de los pesos originales en bf16 a una cuantización afín de 3 bits con tamaño de grupo 64 (3,6 bits por peso), manteniendo el router y el codificador visual en bf16. El resultado ocupa 25,2 GB en el repositorio y alcanza un pico de memoria de aproximadamente 26 GB en una prueba corta con imagen sobre un M3 Ultra.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con pipeline image-text-to-text, lo que indica capacidades multimodales de entrada de texto e imagen. El identificador comercial "35B-A3B" sugiere 35 mil millones de parámetros totales con 3 mil millones activos por token, aunque el recuento real de safetensors asciende a 55.964.571.376 parámetros, cifra que no coincide con la nomenclatura y que conviene tener en cuenta al planificar el despliegue.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran tamaño en equipos de consumo con memoria unificada de Apple, algo impracticable con los pesos completos en bf16. La licencia Apache 2.0 facilita el uso comercial, y la inclusión del tokenizer estándar de Hugging Face con plantilla Jinja evita la dependencia de `trust_remote_code`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), etiqueta `qwen4_moe` |
| Parámetros totales | 55.964.571.376 (según safetensors); la nomenclatura indica 35B |
| Parámetros activos | 3B según nomenclatura (no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 3 bits afín, group size 64 (3,6 bits por peso); router y encoder visual en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE), según la etiqueta `qwen4_moe` del repositorio. La conversión a MLX preserva el router y el codificador visual en bf16 mientras cuantiza el resto de pesos a 3 bits afín con grupo de 64, lo que reduce el peso a 3,6 bits por parámetro. No se incluye la cabeza MTP (multi-token prediction) en esta conversión, y la entrada de vídeo no está soportada; solo texto e imagen.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La model card de esta conversión remite a la model card original de Qwen para esos detalles, que no se han proporcionado. La innovación técnica destacable de esta ficha es la propia cuantización MLX: permite ejecutar un MoE multimodal de gran tamaño en memoria unificada de Apple Silicon con un pico de unos 26 GB, algo inviable con los pesos bf16 completos.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada de imagen: el pipeline es image-text-to-text; se insertan los tokens de visión `<|vision_start|><|image_pad|><|vision_end|>` por cada imagen en el prompt.
- Modo de razonamiento configurable: por defecto `reasoning_effort` es "high"; se puede ajustar a "low" o desactivar con `enable_thinking: false` mediante la configuración de la plantilla de chat.
- No soporta entrada de vídeo en esta conversión.
- No incluye la cabeza MTP (multi-token prediction).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de código y matemáticas: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con `mlx_lm.server` en Apple Silicon con unos 26 GB de pico de memoria, lo que permite desplegar un asistente multi-turno en un M3 Ultra sin GPU dedicada, aprovechando la memoria unificada.
- Análisis de imágenes en local: gracias al pipeline image-text-to-text y a los tokens de visión, se puede describir o interrogar imágenes desde la línea de comandos con `mlx_lm.generate --image`, útil para prototipos de visión por computador sin enviar datos a la nube.
- Prototipado de razonamiento con esfuerzo ajustable: el parámetro `reasoning_effort` permite alternar entre razonamiento alto y bajo según la tarea, lo que sirve para comparar coste y calidad en flujos de agentes antes de fijar una configuración en producción.
- Investigación y evaluación de cuantizaciones: al ser una conversión de 3 bits con router en bf16, es adecuada para estudiar la degradación de calidad frente al modelo original en tareas de texto e imagen.
- Despliegue de servidor de inferencia local: `mlx_lm.server` acepta imágenes como partes `image_url` de los mensajes de chat, lo que permite montar un endpoint compatible con chat multimodal en una estación de trabajo Apple.
- Desarrollo de aplicaciones privadas con licencia permisiva: la licencia Apache 2.0 y la ejecución local facilitan integrar el modelo en productos comerciales donde la confidencialidad de los datos es requisito.
- Pruebas de pipelines multimodales en CI: la instalación vía pip del branch de MLX permite automatizar pruebas de regresión de prompts texto-imagen en entornos macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta un pico de memoria de aproximadamente 26 GB en una prueba corta con imagen sobre un M3 Ultra, sin métricas de calidad, latencia ni throughput.

## Requisitos de hardware

- VRAM/memoria estimada: unos 26 GB de pico en prueba con imagen sobre M3 Ultra, según la model card; el repositorio ocupa 25,2 GB.
- Hardware objetivo: Apple Silicon con memoria unificada; la prueba de referencia se hizo en M3 Ultra. No se documentan requisitos para GPU NVIDIA o AMD.
- GPU de consumo: no aplica directamente, ya que el formato es MLX; en Apple Silicon se requiere un equipo con memoria unificada suficiente (previsiblemente 32 GB o más para margen).
- Opciones de despliegue: `mlx_lm.generate` y `mlx_lm.server` con MLX 0.32.5 y el branch del PR ml-explore/mlx-lm#2141. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mlx-community/Qwen4-35B-A3B-3bit | 55.964.571.376 (safetensors) | no disponible | MLX safetensors 3-bit | Apache 2.0 | Hugging Face |
| mlx-community/Qwen4-35B-A3B-3bit-text | no disponible | no disponible | MLX safetensors 3-bit | Apache 2.0 (presumible) | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B según nomenclatura | no disponible | safetensors bf16 | Apache 2.0 | Hugging Face |

La variante `-text` elimina la entrada de imagen y está pensada solo para texto. El modelo base en bf16 requiere mucha más memoria que esta conversión de 3 bits. No se dispone de datos de rendimiento para comparar calidad entre variantes.

## Limitaciones y advertencias

- La cifra de parámetros reales (55.964.571.376) no coincide con la nomenclatura "35B-A3B"; conviene verificar el recuento antes de dimensionar hardware.
- La cuantización a 3 bits puede degradar la calidad frente al modelo bf16 original; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- No soporta entrada de vídeo y no incluye la cabeza MTP.
- El router y el codificador visual permanecen en bf16, por lo que el ahorro de memoria no es proporcional al resto de pesos.
- Requiere el branch de un PR de mlx-lm y MLX 0.32.5; no es una instalación estándar y puede romperse con actualizaciones.
- Solo se ha probado en Apple Silicon (M3 Ultra); no hay garantías en otros equipos.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribución y las condiciones del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante solo texto: https://huggingface.co/mlx-community/Qwen4-35B-A3B-3bit-text
- PR de mlx-lm utilizado: https://github.com/ml-explore/mlx-lm/pull/2141
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
