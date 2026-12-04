# expedient-ai/CTRL-35B-A3B-MLX-8bit

## Resumen

CTRL-35B-A3B es un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) desarrollado por expedient-ai, derivado del Qwen4-35B-A3B mediante post-entrenamiento orientado a responder preguntas sobre historia documentada a partir de registros fechados. Cuenta con 35B parametros totales, 3B activos por token y una ventana de contexto de 1M tokens, lo que lo situa en la categoria de modelos de contexto largo con capacidades multimodales (image-text-to-text).

La ficha que nos ocupa corresponde concretamente a la variante cuantizada a 8 bits para MLX, pensada para ejecucion en Apple Silicon. Emplea cuantizacion afina de 8 bits con tamano de grupo 64 en todas las capas cuantizables, mientras que la torre de vision permanece en BF16. Los pesos ocupan 59,9 GB (8,56 bits por peso de media).

Su relevancia actual radica en dos factores: por un lado, la combinacion de contexto de 1M tokens con arquitectura MoE de solo 3B parametros activos, que reduce el coste computacional por token; por otro, la disponibilidad de un build MLX que permite desplegar el modelo en hardware Apple. La arquitectura `qwen4_moe` aun no esta integrada en una version estable de mlx-lm y requiere el pull request abierto ml-explore/mlx-lm#2141.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision |
| Parametros totales | 55.964.571.376 (~56B; el nombre comercial indica 35B-A3B) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 8-bit affine, group size 64 (torre de vision en BF16); existen variantes GGUF (BF16 a 1-bit), MLX 4-bit mix y NPU Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); tambien GGUF en el repo hermano |

## Arquitectura y entrenamiento

CTRL-35B-A3B emplea una arquitectura de mezcla de expertos (`qwen4_moe`) con 35B parametros totales y 3B activos por token, e incorpora una torre de vision que lo habilita para tareas image-text-to-text. El modelo parte de Qwen4-35B-A3B y se somete a un post-entrenamiento especifico para responder sobre historia documentada a partir de registros fechados. La model card remite a la ficha del modelo base para los detalles completos de resultados, datos de entrenamiento y metodo; en la informacion disponible no se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica mas destacable de esta variante concreta es la cuantizacion: todas las capas cuantizables usan cuantizacion afina de 8 bits con group size 64, manteniendo la torre de vision en BF16, lo que resulta en 8,56 bits por peso de media y un total de 59,9 GB. La model card menciona que el modelo base dispone de modo de razonamiento (thinking) con parametros de muestreo diferenciados: temperatura 0,7, top-p 0,8 y top-k 20 con thinking desactivado, y 1,0 / 0,95 / 20 con thinking activado.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento (thinking) configurable mediante parametros de muestreo.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision en BF16.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Razonamiento matematico basico: en la validacion, ante la pregunta "What is 17 times 23?", el modelo inicio un desarrollo correcto por propiedad distributiva.
- Capacidades multilingues: no disponible (no se detallan idiomas en la informacion proporcionada).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.

## Casos de uso

- Analisis de archivos historicos y documentacion fechada: el modelo esta post-entrenado especificamente para responder preguntas sobre historia documentada a partir de registros con fecha, por lo que encaja en tareas de consulta sobre corpus historicos estructurados cronologicamente.
- Procesamiento de documentos extensos: con 1M tokens de contexto puede ingerir libros completos, expedientes o colecciones documentales en una sola pasada sin necesidad de fragmentacion.
- Investigacion academica asistida: combinacion de vision y texto para interpretar facsimiles, mapas o imagenes de documentos junto con su transcripcion y contexto.
- Asistencia en escritorio Apple Silicon: el build MLX 8-bit permite ejecutar localmente en Mac con memoria unificada suficiente, util para entornos de desarrollo y prototipado sin GPU dedicada.
- Razonamiento matematico y calculo paso a paso: el modo thinking permite obtener desarrollos intermedios verificables, util en herramientas educativas o de verificacion.
- Extraccion de conocimiento de registros cronologicos: generacion de resumenes o respuestas trazables sobre eventos datados, aprovechando el entrenamiento orientado a fuentes documentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion descrita es cualitativa: los pesos cargaron y generaron texto en Linux con el backend CPU de MLX (MLX 0.32.5, mlx-lm desde el pull request #2141), con un pico de memoria de 60,0 GB y una respuesta correcta en curso al problema 17 × 23 antes del limite de 48 tokens de la prueba. La velocidad en Apple Silicon y la precision en contexto largo aun no se han medido para este build.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 59,9 GB; la validacion reporto un pico de memoria de 60,0 GB. Se requiere memoria unificada o VRAM en torno a esa cifra para cargar el modelo completo.
- GPU recomendadas: el build esta orientado a Apple Silicon (MLX); para otras plataformas existen los formatos GGUF y NPU Q4_0 del mismo modelo.
- Cabe en GPU de consumo: no en GPUs consumer convencionales de 24 GB o menos; requiere equipos con memoria unificada de 64 GB o superior (Mac Studio, MacBook Pro de gama alta) o GPUs de datacenter con 80 GB.
- Opciones de despliegue: mlx-lm (requiere el pull request ml-explore/mlx-lm#2141 o una version posterior que lo integre); llama.cpp u otros runners para la variante GGUF.
- Latencia y throughput: no disponibles; la model card indica que la velocidad en Apple Silicon aun no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CTRL-35B-A3B (MLX 8-bit) | ~56B | 3B | 1M | Apache-2.0 | MLX, GGUF, NPU Q4_0 |
| Qwen4-35B-A3B (base) | 35B | 3B | 1M | Apache-2.0 | BF16 en Hugging Face |
| Alternativas de contexto largo de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion mas directa es con su modelo base Qwen4-35B-A3B, del que hereda arquitectura, tamano y contexto, diferenciandose por el post-entrenamiento en historia documentada y por la cuantizacion. No se dispone de datos de rendimiento comparado con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El post-entrenamiento esta especializado en historia documentada a partir de registros fechados; el rendimiento en dominios ajenos a ese ambito no esta documentado y podria degradarse respecto al modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni tasas de alucinacion para este modelo.
- La velocidad en Apple Silicon y la precision en contexto largo no se han medido para este build, por lo que su comportamiento en produccion con ventanas de 1M tokens es incierto.
- Requiere una version de mlx-lm con el pull request #2141; una instalacion estandar de mlx-lm no cargara la arquitectura `qwen4_moe` hasta que se fusione.
- El requisito de memoria (~60 GB) excluye GPUs de consumo y limita el despliegue a equipos de gama alta.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- Licencia Apache-2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de post-entrenamiento (Arete data y Propaganda_Eval de Nous Research) antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Qwen4-35B-A3B (modelo original): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos BF16 completos: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Variante GGUF (BF16 a 1-bit): https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF
- Variante MLX 4-bit mix: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX
- Variante NPU Q4_0: https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU
- Pull request de mlx-lm con soporte qwen4_moe: https://github.com/ml-explore/mlx-lm/pull/2141
- Digests de pesos (SHA256SUMS): https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit/blob/main/SHA256SUMS
