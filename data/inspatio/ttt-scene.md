# inspatio/TTT-Scene

## Resumen

TTT-Scene 14B es un modelo de generacion de video orientado a la sintesis de vistas novedosas a partir de una imagen o un video de referencia. Lo desarrolla el usuario inspatio y se publica en Hugging Face bajo licencia Apache-2.0, con un unico peso en formato safetensors de aproximadamente 75,1 GB en el repositorio. El modelo combina un estado persistente de entrenamiento en tiempo de prueba (test-time training, TTT) con la recuperacion de frames generados previamente, de modo que la camara puede volver a zonas ya sintetizadas de la escena sin perder coherencia.

El problema que resuelve es la deriva de memoria en generacion de video con control de camara: al recorrer una escena y regresar a un punto anterior, los generadores habituales producen geometria inconsistente. TTT-Scene mantiene una memoria de escena explicita y recupera frames historicos para condicionar las nuevas vistas. Es relevante ahora porque propone un mecanismo de memoria de escena en tiempo de inferencia sobre un backbone de 14.000 millones de parametros, con codigo de inferencia y demo interactiva publicados junto a los pesos.

La informacion disponible es escasa en cuanto a detalles de entrenamiento y evaluacion: la model card no incluye numero de tokens de entrenamiento, composicion del dataset ni resultados de benchmarks. La parte auxiliar del pipeline (VGGT-Omega) tiene terminos no comerciales, lo que condiciona el uso comercial del conjunto aunque los pesos del generador sean Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de 14B con capas adicionales de memoria de escena y estado de test-time training; el tipo concreto de backbone no se detalla |
| Parametros totales | 14B (segun la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuye el checkpoint en safetensors) |
| Idiomas soportados | no disponible (la tarea es generacion de video, no hay datos de idioma) |
| Licencia | Apache-2.0 para los pesos del generador; modelos auxiliares con licencias propias, incluido VGGT-Omega con terminos no comerciales |
| Formato de pesos | safetensors (TTT-Scene-14B.safetensors), SHA-256 00c303c5d5b747d91bf4400353967c5596420dd775e890eeae0785bba4644e34 |

## Arquitectura y entrenamiento

La model card describe un backbone de 14B con capas adicionales de memoria de escena, sobre el que se acopla un estado persistente de test-time training. El mecanismo central combina ese estado TTT con la recuperacion de frames generados para condicionar la sintesis de vistas nuevas, permitiendo que la camara regrese a partes ya generadas de la escena. La demo interactiva depende de VGGT-Omega como modelo auxiliar para la reconstruccion o estimacion de la geometria de la escena.

No se dispone de datos sobre el numero de tokens o clips de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones adicionales mas alla del propio esquema TTT con memoria de escena. Tampoco se documenta si el backbone trabaja en espacio latente de video ni la resolucion de entrenamiento.

## Capacidades

- Generacion de vistas novedosas de una escena a partir de una imagen o un video de referencia.
- Control de camara durante la generacion, con posibilidad de retornar a regiones previamente generadas gracias a la memoria de escena.
- Recuperacion de frames historicos para mantener coherencia geometrica entre vistas.
- Estado persistente de test-time training que se actualiza durante la inferencia.
- Exploracion interactiva mediante demo en vivo (requiere descargar VGGT-Omega).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible ni aplicable a la tarea.
- Modo de razonamiento o generacion de texto: no disponible; el modelo es generativo de video, no un LLM conversacional.

## Casos de uso

- Reconstruccion de recorridos de camara en postproduccion: dado un video de una localizacion, generar vistas adicionales desde angulos no rodados y volver a planos anteriores sin saltos de geometria, apoyandose en la memoria de escena.
- Prototipado de planos para previsualizacion cinematografica: generar variantes de un plano a partir de un frame de referencia con control de movimiento de camara, reduciendo el coste de rodar opciones.
- Creacion de entornos explorables para videojuegos y simuladores: sintetizar vistas de una escena a partir de una imagen inicial y permitir que la camara recorra y retorne zonas, util para validar lay-outs antes de modelar en 3D.
- Realidad aumentada y virtual: generar vistas coherentes de un entorno capturado con video para insertar contenido virtual que debe mantenerse consistente al mover la camara.
- Catalogos inmobiliarios y turisticos: producir recorridos virtuales de una estancia a partir de fotos o video escaso, con capacidad de volver sobre estancias ya mostradas.
- Investigacion en memoria de escena y test-time training: usar el checkpoint y el codigo de inferencia como base reproducible para experimentar con estados TTT persistentes en generacion de video.
- Generacion de datos sinteticos para entrenamiento de modelos de vision: crear secuencias multi-vista con control de camara y coherencia temporal para aumentar datasets de reconstruccion 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint safetensors ocupa 75,1 GB, lo que corresponde a 14B en precision alta (aproximadamente bf16/fp32 segun el reparto de pesos); en bf16 se necesitarian del orden de 30-60 GB de VRAM sumando pesos, activaciones y estado TTT, aunque no hay cifras oficiales publicadas.
- GPU recomendadas: por tamano de checkpoint, GPUs de centro de datos con 80 GB (A100, H100) o configuraciones multi-GPU; no se documentan requisitos oficiales.
- Cabe en GPU de consumo: no de forma directa con el checkpoint publicado en 75,1 GB; no se ofrecen versiones cuantizadas para reducir huella.
- Opciones de despliegue: inferencia mediante el repositorio de GitHub con script de descarga de pesos y assets; la demo interactiva requiere VGGT-Omega. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (orientados a LLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TTT-Scene 14B | 14B | no disponible | Generacion de vistas con memoria de escena | Apache-2.0 (auxiliares con terminos no comerciales) | Pesos en Hugging Face, codigo en GitHub |
| Alternativas de generacion de video con control de camara | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables con datos verificables de parametros, contexto o rendimiento, por lo que no se establece comparativa cuantitativa.

## Limitaciones y advertencias

- La propia model card advierte de que las vistas generadas pueden contener geometria o movimiento incorrectos.
- No hay datos publicados de calidad, benchmarks ni evaluacion cuantitativa de coherencia multi-vista.
- El checkpoint unico de 75,1 GB no incluye versiones cuantizadas, lo que limita el despliegue en hardware de consumo.
- Los modelos auxiliares mantienen sus propias licencias; en particular VGGT-Omega tiene terminos no comerciales, por lo que el pipeline completo no es plenamente comercial aunque los pesos del generador sean Apache-2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 30 de diciembre de 2026, por lo que no existe validacion comunitaria.
- No se documentan sesgos, cobertura de dominios de escena ni comportamiento fuera de las condiciones de los ejemplos oficiales.
- No hay informacion sobre longitud de contexto ni sobre cuantos frames puede mantener el estado de memoria de escena.

## Enlaces

- Hugging Face: https://huggingface.co/inspatio/TTT-Scene
- Project page: https://inspatio.github.io/ttt-scene/
- Paper PDF: https://inspatio.github.io/ttt-scene/assets/TTT-Scene.pdf
- Repositorio de inferencia y ejemplos: https://github.com/inspatio/TTT-Scene
