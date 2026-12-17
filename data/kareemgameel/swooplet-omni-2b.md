# kareemgameel/Swooplet-Omni-2B

## Resumen

Swooplet-Omni-2B es un modelo multimodal "any-to-any" de 2,20 mil millones de parámetros (1,73 B en el componente de lenguaje y 0,47 B en el de visión y audio) desarrollado por kareemgameel como ajuste fino de LiquidAI/LFM3-Omni-2B. Su propósito es el control de ordenador offline: recibe una orden escrita o hablada y responde con la acción correspondiente (clic, escritura, desplazamiento, pulsación de teclas, arrastre, movimiento de ventanas o rellenado de hojas de cálculo), ya sea a partir de una lista de botones de la pantalla o de una captura de imagen.

El modelo está pensado para ejecutarse en dispositivo, con un tamaño de 1,39 GB en su versión cuantizada Q4_K_M y una latencia medida de 0,15 s para comandos escritos y 0,24 s para comandos hablados en un Apple M1 con 8 GB de RAM, una vez leída la lista de botones. Se entrenó sobre los datasets ServiceNow/GroundCUA, xlangai/AgentNet y macpaw-research/Screen2AX-Task, y se distribuye en formato GGUF con licencia lfm1.0. Es relevante ahora porque propone un agente de uso de ordenador completamente local, sin dependencia de la nube, con soporte de voz y grounding de interfaz gráfica en un modelo de tamaño reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal any-to-any LiquidAI/LFM3-Omni-2B) |
| Parametros totales | 2,20 mil millones (1,73 B de lenguaje + 0,47 B de visión y audio; metadatos del Hub: 1.728.801.600) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF), más LoRA en safetensors |
| Idiomas soportados | inglés (en) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | GGUF (modelo y proyector mmproj), safetensors (LoRA) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la información disponible; el modelo parte de LiquidAI/LFM3-Omni-2B, un modelo multimodal any-to-any de Liquid AI, y se ajusta mediante LoRA (el archivo `swooplet_lora.safetensors` contiene 40,4 millones de parámetros entrenados, 0,16 GB). El componente de lenguaje tiene 1,73 B de parámetros y el componente multimodal ("ojos y oídos") 0,47 B.

El entrenamiento se realizó sobre tres datasets: ServiceNow/GroundCUA (grounding de interfaz gráfica), xlangai/AgentNet (clics de personas en Mac) y macpaw-research/Screen2AX-Task (programas de Mac). El modelo implementa una estrategia de dos pasadas para el grounding visual: una primera mirada a la captura completa (0,6 megapíxeles) y una segunda pasada de "close-up" sobre la zona alrededor del punto localizado. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de acciones de control de ordenador: clic, escritura, desplazamiento, pulsación de teclas, arrastre, movimiento de ventanas y rellenado de hojas de cálculo.
- Entrada de comandos escritos y hablados (voz), con detección de cuándo la frase aún no es una orden completa y conviene esperar.
- Grounding visual sobre capturas de pantalla mediante dos pasadas (vista completa y close-up).
- Selección de acciones a partir de una lista de botones de la pantalla.
- Escritura de texto dictado y de textos breves.
- Detección de que un elemento solicitado no está en la lista de botones.
- Reconocimiento de preguntas sobre la pantalla.
- Capacidad any-to-any (texto, voz, imagen) heredada del modelo base.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso más allá de las órdenes de dos pasos en una misma frase.

## Casos de uso

- Automatización de escritorio offline: el modelo recibe una orden escrita o hablada y devuelve la acción concreta (clic, tecla, desplazamiento) para que una aplicación local la ejecute, sin conexión a la nube, con latencias de 0,15 a 0,24 s en un Apple M1.
- Asistentes por voz en dispositivo: al soportar comandos hablados y detectar frases incompletas (25/25 en espera mientras la frase no termina), es adecuado para dictado de acciones y texto por voz en equipos con 8 GB de RAM.
- Rellenado de hojas de cálculo: el modelo incluye una categoría específica de pruebas para hojas de cálculo (20/25 en comandos escritos), por lo que puede integrarse en flujos de entrada de datos tabulares.
- Grounding de interfaz gráfica para agentes de computer-use: con un 83,8 % en ScreenSpot-v2 (escritorio) y un 74,0 % en GroundCUA con close-up, sirve como localizador de elementos en capturas para pipelines de automatización de GUI.
- Control de aplicaciones de Mac: entrenado con datos de programas de Mac (Screen2AX) y clics humanos (AgentNet), es aplicable a la automatización de aplicaciones nativas de macOS.
- Automatización de pulsaciones de teclas y atajos: cubre categorías específicas de pulsación de teclas (29/30 y 13/15 en comandos escritos), útil para macros y flujos de productividad.
- Despliegue en hardware de consumo: con 1,39 GB en disco y unos 2 GB de memoria libre, puede embeberse en aplicaciones de escritorio para usuarios finales.

## Benchmarks y rendimiento

Resultados de comandos (pantallas, formulaciones y voces fuera de entrenamiento; voces sintéticas):

| Prueba | Modelo completo, Kaggle T4 | Versión pequeña (Q4_K_M), Apple M1 |
|---|---|---|
| Comandos escritos | 431/457 (94,3 %) | 435/457 (95,2 %) |
| Comandos hablados | 393/434 (90,6 %) | 388/434 (89,4 %) |

