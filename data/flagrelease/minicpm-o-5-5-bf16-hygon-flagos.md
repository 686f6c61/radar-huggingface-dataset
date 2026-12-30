# FlagRelease/MiniCPM-o-5.5-BF16-hygon-FlagOS

## Resumen

MiniCPM-o 5.5 es un modelo agente omni-modal desarrollado por ModelBest que soporta de forma nativa interacción audio-visual en duplex completo (full-duplex). Combina recepción continua de vídeo y audio con interacción de voz bidireccional y tool calling en tiempo real, lo que permite construir asistentes visuales y agentes interactivos que reaccionan a cambios en el entorno mientras el usuario habla.

El modelo emplea una arquitectura Mixture-of-Experts (MoE) con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activados por inferencia. Acepta hasta 60 fotogramas de vídeo por cada unidad de audio de un segundo, y su mecanismo OmniAgent-Flow prioriza la generación de voz, usando el tiempo restante para razonamiento y llamadas a herramientas. También detecta interrupciones del usuario y cambios visuales en tiempo real.

Esta ficha corresponde a la adaptación de la comunidad FlagOS para aceleradores Hygon (DCU BW1101, 144 GiB por tarjeta), publicada como `FlagRelease/MiniCPM-o-5.5-BF16-hygon-FlagOS`. Es relevante porque demuestra que el modelo puede ejecutarse sobre hardware no NVIDIA con la pila FlagOS (SGLang + FlagGems), manteniendo resultados cercanos al stack nativo de NVIDIA en los benchmarks publicados (mathvista 78 frente a 81; FDB-V3-Full 85,1 frente a 84,1 en F1 de selección de herramienta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) omni-modal con módulo de audio/vídeo en duplex completo; `config.json` con `version` 5.5 |
| Parametros totales | 35.944.829.138 (metadatos del Hub) |
| Parametros activos | Aproximadamente 3 mil millones por inferencia |
| Longitud de contexto | No disponible (el documento detalla hasta 60 fotogramas de vídeo por unidad de audio de 1 s, no una ventana en tokens) |
| Tipos de cuantizacion | Esta release es BF16; no se publican cuantizaciones GGUF/INT4/INT8 en la información disponible |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (con etiqueta ONNX en el Hub); `custom_code`; repositorio de 73,2 GB |
| Pipeline | No disponible |
| Hardware de referencia en esta release | Hygon DCU BW1101, 144 GiB por tarjeta (147440 MiB según PyTorch), 8 tarjetas por host, servicio en una sola tarjeta |
| Runtime de inferencia | SGLang 1.0.0 + `sglang_fl` 0.1.0 + FlagGems 4.2.1rc0; PyTorch 2.9.0+das.opt1.dtk2604; Python 3.10.12 |
| Contenedor | Imagen Docker FlagOS-Hygon en `harbor.baai.ac.cn/flagrelease-public` |

## Arquitectura y entrenamiento

El modelo utiliza una arquitectura Mixture-of-Experts con 35.944.829.138 parámetros totales y unos 3.000 millones activados por inferencia, encapsulada en un módulo omni-modal que procesa audio y vídeo de forma conjunta. La model card destaca dos innovaciones: el soporte nativo de interacción audio-visual en duplex completo (entrada continua de vídeo y audio con salida de voz simultánea, detección de interrupciones y cambios visuales, y revisión de instrucciones mientras corren las herramientas) y el mecanismo OmniAgent-Flow, que asigna la prioridad de temporización a la generación de voz y reserva el resto del presupuesto temporal para razonamiento y llamadas a herramientas. Se documenta además la capacidad de consumir hasta 60 fotogramas de vídeo por unidad de audio de un segundo.

En cuanto al entrenamiento, la información disponible no detalla el número de tokens, la composición del dataset ni si se aplicó RLHF o DPO. Sí se describen resultados de evaluación de ModelBest: 76,6 en Omni-StreamingEval, una media de 86,4 en las cuatro tareas de voz de FDB v1.5, 60,0 % Pass@1 en tool calling en tiempo real y 35,0 en OmniLiveAct. La adaptación FlagOS añadió soporte para 11 chips de T-Head, NVIDIA, Moore Threads, Huawei Ascend, MetaX, Kunlunxin, Hygon, Iluvatar CoreX, Apple y AMD; con cuatro sesiones de voz en duplex completo sobre una sola H100, la latencia P95 del procesamiento de la unidad de audio se redujo un 46 % respecto a la implementación nativa.

