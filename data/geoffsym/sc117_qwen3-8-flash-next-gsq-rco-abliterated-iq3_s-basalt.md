# geoffsym/SC117_Qwen3.8-Flash-Next-GSQ-RCO-abliterated-IQ3_S-basalt

## Resumen

Este repositorio contiene un pack de inferencia en formato `.basalt` (v2) derivado de Qwen3.8-Flash-Next, un modelo de mezcla de expertos (MoE) con capacidad de vision y contexto largo. El artefacto lo publica el usuario geoffsym y combina tres linajes: la cuantizacion IQ3_S de ISTA-DASLab (perfil GSQ-RCO con asignacion de precision por tensor), una "abliteracion" de SC117 que trasplanta 144 tensores de escritura residual desde un GGUF sin censura, y un empaquetado final para el motor de inferencia Basalt. El resultado es un unico fichero de 81,85 GiB que incluye proyector de vision, drafter MTP para decodificacion especulativa y tokenizador.

El modelo resuelve el problema de servir un MoE grande con vision y ventana de 262.144 tokens en una GPU de consumo de 16 GB, a costa de compartir prefills con la CPU y de una cuantizacion agresiva de 3 bits. Es relevante porque demuestra la viabilidad de despliegues de contexto largo en hardware asequible, aunque el artefacto es experimental: cero descargas, cero likes y una antiguedad de publicacion muy reciente.

Conviene subrayar que no es un modelo entrenado desde cero ni una evaluacion de rechazo: la calidad de la abliteracion depende enteramente del trasplante de SC117 y la cuantizacion de 3 bits introduce perdida de fidelidad frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con vision y drafter MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (con KV en int8) |
| Tipos de cuantizacion | IQ3_S (GSQ-RCO, precision mixta por tensor); KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (pack); modelo base bajo Qwen Community License 1.0 |
| Formato de pesos | `.basalt` (formato v2, fichero unico de 81,85 GiB) |
| Modelo base | Qwen/Qwen3.8-Flash-Next |
| Linaje de cuantizacion | ISTA-DASLab GSQ-RCO -> SC117 abliterated |
| Pipeline | image-text-to-text |
| Motor de inferencia | Basalt |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con soporte multimodal de imagen y texto, segun los tags del repositorio. El pack incorpora secciones especificas para el proyector de vision y para un drafter MTP (multi-token prediction) que habilita decodificacion especulativa. El contexto de 262.144 tokens se sirve con cache KV cuantizada en int8.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. El proceso de construccion de este artefacto es puramente post-entrenamiento: cuantizacion GSQ-RCO con perfiles de asignacion por tensor, seguida de un trasplante de 144 tensores de escritura residual desde un GGUF sin censura, conservando las escalas GSQ originales. El empaquetado final se realizo el 25 de noviembre de 2026 con `tools/convert/convert.py` de Basalt, tomando las secciones de vision, MTP y tokenizador del pack oficial de Qwen3.8-Flash-Next.

## Capacidades

- Generacion de texto y razonamiento multi-paso, segun los tags `reasoning` y `long-context`.
- Procesamiento de imagen y texto de forma conjunta (pipeline `image-text-to-text`), con proyector de vision servido mediante `--vision dynamic`.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Decodificacion especulativa mediante drafter MTP, con una tasa de aceptacion medida del 76,1%.
- Comportamiento sin censura por efecto de la abliteracion (trasplante de tensores de rechazo).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Analisis de documentos extensos: el modelo puede ingerir hasta 262.144 tokens en una sola pasada, lo que permite procesar contratos, informes o bases de codigo completas sin trocear, aprovechando el KV en int8 para mantener el uso de VRAM contenido.
- Asistencia sobre capturas y diagramas: al ser image-text-to-text, puede describir interfaces, extraer texto de imagenes y razonar sobre diagramas tecnicos en el mismo contexto que el texto de acompanamiento.
- Despliegue en estacion de trabajo con GPU de consumo: con 14,04 GiB de VRAM en una RTX 5060 Ti de 16 GB y un 55% de prefill derivado a CPU, es viable montar un servidor local de inferencia sin hardware de centro de datos.
- Prototipado de agentes de contexto largo: la ventana de 256K y la decodificacion especulativa permiten mantener historiales de herramientas y observaciones extensos con latencia de decodificacion de 47,8 tok/s.
- Investigacion sobre alineacion y rechazo: al ser un artefacto abliterado, sirve para estudiar como el trasplante de tensores residuales afecta al comportamiento de rechazo, aunque sin evaluacion formal incluida.
- Generacion de codigo y razonamiento tecnico en local: el modelo base Qwen3.8-Flash-Next esta orientado a razonamiento y codigo; este pack permite probarlo en hardware modesto con cuantizacion de 3 bits.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la configuracion de serving del pack, medidos con Basalt `0.6.2.271.g695c8ab7f-1` en una RTX 5060 Ti de 16 GB el 3 de diciembre de 2026:

