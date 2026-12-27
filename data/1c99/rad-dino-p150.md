# 1c99/rad-dino-p150

## Resumen

RAD-DINO es un codificador visual ViT-B/14 de 86,6 millones de parametros entrenado con autosupervision DINOv2 sobre radiografias de torax, desarrollado por Microsoft Health Futures. Esta ficha cubre el paquete `1c99/rad-dino-p150`, una distribucion derivada del modelo original `microsoft/rad-dino` con pesos sin modificar, empaquetada para ejecutarse sobre hardware Tenstorrent p150. El modelo resuelve un problema concreto: la extraccion de representaciones densas de imagenes medicas sin depender de supervisores de texto (como CLIP), lo que se traduce en embeddings de 768 dimensiones de la token CLS mas una rejilla de 37x37 tokens de parche para tareas de segmentacion y recuperacion.

La relevancia es doble. Por un lado, RAD-DINO es una referencia en codificadores medicales autosupervisados, con un articulo publicado en Nature Machine Intelligence (2025) y un preprint en arXiv:2401.10815. Por otro, este repositorio demuestra un caso de despliegue de inferencia en aceleradores Tenstorrent con dos perfiles de precision (`fast` y `accurate`), un servidor HTTP propio en el puerto 20000 y un clasificador logistico de neumonia ajustado sobre 600 radiografias pediatricas del conjunto Kermany. No es un modelo generativo ni un chat: es un extractor de caracteristicas de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/14 (Vision Transformer, patch 14x14, 12 capas, dimension 768) |
| Parametros totales | 86,6 M |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no aplica (entrada fija de 518x518 px en rejilla de 37x37 parches) |
| Tipos de cuantizacion | bf16 (pesos), con matmuls y LayerNorm en HiFi4/HiFi2 segun perfil; acumulacion fp32 |
| Idiomas soportados | no disponible (modelo de vision; no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado en contenedor Docker con `tt-model-manager` 0.1.0, schema 5.1) |

## Arquitectura y entrenamiento

El modelo base es un ViT-B/14 con 86,6 millones de parametros, entrenado mediante autosupervision DINOv2 sobre radiografias de torax. El preprocesado replica la receta del procesador original: conversion a RGB, redimensionado para que el lado corto mida 518 px con interpolacion bicubica y recorte central a 518x518. La salida incluye el token CLS tras la LayerNorm final (768 valores) y, bajo peticion, la rejilla de 37x37 tokens de parche de 768 valores cada uno (1369 filas en `npy` float32, 4,2 MB antes de base64). No se dispone del numero de tokens de entrenamiento, composicion del dataset ni detalles de RLHF/DPO para este paquete; la model card remite a la documentacion del modelo original.

La innovacion tecnica del paquete reside en la implementacion para Tenstorrent p150. El perfil `fast` (por defecto) ejecuta pesos bf16, matmuls y LayerNorm en HiFi4 y atencion en HiFi2, todo con acumulacion fp32 y flujo residual en fp32. El perfil `accurate` eleva todos los matmuls, la atencion y la LayerNorm a HiFi4 con acumulacion fp32. El paquete incluye ademas una sonda de regresion logistica sobre el embedding CLS, ajustada con 600 radiografias pediatricas de Kermany, que devuelve una probabilidad de neumonia.

## Capacidades

- Extraccion de caracteristicas de imagen: embedding CLS de 768 dimensiones tras la LayerNorm final, recomendado para clasificacion, recuperacion y clustering.
- Exportacion opcional de tokens de parche (`return_patch_tokens: true`) en rejilla 37x37x768, con fila `r*37+c` correspondiente al parche de 14x14 px en la posicion (r, c) del recorte de 518x518.
- Sonda de neumonia incluida: probabilidad `p_pneumonia = 1 / (1 + exp(-logit))` a partir de un clasificador logistico; se puede omitir con `probe: false`.
- Entrada de imagen 8-bit JPEG o PNG, hasta 50 Mpx; escala de grises convertida a RGB; aspecto hasta 4:1; imagenes de 16 bits rechazadas (hay que ventanearlas a 8 bits).
- Servidor HTTP propio en el puerto 20000 con `POST /predict`, `GET /health` y `GET /info`; `GET /v1/models` es un stub, no una API de chat compatible con OpenAI.
- Sin soporte de tool calling, agentes, razonamiento multilingue, generacion de texto, vision generativa, audio ni modo de pensamiento.
- Campos desconocidos en la peticion devuelven HTTP 422.

## Casos de uso

