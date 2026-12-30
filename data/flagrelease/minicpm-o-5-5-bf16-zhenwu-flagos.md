# FlagRelease/MiniCPM-o-5.5-BF16-zhenwu-FlagOS

## Resumen

MiniCPM-o 5.5 es un modelo agente omni-modal desarrollado por ModelBest, distribuido en el repositorio FlagRelease/MiniCPM-o-5.5-BF16-zhenwu-FlagOS como adaptación de la comunidad FlagOS para hardware Zhenwu (PPU-ZW810E). El modelo combina interacción audiovisual full-duplex nativa con razonamiento, generación de voz y llamadas a herramientas en tiempo real, pensado para asistentes visuales y agentes interactivos que procesan vídeo y audio de forma continua.

La arquitectura es Mixture-of-Experts con 35.944.829.138 parámetros totales y aproximadamente 3.000 millones activos por inferencia, según la model card. Soporta hasta 60 fotogramas de vídeo por cada unidad de audio de un segundo y detecta interrupciones del usuario y cambios visuales en tiempo real, permitiendo revisar instrucciones mientras las herramientas se están ejecutando mediante el mecanismo OmniAgent-Flow.

Su relevancia inmediata es de despliegue: la comunidad FlagOS publica una imagen de contenedor para PPU-Zhenwu y una adaptación a 11 chips de fabricantes como T-Head, NVIDIA, Moore Threads, Huawei Ascend, MetaX, Kunlunxin, Hygon, Iluvatar CoreX, Apple y AMD. Los pesos están en BF16 (16 shards safetensors, unos 69 GB) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), multimodal omni (visión, audio y texto) |
| Parametros totales | 35.944.829.138 |
| Parametros activos | Aproximadamente 3.000 millones por inferencia |
| Longitud de contexto | No disponible (la model card no declara la ventana de contexto; sí declara recepción de hasta 60 fotogramas de vídeo por unidad de audio de un segundo) |
| Tipos de cuantizacion | BF16 (pesos publicados en BF16); no se indican otras cuantizaciones en la información disponible |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 shards, unos 69 GB); el repositorio también declara ONNX en sus etiquetas |
| Tamano del repositorio | 73,2 GB |
| Pipeline | No disponible |
| Hardware de referencia | PPU-ZW810E 96 GB (1 dispositivo por servicio) |
| Framework de inferencia documentado | SGLang 1.0.0 (commit 168f85b3a1d85935da845cef2dd7fdd777329db1) con sglang-plugin-FL PR #271, FlagGems 8ea59255 y Triton 3.6.0 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con 35.944.829.138 parámetros totales y aproximadamente 3.000 millones activos por cada inferencia, lo que permite mantener capacidad de razonamiento y modalidad completa con un coste de cómputo por token reducido. La model card no detalla el número de expertos, la dimensión oculta, el número de capas ni la composición exacta del codificador visual o del códec de audio.

El entrenamiento y los datos utilizados no están descritos en la información disponible: no se indica el número de tokens, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO u otras optimizaciones por preferencia. La innovación técnica documentada es el mecanismo OmniAgent-Flow, que prioriza la generación de voz y utiliza el tiempo restante para razonamiento y llamadas a herramientas. A ello se suma la capacidad de recibir contexto visual continuo durante la conversación (hasta 60 fotogramas por unidad de audio de un segundo) y de detectar interrupciones y cambios visuales en tiempo real. La adaptación FlagOS añade un backend SGLang específico (`fl-duplex`, protocolo `fl-duplex/1`, endpoint `/v1/duplex`), compilación de caché GEMM del fabricante en el primer arranque (unos 5 minutos en frío, unos 30 segundos en arranques posteriores) y un servicio alternativo compatible con la API de OpenAI en el puerto 18002.

## Capacidades

