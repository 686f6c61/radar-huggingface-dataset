# geoffsym/huihui-ai_Huihui-Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-abliterated-v2-basalt

## Resumen

Huihui Swift 1.5 Qwen3.8 Flash Next GSQ-RCO Abliterated v2 es un empaquetado en formato Basalt de un modelo multimodal de tipo mixto de expertos (MoE) derivado de Qwen/Qwen3.8-Flash-Next, pasado por una cuantizacion GGUF IQ3_S del proyecto Swift-1.5 y por el proceso de abliteracion de huihui-ai. El resultado se publica como un unico fichero `.basalt` de 81,74 GiB que integra los pesos cuantizados junto con el proyector de vision, el tokenizer y el drafter MTP (multi-token prediction) copiados de jesdga/Qwen3.8-Flash-Next-Basalt.

El modelo resuelve la necesidad de ejecutar un modelo MoE multimodal de gran contexto (hasta 262.144 tokens) en hardware de consumo con 16 GB de VRAM, a cambio de comprimir los pesos a IQ3_S y de delegar la parte no cuantizada (vision, tokenizer, drafter) en secciones importadas de otro pack. Es relevante ahora porque demuestra que un pipeline de cuantizacion agresiva mas decodificacion especulativa permite sostener 48 tokens por segundo en decodificacion con contexto de 256K sobre una RTX 5060 Ti, algo impensable con los pesos en precision completa.

El autor del empaquetado es geoffsym; la cuantizacion original la firma ukisai, la abliteracion huihui-ai y el modelo base Qwen. La licencia efectiva es Swift Open License v1.0, con la Qwen Community License 1.0 subyacente en el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con drafter MTP para decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (segun configuracion de ejemplo del autor) |
| Tipos de cuantizacion | IQ3_S (GGUF de origen), empaquetado en formato Basalt; KV cache en int8 |
| Idiomas soportados | no disponible |
| Licencia | Swift Open License v1.0 (modelo base bajo Qwen Community License 1.0) |
| Formato de pesos | Basalt (pack `.basalt` de 81,74 GiB, SHA-256 `c3c3b3c774a58a6d7481043994fe877ae66783962657712da9c551854abd7ca7`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con capacidad de vision, heredada de Qwen3.8-Flash-Next. El pack Basalt no reentrena el modelo: parte de los GGUF `Swift-Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-00001-of-00002.gguf` y `-00002-of-00002.gguf` (cuantizacion IQ3_S de ukisai) y les injerta las secciones de proyector de vision, tokenizer y drafter MTP de jesdga/Qwen3.8-Flash-Next-Basalt mediante la opcion `--sections-from` de la herramienta de conversion. El drafter MTP habilita decodificacion especulativa, que el autor reporta con una tasa de aceptacion del 65,8 % en su benchmark.

El proceso de abliteracion de huihui-ai modifica los pesos para eliminar direcciones de rechazo, lo que afecta al comportamiento del modelo frente a peticiones sensibles. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que esa informacion corresponde al modelo base y no se incluye en la model card de este empaquetado.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text), con entrada de imagenes y texto.
- Contexto muy largo de hasta 262.144 tokens, adecuado para documentos extensos o conversaciones prolongadas.
- Decodificacion especulativa mediante drafter MTP, con aceptacion reportada del 65,8 %.
- Cuantizacion IQ3_S con KV cache en int8 para reducir huella de memoria.
- Vision dinamica (`--vision dynamic`) para gestionar el proyector visual segun la carga.
- Comportamiento abliterado: menor tendencia a rechazar peticiones, lo que puede afectar a la seguridad del contenido generado.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos largos con imagenes: el modelo acepta hasta 262.144 tokens de contexto y entrada visual, por lo que puede analizar informes extensos con graficos y tablas en una sola pasada.
- Asistente multimodal en local: con 13,91 GiB de VRAM en el benchmark del autor, cabe en una GPU de 16 GB como la RTX 5060 Ti y permite desplegar un asistente de vision y texto sin depender de la nube.
- Extraccion de informacion de capturas y PDF escaneados: la combinacion de proyector de vision y contexto largo permite pasar varias paginas y pedir resumenes o campos estructurados.
- Analisis de codigo y documentacion tecnica: el contexto de 256K permite cargar repositorios o manuales completos para responder preguntas sobre ellos.
- Generacion de contenido sin filtros restrictivos: al estar abliterado, encaja en escenarios creativos o de investigacion donde los rechazos del modelo base son un obstaculo, siempre que se asuma el riesgo de seguridad.
- Evaluacion de cuantizaciones y motores de inferencia: el pack sirve como banco de pruebas para medir el impacto de IQ3_S y del drafter MTP en calidad y velocidad frente a los pesos originales.

