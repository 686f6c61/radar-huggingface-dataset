# 3hs4n/Ternary-Bonsai-2.5-27B-Uncensored-heretic-v2.1-mlx-2bit

## Resumen

Ternary-Bonsai-2.5-27B-Uncensored-heretic-v2.1-mlx-2bit es un checkpoint multimodal de 27.359.638.768 parametros publicado por el usuario 3hs4n sobre el modelo base prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit. Se distribuye como un pack de pesos MLX cuantizados en 2 bits (ternario) para ejecucion local en Apple Silicon, con la torre de vision original en FP16 conservada. El modelo combina generacion de texto, razonamiento con modo thinking, soporte de tool calling y comprension de imagenes en un unico checkpoint conversacional image-text-to-text.

El checkpoint se construye aplicando un ajuste "Heretic v2.1.0 ARA" sobre Bonsai 2.5 de Prism ML, cuyo linaje tecnico apunta a la familia Qwen (la model card cita Qwen3.8-27B como checkpoint upstream compatible para fine-tuning). La arquitectura interna declarada en los tags es prism_hadamard_qwen35, es decir, pesos empaquetados con rotacion de Hadamard en formato MLX. El repo ocupa 8,9 GB en disco y los pesos nucleares suman 8,60 GB.

Su relevancia practica es doble: por un lado demuestra que un modelo de ~27B puede comprimirse a 2 bits ternarios y ejecutarse en un Mac con Apple Silicon; por otro, la variante "Uncensored" y el ajuste Heretic lo orientan a usos donde el filtrado estandar resulta limitativo, algo que debe tenerse en cuenta en despliegues de produccion. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); pesos MLX con rotacion Hadamard, tag prism_hadamard_qwen35, linaje Qwen |
| Parametros totales | 27.359.638.768 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits ternario (pack MLX); torre de vision en FP16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx; tamano del repo 8,9 GB, pesos nucleares 8,60 GB |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de ~27B parametros con una torre de vision dedicada que se mantiene en FP16, mientras que el cuerpo de lenguaje se almacena en pesos ternarios de 2 bits empaquetados mediante rotacion de Hadamard (formato MLX). Esta tecnica de rotacion busca preservar la calidad numerica al reducir drasticamente el numero de bits por peso, permitiendo que un modelo de este tamano ocupe 8,60 GB en disco. El pipeline declarado es image-text-to-text y la libreria de referencia es MLX de Apple, orientada a inferencia en Apple Silicon.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni la presencia de fases de RLHF o DPO en la informacion proporcionada. La model card indica que este checkpoint aplica un ajuste "Heretic v2.1.0 ARA" sobre el modelo base de Prism ML y que se trata de un checkpoint de inferencia, no de entrenamiento: para LoRA o QLoRA se recomienda partir de un checkpoint compatible en formato Transformers, como Qwen3.8-27B, y hornear despues los adaptadores en el pack ternario mediante un proceso separado. La variante Compact del mismo autor ahorra unos 187 MB y ambas ediciones coincidieron en las 20 pruebas realizadas, incluyendo OCR y una ida y vuelta de tool call.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat incluida en el pack.
- Razonamiento con modo thinking activable mediante `--enable-thinking` en la CLI de MLX.
- Comprension de imagenes (image-text-to-text) con torre de vision FP16: descripcion, OCR y preguntas sobre graficos, validado con un fixture de grafico de barras.
- Tool calling / function calling: se le pasa un esquema `tools` y el cliente devuelve el resultado de cada herramienta en la conversacion.
- Razonamiento multi-paso orientado a agentes, segun los tags del repositorio.
- Servidor local con API compatible con OpenAI (`/v1/models`, partes de contenido `image_url`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Variante "Uncensored" con ajuste Heretic, orientada a reducir el rechazo de peticiones.

## Casos de uso

- Asistente conversacional local en Mac: el pack se ejecuta con `mlx_vlm.generate` o mediante el servidor local, permitiendo un chatbot privado con historial de chat corto y una imagen por turno sin salir del equipo.
- Analisis de documentos e imagenes con OCR: la torre de vision en FP16 permite extraer texto de capturas o escaneos y responder preguntas sobre ellos; el autor valido OCR dentro de las 20 pruebas del checkpoint.
- Interpretacion de graficos y capturas de dashboards: el fixture incluido (`chart_tallest.png`) demuestra la capacidad de responder preguntas sobre graficos de barras, util para asistentes de analisis de datos.
- Agente con herramientas en local: pasar un esquema `tools` al servidor OpenAI-compatible y orquestar llamadas desde el cliente permite construir agentes que consulten APIs o ejecuten acciones, con la ejecucion de la herramienta en el lado del cliente.
- Generacion de datos sinteticos con Unsloth Studio Data Recipes: arrancar el servidor MLX y conectarlo como proveedor OpenAI-compatible en un bloque Model provider permite previsualizar filas y generar datasets con este checkpoint exacto.
- Integracion en Open WebUI u otros clientes de API: apuntar el cliente a `http://127.0.0.1:PORT/v1` con el ID devuelto por `/v1/models` ofrece una interfaz de chat completa sobre el modelo local.
- Experimentacion con cuantizacion ternaria: util como banco de pruebas para evaluar la calidad de un modelo de ~27B a 2 bits en tareas de vision, razonamiento y tool calling sobre hardware de consumo Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta validaciones cualitativas: coincidencia de las ediciones Full y Compact en 20 fixtures, incluyendo OCR y una ida y vuelta de tool call, y un smoke test visual con respuesta correcta "B" en el grafico de barras incluido.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: los pesos nucleares ocupan 8,60 GB; el consumo en tiempo de ejecucion incluye ademas la cache de prompt y el procesamiento de imagen, por lo que conviene reservar margen adicional sobre esa cifra.
- Hardware objetivo: Apple Silicon exclusivamente (MLX). No hay soporte declarado para CUDA ni para GGUF en este repositorio.
- GPU recomendadas: no se especifican modelos concretos; el requisito es un Mac con Apple Silicon y memoria unificada suficiente para los 8,60 GB de pesos mas cache y procesamiento de imagen.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPU discretas NVIDIA/AMD con este formato.
- Opciones de despliegue: `mlx_vlm.generate` (CLI), `mlx_vlm.server` (API compatible con OpenAI en loopback) y Python 3.11 con `huggingface-hub==1.33.0` y las dependencias de `runtime/requirements.txt`. La importacion directa en LM Studio y Unsloth no esta verificada para esta release.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-Uncensored-heretic-v2.1-mlx-2bit | 27,36B | no disponible | 2 bits ternario MLX + vision FP16 | Apache 2.0 | MLX / Apple Silicon |
| Ternary-Bonsai-2.5-27B-Uncensored-heretic-v2.1-mlx-2bit-compact | mismo cuerpo de lenguaje | no disponible | 2 bits ternario MLX (ahorra ~187 MB) | Apache 2.0 | MLX / Apple Silicon |
| prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit (base) | 27,36B | no disponible | 2 bits ternario MLX | Apache 2.0 (segun repo base) | MLX / Apple Silicon |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF | no disponible | no disponible | GGUF (varios formatos) | no disponible | llama.cpp / Ollama / Unsloth |
| Qwen3.8-27B (upstream citado) | ~27B | no disponible | Transformers FP16/BF16 | no disponible | Transformers, fine-tuning |

## Limitaciones y advertencias

- Checkpoint de inferencia: no esta pensado para entrenamiento directo; los adaptadores LoRA/QLoRA deben entrenarse sobre un checkpoint Transformers compatible y hornearse despues en el pack ternario con validacion adicional.
- Exclusivo de Apple Silicon: requiere MLX; no hay ruta CUDA ni GGUF en este repositorio, lo que limita su despliegue en servidores con GPU NVIDIA.
- La cuantizacion ternaria de 2 bits puede degradar la calidad frente al modelo en FP16 en tareas sensibles; no se han publicado benchmarks que cuantifiquen esa perdida.
- La variante "Uncensored" con ajuste Heretic reduce el filtrado de seguridad, lo que incrementa el riesgo de generar contenido inapropiado o danoso; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos publicados sobre tasas de alucinacion en este checkpoint.
- Idiomas soportados y longitud de contexto no declarados: no se puede garantizar cobertura multilingue ni dimensionar aplicaciones con contexto largo sin verificacion previa.
- La importacion directa en LM Studio y Unsloth no esta verificada para esta release; el autor recomienda usar el servidor MLX y un cliente OpenAI-compatible.
- El consumo real de memoria supera el tamano de los pesos (cache de prompt y procesamiento de imagen); planificar margen en equipos con memoria unificada ajustada.
- Licencia Apache 2.0 declarada, pero conviene verificar las condiciones del modelo base y del ajuste Heretic antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/3hs4n/Ternary-Bonsai-2.5-27B-Uncensored-heretic-v2.1-mlx-2bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit
- Edicion Compact: https://huggingface.co/3hs4n/Ternary-Bonsai-2.5-27B-Uncensored-heretic-v2.1-mlx-2bit-compact
- Heretic v2.1.0: https://github.com/p-e-w/heretic/releases/tag/v2.1.0
- MLX-VLM 0.7.2: https://pypi.org/project/mlx-vlm/0.7.2/
- Unsloth Data Recipes: https://unsloth.ai/docs/new/studio/data-recipe
- Guia de fine-tuning de Unsloth: https://unsloth.ai/docs/get-started/fine-tuning-llms-guide
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Guia Unsloth Qwen3.8: https://unsloth.ai/models/qwen3.8-27b
- GGUF oficial de Prism ML: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
