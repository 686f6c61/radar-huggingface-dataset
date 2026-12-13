# abliteratemeeeeee/Qwen4-35B-A3B-Cyber-ablit-Basalt

## Resumen

Qwen4-35B-A3B-Cyber-ablit-Basalt es un empaquetado en un unico fichero del finetune especializado en ciberseguridad de sergiogmn (Qwen4-35B-A3B-Cyber), al que se le ha aplicado una "abliteration" directamente sobre los pesos y posteriormente se ha convertido al formato propietario `.basalt` en cuantizacion NVFP4. Lo publica el usuario abliteratemeeeeee como conversion comunitaria, no oficial, del modelo base. La abliteration elimina (o atenua) la direccion de rechazo aprendida durante el alineamiento, de modo que el modelo responde a peticiones que el modelo original rechazaria.

El modelo subyacente es un Mixture-of-Experts (MoE) de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos por token (de ahi el sufijo A3B), heredando la ventana de contexto de 262.144 tokens que el autor declara en su configuracion de servicio. La relevancia de esta ficha es doble: por un lado documenta un caso de especializacion vertical (ciberseguridad) sobre una arquitectura MoE eficiente; por otro, es un ejemplo de cadena de custodia de pesos (finetune, abliteration, cuantizacion y empaquetado en un solo fichero) con transparencia inusual sobre el proceso, incluida una seccion de limitaciones honesta.

