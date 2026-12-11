# geoffsym/sergiogmn_Qwen4-35B-A3B-Cyber-basalt

## Resumen

`sergiogmn_Qwen4-35B-A3B-Cyber-basalt` es un empaquetado (pack) en formato Basalt del modelo `sergiogmn/Qwen4-35B-A3B-Cyber`, un fine-tune orientado a ciberseguridad del Qwen4-35B-A3B de Qwen. Lo publica el usuario `geoffsym` en Hugging Face y su funcion es ofrecer una conversion cuantizada lista para el motor de inferencia Basalt, manteniendo la estructura de secciones del pack de referencia `jesdga/Qwen4-35B-A3B-Basalt`.

El modelo subyacente es un transformer de tipo Mixture of Experts (MoE) con 35B parametros totales y 3B activos por token, con capacidad multimodal image-text-to-text y una ventana de contexto que el autor declara operable hasta 1.048.576 tokens. La relevancia de este pack radica en que combina cuantizacion NVFP4 en los expertos enrutados, int8 en proyecciones densas y cabeza de salida, FP8 en hiper-conexiones y un drafter de decodificacion especulativa, todo orientado a ejecucion en GPUs NVIDIA Blackwell (sm_120).

El pack ocupa 32,02 GiB, requiere Basalt 0.7.0 o superior y esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial. Se trata, por tanto, de una distribucion de inferencia optimizada mas que de un modelo entrenado desde cero: su interes esta en el rendimiento medido (hasta 184,2 tokens/s de decodificacion) y en la precision de la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal image-text-to-text; pack Basalt con decodificacion especulativa |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | 3B (segun denominacion del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens (configuracion de servido del autor); 262.144 tokens en la prueba con KV fp16 |
| Tipos de cuantizacion | Expertos enrutados NVFP4; proyecciones densas y cabeza de salida int8; hiper-conexiones FP8; tabla n-gram IQ4_NL; torre de vision BF16; KV cache fp16 o int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt) |
| Tamano del pack | 32,02 GiB (34.384.266.231 bytes) |
| SHA-256 | `0184fc0d492586a447aafff9fc078ca7af6642726e0ac649812a573f94adae9b` |
| Motor requerido | Basalt 0.7.0+ sobre NVIDIA Blackwell (sm_120) |
| Modelo base | sergiogmn/Qwen4-35B-A3B-Cyber (fine-tune de Qwen/Qwen4-35B-A3B) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE con 35B parametros totales y 3B activos, tal como indica su nomenclatura (A3B). El pack no entrena pesos nuevos: convierte el fine-tune Cyber de `sergiogmn` al formato Basalt mediante una cadena de scripts de conversion documentada por el autor (base con tabla PLE en IQ4_NL, proyecciones densas en int8, cabeza de salida en int8, hiper-conexiones en FP8 y fusion del drafter Dflash2).

La innovacion tecnica del pack esta en la cuantizacion y en la decodificacion. Los expertos enrutados usan NVFP4, pero la calibracion oficial (`--expert-stats`) no pudo reproducirse porque exigia ejecutar los pesos en BF16 en vLLM, algo inviable en el hardware del autor; en su lugar se aplicaron escalas por minimos cuadrados, lo que anade aproximadamente 0,007 de KLD (0,4% de top-1) frente al pack calibrado, aunque sigue superando la regla NVFP4 por defecto de NVIDIA Model Optimizer. El pack incorpora ademas los pesos MTP actualizados de Qwen (publicados el 2026-12-07) y el drafter RadixArk/Qwen4-35B-A3B-Dflash2 para decodificacion especulativa, con una tasa de aceptacion de borradores del 63-65% en las pruebas. No se dispone de informacion sobre el dataset de entrenamiento del fine-tune Cyber ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general, heredados del Qwen4-35B-A3B.
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text, torre de vision en BF16).
- Especializacion en ciberseguridad por el fine-tune Cyber del modelo base.
- Decodificacion especulativa mediante drafter MTP/Dflash2, con tasa de aceptacion medida del 63,3-65,0%.
- Soporte de contexto muy largo: hasta 1.048.576 tokens en la configuracion de servido del autor.
- Vision dinamica (`--vision dynamic`) para ajustar el coste de procesamiento visual.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Analisis de seguridad asistido: el fine-tune Cyber permite revisar codigo, configuraciones y logs en busca de patrones de vulnerabilidad, con contexto suficiente para cargar repositorios o trazas completas en una sola ventana.
- Triaje de alertas SOC: con 1M de tokens de contexto se pueden pasar cadenas de eventos y correlacionar senales de multiples fuentes en una misma peticion, reduciendo el numero de llamadas al modelo.
- Procesamiento de documentacion tecnica extensa: manuales, RFCs o informes de auditoria de cientos de miles de tokens caben en contexto, lo que habilita resumenes y preguntas sobre el corpus completo.
- Analisis de capturas y diagramas: la entrada image-text-to-text permite adjuntar diagramas de red o capturas de pantalla junto a texto para tareas de interpretacion.
- Despliegue en estaciones de trabajo con GPU Blackwell: el pack esta pensado para una unica RTX 5060 Ti de 16 GB con 64 GB de RAM, lo que lo hace viable en equipos de analistas sin infraestructura de centro de datos.
- Inferencia de baja latencia en produccion: los 179-184 tokens/s de decodificacion medidos permiten respuestas interactivas en asistentes tecnicos embebidos.
- Servido con contexto largo y KV int8: util para pipelines que necesitan mantener conversaciones o sesiones de analisis muy largas sin reencodificar el contexto.

