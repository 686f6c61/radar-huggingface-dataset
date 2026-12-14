# Jundot/GLM-5.3-Flash-oQ4h-mtp

## Resumen

GLM-5.3-Flash-oQ4h-mtp es una cuantizacion de precision mixta en formato oQh del modelo zai-org/GLM-5.3-Flash, el primer modelo nativamente multimodal de la serie GLM-5. El checkpoint lo publica Jundot (autor de la herramienta oQ/omlx) y esta empaquetado para la libreria MLX de Apple, de modo que solo se puede cargar con oMLX 0.8.0 o posterior con soporte oQh. El modelo base es un transformer disperso de tipo MoE con 320B parametros totales y 18B activos, que combina atencion dispersa y lineal con Manifold-Constrained Hyper-Connections, e incluye encoder de vision y cabeza de prediccion multi-token (MTP).

El checkpoint ocupa 173,461 GiB (186,252 GB) y aplica una media efectiva de 4,637 bits por peso en el conjunto completo (4,617 en el backbone de lenguaje). La cuantizacion oQh rota los pesos de los expertos con una transformada de Hadamard antes de cuantizar, lo que reduce el numero de escalas necesarias y permite invertir el espacio ahorrado en mas bits en las partes mas sensibles. Segun la model card, a nivel oQ4 el checkpoint mantiene la divergencia KL respecto al modelo FP8 original en FLORES+ y Aya y la reduce un 16% en codigo Python.

Es relevante para quienes trabajan con MLX en hardware Apple y necesitan ejecutar un modelo multimodal de gran escala con calidad cercana al original FP8 a un coste de almacenamiento de aproximadamente 4,6 bits por peso. La licencia MIT del modelo base se mantiene en esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atencion dispersa y lineal, Manifold-Constrained Hyper-Connections, encoder de vision y cabeza MTP |
| Parametros totales | 321,323B en el checkpoint (320B en el modelo base) |
| Parametros activos | 18B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh 4-bit grupo 128, oQh 5-bit grupo 128, affine 8-bit grupo 64, affine 4-bit grupo 64, BF16, FP32 (media efectiva 4,637 bits/peso) |
| Idiomas soportados | no disponible (la model card menciona prompts de evaluacion en 7 idiomas, sin listarlos) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato oQh para MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 320B parametros totales y 18B activos que combina atencion dispersa y lineal con Manifold-Constrained Hyper-Connections. Incorpora tres componentes diferenciados: backbone de lenguaje (313,327B parametros logicos), encoder de vision (0,564B) y cabeza de prediccion multi-token (7,433B). La cabeza MTP permite decodificacion especulativa sobre multiples tokens, lo que en teoria mejora el throughput de generacion.

El checkpoint cuantizado distribuye los bits de forma no uniforme: el 71,427% de los pesos logicos (229,512B) usa oQh 4-bit con grupo 128 a 4,25 bits efectivos; el 23,308% (74,893B) usa oQh 5-bit a 5,25 bits efectivos; un 2,793% (8,976B) queda en affine 8-bit grupo 64; un 2,256% (7,248B) en affine 4-bit grupo 64; y una fraccion residual en BF16 (0,189%) y FP32 (0,027%). Atencion, expertos compartidos, embedding de tokens y cabeza de salida se mantienen en 8-bit affine; los expertos enrutados de la cabeza MTP en 4-bit affine; el encoder de vision en BF16. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en el pipeline image-text-to-text.
- Procesamiento de imagenes mediante el encoder de vision integrado (0,564B parametros).
- Razonamiento multimodal: al ser nativamente multimodal, acepta entradas de imagen y texto combinadas.
- Decodificacion especulativa mediante la cabeza MTP, orientada a acelerar la generacion.
- Capacidades de codigo: la model card reporta evaluacion de divergencia KL sobre codigo Python.
- Cobertura multilingue parcial: se evalua con prompts en 7 idiomas (FLORES+ y Aya), aunque no se detalla la lista.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia multimodal en local sobre Apple Silicon: el checkpoint esta pensado para oMLX 0.8.0 o superior, lo que permite ejecutar un modelo de 320B totales y 18B activos en equipos Apple con memoria unificada suficiente, sin depender de GPUs dedicadas.
- Analisis de documentos con imagenes: al combinar encoder de vision y backbone de lenguaje, se puede usar para extraer y razonar sobre capturas, diagramas o paginas escaneadas junto a texto de contexto.
- Generacion y revision de codigo Python: la cuantizacion mantiene una divergencia KL de 0,057 en codigo (frente a 0,068 de oQe), lo que la hace adecuada para tareas de autocompletado y revision en entornos de desarrollo locales.
- Traduccion y tareas multilingues: los resultados de FLORES+ (KL 0,070) y Aya (KL 0,25) sugieren un comportamiento cercano al modelo FP8 en prompts multilingues, util para traduccion asistida y clasificacion de texto en varios idiomas.
- Investigacion sobre cuantizacion: el checkpoint sirve como referencia practica para estudiar el efecto de la rotacion Hadamard y la asignacion no uniforme de bits en modelos MoE multimodales, comparando niveles oQ2, oQ3 y oQ4.
- Prototipado de agentes multimodales en local: la cabeza MTP y el soporte de MLX permiten experimentar con decodificacion especulativa en flujos que combinen imagen y texto, aunque la integracion con frameworks de agentes no esta documentada.
- Despliegue en estaciones de trabajo con memoria unificada: los 173,461 GiB del checkpoint exigen equipos con RAM unificada muy alta; encaja en escenarios de laboratorio o desarrollo interno mas que en produccion de baja latencia.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Solo reporta divergencia KL respecto al modelo FP8 original, comparando oQe y oQh al mismo tamano:

