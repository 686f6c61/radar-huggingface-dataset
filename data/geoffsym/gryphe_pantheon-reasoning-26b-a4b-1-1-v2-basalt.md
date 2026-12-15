# geoffsym/Gryphe_Pantheon-Reasoning-26B-A4B-1.1-V2-basalt

## Resumen

`geoffsym/Gryphe_Pantheon-Reasoning-26B-A4B-1.1-V2-basalt` es un empaquetado cuantizado en formato Basalt del modelo `Gryphe/Pantheon-Reasoning-26B-A4B-1.1-V2`, un fine-tune de `google/gemma-4-26B-A4B-it`. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 26B parametros totales y 4B activos por token, con capacidad multimodal de entrada imagen-texto y una ventana de contexto de 262.144 tokens.

El pack aplica una receta de cuantizacion mixta: expertos enrutados en NVFP4, atencion/MLP/cabeza en FP8 y torre de vision en BF16, acompanado de un modelo drafter (`google/gemma-4-26B-A4B-it-assistant`) para decodificacion especulativa. El resultado ocupa 17,16 GiB en disco, lo que permite ejecutar un modelo de 26B con contexto de 256K en una GPU consumer de 16 GB (RTX 5060 Ti) gracias a la combinacion de cuantizacion agresiva y offload a RAM.

Su relevancia radica en que demuestra que modelos MoE multimodales de gran contexto pueden servirse en hardware de gama media-alta con el motor Basalt, aun cuando este exige NVIDIA Blackwell (`sm_120`) y una version concreta del runtime (0.6.0+). Es un artefacto muy especializado, orientado a usuarios del ecosistema Basalt mas que a un publico general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre base Gemma 4, multimodal imagen-texto |
| Parametros totales | 26B |
| Parametros activos | 4B (denominacion A4B) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 (atencion, MLP, cabeza), BF16 (torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt); tamano 17,16 GiB / 18.425.224.900 bytes |

## Arquitectura y entrenamiento

El modelo subyacente es un fine-tune de `google/gemma-4-26B-A4B-it`, por lo que hereda la arquitectura MoE de Gemma 4 con 26B parametros totales y 4B activos por token. El pack Basalt aplica cuantizacion diferenciada por componente: los expertos enrutados (la mayor parte del peso) se almacenan en NVFP4, mientras que atencion, capas MLP y cabeza de salida usan FP8 y la torre de vision permanece en BF16. Ademas, se integra un drafter derivado de `google/gemma-4-26B-A4B-it-assistant` para decodificacion especulativa, lo que explica la aceleracion en decode.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el fine-tune de Gryphe empleo RLHF, DPO u otras tecnicas de alineamiento. Tampoco se detallan innovaciones especificas de atencion o enrutamiento mas alla de lo implicito en la arquitectura Gemma 4 MoE. El proceso de conversion se realiza con `tools/convert/convert.py` de Basalt (`0.7.3.573.gaaec0942c`), pasando el checkpoint original, el drafter y un nombre de pack.

## Capacidades