- Recuperacion de imagenes medicas similares: el embedding CLS de 768 dimensiones permite construir indices vectoriales sobre radiografias de torax y recuperar casos parecidos; la ventana fija de 518x518 no requiere gestion de contexto variable.
- Clustering no supervisado de cohortes: los tokens de parche (1369 x 768) permiten agrupar estudios por patrones locales, util en exploracion de datos de investigacion.
- Entrenamiento de sondas lineales: el modelo entrega directamente el embedding recomendado por la model card original para ajustar clasificadores lineales por tarea sobre un dataset etiquetado propio.
- Deteccion provisional de neumonia en investigacion: la sonda logistica incluida devuelve una probabilidad calibrada sobre el dataset Kermany; sirve como linea base en experimentos, no como clasificador clinico.
- Segmentacion semantica con decodificadores ligeros: los tokens de parche con geometria explicita (fila r, columna c) alimentan cabezas de segmentacion sobre regiones pulmonares.
- Validacion de pipelines de inferencia en Tenstorrent p150: los perfiles `fast` y `accurate` permiten medir el impacto de precision en una misma arquitectura dentro de un flujo de despliegue en contenedor Docker.
- Extraccion de caracteristicas batch para modelos multimodales posteriores: el embedding CLS puede servir como entrada congelada a un LLM medico que consuma representaciones visuales.
- Control de calidad de datos: detectar imagenes fuera de dominio (por ejemplo, 16-bit sin ventanear) o duplicados por similitud de embeddings antes de entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este paquete no incluye metricas comparativas; remite a la documentacion del modelo original `microsoft/rad-dino` para detalles de entrenamiento y evaluacion.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el paquete esta disenado para Tenstorrent p150, no para GPU. Los pesos bf16 ocupan aproximadamente 0,35 GB en disco.
- Hardware objetivo: Tenstorrent p150 (perfiles `fast` y `accurate`, malla P150).
- GPU consumer: no soportada en esta distribucion; para uso en GPU habria que utilizar el checkpoint original `microsoft/rad-dino` con PyTorch/Transformers.
- Opciones de despliegue: `tt serve 1c99/rad-dino-p150` (requiere Tenstorrent CLI y Docker) o `tt-model serve 1c99/rad-dino-p150` sin la CLI. El servidor escucha en el puerto 20000 o en el siguiente libre.
- Primer arranque: compilacion de kernels para el dispositivo, que tarda varios minutos; el servidor esta listo cuando registra `Application startup complete`.
- Latencia y throughput: no disponibles; la respuesta incluye campos `timing_ms` (decode, lock_wait, preprocess, model_call, probe, total) que permiten medirlos en cada ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | Licencia | Hardware |
|---|---|---|---|---|---|
| `1c99/rad-dino-p150` (este) | 86,6 M | 518x518 px, JPEG/PNG 8 bits | CLS 768 + parches 37x37x768 + sonda neumonia | MIT | Tenstorrent p150 |
| `microsoft/rad-dino` | 86,6 M | misma receta 518x518 | CLS 768 + parches | MIT (segun repositorio base) | GPU/CPU via PyTorch/Transformers |
| Otros codificadores de radiografia DINOv2 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con el propio modelo base: el paquete p150 preserva los pesos sin modificar y anade el empaquetado para Tenstorrent, el servidor HTTP y la sonda de neumonia. No se dispone de datos de otros codificadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La sonda de neumonia se ajusto con 600 radiografias pediatricas de Kermany y no es un clasificador para atencion al paciente; la model card lo declara explicitamente.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el entrenamiento sobre radiografias de torax implica un dominio estrecho y no cubre otras modalidades de imagen.
- Riesgo de alucinacion: no aplica en sentido de generacion de texto; el riesgo es que la sonda o los embeddings generalicen mal fuera de la distribucion de entrenamiento.
- Limitaciones de entrada: solo JPEG o PNG de 8 bits; las imagenes de 16 bits se rechazan y hay que ventanearlas previamente. Aspecto maximo 4:1 y 50 Mpx.
- API no compatible con OpenAI: `GET /v1/models` es un stub; cualquier integracion debe adaptarse al esquema propio de `/predict` y a los campos `image`, `return_patch_tokens` y `probe`.
- Licencia MIT: permite uso comercial y modificacion, pero la responsabilidad clinica y regulatoria del uso de un modelo medico recae sobre el integrador.
- El primer arranque compila kernels durante varios minutos; no es adecuado para escenarios que requieran arranque instantaneo.
- No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset original en esta ficha.

## Enlaces

- Repositorio del paquete en Hugging Face: https://huggingface.co/1c99/rad-dino-p150
- Modelo base: https://huggingface.co/microsoft/rad-dino
- Articulo en Nature Machine Intelligence (2025): https://www.nature.com/articles/s42256-024-00965-w
- Preprint arXiv:2401.10815: https://arxiv.org/abs/2401.10815
- Herramienta de empaquetado tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Requisitos previos de la CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
