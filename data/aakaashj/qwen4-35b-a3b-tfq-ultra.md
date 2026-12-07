# aakaashj/Qwen4-35B-A3B-TFQ-Ultra

## Resumen
Qwen4-35B-A3B-TFQ-Ultra es una cuantizacion del modelo base Qwen/Qwen4-35B-A3B publicada por el usuario aakaashj. Se trata de un checkpoint de 47,07 GB que aplica el esquema TFQ Ultra (TensorFold Quantization) a 4,5 bits por peso en las capas de expertos enrutados, manteniendo el codificador de vision, los pesos MTP y el resto de tensores en su precision original (BF16). El modelo base es un MoE de Qwen con 35B de parametros nominales y 3B activos por token, aunque el checkpoint cuantizado declara 24.611.007.124 parametros reales en safetensors.

La relevancia de esta publicacion es practica: reduce el peso del modelo para permitir inferencia en dispositivos unicos (DGX Spark con CUDA, Apple M5 Max con Metal) mediante el runtime TensorFold, e incluye ocho ficheros FP8 de n-gramas (20,48 GB) preparados para lookup sobre SSD. No es un modelo nuevo ni un fine-tune de capacidades, sino una distribucion cuantizada orientada a despliegue.

La ficha se basa exclusivamente en la informacion disponible en Hugging Face y en la model card; los datos de entrenamiento, benchmarks y composicion del dataset del modelo base no se detallan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con codificador de vision y pesos MTP |
| Parametros totales | 24.611.007.124 (safetensors del checkpoint cuantizado); base nominal 35B-A3B |
| Parametros activos | 3B (segun denominacion del modelo base) |
| Longitud de contexto | 1.048.576 tokens (configurado en el ejemplo de servicio de la model card) |
| Tipos de cuantizacion | TFQ Ultra a 4,5 bits por peso en expertos enrutados; vision encoder, MTP y otros tensores en BF16; n-gramas en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards TFP5 para expertos, 128 partes de n-gramas) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE): 35B de parametros totales con 3B activos por token. Esta publicacion no entrena el modelo; parte del checkpoint BF16 de Qwen y aplica cuantizacion TFQ Ultra (version TFQ 4.2.0) con un adaptador de layout de expertos especifico para Qwen4. Se cuantizaron las 40 capas de expertos enrutados a 4,5 bits por peso, mientras que el codificador de vision, los pesos MTP y el resto de tensores conservan la precision de origen. El checkpoint incluye ademas ocho ficheros FP8 de n-gramas que cubren 128 partes de tabla, disenados para lookup sobre SSD.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La innovacion tecnica destacable de esta distribucion es el esquema de cuantizacion selectiva (solo expertos enrutados) combinado con n-gramas FP8 externos y un runtime nativo (TensorFold) que soporta contexto de hasta 1.048.576 tokens en un solo dispositivo.

## Capacidades
- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de vision mediante el codificador de vision, que se mantiene en BF16.
- Soporte de contexto largo: la model card reporta configuracion de 1.048.576 tokens para un stream.
- Inferencia con decodificacion asistida por n-gramas FP8 almacenados en SSD.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling y comportamiento agente: no disponibles en la informacion proporcionada.

## Casos de uso
- Despliegue en estacion de trabajo unica: el checkpoint de 47,07 GB y el runtime TensorFold permiten servir el modelo en un DGX Spark o un Apple M5 Max sin cluster multi-GPU, adecuado para prototipado y demos internas.
- Procesamiento de documentos largos: con contexto configurado de 1.048.576 tokens, se puede ingerir documentacion extensa, expedientes o bases de codigo en una sola pasada para tareas de resumen y extraccion.
- Analisis de imagenes y texto combinados: el codificador de vision en BF16 permite tareas multimodales como descripcion de imagenes o extraccion de datos de capturas y PDFs escaneados.
- Asistente de codigo en local: al ejecutarse en hardware de escritorio, sirve para autocompletado y explicacion de codigo sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Investigacion sobre cuantizacion: el checkpoint es un caso de estudio reproducible de TFQ Ultra a 4,5 bits en expertos enrutados, con verificacion de checksums y comparacion byte-exacta entre CUDA y CPU reportada por el autor.
- Evaluacion de runtimes alternativos: permite comparar TensorFold frente a vLLM o llama.cpp en terminos de latencia y calidad con el mismo modelo base.
- Servicio de chat con contexto largo en una sola GPU: el ejemplo de la model card (`tensorfold-native serve` con `--parallel 1`) sirve como punto de partida para un endpoint HTTP interno.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta verificaciones tecnicas: checksum correcto en los 40 shards TFP5 de expertos, validacion de cabecera y tamano en las 128 partes de n-gramas, y lectura posicional en SSD con coincidencia byte-exacta entre CUDA y el decodificador de referencia en CPU sobre 4.096 filas muestreadas. No hay datos de MMLU, HumanEval, GSM8K ni latencia o throughput medidos.

## Requisitos de hardware
- VRAM estimada: el checkpoint ocupa 47,07 GB en disco; en inferencia se necesita espacio para pesos cuantizados (expertos a 4,5 bits), tensores BF16 (vision, MTP) y cache KV para el contexto configurado. No se dispone de cifra oficial de VRAM.
- GPU recomendadas: NVIDIA DGX Spark (CUDA nativo) y Apple M5 Max (Metal nativo), segun los PR de TensorFold referenciados. Otras GPU no estan validadas en la informacion disponible.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU consumer; el runtime TensorFold solo documenta los dos dispositivos anteriores.
- Opciones de despliegue: TensorFold nativo (`tensorfold-native serve`), compilado desde los PR #6286 (CUDA) y #6287 (Metal). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: se requieren 20,48 GB adicionales para los n-gramas FP8, con SSD recomendado para el lookup.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TFQ-Ultra | 24,6B reales (35B-A3B nominal) | 1.048.576 tokens configurados | TFQ Ultra 4,5 bits en expertos | Apache 2.0 | Hugging Face, runtime TensorFold |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion a 4,5 bits en expertos enrutados puede degradar la calidad frente al checkpoint BF16 original; no se han publicado evaluaciones que cuantifiquen esa perdida.
- El runtime necesario (TensorFold) solo esta disponible a traves de pull requests en borrador, no en una version estable; el soporte de plataformas es limitado a DGX Spark y Apple M5 Max.
- El contexto de 1.048.576 tokens se reporta como configuracion de un unico stream; el rendimiento real con contextos tan largos no esta medido.
- Los n-gramas FP8 dependen de lectura sobre SSD, lo que puede introducir latencia variable segun el almacenamiento.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base ni de la version cuantizada.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera del ingles sin evaluacion propia.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones del modelo base Qwen y del runtime TensorFold, que se distribuye por separado.
- El autor es un particular (aakaashj), no el equipo de Qwen; la verificacion de integridad la reporta el propio autor, no un tercero independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/aakaashj/Qwen4-35B-A3B-TFQ-Ultra
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Repositorio TFQ (version 4.2.0): https://github.com/ashhart/TFQ/tree/4acdaa3a31450e6df10d6bf7dcb519b380fb99b4
- TensorFold PR #6286 (NVIDIA DGX Spark, CUDA): https://github.com/ashhart/TensorFold/pull/6286
- TensorFold PR #6287 (Apple M5 Max, Metal): https://github.com/ashhart/TensorFold/pull/6287