- Generacion de texto y razonamiento en modo "reasoning" (el nombre del modelo lo indica; la model card no detalla si usa etiquetas think).
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`, torre de vision en BF16).
- Ventana de contexto de 262.144 tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Decodificacion especulativa via drafter `gemma-4-26B-A4B-it-assistant` (47,9% de aceptacion de draft en la medicion publicada).
- No se documenta explicitamente soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de documentos extensos: con 256K de contexto, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada sin necesidad de troceado, util para resumen y extraccion estructurada.
- Procesamiento de documentos con imagenes: al ser `image-text-to-text`, permite extraer informacion de facturas, formularios escaneados o capturas combinando texto e imagen en la misma ventana.
- Razonamiento asistido en local: el modo reasoning y el tamano activo de 4B lo hacen viable para tareas de analisis paso a paso en una estacion de trabajo con RTX 5060 Ti 16 GB, sin depender de la nube.
- Servicio de chat de contexto largo: con prefill de ~1691 t/s y decode de ~103,5 t/s medidos, es adecuado para asistentes conversacionales que mantienen historiales muy largos.
- Prototipado de aplicaciones multimodales sobre Basalt: para desarrolladores que quieran experimentar con el motor Basalt y el formato `.basalt` en tareas de vision-lenguaje.
- Evaluacion de tecnicas de cuantizacion mixta: como referencia practica de como NVFP4 en expertos + FP8 en atencion permite servir un MoE de 26B en 16 GB de VRAM con offload a RAM.
- Despliegue en entornos con restricciones de VRAM: la combinacion de cuantizacion y offload (11,41 GiB VRAM + 11,06 GiB RAM) permite ejecutar el modelo en hardware consumer de gama media-alta.

## Benchmarks y rendimiento

La model card solo publica mediciones de rendimiento del propio pack en una RTX 5060 Ti 16 GB (64 GB DDR4, headless) con Basalt `0.7.3.573.gaaec0942c`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion de draft | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp16 | 2.048 | 1691,1 | 103,5 | 47,9% | 11,41 | 11,06 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 11,41 GiB en la configuracion medida (contexto 256K, KV en fp16, vision dinamica, reserva de 1024 MiB).
- RAM estimada: 11,06 GiB adicionales por offload en la misma configuracion.
- GPU recomendadas: NVIDIA Blackwell (`sm_120`) por requisito del motor Basalt; la medicion oficial se hizo en RTX 5060 Ti 16 GB. No se garantiza soporte en arquitecturas anteriores.
- Cabe en GPU consumer: si, en RTX 5060 Ti 16 GB (y presumiblemente en otras Blackwell con >=16 GB), siempre que se disponga de RAM suficiente para el offload.
- Opciones de despliegue: exclusivamente Basalt (0.6.0+), mediante `basalt-inference serve`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Latencia y throughput: prefill 1691,1 t/s y decode 103,5 t/s con contexto 262.144 y profundidad de prompt 2.048 en RTX 5060 Ti 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| `geoffsym/Gryphe_Pantheon-Reasoning-26B-A4B-1.1-V2-basalt` | 26B totales, 4B activos (MoE) | 262.144 | Apache 2.0 | `.basalt`, solo motor Basalt (Blackwell) |
| `Gryphe/Pantheon-Reasoning-26B-A4B-1.1-V2` (base del pack) | 26B totales, 4B activos (MoE) | no disponible en la info | Apache 2.0 | Pesos originales (formato no detallado) |
| `google/gemma-4-26B-A4B-it` (modelo origen) | 26B totales, 4B activos (MoE) | no disponible en la info | Apache 2.0 | Pesos originales (formato no detallado) |
| `jesdga/Gemma-4-Basalt` (misma receta) | 26B totales, 4B activos (MoE) | no disponible en la info | Apache 2.0 | `.basalt` |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere Basalt 0.6.0+ y GPU NVIDIA Blackwell (`sm_120`); no es portable a otros motores de inferencia ni a GPUs no Blackwell.
- El formato `.basalt` es propietario del motor Basalt, lo que limita la interoperabilidad con vLLM, llama.cpp, Ollama o TGI.
- El pack depende de un drafter externo (`google/gemma-4-26B-A4B-it-assistant`) para la decodificacion especulativa; sin el, el rendimiento de decode puede degradarse.
- La cuantizacion NVFP4/FP8 puede introducir perdida de precision frente al modelo original en tareas sensibles (matematicas, codigo, vision fina); no se publican evaluaciones de calidad que lo cuantifiquen.
- Riesgo de alucinacion: no documentado en la model card, pero inherente a modelos de lenguaje; el modo reasoning no elimina este riesgo.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el fine-tune tambien son Apache 2.0 segun la card; conviene verificar terminos de Gemma 4 en la ficha original de Google.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria.
- El contexto maximo de 262.144 tokens exige KV en fp16 y offload a RAM; con contextos mas cortos el consumo de VRAM baja, pero no se publican mediciones para esos casos.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/Gryphe_Pantheon-Reasoning-26B-A4B-1.1-V2-basalt
- Modelo base: https://huggingface.co/Gryphe/Pantheon-Reasoning-26B-A4B-1.1-V2
- Modelo origen: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Receta de referencia: https://huggingface.co/jesdga/Gemma-4-Basalt
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Documentacion de Gemma 4 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