## Benchmarks y rendimiento

El autor publica un unico benchmark de rendimiento medido en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt `0.8.0.230.g8d3b9c4b4`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion de draft | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | int8 | 2.048 | 492,8 | 48,0 | 65,8 % | 13,91 | 52,73 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13,91 GiB segun el benchmark del autor con contexto de 262.144, KV int8 y `--vision dynamic`, mas una reserva de 1.024 MiB configurada con `--vram-reserve-mib`.
- RAM del sistema: 52,73 GiB en el benchmark, por lo que se recomienda al menos 64 GB de RAM.
- GPU recomendadas: el autor exige NVIDIA Blackwell (`sm_120`) con Basalt 0.6.0 o superior; su prueba se hizo en una RTX 5060 Ti de 16 GB.
- Cabe en GPU de consumo con 16 GB de VRAM (RTX 5060 Ti, RTX 4060 Ti 16 GB, RTX 5070 Ti y similares) siempre que se cumpla el requisito de arquitectura Blackwell del motor.
- Opciones de despliegue: exclusivamente Basalt (`basalt-inference serve`), version 0.6.0+ para ejecutar y 0.8.0.230.g8d3b9c4b4 para construir el pack. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 492,8 t/s y decode de 48,0 t/s a 262.144 tokens de contexto en el hardware citado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui Swift 1.5 Qwen3.8 Flash Next GSQ-RCO Abliterated v2 (este) | no disponible (MoE) | 262.144 | Basalt (IQ3_S) | Swift Open License v1.0 | Hugging Face, 0 descargas |
| huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF | no disponible (MoE) | no disponible | GGUF | no disponible | Hugging Face (modelo base del pack) |
| ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF | no disponible (MoE) | no disponible | GGUF (IQ3_S) | no disponible | Hugging Face (cuantizacion de origen) |
| Qwen/Qwen3.8-Flash-Next | no disponible (MoE) | no disponible | no disponible | Qwen Community License 1.0 | Hugging Face (modelo original) |

No se dispone de datos de parametros, contexto ni benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y procedencia.

## Limitaciones y advertencias

- La cuantizacion IQ3_S es agresiva y puede degradar la calidad respecto a los pesos originales, especialmente en tareas de razonamiento o codigo.
- El modelo esta abliterado: se han eliminado mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino o inapropiado y complica su uso en produccion con requisitos de seguridad.
- Requiere hardware NVIDIA Blackwell (`sm_120`) y Basalt 0.6.0+, lo que excluye GPUs anteriores y otros motores de inferencia.
- El pack depende de secciones (vision, tokenizer, drafter) copiadas de otro repositorio; cambios en ese repositorio o en la version de Basalt pueden romper la compatibilidad.
- El tamaño del fichero (81,74 GiB) y el consumo de RAM (52,73 GiB) exigen maquinas con al menos 64 GB de memoria del sistema.
- La licencia Swift Open License v1.0 es "other" y convive con la Qwen Community License 1.0 del modelo base; conviene revisar ambas antes de un uso comercial.
- No se dispone de informacion sobre idiomas soportados ni sobre sesgos conocidos.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria del empaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/huihui-ai_Huihui-Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-abliterated-v2-basalt
- Modelo base GGUF: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF
- Cuantizacion de origen: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Pack Basalt de referencia: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen3.8 Flash Next: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen38-flash-next.md
