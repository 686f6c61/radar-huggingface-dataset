# kareemgameel/Swooplet-Omni-2B

## Resumen

Swooplet-Omni-2B es un modelo multimodal "any-to-any" de 2.200 millones de parámetros (1,73 mil millones para el componente de lenguaje y 0,47 mil millones para visión y audio) desarrollado por el usuario kareemgameel sobre el modelo base LiquidAI/LFM3-Omni-2B de Liquid AI. Su propósito es controlar un ordenador de forma local y sin conexión: recibe una orden escrita o hablada y responde con la acción concreta a ejecutar (clic, escritura, desplazamiento, pulsación de teclas, arrastre, movimiento de ventanas o rellenado de hojas de cálculo), ya sea a partir de la lista de botones de la pantalla o analizando una captura de pantalla.

El modelo está afinado con los conjuntos de datos ServiceNow/GroundCUA, xlangai/AgentNet y macpaw-research/Screen2AX-Task, y se distribuye en formato GGUF con una versión cuantizada Q4_K_M de 1,39 GB que funciona en un Apple M1 con 8 GB de RAM. Su relevancia actual radica en que ofrece "computer use" y GUI grounding de forma totalmente local en hardware de consumo, con latencias de 0,15 s para comandos escritos y 0,24 s para comandos hablados una vez leída la lista de botones.

