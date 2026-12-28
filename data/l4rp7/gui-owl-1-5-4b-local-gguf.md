# L4rp7/gui-owl-1.5-4b-local-gguf

## Resumen

GUI-Owl-1.5-4B-Local es una distribucion en formato GGUF del modelo vision-lenguaje `mPLUG/GUI-Owl-1.5-4B-Instruct`, preparada por el desarrollador L4rp7 (proyecto `gui-owl-local`, obra de Shlok Bendkule) para ejecutar agentes de interfaz grafica en hardware de consumo mediante llama.cpp. Sobre el checkpoint base se ha aplicado un LoRA fusionado en FP16 con un adaptador de grounding basado en el token `ACTOR` (ID `151669`), y se ha anadido una cabeza de puntero bilineal independiente en FP32 (`BilinearPointerHead`, archivo `best_pointer_head.npz`) que no requiere PyTorch en tiempo de inferencia.

El modelo resuelve la tarea de GUI grounding: dado un captura de pantalla y una instruccion en lenguaje natural, localizar el elemento de la interfaz sobre el que hay que actuar. Es relevante porque combina un VLM de 4.022.468.096 parametros con cuantizacion mixta PQ-BA-WSC en un paquete de 3,19 GB (2,55 GiB de pesos principales, 430 MiB de `mmproj` y 2,52 MiB de cabeza de puntero), lo que permite desplegarlo en GPU consumer sin infraestructura de servidor.

El checkpoint base es Qwen3-VL (segun los tags de la model card) y la licencia declarada es Apache 2.0. La model card reporta resultados zero-shot en ScreenSpot-v2 con la estrategia de dos etapas ZoomClick.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (VLM) basada en Qwen3-VL, con LoRA fusionado y cabeza bilineal de puntero externa |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | PQ-BA-WSC: base Q4_K_M + `attn_q=q8_0` + `attn_k=q8_0` + `mmproj=q8_0` |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`gui-owl-1.5-4b-pqbawsc-q4km.gguf`, `mmproj-q8_0.gguf`) + NPZ FP32 (`best_pointer_head.npz`) |

## Arquitectura y entrenamiento

El punto de partida es `mPLUG/GUI-Owl-1.5-4B-Instruct`, un modelo vision-lenguaje de 4.022.468.096 parametros que, segun los tags del repositorio, se apoya en la arquitectura Qwen3-VL. Encima se ha entrenado un LoRA que, tras fusionarse en FP16, incorpora un adaptador de grounding con el token especial `ACTOR` (ID `151669`) para marcar el punto objetivo en la imagen.

La inferencia combina dos componentes: el GGUF principal con cuantizacion mixta PQ-BA-WSC (Q4_K_M en los pesos generales y q8_0 en las matrices de atencion Q/K y en el proyector multimodal `mmproj`) y una cabeza de puntero bilineal en FP32 almacenada en `best_pointer_head.npz`, que opera sin PyTorch. El entrenamiento del adaptador se realizo en Kaggle con 2xT4 en FP16 durante 10,5 horas, con 2.272 pasos sobre 36.352 muestras. La model card no detalla la composicion del dataset de entrenamiento, ni si hubo RLHF o DPO.

## Capacidades

- GUI grounding: localizacion de elementos de interfaz a partir de una captura de pantalla y una instruccion en lenguaje natural.
- Estrategia de dos etapas ZoomClick: una primera localizacion seguida de un zoom sobre la region candidata para refinar el punto objetivo.
- Comprension visual (vision-lenguaje) sobre capturas de pantalla de escritorio y moviles.
- Compatible con llama.cpp y con el sidecar `gui-owl-local`, que expone la inferencia a traves de un servidor propio.
- Tags que indican `endpoints_compatible` y `conversational`, por lo que el paquete puede servir como modelo conversacional en endpoints compatibles.
- Soporte de tool calling, agentes multi-paso, modo thinking, audio o multilingueidad: no documentado en la informacion disponible.

## Casos de uso

- Automatizacion de escritorio RPA: el sidecar `gui-owl-local` recibe una captura y una instruccion, devuelve coordenadas del elemento objetivo y un agente las traduce en clics y teclas. La cabeza bilineal de puntero en FP32 aporta la salida de coordenadas sin necesidad de PyTorch.
- Agentes de navegador: para formularios y paginas web con elementos similares, el modo ZoomClick hace una primera deteccion global y un zoom sobre la region candidata para desambiguar antes de ejecutar la accion.
- Testing automatizado de aplicaciones de escritorio: generar pasos de interaccion a partir de enunciados en lenguaje natural y validar que los elementos esperados existen y son localizables en la captura actual.
- Asistentes de accesibilidad: traducir instrucciones habladas o escritas a acciones sobre la interfaz, usando la captura como estado del entorno y la etiqueta `ACTOR` como referencia del punto a pulsar.
- Ejecucion local de agentes de computer-use en portatiles con GPU consumer: el paquete completo ocupa 3,19 GB, por lo que cabe en una RTX 4060 de 8 GB en cuantizacion Q4_K_M y no exige conectividad a la nube.
- Integracion en pipelines CI/CD de validacion de UI: ejecutar el grounding en cada cambio de interfaz y comparar la localizacion de los elementos criticos frente a una linea base, con el paquete GGUF distribuido como artefacto versionado.
- Prototipado de agentes con cuantizacion mixta: comparar `attn_q`/`attn_k` en q8_0 frente a cuantizaciones mas agresivas para medir el impacto en precision de grounding sobre esta carga concreta.