## Capacidades

- Generación de texto, razonamiento y tool calling en flujo continuo durante una conversación de voz.
- Interacción audio-visual en duplex completo: escucha y habla simultáneamente, con detección de interrupciones del usuario y de cambios en la escena visual.
- Entrada de vídeo de alta frecuencia: hasta 60 fotogramas por cada unidad de audio de un segundo.
- Razonamiento sobre contexto visual para asistentes en tiempo real y agentes interactivos.
- Llamadas a herramientas en tiempo real integradas en el bucle conversacional (60,0 % Pass@1 en la evaluación reportada).
- Reorientación dinámica de la instrucción: el usuario puede modificar la orden mientras las herramientas están en ejecución.
- Multilingüe limitado a chino e inglés (según etiquetas del Hub y la model card).
- Capacidad de despliegue multiplataforma vía FlagOS (11 familias de aceleradores) y de ejecución en contenedor con servidor SGLang en modo duplex (`--model-type fl-duplex`, hasta 4 sesiones, `--codec-burst 2`, `--playout-reserve-ms 40`).

## Casos de uso

- Atención al cliente con voz en tiempo real: el modelo mantiene conversaciones de voz bidireccionales, interrumpe de forma natural cuando el cliente cambia de tema y puede consultar herramientas (pedidos, stock) mientras sigue hablando, gracias a OmniAgent-Flow y al tool calling en streaming.
- Asistencia en vídeo para accesibilidad: descripción continua de escenas para personas con discapacidad visual, aprovechando los hasta 60 fotogramas por unidad de audio de un segundo y la salida de voz sincronizada.
- Agente de escritorio interactivo: el repositorio FlagDive, publicado por FlagOS sobre este modelo, sirve como base para asistentes de escritorio que ven la pantalla y escuchan al usuario, con capacidad de ejecutar herramientas y de ser corregidos sobre la marcha.
- Supervisión industrial o de seguridad en directo: el modelo recibe un flujo de vídeo y audio y detecta cambios visuales en tiempo real, emitiendo avisos hablados y llamando a herramientas de registro o apertura de incidencias.
- Tutoría interactiva con pizarra o material visual: el modelo ve el ejercicio o la diapositiva mientras explica por voz y puede invocar calculadoras o bases de conocimiento a través de tool calling.
- Automatización de reuniones y transcripción activa: entrada continua de audio y vídeo con generación de resúmenes y acciones, apoyándose en la recepción full-duplex y en la capacidad de cambiar instrucciones durante la sesión.
- Sustitución de hardware en entornos con aceleradores no NVIDIA: al estar adaptado a Hygon DCU y a otras 10 plataformas, permite desplegar el modelo en infraestructura soberana o no dependiente de CUDA con el mismo contrato de servidor SGLang.

## Benchmarks y rendimiento

| Métrica | MiniCPM-o-5.5-Nvidia-Origin | MiniCPM-o-5.5-Hygon-FlagOS |
|---|---|---|
| mathvista | 81 | 78 |
| FDB-V3-Full (F1 de selección de herramienta) | 84,1 | 85,1 |

Resultados de ModelBest citados en la model card (sin tabla comparativa): Omni-StreamingEval 76,6; media de 86,4 en las cuatro tareas de voz de FDB v1.5; 60,0 % Pass@1 en tool calling en tiempo real; OmniLiveAct 35,0. Además, con cuatro sesiones full-duplex sobre una NVIDIA H100, FlagOS reporta una reducción del 46 % en la latencia P95 del procesamiento de la unidad de audio respecto a la implementación nativa.

## Requisitos de hardware

