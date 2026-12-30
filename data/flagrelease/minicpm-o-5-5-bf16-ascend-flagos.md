# FlagRelease/MiniCPM-o-5.5-BF16-ascend-FlagOS

## Resumen

MiniCPM-o 5.5 es un modelo omni-modal con capacidad de agente, publicado por ModelBest, que soporta de forma nativa interaccion audiovisual full-duplex. Emplea una arquitectura Mixture-of-Experts (MoE) con 35.944 millones de parametros totales y aproximadamente 3.000 millones activos por inferencia, lo que permite sostener conversaciones continuas con video y audio sincronizados y llamadas a herramientas en tiempo real.

La ficha corresponde a la variante FlagRelease/MiniCPM-o-5.5-BF16-ascend-FlagOS, una adaptacion de la comunidad FlagOS para el acelerador Huawei Ascend 910C. El repositorio pesa 73,2 GB e incluye pesos en safetensors con codigo personalizado (custom_code) y artefactos ONNX; la validacion se realiza sobre un contenedor FlagOS-Ascend con SGLang 1.0.0 y torch-npu 2.10.0. Su relevancia radica en que demuestra ejecucion del modelo omni-modal completo sobre hardware no NVIDIA, con una degradacion medida de en torno a dos puntos en mathvista respecto a la implementacion nativa y sin perdida en la tarea de seleccion de herramientas.

El modelo esta orientado a asistentes visuales en tiempo real, agentes de escritorio (FlagDive) y pipelines de voz bidireccional. La licencia es Apache-2.0 y los idiomas declarados son chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), multimodal omni (audio-visual) |
| Parametros totales | 35.944.829.138 (aproximadamente 35,9 B) |
| Parametros activos | Aproximadamente 3 B por inferencia |
| Longitud de contexto | no disponible (acepta hasta 60 fotogramas de video por unidad de audio de un segundo) |
| Tipos de cuantizacion | BF16 (la variante publicada es BF16) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (16 shards) y ONNX; requiere custom_code |
| Tamano del repositorio | 73,2 GB |
| Acelerador objetivo | Huawei Ascend 910C (2 dispositivos logicos de 64 GiB) |

## Arquitectura y entrenamiento

MiniCPM-o 5.5 es un transformer Mixture-of-Experts con aproximadamente 35.900 millones de parametros totales y unos 3.000 millones activos por token generado. El componente omni integra entrada y salida de audio y video de forma nativa, con interaccion full-duplex: el modelo detecta interrupciones del usuario y cambios visuales en tiempo real, y permite revisar instrucciones mientras las herramientas estan en ejecucion. El mecanismo OmniAgent-Flow prioriza la generacion de voz y aprovecha el tiempo restante para razonamiento y llamadas a herramientas, lo que reduce la latencia percibida en dialogos hablados.

Los pesos se distribuyen en 16 shards safetensors acompanados de modulos Python personalizados, configuracion, tokenizer, processor y plantilla, que deben copiarse conjuntamente; el cargador ejecuta codigo del modelo, por lo que se recomienda usar una instantanea de confianza. No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del proceso de alineacion (RLHF/DPO). La adaptacion FlagOS sustituye el stack de ejecucion por SGLang 1.0.0 con sglang-fl 0.1.0, FlagGems-sglang 0.1.0, FlagGems y FlagTree 0.7.1+ascend3.5, con comunicacion HCCL y paralelismo tensorial TP2.

## Capacidades

- Interaccion audiovisual full-duplex con video y audio continuos y sincronizados.
- Deteccion de interrupciones del usuario y de cambios visuales en tiempo real.
- Voz bidireccional: entrada de audio y generacion de habla con prioridad sobre el razonamiento.
- Llamada a herramientas en tiempo real y modificacion de instrucciones mientras las herramientas se ejecutan.
- Razonamiento multimodal sobre hasta 60 fotogramas de video por unidad de audio de un segundo.
- Capacidad de agente de escritorio en el ecosistema FlagDive, construido sobre este modelo.
- Soporte multilingue en chino e ingles.
- Modo de razonamiento con etiquetas think (mencionado en la documentacion del modelo).
- Compatibilidad con SGLang y Transformers para despliegue.

## Casos de uso

- Asistente visual en tiempo real: el modelo consume video continuo (hasta 60 fotogramas por unidad de audio de un segundo) y responde por voz mientras detecta cambios en la escena, adecuado para apoyo a operarios o asistencia en remoto.
- Agente de escritorio: FlagDive utiliza MiniCPM-o 5.5 para automatizar tareas en el escritorio con llamadas a herramientas y correccion de instrucciones a mitad de ejecucion.
- Atencion al cliente por voz: la interaccion full-duplex permite detectar interrupciones del cliente y responder sin esperar a que termine el turno, reduciendo la latencia percibida.
- Automatizacion con herramientas: el modelo alcanza un 84,1 de F1 en seleccion de herramientas (FDB-V3-Full en la variante Ascend), lo que lo hace apto para orquestar APIs en pipelines internos.
- Videovigilancia y analisis de flujos en directo: con deteccion de cambios visuales en tiempo real, puede monitorizar video y emitir alertas habladas o llamar a herramientas de notificacion.
- Despliegue en infraestructura no NVIDIA: la imagen FlagOS-Ascend permite ejecutar el modelo completo en dos dispositivos logicos de un Ascend 910C de 64 GiB, util en entornos con requisitos de soberania de hardware.
- Evaluacion multimodal de documentos o escenas: la puntuacion mathvista de 77,5 en la variante Ascend indica capacidad de razonamiento matematico sobre imagenes.