- Interacción audiovisual full-duplex: entrada y salida simultáneas de audio y vídeo, con detección de interrupciones del usuario.
- Recepción continua de contexto visual durante la conversación, con hasta 60 fotogramas de vídeo por unidad de audio de un segundo.
- Generación de voz integrada y prioritizada mediante OmniAgent-Flow.
- Razonamiento multimodal y resolución de tareas visuales (MathVista como referencia de evaluación visual-matemática).
- Llamadas a herramientas en tiempo real, con posibilidad de revisar instrucciones mientras las herramientas están en ejecución.
- Comportamiento de agente de varios pasos (OmniLiveAct como benchmark de referencia).
- Soporte multilingüe limitado a chino e inglés.
- Compatibilidad con los motores de inferencia SGLang (modo `fl-duplex` y servidor `sglang_chat_server.py` con API OpenAI).
- Empaquetado para despliegue en contenedor con dependencias y parámetros preconfigurados.

## Casos de uso

- Asistentes visuales en tiempo real: el modelo procesa flujo continuo de vídeo (hasta 60 fotogramas por unidad de audio de un segundo) junto con audio, lo que permite responder sobre lo que ocurre en la escena mientras el usuario habla.
- Atención al cliente por voz con contexto visual: en llamadas o videollamadas, el modelo detecta interrupciones y cambios en pantalla, y puede reaccionar a lo que el cliente muestra sin necesidad de turnos rígidos.
- Agente de escritorio interactivo: la adaptación incluye FlagDive, un agente de escritorio construido sobre MiniCPM-o 5.5, adecuado para automatizar tareas locales guiadas por voz y visión.
- Automatización con llamadas a herramientas en tiempo real: el mecanismo OmniAgent-Flow permite lanzar funciones mientras continúa la conversación y corregir las instrucciones durante la ejecución de la herramienta, útil en flujos de operaciones donde el requisito cambia a mitad de tarea.
- Evaluación y desarrollo de agentes multi-paso: OmniLiveAct y Omni-StreamingEval ofrecen métricas de referencia para medir agentes de interacción continua, por lo que el modelo sirve como base de estudios comparativos.
- Despliegue en infraestructura no NVIDIA: la imagen `sglang-plugin-fl:minicpm-o-5.5-zhenwu-20261230` permite levantar servicios en PPU-Zhenwu con un solo dispositivo de 96 GB, un escenario habitual en entornos con hardware diverso.
- Prototipado de asistentes educativos: con MathVista como referencia (81 en la variante NVIDIA nativa, 78 en PPU-Zhenwu FlagOS), resulta apto para explicar contenido visual-matemático en inglés o chino.

## Benchmarks y rendimiento

| Metrica | MiniCPM-o-5.5-Nvidia-Origin | MiniCPM-o-5.5-T-Head-FlagOS |
|---|---|---|
| Omni-StreamingEval | 76,6 (resultados de ModelBest, sin desglose por stack) | No disponible |
| FDB v1.5 (media de las cuatro tareas de voz) | 86,4 (resultados de ModelBest, sin desglose por stack) | No disponible |
| Llamada a herramientas en tiempo real (Pass@1) | 60,0 % (resultados de ModelBest) | No disponible |
| OmniLiveAct | 35,0 (resultados de ModelBest) | No disponible |
| MathVista | 81 | 78 |
| FDB-V3 Full (F1 de selección de herramienta) | 84,1 | Evaluando |

Dato de infraestructura: con cuatro sesiones de voz full-duplex simultáneas en una única NVIDIA H100, FlagOS reduce la latencia P95 de procesamiento de la unidad de audio en un 46 % frente a la implementación nativa.

## Requisitos de hardware

