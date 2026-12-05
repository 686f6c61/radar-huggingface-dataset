# Joakimpalm-Zen/NVIDIA-Nemotron-Nano-9B-v2-Q8_0-GGUF

## Resumen

NVIDIA-Nemotron-Nano-9B-v2-Q8_0-GGUF es una cuantizacion en formato GGUF del modelo nvidia/NVIDIA-Nemotron-Nano-9B-v2, publicada por el usuario Joakimpalm-Zen dentro del proyecto Xyntetik Runner. El modelo base es un transformer hibrido desarrollado por NVIDIA que combina capas Mamba-2 (modelo de espacio de estados) con capas de atencion, una arquitectura etiquetada como "nemotron_h" con 8.888.227.328 parametros totales. Esta version concreta empaqueta los pesos en precision Q8_0 (8 bits) para inferencia local eficiente.

La relevancia de esta publicacion es doble. Por un lado, ofrece una version cuantizada de un modelo hibrido SSM/attention de casi 9.000 millones de parametros, una familia arquitectonica que reduce el coste computacional en contextos largos frente a transformers puros. Por otro, el autor la ha construido especificamente para su motor de inferencia propio, xyntetik-runner, un binario unico en C11 con soporte de CPU, CUDA y Metal y servidor compatible con la API de OpenAI.

El autor documenta una validacion comparativa frente a la implementacion en float32 de NVIDIA: 100% de coincidencia top-1 en 100 posiciones y una divergencia KL media de 0,0041 frente a 0,0054 de llama.cpp, ademas de 5 de 6 salidas greedy identicas a llama.cpp b10353. La licencia del modelo base es la NVIDIA Open Model License, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Mamba-2 + atencion (nemotron_h) |
| Parametros totales | 8.888.227.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (esta publicacion); el modelo base admite otras cuantizaciones GGUF |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que intercala capas Mamba-2, un modelo de espacio de estados con estado recurrente, con capas de atencion convencionales. Esta combinacion busca conservar la calidad de los transformers en tareas de recuperacion de informacion y razonamiento, reduciendo el coste de memoria y computo en secuencias largas gracias a la naturaleza recurrente de las capas SSM. La etiqueta "nemotron_h" identifica esta familia dentro del catalogo de NVIDIA.

Sobre el entrenamiento del modelo base no se dispone de informacion en los datos proporcionados: no se especifican el volumen de tokens, la composicion del corpus ni si se aplicaron fases de RLHF o DPO. La publicacion que nos ocupa es exclusivamente una conversion a GGUF; el autor documenta el proceso de cuantizacion y su validacion numerica, pero no aporta detalles sobre el entrenamiento original. La innovacion tecnica destacable de esta ficha es el motor de inferencia asociado, xyntetik-runner, que implementa recuperacion de truncamiento forzado en llamadas a herramientas: cuando una llamada excede su presupuesto de tokens, el motor cierra el documento JSON a la forma mas pequena legal segun el esquema, de modo que los argumentos siguen siendo parseables.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" y la tarea de pipeline text-generation.
- Soporte de llamadas a herramientas (tool calling) a traves del servidor compatible con OpenAI de xyntetik-runner, con decodificacion restringida por esquema.
- Recuperacion de truncamiento forzado: las llamadas a herramientas cortadas por presupuesto de tokens se cierran a un documento JSON valido, comportamiento medido frente a vLLM, llama.cpp, Ollama, TensorRT-LLM y SGLang.
- Conformidad de esquema bajo cuantizacion: el autor reporta 100% de conformidad y seleccion de herramienta hasta Q4_0, con acuerdo de argumentos degradado al 50% en ese nivel.
- Razonamiento multi-paso y bucles de agente, gracias a la estabilidad de las llamadas a herramientas en presupuestos ajustados.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles; el modelo se publica unicamente como text-generation.

## Casos de uso

- Agentes con llamadas a herramientas en local: el modelo puede ejecutar bucles de agente donde cada llamada debe devolver JSON parseable, y la recuperacion de truncamiento del runtime evita reintentos completos cuando el presupuesto de tokens se agota a mitad de argumento.
- Servicio de inferencia autoalojado con API compatible con OpenAI: se puede desplegar con `runner -m NVIDIA-Nemotron-Nano-9B-v2-Q8_0.gguf --serve` y apuntar cualquier cliente OpenAI a `http://localhost:8080/v1`, sin dependencias externas.
- Automatizacion en hardware sin GPU dedicada: el motor incluye ruta de CPU para las capas recurrentes del hibrido Mamba-2, lo que permite servir el modelo en equipos sin acelerador.
- Prototipado de asistentes conversacionales: la cuantizacion Q8_0 reduce el peso del repositorio a 9,5 GB, un tamano manejable para estaciones de trabajo y para distribuir el modelo en entornos de desarrollo.
- Evaluacion de arquitecturas hibridas SSM/attention: util para investigadores que quieran comparar el comportamiento de un modelo Mamba-2 hibrido frente a transformers puros de tamano similar sin montar la pila completa de NVIDIA.
- Integracion en pipelines con requisitos de reproducibilidad: el autor publica una tabla de referencia frente a float32 y comprobaciones de identidad greedy, lo que facilita fijar una version concreta de pesos y motor para resultados repetibles.
- Despliegue en macOS con Metal: el motor soporta Metal ademas de CUDA y CPU, lo que habilita servir el modelo en portatiles Apple Silicon.