## Benchmarks y rendimiento

Rendimiento medido por el autor en una RTX 5060 Ti 16 GB (64 GB DDR4, headless) con Basalt `0.7.1.327.g516d7ade4`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion de borrador | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp16 | 2.048 | 1967,5 | 184,2 | 65,0% | 13,99 | 22,32 | `--vision dynamic` |
| 1.048.576 | int8 | 2.048 | 1961,6 | 179,5 | 63,3% | 13,99 | 22,31 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de calidad es la desviacion de calibracion: aproximadamente 0,007 de KLD (0,4% de top-1) frente al pack NVFP4 calibrado oficialmente.

## Requisitos de hardware

- VRAM estimada: 13,99 GiB medidos en las pruebas del autor, con `--vram-reserve-mib 1024`.
- RAM del sistema: 22,3 GiB medidos, necesarios porque parte de los expertos se descargan a memoria host.
- GPU compatible: exclusivamente NVIDIA Blackwell (sm_120), es decir, RTX 50xx, B100/B200 o equivalentes; no funciona en arquitecturas anteriores.
- Cabe en GPU de consumo: si, en una RTX 5060 Ti de 16 GB segun la medicion del autor; GPUs con 16 GB o mas de VRAM Blackwell son el minimo practico.
- Opciones de despliegue: motor Basalt 0.7.0+ (`basalt-inference serve`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este pack.
- Throughput medido: 1961-1967 t/s de prefill y 179-184 t/s de decodificacion en el hardware de referencia.
- Latencia: no disponible de forma explicita; puede inferirse del throughput de decodificacion en el hardware citado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| geoffsym/sergiogmn_Qwen4-35B-A3B-Cyber-basalt | 35B totales / 3B activos | Hasta 1.048.576 | `.basalt` (NVFP4/int8/FP8) | Apache 2.0 | Requiere Basalt y GPU Blackwell |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | no disponible | `.basalt` | no disponible | Pack de referencia con calibracion NVFP4 oficial; sirve de comparacion de precision |
| sergiogmn/Qwen4-35B-A3B-Cyber | 35B totales / 3B activos | no disponible | safetensors (presumible) | Apache 2.0 | Fine-tune Cyber original, sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Modelo base de Qwen |

No se dispone de datos de rendimiento de calidad para establecer comparaciones cuantitativas entre estas variantes.

## Limitaciones y advertencias

- Dependencia de hardware: solo funciona en NVIDIA Blackwell (sm_120) con Basalt 0.7.0+; no es portable a otras GPUs ni a motores de inferencia convencionales.
- Perdida de precision por calibracion: los expertos NVFP4 usan escalas por minimos cuadrados en lugar de la calibracion oficial, con unas 0,007 de KLD adicionales (0,4% de top-1).
- Formato propietario: los pesos `.basalt` no son safetensors ni GGUF, lo que limita la interoperabilidad y el ecosistema de herramientas disponible.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluacion publicada de tasas de alucinacion para el fine-tune Cyber.
- Sesgos: no disponible informacion sobre sesgos del fine-tune ni del modelo base.
- Idiomas: no se especifica la cobertura linguistica del modelo.
- Uso dual en ciberseguridad: un modelo especializado en seguridad puede emplearse tanto para defensa como para generacion de contenido ofensivo; conviene establecer controles de uso.
- Licencia: Apache 2.0 permite uso comercial, pero debe verificarse que el fine-tune Cyber y el modelo base mantienen la misma licencia, extremo que el autor afirma pero no documenta en detalle.
- Sin datos de calidad: no hay benchmarks de MMLU, HumanEval u otros que permitan validar el rendimiento real en tareas, solo metricas de velocidad.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/geoffsym/sergiogmn_Qwen4-35B-A3B-Cyber-basalt
- Modelo base del fine-tune: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack de referencia Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter de decodificacion especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
- Benchmarks de precision de Basalt para Qwen4: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md