Grounding sobre captura de pantalla (modelo completo):

| Prueba | Primera mirada | Con close-up |
|---|---|---|
| ScreenSpot-v2, escritorio | 279/334 (83,5 %) | 280/334 (83,8 %) |
| GroundCUA, pantallas no vistas | 131/200 (65,5 %) | 148/200 (74,0 %) |
| Botones con nombre en pantallas GroundCUA | 120/179 (67,0 %) | 128/179 (71,5 %) |
| Programas de Mac (Screen2AX) | 27/43 (62,8 %) | 31/43 (72,1 %) |
| Clics humanos en Mac (AgentNet) | 114/191 (59,7 %) | 121/191 (63,4 %) |

Comparativa de grounding:

| Modelo | ScreenSpot-v2, escritorio | GroundCUA, no vistas |
|---|---|---|
| Swooplet-Omni-2B, con close-up | 280/334 (83,8 %) | 148/200 (74,0 %) |
| Swooplet-2B (v1), una mirada a 1 MP | 113/120 (94,2 %) | 57/80 (71,3 %) |
| GUI-Owl-1.5-2B, una mirada a 2 MP | 301/334 (90,1 %) | 123/200 (61,5 %) |

Latencia medida con Q4_K_M en Apple M1 (8 GB, llama.cpp b13368): 0,15 s (mediana) para comando escrito con lista ya leída, 0,24 s para comando hablado, 2,13 s para la primera mirada a una captura nueva y 0,86 s para el close-up. Leer una lista nueva de unos 50 botones tarda entre 0,7 y 1 s.

## Requisitos de hardware

- VRAM/memoria estimada: unos 2 GB de memoria libre durante el funcionamiento y hasta 1,5 GB de memoria del proceso; 1,39 GB en disco para Q4_K_M (modelo + mmproj).
- GPU recomendadas: no se han probado GPU NVIDIA ni AMD; por el uso de memoria, una tarjeta con 4 GB debería ser suficiente según el autor.
- GPU de consumo: funciona en Apple M1 con 8 GB (8 núcleos de GPU); uso de GPU del 96 % para comandos y 98 % para capturas, solo mientras responde.
- Sin GPU: funciona pero lentamente; una versión anterior de tamaño similar tardaba a menudo 10-20 s por comando en un servidor pequeño y hasta un minuto o más al mirar la pantalla.
- Despliegue: GGUF con llama.cpp (probado con b13368), con archivo de modelo y proyector mmproj; también se ofrece LoRA en safetensors.
- Latencia y throughput: 0,15 s (comando escrito) y 0,24 s (hablado) en M1 con Q4_K_M; consumo en vatios no medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | ScreenSpot-v2 (escritorio) | GroundCUA (no vistas) | Licencia |
|---|---|---|---|---|---|
| Swooplet-Omni-2B | 2,20 B (1,73 B lenguaje + 0,47 B multimodal) | Control de ordenador con voz, teclado y grounding | 83,8 % con close-up | 74,0 % con close-up | lfm1.0 |
| Swooplet-2B (v1) | no disponible | Solo clics sobre captura | 94,2 % (muestra aleatoria distinta) | 71,3 % | no disponible |
| GUI-Owl-1.5-2B | no disponible (2B por nombre) | Grounding de GUI | 90,1 % | 61,5 % | no disponible |
| LiquidAI/LFM3-Omni-2B (base) | 2 B | Any-to-any | 51/100 en 100 capturas GroundCUA (antes de entrenar) | no disponible | no disponible |

La comparación con v1 es aproximada porque se evaluó sobre una parte aleatoria de las mismas pruebas; en GroundCUA ambos modelos están muy igualados y en ScreenSpot v1 es claramente superior.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Las pruebas de voz se hicieron con voces sintéticas; no se ha evaluado con personas reales hablando.
- Riesgo de alucinación en la localización de elementos: en GroundCUA (pantallas no vistas) acierta el 74,0 % con close-up, y en clics humanos de Mac (AgentNet) solo el 63,4 %; en botones con nombre de GroundCUA, el 71,5 %.
- En ScreenSpot-v2 es inferior a Swooplet-2B v1 (83,8 % frente a 94,2 %) y a GUI-Owl-1.5-2B (90,1 %).
- Rendimiento débil en algunas categorías de comandos hablados: dictado de palabras (16/19 y 7/13), pulsación de teclas (26/30 y 13/15) y desplazamiento (26/30 y 11/15).
- No probado en GPU NVIDIA ni AMD; el rendimiento sin GPU es muy lento (10-20 s por comando, hasta un minuto o más con captura).
- Licencia lfm1.0 (other): deben revisarse las restricciones de uso comercial antes de desplegarlo en producción.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; es un ajuste fino reciente sin validación comunitaria.
- El consumo energético en vatios no se ha medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kareemgameel/Swooplet-Omni-2B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Swooplet-2B (v1): https://huggingface.co/kareemgameel/Swooplet-2B
- Dataset ServiceNow/GroundCUA: https://huggingface.co/datasets/ServiceNow/GroundCUA
- Dataset xlangai/AgentNet: https://huggingface.co/datasets/xlangai/AgentNet
- Dataset macpaw-research/Screen2AX-Task: https://huggingface.co/datasets/macpaw-research/Screen2AX-Task
