# geoffsym/OpenUncensored_Qwen4-35B-A3B-Uncensored-basalt

## Resumen

OpenUncensored_Qwen4-35B-A3B-Uncensored-basalt es un empaquetado en formato Basalt del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, un fine-tune sin censura del Qwen4-35B-A3B de Alibaba. Lo publica el usuario geoffsym y sigue la misma receta de cuantizacion que el pack de referencia jesdga/Qwen4-35B-A3B-Basalt. No es un modelo nuevo entrenado desde cero, sino un artefacto de despliegue optimizado para el motor de inferencia Basalt.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que explica el sufijo A3B. Incorpora torre de vision, por lo que su pipeline es image-text-to-text. El pack aplica cuantizacion NVFP4 a los expertos enrutados, int8 a las proyecciones densas y a la cabeza de salida, FP8 a las hiperconexiones y una tabla n-gram en IQ4_NL, manteniendo la torre de vision en BF16.

Su relevancia es doble: por un lado ofrece un modelo multimodal sin censura con licencia Apache 2.0 y contexto declarado de hasta 1.048.576 tokens; por otro, exige el motor Basalt 0.7.0 o superior y hardware NVIDIA Blackwell (sm_120), lo que restringe seriamente su portabilidad frente a formatos como GGUF o safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con torre de vision |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | Hasta 1.048.576 tokens (configuracion de ejemplo del autor) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (proyecciones densas y cabeza), FP8 (hiperconexiones), IQ4_NL (tabla n-gram), BF16 (torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .basalt (formato propio del motor Basalt) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso equivalente. Incluye una torre de vision que habilita entrada de imagen y texto. El fine-tune OpenUncensored modifica el comportamiento de rechazo del modelo original; no se dispone de detalles sobre el dataset, el numero de tokens ni si se aplico RLHF o DPO en ese proceso.

El pack Basalt introduce varias innovaciones de despliegue: cuantizacion NVFP4 de los expertos enrutados, int8 en proyecciones densas y cabeza de salida, FP8 en hiperconexiones y una tabla n-gram IQ4_NL. Ademas integra el drafter RadixArk/Qwen4-35B-A3B-Dflash2 para decodificacion especulativa, con una tasa de aceptacion de borradores del 63-66 % segun las mediciones del autor. El pack ocupa 32,02 GiB (34.384.266.251 bytes) y requiere Basalt 0.7.0+ sobre NVIDIA Blackwell (sm_120).

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventanas de contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de vision en BF16.
- Comportamiento sin censura: el fine-tune elimina parte de los rechazos del modelo original.
- Decodificacion especulativa con drafter Dflash2, que acelera la generacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos largos con vision: el contexto de hasta 1.048.576 tokens permite ingerir manuales, informes o expedientes completos junto con imagenes asociadas, y responder preguntas sobre el conjunto sin trocear el material.
- Analisis de imagenes tecnicas: la torre de vision en BF16 admite la descripcion, extraccion de datos y comparacion de diagramas, capturas o fotografias dentro de un mismo flujo de conversacion.
- Investigacion sobre alineacion y censura: al ser un fine-tune sin censura con licencia Apache 2.0, sirve para estudiar el comportamiento de rechazo y compararlo con el modelo original en tareas controladas.
- Generacion de contenido creativo sin restricciones de filtrado: util para escritura de ficcion, guiones o material editorial donde los filtros del modelo base resultan limitantes.
- Despliegue en estaciones de trabajo Blackwell: con 14,44 GiB de VRAM y 22,59 GiB de RAM medidos a 1M de contexto, cabe en una GPU consumer de 16 GB como la RTX 5060 Ti, lo que permite prototipado local de asistentes multimodales.
- Evaluacion de motores de inferencia: el pack sirve como banco de pruebas de Basalt, la decodificacion especulativa y las cuantizaciones NVFP4/int8/FP8 en hardware sm_120.

## Benchmarks y rendimiento

Mediciones del autor sobre RTX 5060 Ti 16 GB (64 GB DDR4, headless) con Basalt 0.7.1.126.g8935b540a:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion de borrador | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp16 | 2.048 | 1758,4 | 166,1 | 66,4 % | 14,55 | 22,61 | --vision dynamic |
| 1.048.576 | int8 | 2.048 | 1716,1 | 170,7 | 63,4 % | 14,44 | 22,59 | --vision dynamic |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 14,44-14,55 GiB segun la configuracion medida por el autor, con reserva de 1.024 MiB.
- RAM del sistema: aproximadamente 22,6 GiB adicionales.
- GPU: requiere NVIDIA Blackwell (sm_120); el autor valida con RTX 5060 Ti 16 GB. Otras GPU Blackwell (RTX 5070, 5080, 5090, B100, B200) no estan verificadas en la informacion disponible.
- GPU no compatibles: arquitecturas anteriores a Blackwell (Ampere, Ada Lovelace, Hopper) no soportan sm_120 y quedan fuera del requisito declarado.
- Cabe en GPU consumer: si, al menos en RTX 5060 Ti de 16 GB con los ajustes medidos.
- Despliegue: exclusivamente mediante el motor Basalt 0.7.0+ con el comando `basalt-inference serve`; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 1.716-1.758 t/s y decode de 166-171 t/s a profundidad de prompt de 2.048 en el hardware citado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| OpenUncensored_Qwen4-35B-A3B-Uncensored-basalt | 35B totales / 3B activos | Hasta 1.048.576 | .basalt | Apache 2.0 | NVIDIA Blackwell (sm_120) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | safetensors (presumible) | Apache 2.0 | Generico |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors (presumible) | Apache 2.0 | Generico |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | no disponible | .basalt | Apache 2.0 | NVIDIA Blackwell (sm_120) |

La diferencia clave frente al modelo original y al fine-tune sin empaquetar es el formato .basalt, que reduce el peso a 32,02 GiB y habilita decodificacion especulativa, a cambio de atarse al motor Basalt y a hardware Blackwell.

## Limitaciones y advertencias

- El fine-tune sin censura elimina filtros de rechazo, lo que aumenta el riesgo de generar contenido danino, ilegal o sesgado; no es apto para despliegues publicos sin moderacion adicional.
- Riesgo de alucinacion inherente al modelo base; no hay evaluaciones de fidelidad publicadas en la informacion disponible.
- Dependencia total del motor Basalt 0.7.0+ y de GPU NVIDIA Blackwell; no hay ruta de despliegue alternativa documentada.
- Idiomas soportados no declarados; el comportamiento multilingue no esta verificado.
- Soporte de tool calling y agentes no documentado.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de censura traslada al desplegador toda la responsabilidad legal y etica sobre el contenido generado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- El contexto de 1.048.576 tokens se ha medido en prefill y decode con profundidad de prompt de solo 2.048; el rendimiento a profundidades mayores no esta reportado.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/OpenUncensored_Qwen4-35B-A3B-Uncensored-basalt
- Modelo base (fine-tune sin censura): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter de decodificacion especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
