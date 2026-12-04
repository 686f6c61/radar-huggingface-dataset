# adventists-ai/Sophon-Realtime-32B-E2E

## Resumen

Sophon-Realtime-32B-E2E es un modelo de voz a voz (audio-to-audio) en modo full-duplex desarrollado por Adventists AI (AI降临派). Resuelve el problema de construir agentes de voz conversacionales de baja latencia que escuchan, deciden si el usuario ha terminado de hablar y responden con voz expresiva en una sola GPU. La arquitectura combina un "cerebro" de 32B parámetros que genera texto con etiquetas de sonido y una "cabeza hablante" (talker) de aproximadamente 350 millones de parámetros que convierte ese texto en vectores de audio continuos sin pasar por tokens de voz discretos.

La innovación principal es la generación end-to-end de audio: el talker empieza a leer la respuesta mientras el cerebro todavía la está escribiendo, produciendo unos 6,5 fotogramas por segundo de vectores continuos que un decodificador de dos pasos y un vocoder restauran a audio de 24 kHz. Risas, toses, suspiros, respiraciones y énfasis los emite el propio talker en el mismo flujo, sin que se pronuncien como texto. Todo el sistema (cerebro, talker y decodificador) cabe en una única GPU de 80 GB con unos 70 GB de ocupación real.

Según la model card, es la variante E2E de la familia Sophon-Realtime v1, que incluye también Tag y Flash sobre el mismo cerebro. El modelo está publicado bajo licencia Apache-2.0, soporta chino e inglés y declara el primer paquete de audio en torno a 0,25 segundos en una H100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cerebro transformer de 32B + cabeza hablante (talker) de ~350M + decodificador de 2 pasos y vocoder; generacion de audio end-to-end en vectores continuos |
| Parametros totales | 32B (cerebro) + ~350M (talker) + decodificador/vocoder |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 en el cerebro (directorio `thinker/`, ~36 GB); no se detallan otras cuantizaciones |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 117,5 GB; subconjuntos de descarga de ~67 GB para motor propio y ~41 GB para vLLM-Omni) |

## Arquitectura y entrenamiento

El sistema separa el razonamiento linguistico de la sintesis de voz. Un cerebro de 32B parámetros recibe el audio del usuario, determina si ha terminado de hablar y redacta la respuesta incluyendo etiquetas de sonido como `[laughter]`, `[cough]`, `[sigh]` o `[breath]`, ademas de marcas de enfasis con `<strong>`. La cabeza hablante, de unos 350 millones de parametros, consume ese texto de forma anticipada (mientras el cerebro sigue generando) y produce vectores de audio continuos a unos 6,5 fotogramas por segundo. Un decodificador de dos pasos y un vocoder convierten esos vectores en audio PCM de 24 kHz. El diseno full-duplex permite interrupciones y solapamiento entre escucha y habla.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. Si menciona que las actualizaciones 1.2.0 y 1.3.0 no modificaron los pesos: los cambios fueron de codigo (segmentacion de respuestas largas en tramos de 25-40 segundos y clonacion de voz zero-shot en el modo de despliegue vLLM-Omni). El repositorio incluye un LoRA (`adapters/tag/`) que ensena al cerebro a escribir respuestas con etiquetas, y un cerebro fusionado con ese LoRA en FP8 dentro de `thinker/`. El tag `duplexjev` sugiere un mecanismo propio de gestion de turnos en duplex, aunque la model card no lo describe en detalle.

## Capacidades

