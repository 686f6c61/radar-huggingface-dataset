# bac2qh/Qingqiu-MT-9B-MLX-4bit

## Resumen

Qingqiu-MT-9B-MLX-4bit es una conversion no oficial a 4 bits en formato MLX del modelo de traduccion Qingqiu-MT-9B, desarrollado por el equipo WPS-Qingqiu de Kingsoft Office. El modelo original es un modelo de traduccion que sigue instrucciones, construido sobre la base Qwen3.5-9B, y esta pensado para tareas de traduccion multilingue guiadas por instrucciones explicitas. Esta version concreta la ha generado el usuario independiente bac2qh con `mlx-lm` 0.31.1 y no cuenta con el respaldo ni la revision de los autores originales.

La relevancia de esta variante es practica: reduce los pesos originales en BF16 (unos 18,8 GB) a un repositorio de 5,1 GB mediante cuantizacion afina de 4 bits con grupo de 64 (aproximadamente 4,5 bits por peso), lo que permite ejecutar el modelo en hardware Apple Silicon con memoria unificada moderada. Al estar en formato MLX, se integra directamente con el ecosistema `mlx-lm` en macOS.

El modelo cuenta con 8.953.803.264 parametros totales (unos 8,95 mil millones) y hereda la arquitectura y el tokenizador de Qwen3.5-9B. La torre de vision del modelo base no se incluye en esta conversion, ya que la traduccion no la utiliza y `mlx-lm` solo carga el modelo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-9B; detalles de capas y atencion no disponibles) |
| Parametros totales | 8.953.803.264 (unos 8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afina, grupo de 64 (aprox. 4,5 bits por peso); pesos originales en BF16 |
| Idiomas soportados | no disponible (la model card menciona multilingue y una tabla de nombres de idioma en la card original) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx-lm` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-9B, un transformer del que esta conversion solo conserva la parte de texto: la torre de vision del modelo base se descarta porque la tarea de traduccion no la emplea y `mlx-lm` no la carga. El proceso de conversion se realizo una sola vez con `mlx-lm` 0.31.1 mediante el comando `mlx_lm convert` con `--q-bits 4` y `--q-group-size 64`, aplicando cuantizacion afina de 4 bits. Los ficheros `chat_template.jinja`, `tokenizer.json` y `tokenizer_config.json` se copian de la revision origen tal como los escribe `mlx-lm`, y `config.json` es la configuracion original con el bloque `quantization` anadido.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo original. La model card indica que el modelo sigue instrucciones de traduccion y que debe usarse en modo sin razonamiento (`enable_thinking=False`), lo que sugiere que el modelo base dispone de un modo de pensamiento que aqui se desactiva por diseno para la tarea de traduccion.

## Capacidades

- Traduccion guiada por instrucciones: el modelo recibe un idioma origen, un idioma destino, una instruccion adicional y el texto a traducir, y devuelve unicamente la traduccion.
- Soporte multilingue: la model card original incluye una tabla de nombres de idioma en ingles (por ejemplo, `Simplified Chinese`) que deben usarse en el prompt.
- Seguimiento de instrucciones de estilo: el campo `instruction` permite imponer restricciones de formato o tono sobre la traduccion.
- Modo sin razonamiento: el uso previsto desactiva el modo de pensamiento del modelo base mediante `enable_thinking=False`.
- No incluye capacidades de vision en esta conversion, pese a que el modelo base Qwen3.5-9B tenga torre de vision.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo traduce textos de referencia entre idiomas con instrucciones de estilo, adecuado por su naturaleza de traduccion por instrucciones y su formato ligero en MLX para equipos Apple.
- Localizacion de interfaces de producto: se puede enviar cada cadena de texto con una instruccion de tono y longitud, y el modelo devuelve solo la traduccion, lo que simplifica el postprocesado en pipelines de localizacion.
- Traduccion de correos y comunicaciones internas: con una unica llamada por mensaje y el modo sin razonamiento, la latencia es predecible y el resultado se integra en herramientas de mensajeria.
- Procesamiento por lotes en un Mac: al ocupar 5,1 GB en disco y cargarse con `mlx-lm`, permite ejecutar traducciones por lotes en un Mac con memoria unificada suficiente sin depender de GPU dedicadas.
- Generacion de subtitulos o transcripciones traducidas: el modelo acepta texto plano y devuelve solo la traduccion, lo que encaja en un paso posterior a la transcripcion automatica.
- Prototipado de sistemas de traduccion especializada: el campo `instruction` permite probar consignas de dominio (juridico, medico, marketing) sin reentrenar, usando esta version cuantizada como banco de pruebas local.
- Traduccion de codigo y comentarios en repositorios: la model card incluye un ejemplo de traduccion de una frase sobre recursion, lo que sugiere uso para comentarios y documentacion de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio pesa 5,1 GB en disco en cuantizacion de 4 bits; la carga en memoria requiere espacio adicional para el contexto y el estado de inferencia, por lo que se recomienda disponer de al menos 8 GB de memoria unificada.
- Hardware recomendado: equipos Apple Silicon con `mlx-lm` (la libreria es especifica de MLX); no se indica compatibilidad con CUDA.
- GPU consumer: no aplica en el sentido habitual; el formato MLX esta pensado para chips Apple (series M). No se dispone de datos para GPUs NVIDIA.
- Opciones de despliegue: `mlx-lm` (carga y generacion mediante `load` y `generate`); no se indican otras opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qingqiu-MT-9B-MLX-4bit | 8,95 mil millones | no disponible | MLX safetensors 4 bits | Apache 2.0 | Conversion no oficial, solo texto |
| Qingqiu-MT-9B (original) | 8,95 mil millones | no disponible | BF16, unos 18,8 GB | Apache 2.0 | Modelo base oficial, incluye torre de vision |
| Alternativas de traduccion de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Conversion no oficial: no esta revisada ni respaldada por los autores originales; los resultados pueden diferir de los del modelo base.
- Sin torre de vision: cualquier caso de uso que requiera imagen y texto no es posible con esta version.
- Formato exclusivo MLX: no es directamente utilizable en entornos CUDA o con otras librerias de inferencia sin conversion adicional.
- Idiomas soportados no documentados en esta ficha: la card remite a la tabla de idiomas de la card original, que no se incluye en la informacion disponible.
- Riesgo de alucinacion y de traduccion infiel: no se han publicado evaluaciones de calidad en la informacion disponible.
- Uso previsto restringido: un solo mensaje de usuario, sin system prompt y con `enable_thinking=False`; desviarse de este formato puede degradar la calidad.
- Licencia Apache 2.0 con aviso de copyright de Alibaba Cloud para el modelo base Qwen3.5-9B; conviene revisar el fichero `LICENSE` antes de uso comercial.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bac2qh/Qingqiu-MT-9B-MLX-4bit
- Modelo base: https://huggingface.co/WPS-Qingqiu/Qingqiu-MT-9B
- Revision del modelo base: https://huggingface.co/WPS-Qingqiu/Qingqiu-MT-9B/tree/82385ebe32388d1fb0f406a288a1bd66d464bea8
- Libreria MLX: https://github.com/ml-explore/mlx
- No se han encontrado papers, blogs o demos adicionales en la informacion proporcionada.
