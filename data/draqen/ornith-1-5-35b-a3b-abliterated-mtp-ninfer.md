# Draqen/Ornith-1.5-35B-A3B-Abliterated-MTP-NInfer

## Resumen

Ornith-1.5-35B-A3B-Abliterated-MTP-NInfer es un artefacto de inferencia local publicado por el usuario Draqen en Hugging Face, derivado del modelo abliterado de Huihui (Huihui-Ornith-1.5-35B-A3B-abliterated), que a su vez parte de la familia Ornith 1.5, asociada en los tags a Qwen3.6. No se trata de un modelo entrenado desde cero, sino de un checkpoint empaquetado en el formato propietario `.ninfer` para el backend NInfer, pensado para ejecutarse en una única GPU de consumo RTX 3090 con 24 GB de VRAM.

La particularidad tecnica principal es la sustitucion de la cabeza MTP (multi-token prediction) original de Ornith por la cabeza destilada por Shisa AI, lo que eleva la tasa de aceptacion del borrador en decodificacion especulativa del 32,19 % al 60,51 % segun las pruebas publicadas por Shisa. El paquete incluye ademas un companero DFlash de z-lab, aunque la ruta validada en RTX 3090 usa MTP con ventana de borrador de cuatro tokens.

El modelo es multimodal (image-text-to-text), conserva la torre de vision en memoria del sistema mediante modo overlay y ofrece una ventana de contexto por defecto de 237.568 tokens con KV en formato rk4v4. Su relevancia actual radica en que demuestra un flujo de despliegue de un modelo de 35B totales con 3B activos (MoE) en hardware de gama alta de consumo, con decodificacion especulativa y vision activada, algo poco habitual en artefactos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura A3B del checkpoint base; detalles de capas y atencion no disponibles |
| Parametros totales | 35B (segun nombre del modelo; no confirmado en la model card) |
| Parametros activos | 3B (segun sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | 237.568 tokens por defecto en el launcher (KV rk4v4); configurable, por ejemplo 196.608 |
| Tipos de cuantizacion | Cuantizacion groupwise-int propia del formato NInfer; niveles exactos no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor v3), tamano de descarga 21,23 GiB (22.791.114.843 bytes) |

## Arquitectura y entrenamiento

El checkpoint subyacente es un modelo de lenguaje multimodal de la familia Ornith 1.5, con arquitectura MoE de 35B parametros totales y 3B activos, segun la convencion de nombres del repositorio base. Incluye una torre de vision que, en este empaquetado, se mantiene en memoria del sistema (overlay) para no consumir VRAM de la GPU, permitiendo vision a contexto completo en una RTX 3090. Sobre el checkpoint abliterado de Huihui se injerta la cabeza MTP entrenada por Shisa AI mediante destilacion KL, y se anade como companero el modulo DFlash de z-lab.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo original; la model card de este artefacto solo describe el proceso de empaquetado y sustitucion de cabezas. La innovacion tecnica destacable es la decodificacion especulativa con cabeza MTP mejorada (ventana de cuatro tokens, `--draft-tokens 4 --lm-head-draft`), que acelera la generacion aceptando tokens predichos en lote, combinada con KV cache cuantizado rk4v4 y CUDA graphs en el backend NInfer.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno con contexto muy largo (hasta 237.568 tokens por defecto).
- Procesamiento de imagenes (pipeline image-text-to-text): respuestas sobre imagenes de hasta 1920x1080 con latencia al primer token de 0,9-1,5 s en RTX 3090.
- Modo sin censura (abliterated): el checkpoint base ha sido sometido a abliteracion, lo que reduce los rechazos del modelo ante contenido sensible.
- Decodificacion especulativa con MTP y ventana de borrador configurable, con aceptacion de borrador del 60,51 % segun pruebas de Shisa.
- Servicio mediante API compatible con OpenAI (`/v1`, streaming), integrable en clientes como OpenCode.
- Capacidades de vision desactivables (`--vision off`) para ejecucion solo texto con mas margen de VRAM.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local de larga conversacion: con 237.568 tokens de contexto, el modelo puede mantener sesiones extensas con documentos completos o historiales largos sin truncar, todo en una sola RTX 3090.
- Analisis de imagenes en local: gracias a la torre de vision en overlay y a la latencia de primer token de 0,9-1,5 s, es adecuado para describir capturas, diagramas o documentos escaneados sin enviar datos a la nube.
- Generacion de codigo en un IDE con cliente OpenAI-compatible: el endpoint `/v1` con streaming permite conectar editores o asistentes tipo OpenCode y obtener respuestas token a token.
- Prototipado de agentes sin restricciones de contenido: el caracter abliterated lo hace util para experimentar con prompts que otros modelos rechazan, siempre con supervision humana.
- Investigacion sobre decodificacion especulativa: la combinacion de cabeza MTP de Shisa y DFlash permite medir tasas de aceptacion y throughput en hardware de consumo.
- Despliegue de un MoE grande en una unica GPU: sirve como referencia practica de cuantizacion groupwise-int y gestion de KV cache rk4v4 para servir un 35B-A3B en 24 GB de VRAM.
- Generacion de contenido creativo sin filtros: util para escritura de ficcion o guiones donde los rechazos del modelo base resultan limitantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son mediciones del mantenedor:

