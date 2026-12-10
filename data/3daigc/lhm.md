# 3DAIGC/LHM

## Resumen

LHM (Large Animatable Human Reconstruction Model) es un modelo de reconstruccion 3D de humanos animables a partir de una sola imagen, desarrollado por el equipo 3DAIGC. Se trata de un modelo feed-forward que genera una representacion 3D completa y animable de una persona en segundos, sin necesidad de optimizacion por instancia ni de multiples vistas. El modelo se publico junto al paper arXiv:2503.10625 y esta disponible en Hugging Face con licencia CC-BY-4.0.

La relevancia de LHM radica en su enfoque feed-forward: frente a metodos de reconstruccion que requieren optimizacion iterativa o captura multivista, LHM infiere la geometria y la estructura animable en una sola pasada. Se entrena sobre un dataset de video a gran escala con una perdida de reconstruccion de imagen, lo que le confiere capacidad de generalizacion a escenarios del mundo real diversos.

El repositorio principal `3DAIGC/LHM` ocupa 42.8 GB e incluye los pesos del modelo. Existen variantes publicadas por el mismo autor: `LHM-500M`, `LHM-500M-HF` y `LHM-1B`, que corresponden a configuraciones de 500 millones y 1000 millones de parametros respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo feed-forward de reconstruccion 3D humana animable (detalle arquitectonico no disponible en la informacion proporcionada) |
| Parametros totales | Variantes de 500M y 1B (segun repositorios LHM-500M y LHM-1B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (repo de 42.8 GB; se descarga via `snapshot_download`) |

## Arquitectura y entrenamiento

LHM es un modelo feed-forward disenado para reconstruir un humano 3D animable a partir de una unica imagen. La model card indica que se entrena sobre un dataset de video a gran escala utilizando una perdida de reconstruccion de imagen, lo que le permite generalizar a escenarios reales diversos. No se detalla en la informacion proporcionada el tipo exacto de backbone (transformer, hibrido, etc.), el numero de tokens de entrenamiento ni la composicion del dataset.

La innovacion principal es la inferencia en una sola pasada (feed-forward) que produce una representacion 3D animable en segundos, evitando optimizaciones por instancia. No se especifica en la informacion disponible si se emplearon tecnicas de RLHF, DPO u otras etapas de alineacion, ni detalles sobre atencion lineal o decodificacion especulativa.

## Capacidades

- Reconstruccion 3D de humanos animables a partir de una sola imagen (image-to-3D).
- Generacion de mallas/representaciones 3D con estructura apta para animacion.
- Generalizacion a escenarios del mundo real diversos gracias al entrenamiento sobre video a gran escala.
- Inferencia rapida en segundos (feed-forward, sin optimizacion por instancia).
- Variantes de distinto tamano (500M y 1B) para equilibrar calidad y coste.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el modelo opera sobre imagenes, no texto).
- Capacidades especiales (vision, audio, thinking mode): vision de entrada (imagen); no se documentan otras.

## Casos de uso

- Creacion de avatares 3D animables para videojuegos: a partir de una foto del usuario, LHM genera un humano 3D animable en segundos, adecuado para pipelines de generacion de avatares en produccion.
- Previsualizacion rapida en estudios de animacion: los artistas pueden obtener un borrador 3D animable de un personaje desde un concept art en una sola imagen, acelerando la iteracion.
- Realidad aumentada y virtual: generacion de avatares 3D animables para experiencias de RA/RV a partir de una selfie, gracias a la inferencia feed-forward de baja latencia.
- Moda y comercio electronico: reconstruccion 3D animable de modelos a partir de fotos de catalogo para probadores virtuales y demostraciones de prendas.
- Telepresencia y videollamadas volumetricas: creacion de representaciones 3D animables del interlocutor desde un unico frame, habilitando comunicacion volumetrica.
- Investigacion en vision por computador: linea base reproducible (pesos publicos, licencia CC-BY-4.0) para tareas de reconstruccion 3D humana y animacion.
- Generacion de contenido para redes sociales: conversion de fotos en avatares 3D animables para contenido interactivo, aprovechando la rapidez del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 42.8 GB en disco, lo que incluye pesos de las variantes; la VRAM necesaria dependera de la variante (500M o 1B) y del pipeline de reconstruccion.
- GPU recomendadas: no disponible de forma explicita. Por el tamano de las variantes (500M-1B), es razonable esperar que quepan en GPUs de consumo modernas, pero no se confirma en la informacion.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: descarga via `huggingface_hub.snapshot_download`; existe un Hugging Face Space (`3DAIGC/LHM`) y un repositorio GitHub (`aigc3d/LHM`) con instrucciones de uso. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo image-to-3D).
- Latencia y throughput: la model card indica inferencia "en segundos"; no se proporcionan cifras concretas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de reconstruccion 3D humana animable con datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre video a gran escala, podria heredar sesgos de representacion del dataset.
- Riesgo de alucinacion geometrica: al ser un modelo generativo feed-forward, puede producir geometria plausible pero incorrecta en poses o prendas no vistas.
- Limitaciones de contexto o idioma: el modelo opera sobre imagenes; el unico idioma declarado es "en", sin que se documenten capacidades de texto.
- Restricciones de licencia: licencia CC-BY-4.0, que permite uso comercial con atribucion; conviene revisar los terminos exactos y la atribucion requerida. La model card menciona Apache-2.0 en un badge, lo que genera ambiguedad sobre la licencia efectiva; debe verificarse antes de uso en produccion.
- Caveat para produccion: no se documentan garantias de calidad, limites de resolucion de entrada ni condiciones de fallo; se recomienda validacion en el dominio objetivo.
- El repositorio principal ocupa 42.8 GB, lo que implica requisitos de almacenamiento y descarga considerables.

## Enlaces

- Hugging Face: https://huggingface.co/3DAIGC/LHM
- Paper (arXiv): https://arxiv.org/pdf/2503.10625
- Pagina del proyecto: https://aigc3d.github.io/projects/LHM/
- Hugging Face Space: https://huggingface.co/spaces/3DAIGC/LHM
- Repositorio GitHub: https://github.com/aigc3d/LHM/tree/main
- Variante 500M-HF: https://huggingface.co/3DAIGC/LHM-500M-HF
- Variante 500M: https://huggingface.co/3DAIGC/LHM-500M
- Variante 1B: https://huggingface.co/3DAIGC/LHM-1B