La licencia es lfm1.0 (etiquetada como "other" en el Hub) y el único idioma declarado es inglés. El repositorio ocupa 3,9 GB y el modelo acumula 4.943 descargas y 18 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LiquidAI/LFM3-Omni-2B, multimodal any-to-any) |
| Parametros totales | 2.200 millones (1,73 mil millones de lenguaje + 0,47 mil millones de visión y audio); metadatos del Hub: 1.728.801.600 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; se menciona explícitamente Q4_K_M (versión pequeña, 1,39 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF |
| Pipeline | any-to-any |
| Modelo base | LiquidAI/LFM3-Omni-2B |
| Tamano del repositorio | 3,9 GB |

## Arquitectura y entrenamiento

No se proporciona detalle sobre la arquitectura interna más allá de que el modelo es multimodal "any-to-any" y que consta de dos componentes diferenciados: 1,73 mil millones de parámetros para lenguaje y 0,47 mil millones para visión y audio ("eyes and ears"). El modelo base es LiquidAI/LFM3-Omni-2B de Liquid AI, sobre el cual se ha realizado un ajuste fino orientado a computer use y GUI grounding.

El entrenamiento se apoya en tres conjuntos de datos: ServiceNow/GroundCUA, xlangai/AgentNet y macpaw-research/Screen2AX-Task. No se indica el número de tokens, la composición detallada del dataset ni si hubo fases de RLHF o DPO. Como innovación técnica destacable, el modelo emplea un procedimiento de dos pasadas para localizar clics en capturas de pantalla: una primera mirada a toda la pantalla (0,6 megapíxeles) y una segunda pasada de "close-up" sobre la zona candidata, lo que mejora la precisión de localización (por ejemplo, de 65,5 % a 74,0 % en GroundCUA con pantallas reservadas).

## Capacidades

- Generación de acciones de control de ordenador a partir de comandos escritos o hablados: clic, escritura, desplazamiento (scroll), pulsación de teclas, arrastre, movimiento de ventanas y rellenado de hojas de cálculo.
- GUI grounding: localización de elementos en capturas de pantalla, con modo de una pasada y modo de dos pasadas (primera mirada + close-up).
- Comprensión de voz: acepta comandos hablados (probado con voces sintéticas, no con personas reales).
- Selección de acciones a partir de una lista de botones de la pantalla o de la propia captura.
- Gestión de comandos de varios pasos en una misma frase (dos pasos en una oración: 25/25 en todas las variantes probadas).
- Detección de espera cuando la frase aún no ha terminado o no es todavía un comando (30/30 en la mayoría de variantes).
- Reconocimiento de preguntas sobre la pantalla y de situaciones en las que el elemento solicitado no está en la lista.
- Dictado de palabras y escritura de texto corto.
- Capacidad de "notice that a text should be written" y de distinguir cuándo debe escribir texto.
- No se menciona soporte explícito de tool calling, function calling ni de agentes multi-paso autónomos más allá de la descomposición en pasos que realiza la aplicación Swooplet.

## Casos de uso

- Automatización de escritorio local sin conexión: el modelo recibe órdenes escritas o habladas y devuelve la acción a ejecutar (clic, tecla, scroll), lo que permite construir asistentes de escritorio que funcionan íntegramente en el dispositivo con una cuantización Q4_K_M de 1,39 GB.
- Control por voz de aplicaciones de escritorio: con latencias de 0,24 s para comandos hablados una vez leída la lista de botones, es adecuado para interfaces de accesibilidad o manos libres en Mac, Windows y Linux.
- Rellenado de hojas de cálculo: el modelo incluye pruebas específicas de "Spreadsheets" (20/25 en comandos escritos y 21-22/25 en hablados), por lo que puede emplearse para introducir datos en celdas a partir de instrucciones en lenguaje natural.
- Localización de elementos en pantalla (GUI grounding) para pipelines de automatización de pruebas: con un 83,8 % en ScreenSpot-v2 (escritorio) y un 74,0 % en GroundCUA con pantallas reservadas usando el modo close-up, sirve para identificar botones y campos en interfaces cambiantes.
- Asistente de accesibilidad para personas con movilidad reducida: el modelo traduce una orden verbal en acciones concretas de ratón y teclado, y la aplicación Swooplet añade el movimiento físico del cursor y la confirmación antes de borrar.
- Automatización de tareas administrativas repetitivas en Mac: las pruebas con programas de Mac (Screen2AX, 72,1 % con close-up) y con clics de personas en Mac (AgentNet, 63,4 %) indican que puede usarse para reproducir flujos de trabajo en aplicaciones nativas.
- Integración en aplicaciones propias: el modelo es completo y utilizable en proyectos de terceros, con los mismos archivos y tres pasos de instalación en Windows, Mac y Linux, lo que facilita incrustarlo en herramientas de automatización internas.

## Benchmarks y rendimiento

Resultados de comandos (pantallas, frases y voces reservadas para test; voces sintéticas):

| Prueba | Modelo completo, Kaggle T4 | Versión pequeña (Q4_K_M), Apple M1 |
|---|---|---|
| Comandos escritos | 431/457 (94,3 %) | 435/457 (95,2 %) |
| Comandos hablados | 393/434 (90,6 %) | 388/434 (89,4 %) |

Desglose por tipo de comando (modelo completo / versión pequeña, escritos y hablados):

| Tipo de comando | Escrito, completo | Hablado, completo | Escrito, pequeño | Hablado, pequeño |
|---|---|---|---|---|
| Elegir de la lista de botones | 60/60 | 57/58 | 60/60 | 55/58 |
| Abrir una aplicación | 20/20 | 19/20 | 20/20 | 19/20 |
| Dos pasos en una frase | 25/25 | 25/25 | 25/25 | 25/25 |
| Esperar mientras la frase no termina | 25/25 | 25/25 | 25/25 | 25/25 |
| Esperar cuando aún no es un comando | 30/30 | 30/30 | 30/30 | 29/30 |
| Detectar que debe escribir texto | 25/25 | 25/25 | 25/25 | 25/25 |
| Sliders, interruptores y campos | 25/25 | 24/25 | 25/25 | 24/25 |
| Mostrar dónde está algo | 24/25 | 23/23 | 25/25 | 23/23 |
| Detectar que no está en la lista | 19/20 | 16/19 | 20/20 | 15/19 |
| Pulsar teclas | 29/30 | 26/30 | 30/30 | 24/30 |
| Pulsar teclas, segundo conjunto | 13/15 | 13/15 | 12/15 | 15/15 |
| Escribir palabras dictadas | 28/30 | 16/19 | 29/30 | 16/19 |
| Escribir palabras dictadas, segundo conjunto | 19/20 | 7/13 | 19/20 | 7/13 |
| Scroll | 24/30 | 26/30 | 25/30 | 26/30 |
| Scroll, segundo conjunto | 13/15 | 11/15 | 13/15 | 9/15 |
| Arrastrar, mover ventanas, repetir tecla | 22/25 | 17/25 | 22/25 | 17/25 |
| Hojas de cálculo | 20/25 | 21/25 | 20/25 | 22/25 |
| Detectar una pregunta sobre la pantalla | 10/12 | 12/12 | 10/12 | 12/12 |

Clics sobre captura de pantalla (modelo completo; primera mirada vs. con close-up):

| Prueba | Primera mirada | Con close-up |
|---|---|---|
| ScreenSpot-v2, escritorio | 279/334 (83,5 %) | 280/334 (83,8 %) |
| GroundCUA, pantallas reservadas | 131/200 (65,5 %) | 148/200 (74,0 %) |
| Botones con nombre en pantallas GroundCUA | 120/179 (67,0 %) | 128/179 (71,5 %) |
| Programas de Mac (Screen2AX) | 27/43 (62,8 %) | 31/43 (72,1 %) |
| Clics de personas en Mac (AgentNet) | 114/191 (59,7 %) | 121/191 (63,4 %) |

Comparativa con modelo del mismo tamaño:

| | ScreenSpot-v2, escritorio | GroundCUA, pantallas reservadas |
|---|---|---|
| Swooplet-Omni-2B, con close-up | 280/334 (83,8 %) | 148/200 (74,0 %) |
| GUI-Owl-1.5-2B, una mirada a 2 megapíxeles | 301/334 (90,1 %) | 123/200 (61,5 %) |

En Mac, con la versión pequeña y 100 capturas de GroundCUA: 61 aciertos en la primera mirada y 73 con close-up; el modelo base LFM3-Omni-2B obtenía 51 de 100 antes del ajuste fino (una mirada).

## Requisitos de hardware

- Versión pequeña cuantizada (Q4_K_M, ambos archivos): 1,39 GB, ejecutada en un Apple M1 con 8 GB de RAM.
- Modelo completo: probado en una GPU Kaggle T4 para las pruebas de comandos.
- GPU NVIDIA y AMD: no probadas con estos archivos; se indica que están soportadas por llama.cpp.
- Latencias medidas con Q4_K_M en Apple M1 (GPU de 8 núcleos, 8 GB) y llama.cpp b13368: comando escrito con lista ya leída, 0,15 s de mediana y 0,25 s para el 10 % más lento; comando hablado, 0,24 s de mediana y 0,35 s para el 10 % más lento; primera mirada a una captura nueva, 2,13 s; close-up, 0,86 s.
- Despliegue: formato GGUF compatible con llama.cpp; la aplicación Swooplet (código y descargas en GitHub) se apoya en este modelo y añade el movimiento del ratón, la transcripción en vivo con Earlybird-29M y la descomposición de peticiones largas en pasos.
- Compatibilidad de sistemas: los mismos archivos y tres pasos de instalación en Windows de 64 bits, Mac y Linux; probado en Windows Server 2025 sin GPU y Ubuntu 24.04 sin GPU con 6 comandos de ejemplo correctos en ambos casos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GUI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swooplet-Omni-2B | 2,20 mil millones (1,73 lenguaje + 0,47 visión/audio) | No disponible | ScreenSpot-v2 83,8 %; GroundCUA 74,0 % (con close-up) | lfm1.0 | GGUF en Hugging Face |
| GUI-Owl-1.5-2B | No disponible | No disponible | ScreenSpot-v2 90,1 %; GroundCUA 61,5 % | No disponible | No disponible |
| LiquidAI/LFM3-Omni-2B (modelo base) | 2 mil millones (según nombre) | No disponible | 51/100 en las mismas 100 capturas de GroundCUA (una mirada) | No disponible | En Hugging Face |

Swooplet-Omni-2B supera a GUI-Owl-1.5-2B en GroundCUA (74,0 % frente a 61,5 %), un conjunto cercano a sus datos de entrenamiento, mientras que GUI-Owl es mejor en ScreenSpot-v2 (90,1 % frente a 83,8 %). Frente a su modelo base LFM3-Omni-2B, el ajuste fino mejora la localización de 51/100 a 61/100 en la primera mirada (73/100 con close-up) sobre las mismas capturas.

## Limitaciones y advertencias

- Solo inglés: el único idioma declarado es "en".
- Las pruebas de voz se hicieron con voces sintéticas; no se ha probado con personas reales hablando.
- Las tarjetas GPU NVIDIA y AMD no se han probado con estos archivos (solo se indica que llama.cpp las soporta).
- La aplicación Swooplet está en versión de prueba temprana y su versión para Windows todavía no puede controlar el ordenador.
- La licencia lfm1.0 ("other") impone condiciones que deben revisarse antes de uso comercial; no se detallan en la información disponible.
- Riesgo de alucinación en la localización de elementos: en GroundCUA con pantallas reservadas la precisión es del 74,0 %, y en AgentNet (clics de personas en Mac) del 63,4 %, por lo que conviene validar las acciones antes de ejecutarlas.
- El modelo no ejecuta las acciones por sí mismo: la aplicación anfitriona debe mover el ratón, mostrar las palabras en vivo, dividir peticiones largas en pasos y pedir confirmación antes de borrar.
- El modo close-up añade dos pasadas de visión (2,13 s + 0,86 s en M1) frente a una sola mirada, lo que afecta a la latencia en capturas nuevas.
- No se dispone de datos sobre longitud de contexto, sesgos conocidos ni composición detallada del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kareemgameel/Swooplet-Omni-2B
- Modelo base LiquidAI/LFM3-Omni-2B: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Aplicación Swooplet (código y descargas): https://github.com/kareem-g/swooplet
- Modelo de transcripción Earlybird-29M: https://huggingface.co/sahilmahendrakar/Earlybird-29M
- Vídeo de animación: https://huggingface.co/kareemgameel/Swooplet-Omni-2B/resolve/main/motion.mp4
- Vídeo de demostración: https://huggingface.co/kareemgameel/Swooplet-Omni-2B/resolve/main/demo.mp4
- Miniatura: https://huggingface.co/kareemgameel/Swooplet-Omni-2B/resolve/main/thumbnail.png
- Licencia: https://huggingface.co/kareemgameel/Swooplet-Omni-2B/blob/main/LICENSE
