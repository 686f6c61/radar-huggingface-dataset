# expedient-ai/CTRL-35B-A3B-MLX-8bit-Preview

## Resumen

CTRL-35B-A3B es un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) desarrollado por expedient-ai, obtenido mediante post-entrenamiento de Qwen4-35B-A3B para responder preguntas sobre historia documentada a partir del registro fechado. El modelo cuenta con 35B parametros totales, 3B parametros activos por token y una ventana de contexto de 1M tokens, lo que lo situa en la categoria de modelos de contexto largo con capacidad multimodal.

Esta ficha corresponde concretamente a la variante MLX de 8 bits (CTRL-35B-A3B-MLX-8bit-Preview), una cuantizacion del checkpoint base orientada a ejecucion en Apple Silicon mediante la libreria MLX. Se trata de una preview de la epoca 1, conservada como referencia; la version de lanzamiento se publicara bajo el identificador expedient-ai/CTRL-35B-A3B.

La relevancia de esta build radica en que permite ejecutar un MoE de 35B con vision y contexto de 1M en hardware Apple Silicon con cuantizacion de 8 bits (8,56 bits por peso de media, 59,9 GB en disco), manteniendo la torre de vision en BF16. Su publicacion es reciente (diciembre de 2026) y el soporte de la arquitectura qwen4_moe en mlx-lm aun depende de un pull request abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision |
| Parametros totales | 55.964.571.376 (~35B nominales, 55,96B reales en safetensors) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 8-bit affine con group size 64; torre de vision en BF16; media de 8,56 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); repositorios companion en GGUF (BF16 a 1-bit), MLX 4-bit mix y NPU Q4_0 |
| Libreria | mlx (mlx-lm, requiere PR #2141) |
| Tamano del repo | 59,9 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

CTRL-35B-A3B emplea la arquitectura Qwen4 MoE (identificador qwen4_moe), un transformer de mezcla de expertos con 35B parametros nominales y 3B activos por token, disenado para contexto largo de hasta 1M tokens e integrando una torre de vision que permanece en BF16 tras la cuantizacion. El modelo parte de Qwen4-35B-A3B y se post-entrena para responder sobre historia documentada a partir del registro fechado; la model card menciona el uso de datos Arete y Propaganda_Eval de Nous Research entre los agradecimientos, aunque no se detalla la composicion exacta del dataset ni el numero de tokens de entrenamiento.

La innovacion tecnica mas destacable de esta build concreta es la cuantizacion: todas las capas cuantizables usan cuantizacion afin de 8 bits con group size 64, mientras que la torre de vision se mantiene en BF16, resultando en 8,56 bits por peso de media y 59,9 GB de pesos totales. La conversion se realizo con una version de mlx-lm que incluye el soporte de qwen4_moe en el pull request ml-explore/mlx-lm#2141, aun no fusionado en una release estable. No se especifican en la informacion disponible detalles sobre RLHF, DPO ni estrategias de decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento: el modelo realiza cadenas de razonamiento matematico, como demuestra la validacion con la propiedad distributiva para 17 × 23.
- Capacidad multimodal image-text-to-text: procesa imagenes junto con texto gracias a su torre de vision en BF16.
- Contexto largo: ventana de 1M tokens, adecuada para documentos extensos y registros historicos fechados.
- Modo thinking: la model card especifica parametros de muestreo distintos con thinking activado (temperatura 1.0, top-p 0.95, top-k 20) y desactivado (0.7 / 0.8 / 20).
- Especializacion en historia documentada: post-entrenado para responder preguntas sobre el registro historico fechado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Consulta de archivos historicos documentados: el modelo puede procesar grandes volumenes de registros fechados (hasta 1M tokens) y responder preguntas concretas sobre eventos, fechas y fuentes, aprovechando su post-entrenamiento especifico en historia documentada.
- Analisis de documentos historicos escaneados: al ser image-text-to-text, puede recibir imagenes de manuscritos o documentos digitalizados junto con preguntas textuales, combinando la torre de vision con el razonamiento sobre el registro.
- Investigacion academica asistida: investigadores pueden cargar corpus extensos de fuentes primarias y secundarias en una sola ventana de contexto para extraer cronologias, contrastar afirmaciones o localizar referencias cruzadas.
- Verificacion de afirmaciones historicas: el modelo puede evaluar si una afirmacion se sostiene contra el registro fechado, util en tareas de fact-checking documental o divulgacion historica.
- Ejecucion local en Apple Silicon: desarrolladores con Mac equipados con Apple Silicon pueden desplegar el modelo cuantizado a 8 bits mediante MLX para prototipado y experimentacion sin depender de infraestructura cloud, aunque con requisitos de memoria elevados (60 GB en la validacion).
- Generacion de material divulgativo: redaccion de resumenes, cronologias y explicaciones sobre periodos historicos a partir de fuentes cargadas en contexto, con el modo thinking activado para mejorar la coherencia del razonamiento.
- Procesamiento de corpus multimodales: combinacion de texto e imagenes (mapas, fotografias, facsimiles) en un mismo flujo de analisis gracias al pipeline image-text-to-text.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es cualitativa: los pesos cargaron y generaron texto en Linux con el backend CPU de MLX (MLX 0.32.5, mlx-lm desde el PR #2141); ante la pregunta "What is 17 times 23?", el modelo inicio un desarrollo correcto por propiedad distributiva antes del limite de 48 tokens de la prueba, con un pico de memoria de 60,0 GB. La velocidad en Apple Silicon y la precision en contexto largo aun no se han medido para esta build.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 60,0 GB de pico de memoria medidos en la validacion con backend CPU de MLX; el repositorio ocupa 59,9 GB en disco.
- GPU recomendadas: no se especifican en la informacion disponible; el modelo esta orientado a Apple Silicon mediante MLX, por lo que se requiere un Mac con memoria unificada suficiente (configuraciones de 64 GB o superiores son el minimo practico segun el pico medido).
- Cabe en GPU consumer: no hay datos que lo confirmen; el pico de 60 GB supera la VRAM de las RTX 4090 (24 GB) y requiere multiples GPU o memoria unificada de Apple Silicon de gama alta.
- Opciones de despliegue: mlx-lm (requiere el PR ml-explore/mlx-lm#2141 hasta su fusion); existen formatos companion en GGUF (BF16 a 1-bit) para llama.cpp y una variante NPU Q4_0.
- Latencia y throughput: no medidos para esta build; la model card indica explicitamente que la velocidad en Apple Silicon esta pendiente de medicion.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CTRL-35B-A3B (MLX 8-bit) | ~35B nominales / 3B activos | 1M | Texto + imagen | Apache-2.0 | Preview en HF, requiere PR de mlx-lm |
| Qwen4-35B-A3B (modelo base) | ~35B / 3B activos | 1M | Texto + imagen | Apache-2.0 | Publicado por Qwen |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable identificable en la informacion proporcionada es el modelo base Qwen4-35B-A3B, del que CTRL hereda arquitectura, contexto y licencia, diferenciandose por el post-entrenamiento en historia documentada y por la cuantizacion MLX de 8 bits. No se dispone de datos de benchmarks que permitan comparar rendimiento con otras alternativas.

## Limitaciones y advertencias

- Es una preview de la epoca 1: la version de lanzamiento se publicara por separado como expedient-ai/CTRL-35B-A3B, por lo que esta build puede quedar obsoleta.
- La arquitectura qwen4_moe no esta en una release estable de mlx-lm; es necesario instalar desde el pull request #2141, lo que introduce riesgo de inestabilidad y cambios de API.
- La velocidad en Apple Silicon y la precision en contexto largo no se han medido; no hay garantias de rendimiento en produccion.
- El pico de memoria medido (60 GB) limita el despliegue a equipos con memoria unificada muy alta o a configuraciones multi-GPU.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad factual, especialmente critico en un modelo orientado a historia documentada donde las afirmaciones deben sustentarse en fuentes.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento en castellano.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero al derivar de Qwen4-35B-A3B conviene verificar las condiciones del modelo base y de los datos de post-entrenamiento (Arete, Propaganda_Eval de Nous Research).
- La validacion se realizo solo con backend CPU de MLX en Linux; el comportamiento en Metal/GPU de Apple Silicon esta sin verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit-Preview
- Modelo base (BF16): https://huggingface.co/expedient-ai/CTRL-35B-A3B-Preview
- Version de lanzamiento anunciada: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Coleccion CTRL: https://huggingface.co/expedient-ai
- Variante GGUF: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF-Preview
- Variante MLX 4-bit mix: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-Preview
- Variante NPU Q4_0: https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU-Preview
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pull request de mlx-lm con soporte qwen4_moe: https://github.com/ml-explore/mlx-lm/pull/2141
- Digests de pesos: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit-Preview/blob/main/SHA256SUMS
