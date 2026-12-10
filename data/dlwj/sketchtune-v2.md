# dlwj/sketchtune-v2

## Resumen

SketchTune v2 es un modelo neuronal de elevación 2D→3D de figuras de palo (stick figures) desarrollado por el usuario dlwj. Convierte dibujos esquemáticos de personas —incluidos monigotes infantiles con cabezas sobredimensionadas o trazos incompletos— en un rig 3D con rotaciones articulares, todo dentro de un único grafo ONNX pensado para ejecutarse en el navegador mediante WebGPU. El modelo tiene 1,69 millones de parámetros y pesa 6,61 MB en FP32 (3,32 MB en FP16), lo que lo sitúa en la categoría de modelos ultraligeros de inferencia en el cliente.

El problema que resuelve es concreto: los pipelines acoplados de estimación de pose 2D→3D suelen fallar con dibujos casuales, inclinando los cuerpos hacia atrás o descartando extremidades cuando la proporción cabeza-cuerpo no es realista. SketchTune v2 desacopla ambas etapas dentro de un mismo grafo: primero detecta 15 puntos anatómicos sobre el trazo con mapas de calor DSNT y después eleva esas coordenadas normalizadas a rotaciones 3D excluyendo explícitamente el radio de la cabeza dibujada del cálculo de profundidad.

Es relevante por su enfoque de despliegue: inferencia de 8,1 ms p50 y 9,4 ms p95 en Chrome WebGPU sin cómputo de servidor, lo que habilita estudios de animación en vivo en el navegador. La licencia Apache 2.0 y el formato ONNX facilitan su integración en aplicaciones web sin dependencias de backend.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX unico con dos etapas: parser espacial DSNT de 15 landmarks (Stage A) y elevador 3D invariante a escala con K=3 (Stage B); ajuste final por Huber-IRLS de similitud 2D con clamp de roll de ±35° |
| Parametros totales | 1,69 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32 (6,61 MB) y FP16 (3,32 MB) |
| Idiomas soportados | No disponible (modelo no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32 y FP16) y checkpoint PyTorch (.pt) |

## Arquitectura y entrenamiento

SketchTune v2 es una red de vision de un solo grafo con dos etapas encadenadas. La Stage A es un parser espacial basado en DSNT (Differentiable Spatial to Numerical Transform) que detecta mapas de calor de 15 articulaciones anatomicas y su visibilidad directamente sobre los trazos de tinta. La Stage B es un elevador 3D invariante a escala con K=3 que transforma los landmarks 2D normalizados en rotaciones de rig 3D, excluyendo de forma explicita el radio de la cabeza dibujada del calculo de profundidad. El resultado se reajusta al plano del papel mediante una similitud 2D resuelta con Huber-IRLS y un clamp de roll de ±35°.

El entrenamiento utiliza el dataset publicado por el autor, `dlwj/sketchtune-dataset`, orientado a monigotes infantiles y dibujos casuales (identificado como EXP-064 en la model card). No se especifican en la informacion disponible el numero de tokens ni la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables en un modelo de vision de este tipo). La innovacion tecnica destacable es el desacoplamiento de las dos etapas dentro de un unico grafo ONNX, que evita los fallos tipicos de los CNNs acoplados ante proporciones no realistas.

## Capacidades