| Metrica | Valor |
|---|---:|
| Prefill | 457,7 tok/s |
| Decode | 47,8 tok/s |
| Aceptacion del drafter MTP | 76,1% |
| VRAM utilizada | 14,04 GiB |
| RAM del sistema | 52,55 GiB |
| Contexto servido | 262.144 tokens con KV int8 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14,04 GiB en la configuracion medida, con `--vram-reserve-mib 1024` y KV en int8.
- RAM del sistema: 52,55 GiB en la configuracion medida, con `--prefill-cpu-share 0.55` (el 55% del prefill se ejecuta en CPU).
- GPU recomendadas: RTX 5060 Ti de 16 GB (verificada); GPUs con 16 GB o mas de VRAM en general; A100 y H100 no estan documentadas para este pack pero permitirian reducir o eliminar la derivacion de prefill a CPU.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB como la RTX 5060 Ti, a costa de usar RAM del sistema para parte del prefill.
- Opciones de despliegue: exclusivamente el motor Basalt (`basalt-inference serve`); no hay pesos en safetensors, GGUF ni otros formatos en este repositorio.
- Latencia y throughput: prefill de 457,7 tok/s y decodificacion de 47,8 tok/s en la configuracion de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este pack (SC117 abliterated IQ3_S Basalt) | no disponible (MoE) | 262.144 | `.basalt` | apache-2.0 (pack) | Solo motor Basalt; vision y MTP incluidos |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | no disponible | no disponible | GGUF | no disponible | Cuantizacion GSQ-RCO sin abliterar; compatible con llama.cpp y ecosistema GGUF |
| SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF | no disponible | no disponible | GGUF | apache-2.0 | Version abliterada en GGUF, sin empaquetado Basalt ni secciones de vision/MTP |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | safetensors | Qwen Community License 1.0 | Modelo original sin cuantizar; requiere hardware de centro de datos |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion IQ3_S de 3 bits introduce perdida de fidelidad frente al modelo original; no se han publicado evaluaciones de calidad que la cuantifiquen.
- La abliteracion no ha sido evaluada formalmente: el propio autor advierte que "no es un artefacto con evaluacion de rechazo" y que su calidad depende del trasplante de SC117. Puede degradar el comportamiento en tareas que requieren rechazo seguro.
- El pack solo funciona con el motor Basalt; no es portable a llama.cpp, vLLM, Ollama ni TGI.
- La licencia del pack es apache-2.0, pero el modelo base Qwen3.8-Flash-Next sigue bajo la Qwen Community License 1.0, con las restricciones de uso comercial que esta impone. Es imprescindible revisar `LICENSE-QWEN` antes de un uso en produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; aplicable el riesgo habitual de los modelos de lenguaje, agravado por la cuantizacion agresiva.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingue concreto.
- El repositorio tiene cero descargas y cero likes, y fue publicado muy recientemente; no hay validacion independiente de su comportamiento.
- El rendimiento medido depende de la derivacion del 55% del prefill a CPU; sin esa configuracion los requisitos de VRAM y RAM cambian.
- Sesgos conocidos: no disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/geoffsym/SC117_Qwen3.8-Flash-Next-GSQ-RCO-abliterated-IQ3_S-basalt
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantizacion GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Abliteracion de SC117: https://huggingface.co/SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