## Benchmarks y rendimiento

Los datos disponibles no son benchmarks de tareas (MMLU, HumanEval, GSM8K), sino metricas de fidelidad de la cuantizacion y de comportamiento del runtime.

| Metrica | Resultado |
|---|---|
| Coincidencia top-1 frente a float32 de NVIDIA (100 posiciones) | 100% (margen cualificado) |
| Divergencia KL media, xyntetik-runner | 0,0041 |
| Divergencia KL media, llama.cpp | 0,0054 |
| Salidas greedy identicas a llama.cpp b10353 | 5 de 6 (la discrepancia es un empate cercano) |
| Conformidad de esquema de tool call en escalera de cuantizacion | 100% hasta Q4_0 |
| Acuerdo de argumentos en Q4_0 | 50% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q8_0: en torno a 9-10 GB para los pesos, mas overhead de contexto y estado recurrente; el repositorio ocupa 9,5 GB.
- GPU recomendadas: A100 o H100 para servicio concurrente; RTX 4090 (24 GB) para inferencia comoda con contexto amplio; RTX 3090 como alternativa de 24 GB.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas para Q8_0 con contexto moderado; en 8 GB seria necesario recurrir a cuantizaciones menores del modelo base.
- Opciones de despliegue: xyntetik-runner (binario unico C11, CPU/CUDA/Metal, servidor compatible con OpenAI) es el motor previsto por el autor; llama.cpp tambien se cita como referencia de validacion. vLLM, TGI y Ollama no se documentan para este archivo en la informacion disponible.
- Latencia y throughput: no disponibles. El autor no publica cifras de tokens por segundo para esta publicacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-Nano-9B-v2 Q8_0 (esta ficha) | 8.888 M | no disponible | GGUF Q8_0 | NVIDIA Open Model License | Hibrido Mamba-2; validado frente a float32 |
| nvidia/NVIDIA-Nemotron-Nano-9B-v2 (original) | 8.888 M | no disponible | safetensors | NVIDIA Open Model License | Pesos de referencia en float32/precision original |
| llama.cpp b10353 (runtime) | no aplica | no aplica | no aplica | MIT | Referencia de comparacion: KL 0,0054 y 5/6 salidas greedy identicas |
| vLLM 0.27.1, Ollama 0.32.14, TensorRT-LLM 1.2.1, SGLang 0.5.17 (runtimes) | no aplica | no aplica | no aplica | varias | Medidos en el benchmark de truncamiento de tool calls; no devuelven llamada ejecutable con presupuesto corto |

No se dispone de datos para comparar con modelos de pesos abiertos de tamano similar de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia NVIDIA Open Model License no es una licencia de codigo abierto permisiva; conviene revisar sus terminos antes de cualquier uso comercial o redistribucion.
- El autor declara explicitamente que la publicacion "no es un derivado con umbral de calidad" (not a bar-gated derivative): la validacion se limita a 100 posiciones y a comprobaciones greedy, no a una evaluacion exhaustiva de calidad.
- El acuerdo de argumentos en tool calling decae al 50% en Q4_0, aunque la forma del JSON se mantenga; en Q8_0 el riesgo es menor pero no nulo.
- Los datos de truncamiento de TensorRT-LLM y SGLang se midieron sobre un sustituto Qwen3-1.7B, no sobre este modelo.
- No hay informacion sobre sesgos, idiomas soportados ni tasas de alucinacion del modelo base en los datos proporcionados.
- La longitud de contexto no esta documentada en esta ficha; planificar el despliegue sin asumir una ventana concreta.
- El modelo esta pensado para servirse con xyntetik-runner; otras pilas pueden requerir verificacion adicional del soporte de la arquitectura hibrida nemotron_h.
- El ecosistema de validacion es de un unico autor y con pocas descargas (202) y likes (1) en el momento de la consulta; tratar la evidencia como preliminar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Joakimpalm-Zen/NVIDIA-Nemotron-Nano-9B-v2-Q8_0-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-9B-v2
- Motor xyntetik-runner: https://github.com/Joakimpalm-Zen/xyntetik-runner
- Documentacion de modelos y conversion: https://github.com/Joakimpalm-Zen/xyntetik-runner#models-and-conversion
- Golden pass 2026-09-07: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/golden-pass-2026-09-07.md
- Fila del roster de soporte: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/model-support.md#nvidia-nemotron-nano-9b-v2-q8_0
- Resultados de comunidad: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/community-results.md
- Coleccion Runner Releases: https://huggingface.co/collections/Joakimpalm-Zen/runner-releases-6aa98baaed03bba0e8a561ae
- Coleccion Runner Compatibility Reports: https://huggingface.co/collections/Joakimpalm-Zen/xyntetik-research-runner-compatibility-reports-6aa98baf2859827a8d866165
- Solicitar un modelo: https://github.com/Joakimpalm-Zen/xyntetik-runner/issues/new?template=model_request.yml
- Reportar un resultado: https://github.com/Joakimpalm-Zen/xyntetik-runner/issues/new?template=result_report.yml
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