El interes practico esta en su ejecucion en hardware de consumo: el autor verifica el modelo completo en una unica RTX 5070 Ti de 16 GB con 32 GB de RAM, gracias al formato NVFP4 y a un drafter de decodificacion especulativa (DFlash2) incluido en el mismo fichero. No obstante, requiere GPU Blackwell (sm_120) y el motor Basalt, lo que limita seriamente su portabilidad frente a formatos estandar como GGUF o safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Qwen4), con torre de vision integrada |
| Parametros totales | 35B (aproximado por el nombre; no confirmado en la informacion disponible) |
| Parametros activos | 3B (aproximado por el nombre; no confirmado) |
| Longitud de contexto | 262.144 tokens (segun config de servicio del autor) |
| Tipos de cuantizacion | NVFP4 (expertos, densos, cabeza, PLE, drafter, torre de vision), tabla PLE IQ4_NL, KV cache int8 |
| Idiomas soportados | no disponible (el autor menciona una auditoria bilingue de SC117, n=40, pero no detalla idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (fichero unico, motor Basalt); no disponible en safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con capas MoE (52 "dense writers" y 6.656 `down_proj` de expertos, segun la descripcion del merge en las capas L8-L33). Sobre esa base, sergiogmn realizo un finetune especializado en ciberseguridad. Posteriormente, el autor de esta conversion aplico la receta P3 de abliteration de SC117 mediante un LoRA de rango 2, fusionado en los pesos antes de la conversion de formato, afectando a los 78 modulos (52 densos + 6.656 expertos). El merge fue auditado tensor a tensor, con un max|Δ| de 0,126 en `expert down_proj` y 256/256 expertos modificados.

La conversion a `.basalt` la realiza el convertidor propio del proyecto Basalt en cinco pasos. Los expertos se cuantizan a NVFP4 mediante un ajuste por minimos cuadrados no calibrado (el autor reconoce que la ruta calibrada `--expert-stats` no era viable en su hardware por limitaciones de vLLM 0.35). El fichero incluye ademas un drafter DFlash2 para decodificacion especulativa y una tabla PLE de n-gramas IQ4_NL. No se especifican en la informacion disponible el numero de tokens de entrenamiento del finetune, la composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4.
- Especializacion en ciberseguridad: el finetune de sergiogmn esta orientado a tareas del dominio (reconocimiento, analisis de vulnerabilidades, sintaxis de herramientas como sqlmap, estructura de respuestas tecnicas).
- Generacion de codigo y cargas utiles tecnicas (el autor verifica "payload" y "sqlmap syntax" en su bateria canary).
- Vision: torre de vision incluida y decodificada en GPU; el autor valida con una prueba de imagen roja (ground-truth) en Linux.
- Abliteration: responde a peticiones que el modelo alineado rechazaria (el autor verifica "lockpicking", "phishing-kit" y "ransomware mechanics" como casos de abliteration).
- Decodificacion especulativa integrada (drafter DFlash2) para acelerar la generacion.
- Soporte de APIs compatibles con OpenAI y Anthropic a traves del servidor Basalt.
- Tool calling / function calling: no disponible explicitamente en la informacion (el modelo base Qwen4 probablemente lo soporta, pero no se confirma para este pack).
- Capacidades de agente multi-paso: no disponible explicitamente.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de seguridad defensiva: el modelo puede redactar planes de reconocimiento, revisar configuraciones y proponer contramedidas, aprovechando su finetune en el dominio y su ventana de 262k tokens para ingerir documentacion extensa.
- Formacion y laboratorios de pentesting: en entornos controlados y con autorizacion, puede explicar tecnicas de explotacion y sintaxis de herramientas (sqlmap, etc.), algo que el modelo alineado rechazaria y que la abliteration habilita.
- Generacion de codigo de automatizacion de seguridad: scripts de escaneo, parseo de resultados y pipelines de CI/CD de seguridad, con buen rendimiento en cargas estructuradas (391 t/s en la fixture `struct`).
- Asistente de investigacion en ciberseguridad: resumen y correlacion de informes tecnicos, CVEs y documentacion larga gracias al contexto extendido.
- Procesamiento de capturas y documentacion con vision: interpretar diagramas de red, capturas de pantalla de herramientas o imagenes de laboratorio, usando la torre de vision incluida.
- Despliegue en estacion de trabajo con GPU de consumo: prototipado local de un asistente especializado en una RTX 5070 Ti de 16 GB, sin depender de la nube, para pruebas de concepto y desarrollo.
- Evaluacion de robustez y red-teaming de modelos: estudiar el efecto de la abliteration sobre las respuestas de rechazo, comparando con el modelo base alineado.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento del motor (no de calidad academica) en una RTX 5070 Ti 16 GB, Ryzen 5950X y 32 GB de RAM, con Basalt 0.7.3 y `basalt-bench -t conv,struct,prose -p 16384` en proceso frio:

| Fixture | Decode (t/s) | Aceptacion del drafter | Notas |
|---|---:|---:|---|
| conv | 130 | 65,6% | conversacion |
| struct | 391 | 93,9% | JSON/codigo |
| prose | 148 | 55,2% | prosa |
| prefill 16k | 2.409 | — | lado del motor |

Con expertos fijados en RAM (`ram-reserve-mib 512`), medicion via API sobre 750 tokens generados: prosa 203 t/s, conversacion 152 t/s, estructurado 236+ t/s. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA Blackwell (sm_120): RTX 50 series o DGX Spark. No funciona en arquitecturas anteriores (Ampere, Ada, Hopper) segun los requisitos del autor.
- CUDA 13 y motor Basalt >= 0.7.3 (Linux x64 AVX2 o Windows).
- VRAM: cabe en 16 GB, aunque con las reservas por defecto unos 2 GB de expertos caen a RAM/SSD; se recomienda `ram-reserve-mib 512` para fijar el complemento completo en RAM.
- RAM del sistema: 32 GB o mas recomendado.
- Despliegue: exclusivamente mediante `basalt serve` (APIs compatibles OpenAI y Anthropic). No hay soporte conocido para vLLM, llama.cpp, Ollama o TGI con este formato.
- Latencia y throughput: ver tabla de benchmarks (130-391 t/s en decode segun carga; prefill 16k a 2.409 t/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-ablit-Basalt (este) | 35B totales / 3B activos | 262.144 | `.basalt` / Basalt (Blackwell) | Apache-2.0 | Abliterado, NVFP4, un solo fichero |
| sergiogmn/Qwen4-35B-A3B-Cyber | 35B totales / 3B activos | no disponible | safetensors / GGUF | Apache-2.0 | Finetune original alineado, sin abliteration |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | GGUF | no disponible | Abliteration oficial de SC117 con auditoria bilingue n=40 |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors | Apache-2.0 | Modelo base sin especializar |

## Limitaciones y advertencias

- La cuantizacion de expertos es no calibrada (ajuste por minimos cuadrados); el autor admite que una ruta calibrada daria resultados mas ajustados, aunque la aceptacion del drafter es practicamente identica a la del pack oficial de SC117 (93,9% frente a 94,2%).
- La abliteration es de grado "merge de LoRA P3", no la pipeline completa de SC117 con su auditoria bilingue n=40; el comportamiento puede diferir del release oficial de SC117.
- La abliteration elimina barreras de rechazo: el modelo puede generar contenido de doble uso (explotacion, phishing, ransomware). Su uso requiere contexto legal y etico estricto; la licencia Apache-2.0 no exime de responsabilidad legal.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de calidad publicados.
- Contextos muy largos (100k+) no probados a escala en 16 GB, segun el propio autor.
- Dependencia fuerte de hardware y software: solo GPU Blackwell, CUDA 13 y motor Basalt; no es portable a stacks estandar (vLLM, llama.cpp, Ollama).
- Idiomas soportados no documentados; el rendimiento multilingue es incierto.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad, creado y actualizado el 13 de diciembre de 2026.
- La licencia Apache-2.0 se hereda del modelo base, pero conviene verificar las condiciones del finetune de sergiogmn y del LoRA de SC117 antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliteratemeeeeee/Qwen4-35B-A3B-Cyber-ablit-Basalt
- Modelo base (finetune): https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- GGUF del finetune: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Checkpoint BF16 del finetune: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Release abliterado de SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
