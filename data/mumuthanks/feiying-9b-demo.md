# Mumuthanks/FeiYing-9B-Demo

## Resumen
FeiYing-9B-Demo (飞影) es un modelo multimodal de tipo image-text-to-text publicado por Mumuthanks, obtenido mediante fine-tuning supervisado de Qwen/Qwen3.5-9B. Su proposito es actuar como cerebro de un agente de control de navegador: dado un captura de pantalla, un objetivo del usuario y contexto reciente opcional, emite comandos orientados a linea como `CLICK 500 450`, `TYPE "green"` o `KEY Enter`, con coordenadas normalizadas de 0 a 1000 en cada eje.

Es una demo de investigacion pensada para probar control de navegador de baja latencia e interrumpible en una sola RTX 4090 junto al runtime FeiYing. La gestion de interrupciones, el reconocimiento de audio, el control del navegador y la memoria se ejecutan fuera del modelo; este checkpoint solo consume imagenes y texto.

El modelo tiene 9.000 millones de parametros (segun la nomenclatura del checkpoint base) y se distribuye con licencia Apache 2.0. La relevancia actual reside en su enfoque de GUI agent especializado en grounding visual y control en tiempo real, acompanado de resultados autoinformados en OSWorld-G, ScreenSpot-Pro y Skydive-Arena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text derivado de Qwen3.5-9B (no se detalla la arquitectura interna en la informacion disponible) |
| Parametros totales | 9B (segun la nomenclatura del checkpoint; recuento no verificado) |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; tamano del repo 19,3 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
FeiYing-9B-Demo parte de Qwen/Qwen3.5-9B como modelo base y se obtiene mediante fine-tuning supervisado (SFT) con ms-swift. Durante el ajuste se actualizan el modelo de lenguaje y el alineador visual, mientras que el backbone de vision permanece congelado. El entrenamiento se realizo durante una epoca con tamano de batch efectivo de 48 y un pico de learning rate que la model card no llega a detallar en la informacion proporcionada.

El checkpoint publicado corresponde a la version V3, paso de optimizador 418. La salida del modelo es un conjunto corto de acciones de navegador en formato de texto orientado a linea, con coordenadas normalizadas por eje (0-1000). Las tareas de reconocimiento de audio (Qwen3-ASR-1.7B en una GPU separada), gestion de interrupciones, control real del navegador y memoria se delegan al runtime externo FeiYing.

## Capacidades
- Generacion de comandos de accion para control de navegador a partir de capturas de pantalla y texto.
- Localizacion visual de controles (grounding) con coordenadas normalizadas de 0 a 1000 por eje.
- Interpretacion de instrucciones en lenguaje natural y contexto reciente opcional para generar secuencias cortas de acciones.
- Soporte para tareas de edicion colaborativa en tiempo real y seguimiento de instrucciones que cambian durante la ejecucion (evaluado en Skydive-Arena).
- Tareas de memoria de largo horizonte en escenarios de agente (evaluado en la tarea Courier).
- Capacidad multimodal image-text-to-text (entrada de imagen y texto).
- No se documentan en la informacion disponible capacidades de codigo general, matematicas, tool calling generico, ni modos de razonamiento extendido (etiquetas think).

## Casos de uso
- Automatizacion de tareas web repetitivas: el modelo recibe una captura del navegador y un objetivo, y propone acciones como clics, teclas y texto para completar el flujo; el runtime FeiYing ejecuta e interrumpe segun haga falta.
- Pruebas end-to-end de interfaces web: integrado en un pipeline de QA, los comandos generados pueden validar que botones y controles responden segun lo esperado tras cambios de UI.
- Asistentes de accesibilidad para control por voz: el runtime convierte instrucciones habladas (reconocidas con Qwen3-ASR-1.7B) en comandos de raton y teclado, y el modelo traduce cada instruccion mas la captura en acciones concretas.
- Soporte interactivo con interrupciones: en escenarios donde el usuario corrige o cambia la peticion mientras el agente trabaja, el modelo vuelve a generar acciones a partir de una observacion nueva.
- Automatizacion de formularios y relleno de datos: con instrucciones y capturas del formulario, el modelo emite secuencias `CLICK` y `TYPE` que el runtime aplica sobre los campos.
- Investigacion en GUI agents: punto de partida para reproducir evaluaciones de grounding (ScreenSpot-Pro, subconjunto OSWorld-G) y experimentar con adaptadores y estrategias de prompting.
- Demos de control de navegador de baja latencia en una GPU de consumo: pensado para ejecutarse en una unica RTX 4090 con el runtime FeiYing.

## Benchmarks y rendimiento

Resultados autoinformados por el autor (no enviados a los leaderboards oficiales):

| Benchmark | Tarea | Resultado | Desglose |
|---|---|---:|---|
| OSWorld-G | Localizar controles de escritorio (subconjunto de 510 elementos) | 71,37% | 364/510 objetivos acertados |
| ScreenSpot-Pro | Localizar controles en software profesional | 49,15% | 777/1581 objetivos acertados |
| Skydive-Arena · Studio | Coedicion de poster con instrucciones habladas cambiantes | 774/1000 | 4/5 niveles superados |
| Skydive-Arena · Courier | Seguimiento de pedidos con cambios de asiento y revisiones habladas | 736/1000 | 2/5 niveles superados |
| Skydive-Arena · Mean | Todas las tareas validas, ponderadas igual | 230,8/1000 | 12/13 validas en la configuracion original |