- Conversacion de voz a voz full-duplex: escucha continua, deteccion de fin de turno e interrupciones.
- Generacion de voz expresiva con paralinguistica: risas, toses, suspiros, respiraciones y palabras enfatizadas integradas en el mismo flujo de audio.
- Clonacion de voz zero-shot con grabaciones de 5 a 12 segundos (solo en despliegue vLLM-Omni, codigo 1.3.0 o superior).
- Respuestas largas: segmentacion automatica en tramos de 25-40 segundos; hasta unos 14 minutos de audio en el modo vLLM-Omni.
- Transcripcion implicita de la entrada de voz: la model card reporta una tasa de error de palabra de 3,1 % en chino y 1,9 % en ingles sobre el mismo lote de frases.
- Soporte de camara en la demo de Hugging Face Spaces (vision en el entorno de demostracion; la model card no detalla las capacidades visuales del modelo).
- Interfaces de servicio: WebSocket `/ws` en el motor propio y endpoints `/v1/realtime` y `/v1/chat/completions` en vLLM-Omni.
- Capacidades multilingues limitadas a chino e ingles.
- No se menciona soporte explicito de tool calling ni de razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Agentes de voz para atencion al cliente: el modo full-duplex permite que el usuario interrumpa y el modelo detecte el fin de turno, con un primer paquete de unos 0,25 segundos que evita silencios artificiales en la conversacion.
- Asistentes telefonicos o de call center: con 16 conversaciones concurrentes por H100 y una latencia mediana de primer paquete de 0,44 segundos, es viable atender varias llamadas simultaneas en una sola GPU.
- Avatares y personajes virtuales expresivos: las etiquetas de risa, suspiro y enfasis permiten que el agente suene natural en videojuegos, experiencias interactivas o compania conversacional, sin posprocesar el audio.
- Clonacion de voz para locuciones personalizadas: con una muestra de 5-12 segundos se puede mantener una identidad vocal concreta en el modo vLLM-Omni, util para narracion o asistentes de marca (con consentimiento del titular de la voz).
- Sistemas de accesibilidad: interfaz de voz natural para personas con movilidad reducida o como asistente lector conversacional en chino e ingles.
- Evaluacion e investigacion en paralinguistica: el modelo sirve como base para estudiar la generacion de marcadores no verbales en dialogo hablado, con benchmarks publicados (NVV-SuperBench) y metricas desglosadas por fenomeno.
- Prototipado rapido en Spaces: la demo publica permite probar el modelo sin GPU propia, lo que facilita validar el comportamiento antes de invertir en infraestructura.

## Benchmarks y rendimiento

Resultados declarados en la model card. NVV-SuperBench usa las preguntas y metricas oficiales, 50 elementos por clase e idioma, con Gemini 3 Flash como juez y F1 como metrica.

| Benchmark | Resultado |
|---|---|
| VoiceBench (cerebro) | 82,8 |
| Big Bench Audio (cerebro) | 81,8 % |
| NVV-SuperBench, cuatro clases, ingles | 0,75 |
| NVV-SuperBench, cuatro clases, chino | 0,85 |
| NVV-SuperBench risa (en / zh) | 0,70 / 0,86 |
| NVV-SuperBench tos (en / zh) | 0,76 / 0,95 |
| NVV-SuperBench suspiro (en / zh) | 0,92 / 0,87 |
| NVV-SuperBench respiracion (en / zh) | 0,64 / 0,74 |
| Tasa de error de palabra, chino | 3,1 % |
| Tasa de error de palabra, ingles | 1,9 % |

Latencia y concurrencia en una H100 80 GB (motor propio, instalacion limpia):

| Usuarios en 10 s | Primer paquete mediana / P90 | Respuestas con retraso de reproduccion > 0,3 s |
|---|---|---|
| 1 | 0,25 s | 0 |
| 8 | 0,44 / 0,77 s | 0 / 8 |
| 16 | 0,44 / 0,56 s | 0 / 16 |
| 24 | 0,58 / 0,94 s | 7 / 24 |
| 32 | 0,67 / 0,80 s | 23 / 32 |

En vLLM-Omni (version 1.6.3, 29-11-2026): primer paquete de unos 0,3 s en una sola via; con 16 vias, mediana de 0,35 s y P90 de 0,48 s; en full-duplex, mediana de 0,45 s desde que el usuario termina de hablar hasta que suena la respuesta.

## Requisitos de hardware