- Elevacion 2D→3D de figuras de palo dibujadas a mano, incluyendo monigotes infantiles con cabezas de 2-3 veces el tamano real.
- Deteccion de 15 landmarks anatomicos 2D con mapas de calor DSNT y estimacion de visibilidad.
- Prediccion de rotaciones de rig 3D a partir de los landmarks normalizados.
- Invariancia a escala y posicion: salida identica a nivel de bit en garabatos de 0,35x colocados en una esquina.
- Guarda contra alucinacion: no genera extremidades inexistentes ante circulos sueltos o lineas aisladas.
- Robustez de verticalidad: 100% de uprightness en la evaluacion Child-Stick Gauntlet.
- Recuperacion de piernas: 100% de leg recall en la misma evaluacion.
- Ejecucion en navegador mediante WebGPU (Chrome), sin computo de servidor.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Estudio de animacion en vivo en el navegador: el modelo eleva el monigote dibujado por el usuario a un rig 3D en 8,1 ms p50, permitiendo previsualizacion instantanea mientras se dibuja, sin backend.
- Herramienta educativa de dibujo: ninos y principiantes dibujan figuras de palo y ven el resultado en 3D al instante; la invariancia a escala y la guarda contra alucinacion evitan artefactos con trazos incompletos.
- Prototipado rapido de personajes: generacion de rigs 3D basicos a partir de bocetos para iterar poses antes de modelar en herramientas de animacion.
- Aplicaciones web offline-first: al pesar 6,61 MB en FP32 y ejecutarse en WebGPU, puede empaquetarse en una PWA que funcione sin conexion.
- Filtro o preprocesado en pipelines de captura de movimiento: conversion de bocetos a poses 3D iniciales que luego se refinan con datos reales.
- Demos interactivas y instalaciones: integracion en espacios de Hugging Face o webs de museo donde el usuario dibuja y obtiene un rig animable en tiempo real.
- Generacion de contenido para juegos indie: creacion de esqueletos 3D provisionales a partir de conceptos dibujados a mano para prototipos rapidos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Uprightness | 100% |
| Leg recall | 100% |
| Error en articulaciones distales | 1,6% de la diagonal del cuerpo |
| Guarda contra alucinacion | Cero extremidades alucinadas en circulos sueltos o lineas aisladas |
| Invariancia a escala y posicion | Salida identica a nivel de bit en garabatos de 0,35x en esquina |
| Latencia WebGPU (Chrome) | 8,1 ms p50 / 9,4 ms p95 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible; las metricas anteriores son internas del autor sobre el conjunto Child-Stick Gauntlet.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB; el modelo FP32 ocupa 6,61 MB y el FP16 3,32 MB, por lo que cabe en cualquier GPU integrada o discreta.
- GPU recomendadas: cualquier GPU con soporte WebGPU en Chrome (integradas Intel/AMD, Apple Silicon, NVIDIA GTX/RTX, AMD Radeon). No requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo de la ultima decada, e incluso en GPUs integradas.
- Opciones de despliegue: ONNX Runtime Web con WebGPU, ONNX Runtime nativo, y el checkpoint PyTorch para exportaciones propias. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables).
- Latencia y throughput: 8,1 ms p50 y 9,4 ms p95 en Chrome WebGPU, lo que equivale a mas de 100 inferencias por segundo en el cliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SketchTune v2 | 1,69 M | No aplica | Elevacion 2D→3D de stick figures en ONNX/WebGPU | Apache 2.0 | Hugging Face |
| SketchTune v1 | No disponible | No aplica | Version archivada del mismo autor | No disponible | Hugging Face (archivado) |
| Otros elevadores 2D→3D de pose | No disponible | No aplica | No se dispone de datos comparativos en la informacion proporcionada | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en figuras de palo; no funciona con fotografias, renders ni dibujos realistas de personas.
- La salida es un rig 3D de rotaciones articulares, no una malla ni un modelo volumetrico; no genera geometria de superficie.
- El clamp de roll de ±35° limita la orientacion del cuerpo y puede recortar poses muy inclinadas.
- No se especifican sesgos conocidos en la informacion disponible, aunque al entrenarse con un dataset propio de monigotes infantiles podria heredar sesgos de ese conjunto.
- Riesgo de alucinacion bajo segun la evaluacion del autor, pero limitado a los escenarios probados (circulos sueltos y lineas aisladas); no hay validacion independiente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de ONNX Runtime Web y WebGPU, cuya disponibilidad varia segun navegador y sistema operativo.
- No hay datos publicados sobre el numero de muestras del dataset de entrenamiento ni sobre validacion externa.
- El repositorio muestra 0 descargas y 0 likes, por lo que no existe evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dlwj/sketchtune-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/dlwj/sketchtune-dataset
- Version anterior archivada: https://huggingface.co/dlwj/sketchtune-v1
- Demo en vivo (Space): https://huggingface.co/spaces/dlwj/sketchtune