Comparacion indicada por el autor en las mismas 12 tareas de Skydive-Arena: FeiYing 230,8; Open-Skydive 235,0; Freefall 217,1 (evaluaciones separadas). En ScreenSpot-Pro, el autor situa a FeiYing (49,15%) por encima de Operator y de dos entradas de GPT-5 redimensionado, pero por debajo de Seed-1.5-VL. La media de 13 tareas, incluyendo una repeticion de la tarea That, es de 223,3/1000.

Desglose completo por categoria publicado por el autor:

| Categoria | Puntuaciones por tarea |
|---|---|
| Vision dinamica | Cups 284 · Penguin 138 |
| Coordinacion audiovisual | That 133 (repeticion) · Chorus 0 · Foley 35 |
| Colaboracion en tiempo real | Stop 318 · Studio 774 |
| Memoria de largo horizonte | Courier 736 · Festival 9 |
| Tareas combinadas | Duet 6 · Desk 413 · Mask 57 · Robot 0 |

Nota del autor: los logs historicos identifican el servicio V3 pero omiten hashes de pesos, por lo que no se puede verificar de forma independiente que correspondan exactamente a este release.

## Requisitos de hardware
- El autor apunta a ejecucion en una unica RTX 4090 para el caso de demo con el runtime FeiYing; no se detalla la cuantizacion empleada.
- Tamano del repo en safetensors: 19,3 GB, lo que sugiere pesos en precision alta (16 bits) para 9B parametros; la VRAM exacta de inferencia no esta disponible en la informacion proporcionada.
- GPU recomendadas por el autor: RTX 4090 para la demo; no se detallan alternativas de datacenter (A100, H100, etc.).
- Cabe en GPU de consumo segun el autor (RTX 4090), condicionado a la precision y a la gestion de imagenes de hasta 1920 pixeles de ancho usada en evaluacion.
- Opciones de despliegue: transformers; el runtime FeiYing (repositorio GitHub) para el bucle de control. No se documentan soportes de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el autor describe el objetivo como control de navegador de baja latencia e interrumpible, sin cifras.
- El escenario de evaluacion real-time uso una GPU separada para Qwen3-ASR-1.7B, por lo que el despliegue con voz requiere dos GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FeiYing-9B-Demo | 9B (Qwen3.5-9B finetune) | No disponible | ScreenSpot-Pro 49,15%; OSWorld-G subconjunto 71,37%; Skydive-Arena 230,8/1000 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible en la informacion | Incluido como referencia en los graficos del autor, sin cifras desglosadas | No indicada en la informacion | Hugging Face |
| Open-Skydive | No disponible | No disponible | Skydive-Arena 235,0 en las mismas 12 tareas (resultados publicados) | No disponible | No disponible |
| Freefall | No disponible | No disponible | Skydive-Arena 217,1 en las mismas 12 tareas (resultados publicados) | No disponible | No disponible |
| Seed-1.5-VL | No disponible | No disponible | Por encima de FeiYing en ScreenSpot-Pro segun el autor | No disponible | No disponible |

## Limitaciones y advertencias
- Modelo de demostracion de investigacion (research preview): no se indica que haya sido validado para uso en produccion.
- Las puntuaciones de benchmarks son autoinformadas; el autor no las ha enviado a leaderboards oficiales y no puede verificar que los logs historicos correspondan exactamente a este release.
- En Skydive-Arena hay tareas con puntuaciones muy bajas o cero (Chorus, Robot, Duet 6, Festival 9), lo que indica una cobertura muy desigual de escenarios.
- La tarea That tuvo que repetirse porque el agente silencio el audio; se anadio una advertencia de silencio a cada observacion.
- El modelo no gestiona interrupciones, audio ni memoria por si mismo: dependen del runtime FeiYing y de un ASR externo, lo que anade complejidad y requisitos de despliegue.
- Las coordenadas se normalizan por eje a 0-1000, por lo que el rendimiento depende de factores de escala y del procesamiento de imagenes (hasta 1920 pixeles de ancho en evaluacion); los prompts y el procesamiento varian entre informes externos, dificultando comparaciones limpias.
- Idiomas soportados no disponibles en la informacion proporcionada; no se puede garantizar calidad multilingue.
- Sesgos conocidos y riesgo de alucinacion: no documentados por el autor en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Fecha del checkpoint y numero de descargas y likes nulos en el momento de la consulta, indicio de un modelo muy reciente y sin adopcion verificada.

## Enlaces
- Hugging Face: https://huggingface.co/Mumuthanks/FeiYing-9B-Demo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Runtime FeiYing: https://github.com/thanksmumu/FeiYing
- Datos de benchmark en CSV: https://github.com/thanksmumu/FeiYing/blob/main/results/benchmarks.csv
- Skydive-Arena (MiniSkydive): https://github.com/MiG-NJU/MiniSkydive/tree/dcd095abbcc23d3f35b64e15087e6e940232bda9/skydive-arena
- Puntuaciones por tarea de Skydive-Arena: https://github.com/MiG-NJU/MiniSkydive/blob/dcd095abbcc23d3f35b64e15087e6e940232bda9/skydive-arena/README.md#per-task-leaderboard-1000-point-programmatic-scale
- OSWorld-G: https://github.com/xlang-ai/OSWorld-G/blob/daa6bd8e0e629f0917ad2984df930bf0bd967540/benchmark/OSWorld-G.json
- Leaderboard ScreenSpot-Pro: https://gui-agent.github.io/grounding-leaderboard/
- Snapshot ScreenSpot-Pro: https://github.com/gui-agent/grounding-leaderboard/blob/6b9262b785f66f5ba12ad4627dc36bbdfe874374/results/screenspot_pro.json
- Evaluacion Jedi: https://osworld-grounding.github.io/
- NorthCUA: https://arxiv.org/html/2611.02102v1#S6.T6
