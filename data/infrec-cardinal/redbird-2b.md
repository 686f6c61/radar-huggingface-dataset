# InfRec-Cardinal/RedBird-2B

## Resumen

RedBird-2B es un modelo de enrutamiento (model routing) multimodal desarrollado por InfRec · Cardinal AI Lab. Su funcion no es generar contenido final, sino puntuar y seleccionar, entre un conjunto de backends candidatos, cual producira la mayor calidad para una peticion dada. Recibe la descripcion de la tarea, modalididades de entrada (texto, imagen, fotogramas de video, audio) y un contrato de salida, y devuelve un `selected_model` junto con una puntuacion normalizada 0-1 por cada backend elegible.

El modelo se construye sobre Qwen3.5-2B mediante fine-tuning supervisado del backbone (incluyendo el codificador de vision, procesador y tokenizador) mas un adaptador LoRA de rango 16 y cabezas de enrutamiento (`router_heads.safetensors`) con proyeccion de audio. Su relevancia actual radica en que aborda un problema practico de los pipelines multimodales: decidir de forma automatica que generador (por ejemplo, de malla 3D a partir de imagen) usar antes de invocar un backend costoso.

El checkpoint completo ocupa unos 8,95 GB y se distribuye bajo la RedBird Community License 1.0, que permite servicio comercial gratuito dentro de umbrales de 10.000 usuarios activos y 100.000 USD de ingresos mensuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer Qwen3.5-2B con fine-tuning supervisado + adaptador LoRA (rango 16) + cabezas de enrutamiento |
| Parametros totales | 2B en el backbone (parametros del adaptador y cabezas no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo usa BF16 en CUDA y FP32 en CPU) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | RedBird Community License 1.0 (`redbird-community-1.0`) |
| Formato de pesos | safetensors (backbone en 3 shards, `adapter/`, `router_heads.safetensors`) |

## Arquitectura y entrenamiento

RedBird-2B parte de Qwen3.5-2B, cuyo backbone se modifico mediante supervised fine-tuning, conservando el codificador de vision, el procesador y el tokenizador. Sobre ese backbone se anade un adaptador LoRA de rango 16 (epoch 1, step 2.497, seleccionado por perdida de desarrollo) y unas cabezas de enrutamiento separadas que producen la puntuacion de calidad por backend. Para entradas largas, el enrutador promedia los logits por ventana ponderados por el numero de tokens de contenido original antes de ordenar los modelos elegibles.

El sistema incorpora procesamiento multimodal: imagenes, fotogramas de video con marcas de tiempo y audio. Para audio, la primera peticion carga el modelo LAION CLAP (`clap-htsat-unfused`), que puede inicializarse desde una copia local para uso offline. El vocabulario de backends es fijo: 32 identificadores definidos en `router_config.json`. No se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Enrutamiento de modelos: devuelve `selected_model` y un mapa `scores` descendente con calidad estimada normalizada 0-1 por backend candidato.
- Evaluacion multimodal de la peticion: texto, imagen, fotogramas de video (con timestamps) y audio.
- Contratos de salida: permite especificar modalidad, tarea y formatos requeridos (por ejemplo `modality: 3d`, `task: image_to_3d`, `required_formats: ["glb"]`).
- Presets especializados: `--3d` incluye siete backends de evaluacion (cinco generadores 3D y dos agentes de codigo con Blender); `--candidates` permite subconjuntos reducidos.
- Puntuacion independiente por backend: las puntuaciones no suman 1 y se interpretan como calidad normalizada.
- Capacidad multilingue limitada a ingles y chino.
- No requiere credenciales, endpoints ni servicios de ejecucion de backends para calcular la clasificacion.

## Casos de uso

- Enrutamiento image-to-3D: dada una imagen de referencia y un contrato de salida `glb`, el modelo selecciona el generador 3D mas adecuado entre los candidatos disponibles; la aplicacion envia despues la peticion al backend elegido para crear la malla.
- Modelado mecanico: con el preset `--3d` y tareas de modelado mecanico, el enrutador elige entre generadores 3D y agentes de codigo con Blender segun la calidad esperada.
- Orquestacion de pipelines multimodales: antes de invocar un backend costoso de video o audio, RedBird puntua los candidatos y evita ejecuciones innecesarias.
- Seleccion dinamica de proveedor en produccion: con 32 identificadores de backend en el vocabulario fijo, permite cambiar de proveedor subyacente sin reentrenar el enrutador.
- Filtrado previo de peticiones: descartar backends que no cumplen el contrato de salida (formatos requeridos) antes de lanzar la generacion.
- Evaluacion comparativa de backends: usar las puntuaciones 0-1 para monitorizar la calidad esperada de cada backend a lo largo del tiempo.
- Despliegue offline: el enrutamiento de texto e imagen usa solo los ficheros del repositorio; con una copia local de CLAP tambien funciona offline para audio.

