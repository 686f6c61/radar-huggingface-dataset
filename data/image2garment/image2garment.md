# image2garment/Image2Garment

## Resumen

Image2Garment es un marco de investigacion presentado en el congreso 3DV 2027 que aborda un problema especifico de vision por computador y simulacion fisica: generar, a partir de una unica imagen de una prenda, un patron de costura y unos parametros fisicos de tejido que permitan simular la prenda sobre un cuerpo en movimiento. No es un modelo unico, sino un ecosistema de tres modelos encadenados (uno de prediccion de patron, otro de atributos de tejido y otro de parametros mecanicos) mas tres conjuntos de datos asociados.

El desarrollo corre a cargo del grupo image2garment, con apoyo parcial de LVMH y financiacion de la NSF y la agencia japonesa JST ASPIRE, y uso de los recursos GPU del cluster Marlowe de la Universidad de Stanford. La relevancia actual del proyecto radica en que cierra la brecha entre reconstruccion visual de ropa y simulacion fisica lista para produccion en videojuegos, efectos visuales o comercio electronico, un paso que habitualmente requiere intervencion manual de disenadores de patrones.

El repositorio `image2garment/Image2Garment` es un indice sin pesos propios: cada componente vive en un repositorio independiente y el acceso esta restringido a investigacion academica no comercial, con aprobacion manual caso por caso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los modelos son independientes: I2G-GarmentParticles, I2G-Attributes-Qwen3.5-9B, I2G-Mechanics-TabPFN) |
| Parametros totales | no disponible (el componente de atributos se basa en Qwen3.5-9B, resto no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (research-only, solo investigacion academica no comercial) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de los tres modelos. Por su nomenclatura y descripcion, el pipeline se compone de: I2G-GarmentParticles, que toma una imagen de prenda y predice un patron de costura (probablemente mediante representaciones de particulas); I2G-Attributes-Qwen3.5-9B, un modelo multimodal basado en Qwen3.5 de 9B que extrae de la imagen el material dominante, la estructura y la familia de tejido; e I2G-Mechanics-TabPFN, un modelo tabular basado en TabPFN que traduce los atributos de tejido en 18 parametros de simulacion fisica.

Los datos de entrenamiento se apoyan en tres datasets publicados en el mismo espacio: I2G-Attributes (etiquetas de tejido de 2.355 prendas de venta al por menor, sin imagenes), I2G-Mechanics (1.361 tejidos con composicion y parametros de simulacion) e I2G-Dynamics (40 prendas con patrones de costura y materiales). No se indica numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. Tampoco se documenta ninguna innovacion de decodificacion especulativa, atencion lineal u otras optimizaciones.

## Capacidades

- Prediccion de patron de costura a partir de una imagen de prenda (I2G-GarmentParticles).
- Clasificacion de atributos de tejido: material dominante, estructura y familia de tejido (I2G-Attributes-Qwen3.5-9B).
- Estimacion de 18 parametros mecanicos de simulacion fisica de tela (I2G-Mechanics-TabPFN).
- Generacion de prendas simulables sobre un cuerpo en movimiento, combinando patron y parametros fisicos.
- Soporte de tool calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponibles.
- Modos especiales (thinking, vision, audio): vision en el componente basado en Qwen3.5; resto no disponible.

## Casos de uso

- Efectos visuales y vestuario digital: a partir de una foto de referencia de una prenda de vestuario, el pipeline genera el patron y los parametros de tejido necesarios para simularla sobre un actor en una escena, evitando modelado manual en Marvelous Designer.
- Avatares y videojuegos: conversion de catalogo fotografico de ropa en activos simulables, permitiendo reutilizar las prendas en motores fisicos con comportamiento de tela coherente.
- Comercio electronico y prueba virtual: estimar parametros mecanicos realistas a partir de fotos de producto para alimentar simuladores de ajuste y caida de la prenda.
- Investigacion en computacion grafica: evaluacion de pipelines de reconstruccion y simulacion de ropa sobre el benchmark I2G-Dynamics (40 prendas con patrones y materiales).
- Generacion de datasets de tela: I2G-Mechanics (1.361 tejidos) puede usarse como fuente de verdad fisica para entrenar modelos de simulacion o aprendizaje por refuerzo sobre cloth.
- Diseño asistido de patrones: dar al disenador un patron inicial automatico como punto de partida editable, reduciendo el tiempo de iteracion.
- Clasificacion automatica de catalogo de tejidos: uso del componente I2G-Attributes-Qwen3.5-9B para etiquetar material y estructura a partir de imagenes de producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el componente de atributos se basa en Qwen3.5-9B, lo que situa su inferencia en el orden de las decenas de GB en precision completa (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles; el autor menciona GPU del cluster Marlowe de Stanford para entrenamiento y evaluacion, sin especificar modelo.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama, TGI ni similares).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no declara resultados comparativos ni modelos competidores.

## Limitaciones y advertencias

- Licencia research-only: solo investigacion academica no comercial. Cualquier uso comercial esta prohibido.
- Acceso restringido: cada repositorio se aprueba manualmente y por separado; hay que solicitar acceso por correo a selimcan@stanford.edu con el asunto "[Image2Garment]", indicando nombre, institucion y uso previsto.
- El repositorio principal no contiene pesos ni codigo descargable: es un indice de componentes.
- Riesgo de alucinacion: no cuantificado en la documentacion, pero el componente I2G-Attributes-Qwen3.5-9B es un modelo multimodal generativo, por lo que puede producir clasificaciones erroneas de tejido.
- Idiomas soportados: no disponibles; no se documentan.
- Contexto y cuantizaciones: no documentados, lo que dificulta estimar costes de despliegue.
- El pipeline depende de Marvelous Designer para generar nuevas simulaciones sobre el benchmark I2G-Dynamics, lo que anade dependencia de software propietario.

## Enlaces

- Repositorio principal: https://huggingface.co/image2garment/Image2Garment
- Modelo I2G-GarmentParticles: https://huggingface.co/image2garment/I2G-GarmentParticles
- Modelo I2G-Attributes-Qwen3.5-9B: https://huggingface.co/image2garment/I2G-Attributes-Qwen3.5-9B
- Modelo I2G-Mechanics-TabPFN: https://huggingface.co/image2garment/I2G-Mechanics-TabPFN
- Dataset I2G-Attributes: https://huggingface.co/datasets/image2garment/I2G-Attributes
- Dataset I2G-Mechanics: https://huggingface.co/datasets/image2garment/I2G-Mechanics
- Dataset I2G-Dynamics: https://huggingface.co/datasets/image2garment/I2G-Dynamics
- Pagina del proyecto: https://image2garment.github.io/
- Codigo: https://github.com/image2garment/Image2Garment
- Contacto de acceso y licencias: selimcan@stanford.edu