- Pesos en BF16: 16 shards safetensors, aproximadamente 69 GB (repositorio completo de 73,2 GB). Requiere memoria de dispositivo holgada: el entorno de referencia utiliza una PPU-ZW810E de 96 GB por servicio.
- GPU de referencia documentada: PPU-ZW810E 96 GB, un dispositivo por contenedor; el servicio `fl-duplex` exige exactamente un nodo de dispositivo (`/dev/alixpu_ppuN`) por contenedor.
- Configuración alternativa en NVIDIA: los benchmarks comparativos se hicieron sobre NVIDIA H100 con cuatro sesiones full-duplex simultáneas; no se detalla el número de GPUs empleado.
- GPU de consumo: no disponible; no se documenta VRAM mínima para tarjetas consumer (RTX 4090 u otras) ni una cuantización por debajo de BF16.
- Opciones de despliegue: SGLang 1.0.0 con `sglang-plugin-fl` (modo `fl-duplex`, puerto 8145, endpoint `/v1/duplex`) y servidor de chat compatible con OpenAI en el puerto 18002 vía `sglang_chat_server.py`; la model card no documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de sistema del contenedor: `--shm-size 64g`, red en modo host, Python 3.12.3, torch 2.11.0 (API CUDA 13.0), transformers 5.19.0, tokenizers 0.23.2, Triton 3.6.0 y driver PPU-SMI 2.1.1.
- Latencia: la model card no publica TTFT ni throughput. Sí publica una reducción del 46 % en la latencia P95 de la unidad de audio en comparación con la implementación nativa. El arranque del servidor tarda unos 5 minutos en frío (compilación de caché GEMM del fabricante) y unos 30 segundos en caliente.
- Ajuste de contexto: el servidor de chat fija `O5_MAX_NEW_TOKENS_CAP=16384`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 (FlagRelease/MiniCPM-o-5.5-BF16-zhenwu-FlagOS) | 35,9 B totales, aprox. 3 B activos (MoE) | No disponible | Texto, visión, audio, full-duplex | Apache 2.0 | Hugging Face, ModelScope, imagen Docker FlagOS |
| MiniCPM-o-5.5-Nvidia-Origin (variante nativa de referencia) | 35,9 B totales, aprox. 3 B activos (MoE) | No disponible | Texto, visión, audio, full-duplex | Apache 2.0 (según la model card) | Mencionada en la model card como referencia de evaluación |
| MiniCPM-o-5.5-T-Head-FlagOS (variante T-Head) | 35,9 B totales, aprox. 3 B activos (MoE) | No disponible | Texto, visión, audio, full-duplex | Apache 2.0 (según la model card) | Imagen Docker FlagOS, disponible en la model card |
| Otras alternativas de la categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos: la model card no documenta análisis de sesgos; el entrenamiento se limita a chino e inglés, lo que reduce la cobertura cultural y lingüística fuera de esos idiomas.
- Alucinación: no se publican evaluaciones específicas de fidelidad factual ni tasas de alucinación. La puntuación de 35,0 en OmniLiveAct y el 60,0 % de Pass@1 en llamadas a herramientas en tiempo real indican un margen de error considerable en tareas de agente de varios pasos.
- Contexto: la longitud de contexto no está declarada, por lo que no debe asumirse una ventana concreta en producción sin verificar `config.json`. El límite `O5_MAX_NEW_TOKENS_CAP=16384` aplica solo al servidor de chat incluido.
- Idiomas: solo chino e inglés; el rendimiento fuera de esos idiomas no está evaluado.
- Hardware y portabilidad: el despliegue documentado depende de SGLang 1.0.0 y el plugin `sglang-plugin-fl` más el soporte de PPU-Zhenwu. No hay receta publicada para vLLM, llama.cpp, Ollama o TGI, ni cuantizaciones por debajo de BF16, de modo que llevarlo a una GPU de consumo no está documentado.
- Licencia: Apache 2.0 permite uso comercial, pero los términos aplicables deben verificarse en el repositorio original de ModelBest, ya que este ID corresponde a una redistribución de FlagRelease.
- Repositorio con escasa tracción: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado. La página del README aparece truncada, por lo que faltan datos de uso y configuración.
- Volumen de código y dependencias: el contenedor exige `--shm-size 64g`, red host, dispositivo específico y compilación de caché en el primer arranque; el arranque en frío de unos 5 minutos debe contemplarse en orquestadores con sondas de salud agresivas.
- Formato: las etiquetas del repositorio incluyen `onnx` y `custom_code` además de safetensors; la carga fuera de SGLang puede requerir configuración adicional no documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FlagRelease/MiniCPM-o-5.5-BF16-zhenwu-FlagOS
- Imagen Docker FlagOS (Zhenwu): `harbor.baai.ac.cn/flagrelease-public/sglang-plugin-fl:minicpm-o-5.5-zhenwu-20261230`
- Descarga vía ModelScope: `FlagRelease/MiniCPm-o-5.5-zhenwu-FlagOS`
- FlagDive, agente de escritorio sobre MiniCPM-o 5.5: no disponible el enlace directo en la información proporcionada
- Paper, blog y demos oficiales: no disponibles en la información proporcionada