## Benchmarks y rendimiento

Evaluacion del enrutador usando la calidad registrada del backend seleccionado. La linea base fija elige el backend con mayor puntuacion en los ejemplos comunes de entrenamiento de cada benchmark y metrica. Calidad normalizada en escala 0-100.

| Evaluacion | Entradas de test compartidas | RedBird-2B | Linea base fija |
|---|---:|---:|---:|
| Media macro sobre 31 grupos benchmark-metrica | 22.373 de 23.270 | 78,054 | 77,933 |
| P3D-Bench, image to 3D | 78 de 80 | 76,576 | 76,450 |
| MechBench-36, modelado mecanico | 7 de 7 | 88,836 | 88,836 |

Excluyendo los 13 ejemplos de Terminal-Bench, el enrutador de 2B queda 0,303 puntos por debajo de la linea base fija en los 30 grupos restantes. Los subconjuntos 3D son pequenos, por lo que la diferencia frente a la linea base es marginal.

## Requisitos de hardware

- VRAM estimada: el release completo ocupa unos 8,95 GB en disco; en inferencia usa BF16 en CUDA y FP32 en CPU (VRAM exacta no disponible).
- GPU recomendadas: no disponible en la informacion proporcionada; se indica compatibilidad con dispositivos CUDA.
- GPU de consumo: no se especifica; el tamano del checkpoint (8,95 GB) sugiere que no cabe en GPUs de gama media sin cuantizacion, pero no hay datos confirmados.
- Opciones de despliegue: inferencia via `redbird.py` y `redbird_inputs.py` incluidos en el repositorio; descarga con `hf download` o `ms download` (ModelScope). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de enrutamiento similares en la informacion disponible. La evaluacion interna compara RedBird-2B frente a una linea base fija (no un modelo) y frente a otros dos tamanos de enrutador evaluados, cuyos resultados no se detallan.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RedBird-2B | 2B (backbone) | no disponible | RedBird Community 1.0 | Hugging Face, ModelScope |
| Linea base fija (no neuronal) | no aplica | no aplica | no aplica | interna |
| Enrutadores de otros tamanos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las ganancias frente a la linea base fija son minimas (78,054 frente a 77,933 en la media macro) y negativas al excluir Terminal-Bench (-0,303 puntos).
- Los subconjuntos 3D son pequenos (78 de 80 en P3D-Bench, 7 de 7 en MechBench-36), por lo que los resultados tienen alta varianza.
- El autor recomienda probar con peticiones y backends propios antes de desplegar.
- Requiere el release completo: los tres shards de `backbone/`, `adapter/` y `router_heads.safetensors`; un snapshot parcial no funciona y los pesos originales de Qwen no sustituyen al checkpoint fine-tuneado.
- Vocabulario de backends fijo de 32 identificadores; los IDs pueden diferir de los nombres actuales de las APIs.
- Idiomas limitados a ingles y chino.
- Licencia: servicio comercial gratuito solo dentro de 10.000 usuarios activos y 100.000 USD de ingresos mensuales por grupo (afiliados y despliegues derivados incluidos); superar cualquiera de los dos umbrales exige acuerdo separado.
- El backbone Qwen subyacente conserva su licencia Apache 2.0 original; los modelos y servicios externos mantienen sus propios terminos.
- No se dispone de datos sobre sesgos, tasa de alucinacion ni longitud de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/InfRec-Cardinal/RedBird-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo de audio CLAP: https://huggingface.co/laion/clap-htsat-unfused
- Licencia (LICENSE) y version zh-CN (LICENSE.zh-CN.md), NOTICE, LICENSE-Qwen, COMMERCIAL.md, candidates.json y router_config.json: referenciados en el repositorio de Hugging Face.