## Benchmarks y rendimiento

| Metrica | MiniCPM-o-5.5-Nvidia-Origin | MiniCPM-o-5.5-Ascend-FlagOS |
|---|---|---|
| mathvista | 81 | 77,5 |
| FDB-V3-Full (F1 de seleccion de herramientas) | 84,1 | 84,1 |

Resultados publicados por ModelBest (no desglosados por variante en la informacion disponible):

| Metrica | Valor |
|---|---|
| Omni-StreamingEval | 76,6 |
| FDB v1.5 (media de las cuatro tareas de habla) | 86,4 |
| Llamada a herramientas en tiempo real (Pass@1) | 60,0 % |
| OmniLiveAct | 35,0 |

Ademas, en ejecucion de cuatro sesiones de voz full-duplex simultaneas sobre una unica NVIDIA H100, FlagOS redujo la latencia P95 de procesamiento de la unidad de audio un 46 % frente a la implementacion nativa.

## Requisitos de hardware

- Ascend 910C: un acelerador fisico con dos dispositivos logicos de 64 GiB cada uno (validacion con dispositivos 4 y 5).
- Repositorio de 73,2 GB, por lo que se requiere almacenamiento local equivalente mas el directorio de estado para logs y caches de compilacion.
- Entorno de contenedor: openEuler 22.03 LTS-SP4 (aarch64) en el host, Ubuntu 22.04.5 LTS (linux/arm64) en el contenedor, driver 25.5.0, CANN 9.1.0, Docker 20.10.8 con runtime Ascend, CPython 3.12.13, PyTorch 2.10.0+cpu y torch-npu 2.10.0.post6.
- Servicio de inferencia mediante la imagen harbor.baai.ac.cn/flagos-inner-models-release/minicpm-o-5.5-ascend..., con SGLang 1.0.0 y comunicacion HCCL en TP2.
- Arranque en frio de aproximadamente 176 segundos en el host de validacion; la primera peticion puede tardar mas mientras se compilan kernels adicionales.
- No cabe en GPU de consumo: con unos 36.000 millones de parametros en BF16, la huella supera los 72 GB de pesos, fuera del alcance de tarjetas como RTX 4090.
- VRAM estimada: no disponible de forma explicita; el repositorio de 73,2 GB y la configuracion de dos dispositivos de 64 GiB implican una huella superior a 70 GB.
- Opciones de despliegue adicionales (llama.cpp, Ollama, vLLM o TGI): no disponibles para esta variante; la documentacion solo describe SGLang con FlagOS y Transformers 5.19.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento conocido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 (Ascend FlagOS) | 35,9 B totales / ~3 B activos | no disponible | mathvista 77,5; FDB-V3-Full 84,1 | Apache-2.0 | Hugging Face y ModelScope |
| MiniCPM-o 5.5 (Nvidia Origin) | 35,9 B totales / ~3 B activos | no disponible | mathvista 81; FDB-V3-Full 84,1 | Apache-2.0 | checkpoint original de ModelBest |
| Alternativas omni-modales de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas declarados limitados a chino e ingles; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible, aunque el modelo maneja hasta 60 fotogramas por unidad de audio de un segundo.
- La variante Ascend pierde 3,5 puntos en mathvista (77,5 frente a 81) respecto a la implementacion nativa NVIDIA.
- El checkpoint incluye codigo Python personalizado que el cargador ejecuta; es necesario usar una instantanea de confianza para evitar ejecucion de codigo no verificado.
- Requiere mantener juntos los 16 shards, configuracion, tokenizer, processor, plantilla y el archivo assets/highway.png para la prueba de humo del contenedor.
- El arranque en frio de unos 176 segundos y la compilacion de kernels en la primera peticion afectan a despliegues con requisitos de arranque rapido.
- El modelo no publica informacion sobre sesgos, tasa de alucinacion ni evaluaciones de seguridad.
- Aunque la licencia Apache-2.0 permite uso comercial, la infraestructura objetivo (Ascend 910C y CANN 9.1.0) condiciona el despliegue a disponibilidad de hardware especifico.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad fuera del entorno de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/MiniCPM-o-5.5-BF16-ascend-FlagOS
- Checkpoint original de ModelBest: https://huggingface.co/openbmb/MiniCPM-o-5
- Imagen de contenedor FlagOS-Ascend: harbor.baai.ac.cn/flagos-inner-models-release/minicpm-o-5.5-ascend001-gems0.0-tree0.7.1-cxnone-pluginnone-vllmnone-sglang1.0.0-sglangfl0.1.0-cp312-ptnpu210-cann91-a64-25.5.0:202612300435
- Descarga via ModelScope: `modelscope download --model FlagRelease/MiniCPM-o-5.5-BF16-ascend-FlagOS`