| Metrica | Valor |
|---|---|
| Aceptacion de borrador, cabeza MTP original de Ornith | 32,19 % |
| Aceptacion de borrador, cabeza MTP de Shisa (destilacion KL) | 60,51 % |
| Decodificacion en RTX 3090 (NInfer v0.16.1, rk4v4, CUDA graphs, MTP4) | 175-330 tokens/s en peticiones de prompt corto |
| Latencia al primer token, imagen 1920x1080 | 0,9-1,5 s |
| Contexto con mas de 110K tokens activos (NInfer-3090 v0.6) | Bucles de repeticion ocasionales; mitigado con watchdog |

Estos datos son comprobaciones puntuales, no benchmarks controlados, y la velocidad en contexto largo con v0.16.1 no se ha medido.

## Requisitos de hardware

- VRAM: el artefacto esta pensado para 24 GB (RTX 3090); la descarga ocupa 21,23 GiB y la torre de vision se aloja en RAM del sistema.
- GPU recomendada: RTX 3090 con el backend Don-Chad/ninfer-3090 v0.16.1 (Windows x64). Otras GPU pueden funcionar con NInfer upstream, pero no esta verificado para este artefacto.
- GPU de consumo: si, cabe en RTX 3090; no hay datos para otras consumer GPU.
- Despliegue: exclusivamente backend NInfer (formato contenedor v3; versiones v0.6.x y anteriores no pueden cargarlo). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 175-330 tokens/s en decodificacion con prompts cortos y 0,9-1,5 s al primer token en imagenes 1080p, medidos en la maquina del mantenedor.
- Software adicional: Python 3 en PATH, launcher `launch-ornith-3090.py` y watchdog obligatorio en el puerto 8080.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Abliterated-MTP-NInfer | 35B totales / 3B activos | 237.568 tokens | Apache 2.0 | Solo formato `.ninfer` con backend NInfer |
| huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated (base) | 35B totales / 3B activos | No disponible | Apache 2.0 | Pesos estandar en Hugging Face |
| shisa-ai/Ornith-1.5-35B-A3B-MTP-ONLY | Cabeza MTP para Ornith 35B-A3B | No aplica | No disponible | Cabeza MTP aislada |
| z-lab/Qwen3.6-35B-A3B-DFlash | 35B totales / 3B activos | No disponible | No disponible | Modulo DFlash |

No se dispone de datos de rendimiento comparativos entre estas variantes mas alla de la tasa de aceptacion del borrador MTP.

## Limitaciones y advertencias

- Artefacto ligado a un backend concreto: requiere NInfer v0.16.1 o superior y contenedor v3; no es portable a otros motores de inferencia.
- Solo validado en la maquina del mantenedor (RTX 3090, Windows); el comportamiento en otros equipos es desconocido.
- Watchdog obligatorio: en la version anterior se observaron bucles infinitos con mas de ~110K tokens activos; no se ha confirmado si v0.16.1 los reproduce.
- Modelo abliterated y etiquetado como no apto para todas las audiencias: puede generar contenido sensible, ofensivo o inseguro sin filtros, lo que exige supervision y politicas de uso en produccion.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones de fidelidad publicadas.
- Idiomas soportados no documentados; el rendimiento multilingue es incierto.
- Rendimiento en contexto largo con v0.16.1 sin medir; los datos de throughput corresponden a prompts cortos.
- Las cifras de 35B/3B provienen del nombre del modelo y no estan confirmadas en la model card.
- Licencia Apache 2.0 declarada, pero las licencias de los componentes base (cabeza MTP de Shisa, DFlash de z-lab) no se detallan y conviene verificarlas antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Draqen/Ornith-1.5-35B-A3B-Abliterated-MTP-NInfer
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Cabeza MTP de Shisa: https://huggingface.co/shisa-ai/Ornith-1.5-35B-A3B-MTP-ONLY
- Modulo DFlash: https://huggingface.co/z-lab/Qwen3.6-35B-A3B-DFlash
- Backend NInfer-3090 v0.16.1: https://github.com/Don-Chad/ninfer-3090/releases/tag/v0.16.1-rtx3090
- NInfer upstream: https://github.com/Neroued/ninfer