- VRAM estimada: unos 70 GB reales en una GPU de 80 GB (todo el sistema en una tarjeta).
- GPU recomendadas: H100 80 GB (referencia de todas las mediciones). En una RTX PRO 6000 (Blackwell, 96 GB) funciona con vLLM-Omni, pero solo sostiene 4-8 conversaciones concurrentes y la parte de sintesis va aproximadamente el doble de lenta.
- No cabe en GPU de consumo: el cerebro de 32B en FP8 ya ocupa unos 36 GB, por encima de los 24 GB de una RTX 4090. Para ese perfil, la model card remite a Sophon-Realtime-4B-Flash.
- Requisitos de software: Linux, driver NVIDIA 580 o superior.
- Opciones de despliegue: motor propio (clon del repositorio de GitHub y `scripts/install.sh`, WebSocket en `/ws`) o vLLM-Omni (endpoints `/v1/realtime` y `/v1/chat/completions`).
- Espacio en disco: repo completo de 117,5 GB; descargas parciales de unos 67 GB (motor propio) o 41 GB (vLLM-Omni).
- Throughput: hasta 16 conversaciones concurrentes por H100 con el motor propio y sin retrasos de reproduccion; 40 conversaciones se recomiendan para la variante Flash.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NVV-SuperBench (en / zh) | Primer paquete | Licencia | Idiomas |
|---|---|---|---|---|---|---|
| Sophon-Realtime-32B-E2E | 32B + ~350M | no disponible | 0,75 / 0,85 | ~0,25 s | Apache-2.0 | zh, en |
| Sophon-Realtime-32B-Tag | 32B | no disponible | 0,80 / 0,86 | ~0,45 s | Apache-2.0 | zh, en y varias lenguas europeas |
| Sophon-Realtime-32B-Flash | 32B | no disponible | 0,63 / 0,77 | 0,22 s | Apache-2.0 | zh, en, varias europeas, ja, ru |
| Sophon-Realtime-4B-Flash | 4B | no disponible | no disponible | no disponible | Apache-2.0 | no disponible |

La model card solo ofrece comparaciones dentro de la propia familia. No se dispone de datos de otros modelos de voz a voz comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Un solo timbre de voz integrado; la clonacion de voz solo esta disponible en el modo vLLM-Omni y requiere codigo 1.3.0 o superior.
- Respuestas unicamente en chino e ingles.
- Duracion maxima por respuesta de unos 4,6 minutos de audio en el motor propio y unos 2,5 minutos en vLLM-Omni; al superarse, la respuesta termina en ese punto.
- Precision degradada en respuestas largas: a partir de unos 2,5 minutos el modelo empieza a leer mal el texto; se recomienda limitar cada respuesta a 2,5 minutos.
- El rendimiento medido depende de la H100; en otras GPU (por ejemplo RTX PRO 6000) la concurrencia cae a 4-8 vias y la sintesis va mas lenta.
- Riesgo de alucinacion y de errores de transcripcion en la entrada de audio (3,1 % WER en chino, 1,9 % en ingles sobre el conjunto evaluado).
- Riesgo de uso indebido de la clonacion de voz: la propia model card exige clonar solo la propia voz o voces con permiso y prohibe la suplantacion o el fraude.
- Licencia Apache-2.0: permite uso comercial, pero el despliegue exige infraestructura de gama alta (80 GB de VRAM) y dependencias de codigo especificas (motor propio o vLLM-Omni).
- La model card no documenta sesgos, contexto maximo ni comportamiento fuera de chino e ingles; conviene validar en produccion antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-E2E
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/adventists-ai/Sophon-Realtime
- Repositorio GitHub: https://github.com/adventists-ai/sophon-realtime
- Guia de despliegue: https://github.com/adventists-ai/sophon-realtime/blob/main/docs/deploy_CN.md
- README del modo vLLM-Omni: https://github.com/adventists-ai/sophon-realtime/blob/main/e2e/README_CN.md
- Registro de cambios: https://github.com/adventists-ai/sophon-realtime/blob/main/CHANGELOG.md
- Modelo en ModelScope: https://www.modelscope.cn/models/AdventistsAI/Sophon-Realtime-32B-E2E
- Variante 4B-Flash: https://huggingface.co/adventists-ai/Sophon-Realtime-4B-Flash
- Demo de 4B-Flash en ZeroGPU: https://huggingface.co/spaces/adventists-ai/sophon-realtime-4b-flash
- Variante Tag en ModelScope: https://www.modelscope.cn/models/AdventistsAI/Sophon-Realtime-32B-Tag
- Variante Flash en ModelScope: https://www.modelscope.cn/models/AdventistsAI/Sophon-Realtime-32B-Flash