- Referencia oficial de esta release: una Hygon DCU BW1101 con 144 GiB (147440 MiB reportados por PyTorch) por tarjeta, servicio en una única tarjeta; hosts de 8 tarjetas.
- Consumo estimado de memoria: el checkpoint completo ocupa 73,2 GB en BF16, por lo que la inferencia requiere del orden de 70-80 GB de memoria de acelerador sin cuantificar; con cuantización a 8 bits o 4 bits (no publicada en esta release) bajaría a rangos aproximados de 36 GB y 18 GB respectivamente, sin datos oficiales confirmados.
- No cabe en GPUs de consumo en BF16: se necesitan tarjetas de 80 GB o más (H100, A100 80 GB) o aceleradores con 144 GiB como el Hygon DCU BW1101. En una RTX 4090 de 24 GB solo sería viable con cuantizaciones no publicadas.
- Despliegue soportado: servidor SGLang con `sglang_fl` y FlagGems dentro de la imagen Docker FlagOS-Hygon; la model card también menciona adaptaciones para NVIDIA, T-Head, Moore Threads, Huawei Ascend, MetaX, Kunlunxin, Iluvatar CoreX, Apple y AMD. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Parámetros de servicio observados: `--attention-backend triton`, `--graph`, `--greedy`, `--seed 41`, `--max-sessions 4`, `--codec-burst 2`, `--playout-reserve-ms 40`.
- Latencia y throughput: no se publican cifras absolutas de latencia o tokens/s; solo la mejora relativa del 46 % en P95 del procesamiento de audio con cuatro sesiones sobre H100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Capacidades clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 (esta release, Hygon FlagOS) | 35,9 B totales / ~3 B activos (MoE) | No disponible | Audio-vídeo full-duplex, tool calling en tiempo real, agentes | Apache 2.0 | Hugging Face y ModelScope; imagen Docker FlagOS-Hygon |
| MiniCPM-o 5.5 (variante NVIDIA-Origin) | 35,9 B totales / ~3 B activos (MoE) | No disponible | Las mismas; mathvista 81 y FDB-V3-Full 84,1 | Apache 2.0 | Stack nativo NVIDIA |
| MiniCPM-o 5.5 (otras plataformas FlagOS: 10 chips adicionales) | 35,9 B totales / ~3 B activos (MoE) | No disponible | Las mismas; datos por plataforma no disponibles | Apache 2.0 | Repositorios FlagRelease por plataforma |

Nota: no se dispone en la información proporcionada de comparativas con modelos de otra familia, por lo que no se incluyen cifras de terceros.

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés según las etiquetas del Hub y la model card; el rendimiento en otros idiomas oficiales europeos no está documentado.
- El modelo puede alucinar: no se publican tasas de fiabilidad ni mecanismos de verificación, y en generación de voz en tiempo real los errores pueden propagarse sin posibilidad de corrección.
- Los resultados publicados provienen de evaluaciones de ModelBest; no hay verificación independiente disponible en la información consultada.
- Esta release concreta depende de un stack de software muy específico (DTK 26.04, PyTorch 2.9.0+das.opt1.dtk2604, SGLang 1.0.0, `sglang_fl` 0.1.0, FlagGems 4.2.1rc0, imagen Docker concreta); actualizar cualquiera de esos componentes invalida la configuración validada.
- El repositorio tiene un tamaño de 73,2 GB; descargar y almacenar el checkpoint completo exige capacidad de disco y de memoria significativa.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene revisar las condiciones de los componentes de código personalizado (`custom_code`) y de los modelos de vídeo/audio auxiliares no detallados en la ficha.
- No se documentan tamaños de contexto máximos en tokens; planificar ventanas largas de texto exige verificación previa con el runtime.
- Cero descargas y cero likes en el Hub en el momento de la consulta: la release no tiene aún validación comunitaria.
- El límite de 60 fotogramas por unidad de audio de un segundo y la latencia de reproducción dependen de la configuración (`--codec-burst`, `--playout-reserve-ms`) y del hardware; en aceleradores distintos de los evaluados puede degradarse.
- No se ofrece cuantización oficial para GPUs de consumo, por lo que no debe asumirse un despliegue en tarjetas de 24 GB.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/MiniCPM-o-5.5-BF16-hygon-FlagOS
- ModelScope (descarga del checkpoint referida en la model card): FlagRelease/MiniCPM-o-5.5-BF16-hygon-FlagOS
- Registro de imágenes FlagOS: `harbor.baai.ac.cn/flagrelease-public`
- Repositorio de agentes FlagDive: mencionado en la model card, URL no disponible
- Ejecuciones y resultados de benchmark en el Hub distintos a los tabulados aquí: no disponible