## Benchmarks y rendimiento

Resultados zero-shot en `lmms-lab/ScreenSpot-v2` reportados en la model card, medidos sobre el checkpoint FP16:

| Benchmark | Configuracion | Acierto |
|---|---|---|
| ScreenSpot-v2 completo (n = 1.272) | Etapa 1 | 74,92 % |
| ScreenSpot-v2 completo (n = 1.272) | ZoomClick 2 etapas | 86,56 % (+11,64 pp) |
| ScreenSpot-v2 subconjunto Desktop (n = 200) | Etapa 1 | 83,5 % |
| ScreenSpot-v2 subconjunto Desktop (n = 200) | ZoomClick 2 etapas | 93,0 % (3,0 % en el paso 0) |

Las cifras corresponden al checkpoint FP16 tras 2.272 pasos y 36.352 muestras. La model card no publica el resultado del paquete GGUF Q4_K_M ni el del checkpoint base sin adaptador.

## Requisitos de hardware

- VRAM para inferencia: el paquete pesa 3,19 GB (2,55 GiB el GGUF Q4_K_M, 430 MiB el `mmproj` q8_0 y 2,52 MiB la cabeza npz en FP32). Con overhead de contexto y vision, se puede operar en GPUs de 8 GB.
- GPU recomendadas: cualquier GPU consumer de 8 GB o mas (RTX 4060 8 GB, RTX 4070 12 GB, RTX 4080/4090); en el lado profesional, A100 y H100 son suficientes con holgura, aunque el modelo esta pensado para inferencia local.
- Consumer GPU: si, el rango objetivo son tarjetas de 8 GB en adelante.
- Opciones de despliegue: llama.cpp y el servidor `engine.gui_owl.server` del repositorio `gui-owl-local`. El tag `endpoints_compatible` sugiere compatibilidad con endpoints que acepten GGUF. No se mencionan vLLM, Ollama ni TGI en la documentacion disponible.
- Latencia y rendimiento: no disponibles; no se publican medidas de throughput ni de tiempo por inferencia.

## Comparativa con modelos similares

No se han publicado comparativas directas contra otros modelos de la misma categoria en la informacion disponible. Como referencias por tamano y tarea:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| L4rp7/gui-owl-1.5-4b-local-gguf | 4.022.468.096 | No disponible | Apache 2.0 | GGUF en Hugging Face |
| mPLUG/GUI-Owl-1.5-4B-Instruct (base) | 4.022.468.096 | No disponible | No disponible | Hugging Face |
| Otros VLM de 4B orientados a UI | No disponible | No disponible | No disponible | No disponible |

La unica comparacion interna documentada es la del adaptador frente a su estado inicial (3,0 % -> 83,5 % en el subconjunto Desktop en etapa 1), que no constituye una comparativa entre modelos.

## Limitaciones y advertencias

- Solo se han publicado metricas de grounding sobre ScreenSpot-v2; no hay datos de tareas de agentes de varios pasos ni de ejecucion real de acciones.
- Los resultados de ScreenSpot-v2 corresponden al checkpoint FP16; no se ha publicado el rendimiento de la version cuantizada Q4_K_M, que es precisamente la que se distribuye en este repositorio.
- No hay informacion sobre sesgos, idiomas soportados, longitud de contexto ni calidad multilingue.
- Riesgo de alucinacion en la localizacion de elementos inexistentes o ambiguos: la cabeza de puntero siempre devuelve coordenadas, por lo que el agente debe validar la accion antes de ejecutarla.
- El paquete depende del codigo externo `gui-owl-local` (sidecar en Python y sandbox de co-ejecucion en Rust); el GGUF por si solo no expone la cabeza de puntero ni la logica de ZoomClick.
- La licencia Apacha 2.0 cubre el paquete; conviene verificar la licencia del modelo base `mPLUG/GUI-Owl-1.5-4B-Instruct` antes de un uso comercial, ya que no esta declarada en la informacion disponible.
- Repositorio con 0 descargas y 0 likes y publicado el mismo dia de la ficha: es un artefacto reciente y sin validacion de la comunidad.
- En produccion, la precision del grounding puede degradarse con escalas de pantalla, temas oscuros, interfaces con muchos elementos pequenos o capturas comprimidas; no hay estudios publicados al respecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/L4rp7/gui-owl-1.5-4b-local-gguf
- Modelo base: https://huggingface.co/mPLUG/GUI-Owl-1.5-4B-Instruct
- Repositorio de codigo `gui-owl-local`: https://github.com/l4rp7/gui-owl-local
- Dataset de evaluacion ScreenSpot-v2: https://huggingface.co/datasets/lmms-lab/ScreenSpot-v2
