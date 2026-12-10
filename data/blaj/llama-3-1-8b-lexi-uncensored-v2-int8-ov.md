# blaj/Llama-3.1-8B-Lexi-Uncensored-V2-int8-ov

## Resumen

Llama-3.1-8B-Lexi-Uncensored-V2-int8-ov es una conversion a formato OpenVINO IR con cuantizacion int8 del modelo Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2, un fine-tune sin censura (abliterated) de Llama 3.1 8B de Meta. El repositorio lo publica el usuario blaj y su proposito es ofrecer una variante optimizada para inferencia en hardware Intel, en concreto CPU e iGPU Arc, mediante OpenVINO y el servidor OpenVINO Model Server (OVMS).

El modelo mantiene la arquitectura original de Llama 3.1 8B: transformer decoder con 32 capas, dimension oculta de 4096 y vocabulario de 128.256 tokens. La unica intervencion respecto al modelo base es la conversion de pesos y la compresion a int8 asimetrico por canal, sin cambios en la topologia ni en el entrenamiento.

Su relevancia es acotada y muy especifica: sirve para desplegar un modelo de 8B en equipos sin GPU dedicada, como portatiles con Intel Core Ultra, a costa de un throughput moderado (11,3 tok/s en el benchmark del autor). No incorpora mejoras de capacidad respecto al modelo base; es una pieza de infraestructura de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder), 32 capas, hidden 4096, vocab 128256 |
| Parametros totales | 8B (aproximado, heredado de Llama 3.1 8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128k, pero la model card no lo confirma para esta conversion) |
| Tipos de cuantizacion | int8 asimetrico por canal (existen builds hermanos int4 y fp16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B sin modificaciones estructurales: un transformer decoder denso de 32 capas con atencion multi-cabeza, normalizacion RMSNorm y activacion SwiGLU. El modelo base Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2 es un fine-tune abliterated, es decir, se le han eliminado o atenuado las direcciones de activacion asociadas al rechazo, de modo que responde sin filtros de seguridad aprendidos. No se dispone de informacion sobre el dataset de ese fine-tune, el numero de tokens empleados ni si hubo RLHF o DPO.

La contribucion de este repositorio es puramente de conversion. El autor parte de safetensors en BF16 (4 shards) y aplica un proceso en dos etapas: primero exporta a OpenVINO IR en fp16 con `optimum-cli export openvino --task text-generation-with-past --weight-format fp16` (transformers 5.5.0, optimum-intel 2.2.0), y despues comprime los pesos con `nncf.compress_weights`. Senala explicitamente que una exportacion directa a int4 en una sola pasada agota la memoria en una maquina de 30 GB para este tamano. El modelo es stateful (expone `beam_idx`) y no incluye metadatos `hidden_states_decoder_layers`, por lo que no puede usarse como objetivo de decodificacion especulativa DFlash ni emparejarse con un draft.

## Capacidades

- Generacion de texto conversacional y continuacion de texto en ingles (idiomas no declarados en la model card).
- Respuestas sin filtrado de seguridad heredado, al ser un fine-tune abliterated.
- Razonamiento basico y generacion de codigo, heredados de Llama 3.1 8B.
- Inferencia stateful con cache KV gestionada por OpenVINO, adecuada para conversaciones multi-turno.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta conversion.
- Capacidades de agente y razonamiento multi-paso: no confirmadas para esta conversion.
- Sin vision, audio ni modo thinking: el modelo base es exclusivamente de texto.

## Casos de uso

- Despliegue en portatiles con Intel Core Ultra: el formato OpenVINO IR con int8 permite ejecutar un modelo de 8B en la iGPU Arc integrada con 30 GB de RAM, sin GPU dedicada, usando OVMS con `target_device: GPU`.
- Prototipado de chatbots sin censura en local: util para investigacion sobre comportamiento de modelos abliterated, generacion creativa sin restricciones o pruebas de robustez frente a prompts adversarios, siempre en entornos controlados.
- Servicio de generacion de texto en CPU Intel: con `PERFORMANCE_HINT: THROUGHPUT` y multiples streams, se puede montar un endpoint REST con OVMS para cargas de baja concurrencia en hardware de escritorio.
- Evaluacion comparativa de cuantizaciones: al existir builds int4, int8 y fp16 del mismo modelo, sirve para medir el compromiso entre calidad y velocidad en hardware Intel antes de elegir un formato para produccion.
- Generacion de texto por lotes en entornos con requisitos de privacidad: al ejecutarse en local sin llamadas a API externas, encaja en flujos donde los datos no pueden salir de la maquina.
- Base para experimentos de decodificacion y serving: aunque no admite pairing DFlash, se puede usar como modelo de referencia para comparar latencias de OVMS frente a otros runtimes en el mismo hardware.

## Benchmarks y rendimiento

El autor publica un unico benchmark de throughput en un equipo concreto: Intel Core Ultra 7 258V (iGPU Arc 130V/140V), 30 GB de RAM, OVMS 2026.4.0 sobre GPU, decodificacion greedy, 128 tokens nuevos maximos, media de 3 ejecuciones tras warmup.

| Build | tok/s | Relativo a int4 |
|---|---|---|
| int4 | 23,5 | 1,00x |
| int8 (este build) | 11,3 | 0,48x |
| fp16 | 6,0 | 0,26x |

El autor indica que la decodificacion en esta iGPU esta limitada por ancho de banda de memoria, por lo que el throughput escala casi exactamente con el tamano del modelo. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el repositorio ocupa 8,1 GB (7,6 GB segun la model card); en int8 se necesita espacio suficiente para pesos mas cache KV, y el autor lo ejecuta en una maquina de 30 GB de RAM compartida con la iGPU.
- GPU recomendadas: iGPU Intel Arc 130V/140V (probado); cualquier GPU Intel compatible con OpenVINO. No hay datos de rendimiento en A100, H100 ni RTX 4090 para este build.
- GPU de consumo: si cabe en iGPU integradas, cabe tambien en GPUs de consumo con suficiente memoria, pero no se aportan cifras para esas plataformas.
- Opciones de despliegue: OpenVINO Model Server (OVMS) con configuracion JSON y `graph.pbtxt` en el directorio del modelo; tambien es posible usar OpenVINO Runtime directamente desde Python. No es compatible con llama.cpp, Ollama ni vLLM, que requieren GGUF o safetensors.
- Latencia y throughput: 11,3 tok/s en el hardware de referencia con int8; 23,5 tok/s con int4 y 6,0 tok/s con fp16 en el mismo equipo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este build (int8-ov) | 8B | no disponible | OpenVINO IR int8 | llama3.1 | 11,3 tok/s en iGPU Arc; sin pairing DFlash |
| Llama-3.1-8B-Lexi-Uncensored-V2-int4-ov | 8B | no disponible | OpenVINO IR int4 | llama3.1 | 23,5 tok/s, el mas rapido y pequeno del mismo autor |
| Llama-3.1-8B-Lexi-Uncensored-V2-fp16-ov | 8B | no disponible | OpenVINO IR fp16 | llama3.1 | 6,0 tok/s, mayor fidelidad de pesos |
| Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2 | 8B | no disponible | safetensors | llama3.1 | Modelo base sin cuantizar; requiere runtime compatible con transformers |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento cognitivo frente a otros modelos de 8B.

## Limitaciones y advertencias

- Modelo sin censura: no filtra salidas y puede generar contenido ofensivo, ilegal o danino. El propio autor advierte de que hay que evaluarlo antes de desplegarlo.
- Riesgo de alucinacion inherente a un modelo de 8B, sin mitigaciones adicionales en esta conversion.
- Idiomas soportados no declarados; el modelo base esta orientado principalmente al ingles.
- Longitud de contexto no confirmada en la model card; no asumir los 128k de Llama 3.1 sin verificacion.
- Licencia Llama 3.1 Community License: impone restricciones de uso comercial, obligaciones de atribucion y politicas de uso aceptable que deben revisarse antes de produccion.
- Formato propietario de Intel: no portable a otros runtimes sin reconversion; no funciona con llama.cpp, Ollama ni vLLM.
- Sin metadatos de capas ocultas: no se puede usar como objetivo de decodificacion especulativa DFlash ni emparejar con un modelo draft.
- Throughput bajo en hardware de referencia (11,3 tok/s); no apto para cargas de alta concurrencia o baja latencia.
- Repositorio con muy poca traccion (16 descargas, 0 likes) y sin validacion comunitaria de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/blaj/Llama-3.1-8B-Lexi-Uncensored-V2-int8-ov
- Modelo base: https://huggingface.co/Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2
- Build fp16: https://huggingface.co/blaj/Llama-3.1-8B-Lexi-Uncensored-V2-fp16-ov
- Build int4: https://huggingface.co/blaj/Llama-3.1-8B-Lexi-Uncensored-V2-int4-ov
- Guia de conversion a OpenVINO IR: https://devnotes.page/posts/how-to-convert-models-to-openvino-ir/
- Perfil del autor: https://huggingface.co/blaj