| Nivel | Tamano | FLORES+ KL (oQe -> oQh) | Aya KL (oQe -> oQh) | Codigo KL (oQe -> oQh) |
|---|---|---|---|---|
| oQ2 | 98,6 GiB | 0,34 -> 0,24 (-28%) | 0,80 -> 0,69 (-14%) | 0,25 -> 0,19 (-24%) |
| oQ3 | 134,1 GiB | 0,13 -> 0,11 (-15%) | 0,41 -> 0,37 (-10%) | 0,10 -> 0,11 (+5%) |
| oQ4 | 169,4 GiB | 0,069 -> 0,070 (+2%) | 0,25 -> 0,25 (-1%) | 0,068 -> 0,057 (-16%) |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el checkpoint completo ocupa 173,461 GiB (186,252 GB), por lo que requiere un equipo con al menos esa cantidad de memoria disponible para cargarlo entero.
- GPU dedicadas: no aplica de forma directa, ya que el formato oQh esta disenado para MLX y oMLX; no se documenta soporte en CUDA.
- Cabe en GPU de consumo: no. Los 173,461 GiB superan con amplio margen la memoria de cualquier GPU de consumo actual (RTX 4090 con 24 GB, por ejemplo).
- Hardware Apple: necesario un Mac con memoria unificada igual o superior al tamano del checkpoint; no se especifican modelos concretos en la model card.
- Opciones de despliegue: exclusivamente oMLX 0.8.0 o posterior con soporte oQh. Las versiones anteriores de oMLX no pueden cargarlo. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La cabeza MTP esta pensada para decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-oQ4h-mtp (este) | 321,323B / 18B | no disponible | oQh 4-bit mixto (4,637 bits/peso) | MIT | MLX / oMLX 0.8.0+ |
| zai-org/GLM-5.3-Flash (base) | 320B / 18B | no disponible | FP8 original | MIT | MLX y otros motores compatibles |
| Variantes oQe del mismo modelo base | 320B / 18B | no disponible | oQ2, oQ3, oQ4 estandar MLX | MIT | Cualquier motor MLX compatible |

No se dispone de datos de benchmarks estandar para comparar el rendimiento frente a alternativas de otros fabricantes; la unica comparacion publicada es la divergencia KL frente a oQe y frente al modelo FP8 original.

## Limitaciones y advertencias

- Requiere oMLX 0.8.0 o posterior con soporte oQh; las versiones anteriores no pueden cargar el checkpoint.
- La model card advierte de que es una cuantizacion legacy (oQh v1) y que sera actualizada al formato oQh trellis (oQh v2), lo que puede implicar cambios futuros en el repositorio.
- El tamano de 173,461 GiB limita su uso a equipos con memoria unificada muy alta; no es desplegable en GPU de consumo ni en servidores convencionales sin ese volumen de memoria.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto o idioma en la informacion disponible.
- La lista de idiomas soportados no esta publicada; solo se sabe que la evaluacion usa prompts en 7 idiomas sin especificarlos.
- No hay datos sobre soporte de tool calling, function calling ni comportamiento agentico, lo que impide garantizar su uso en pipelines de agentes.
- No se publican benchmarks estandar, por lo que la evaluacion de calidad se limita a la divergencia KL frente al modelo FP8.
- La licencia MIT se hereda del modelo base; conviene revisar el archivo LICENSE del repositorio para confirmar terminos de uso comercial.
- Al ser una cuantizacion de 4,6 bits por peso, existe una perdida de calidad respecto al modelo original, cuantificada en la tabla de divergencia KL pero no en tareas concretas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jundot/GLM-5.3-Flash-oQ4h-mtp
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Herramienta oQ / omlx: https://github.com/jundot/omlx
- Pull request del formato oQh: https://github.com/jundot/omlx/pull/5317
