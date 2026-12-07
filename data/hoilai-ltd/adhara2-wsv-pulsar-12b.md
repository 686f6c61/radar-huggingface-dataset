# hoilai-ltd/Adhara2-WSV-Pulsar-12B

## Resumen

Adhara2-WSV-Pulsar-12B es un modelo multimodal de percepcion de estado del mundo fisico (world-state perception) desarrollado por Xi'an Hoilai Technology Co., Ltd. (HoiLai / Adhara Lab). Se construye sobre el backbone denso `google/gemma-4-12B`, un transformer multimodal unificado sin encoder separado de 11.960 millones de parametros, 48 capas y una dimension oculta de 3840, que conserva la ventana de contexto nativa de 256K tokens del modelo original. Sobre ese backbone, HoiLai ha entrenado cinco cabezas MLP discriminativas que predicen propiedades fisicas de una escena a partir de pares de recortes de imagen (antes/despues).

El modelo resuelve un problema concreto: dado un par de imagenes de una escena (o una secuencia de video), determinar de forma estructurada si un objeto ha cambiado, de que tipo es, que relacion mantiene con otros objetos, su posicion relativa y sus atributos de contacto y soporte. En lugar de generar texto libre, opera en modo discriminativo sobre las representaciones internas del backbone, deteniendose en las capas tempranas (L4 a L16) donde los autores demuestran que se concentra la informacion espacial y semantica mas util para estas tareas. Es relevante porque ofrece una via de bajo coste (inferencia aproximadamente 3 veces mas rapida en modo discriminativo) para dotar a sistemas roboticos y de vision de un "estado del mundo" estructurado y verificable.

La propuesta encaja en el ambito de los world models aplicados a robotica y agentes fisicos: el modelo combina un backbone multimodal capaz de procesar imagen unica, par de imagenes, multiples imagenes y streams de video con un conjunto de cabezas de clasificacion auditadas con protocolo reproducible. La licencia del backbone es Apache-2.0 y las cabezas, el codigo de runtime y los informes se liberan bajo MIT, lo que facilita su uso comercial y su integracion en pipelines de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal unificado sin encoder (`Gemma4UnifiedForConditionalGeneration`), atencion visual bidireccional |
| Parametros totales | 11.959.730.224 (11,96B, denso) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256K tokens (nativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (backbone); MIT (cabezas WSV, runtime e informes) |
| Formato de pesos | safetensors; cabezas en `.pt` (PyTorch) |
| Dimension oculta | 3840 |
| Numero de capas | 48 |
| Tokens visuales por recorte 224x224 | 256 (bidireccional) |
| Tamano del repo | 24,1 GB |
| Modelo base | google/gemma-4-12B |

## Arquitectura y entrenamiento

El backbone es un transformer denso de 48 capas con dimension oculta 3840 y atencion visual bidireccional, que procesa cada recorte de 224x224 en 256 tokens visuales. Esta densidad de tokens visuales (4 veces la de Qwen3-VL-8B, que usa 64) es la que los autores identifican como causa de la mejora en razonamiento espacial por pares sobre escenas no vistas. El modelo soporta de forma nativa imagen unica, par de imagenes, multiples imagenes y streams de video mediante el token especial de video, con una ventana de contexto de 256K tokens.

Sobre el backbone congelado se han reentrenado cinco cabezas MLP de percepcion de estado del mundo (change, type, relation, rel_pos, attrs) bajo un esquema congelado de splits, semilla (`20261207`) y 20 epocas, con seleccion por macro-F1 de desarrollo de fuentes iguales. La innovacion principal es el hallazgo arquitectonico de que todas las cabezas optimas seleccionan capas tempranas o medias: `attrs` en L4, `type` y `relation` en L8, y `change` y `rel_pos` en L16, lo que permite un modo discriminativo rapido que detiene la inferencia en la capa 16. El entrenamiento se realizo sobre los splits `v3` (3000 train / 1000 val) y `v4` (96 train / 48 val), con evaluacion post-congelacion sobre `v4_holdout` (72 pares, 6 grupos de plantilla, 3 familias de escena) y `v3_regression` (1000 pares de test). No se documenta en la informacion disponible el uso de RLHF o DPO, ni el volumen total de tokens de entrenamiento del backbone.

## Capacidades

- Percepcion discriminativa de estado del mundo: clasificacion de cambio de entidad (4 clases), tipo de entidad (22 clases), relacion por pares (12 clases), posicion relativa (10 clases) y atributos de contacto/soporte.
- Inferencia multimodal unificada: imagen unica, par de imagenes, multiples imagenes (por ejemplo, 4 fotogramas) y stream de video mediante el token de video.
- Generacion de texto condicionada a imagen y video (pipeline image-text-to-text y video-text-to-text).
- Razonamiento espacial por pares sobre escenas no vistas, con verificacion de relaciones y posiciones relativas conjuntas.
- Salida estructurada (structured-output) orientada a grafos de escena (scene-graph) y a interfaces de estado fisico.
- Modo discriminativo rapido con parada temprana en la capa 16 para las cinco cabezas.
- Soporte multilingue limitado a ingles y chino.
- Capacidad de servir como interfaz backbone-agnostica para forecasting condicionado por acciones en robotica.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido (thinking) en la informacion disponible.

## Casos de uso

- Robotica de manipulacion: el modelo puede actuar como interfaz de estado fisico que, a partir de un par de imagenes antes/despues de una accion, devuelve si el objeto ha cambiado, su tipo y sus relaciones de contacto y soporte, alimentando el bucle de control del manipulador.
- Verificacion de tareas en entornos simulados: dado un par de fotogramas, comprobar si una accion provoco el cambio esperado (por ejemplo, si un objeto fue desplazado) usando la cabeza de cambio con 0 falsos positivos de no-cambio en el holdout reportado.
- Grafos de escena para navegacion: extraer relaciones y posiciones relativas entre entidades para construir representaciones estructuradas del entorno que un agente movil pueda consumir.
- Analisis de video para monitorizacion: procesar streams de 8 fotogramas con el token de video para describir movimiento y cambios de estado en escenas fisicas, con un coste de aproximadamente 70 tokens por fotograma y ventana nativa de 256K.
- Anotacion y auditoria de datasets de vision: usar el modo discriminativo rapido (parada en L16) para etiquetar pares de recortes a gran escala con las cinco cabezas, reduciendo el coste de inferencia frente al paso completo por las 48 capas.
- Investigacion en world models: servir como backbone-agnostic interface para experimentos de forecasting condicionado por acciones, comparando el comportamiento de las cabezas sobre distintas representaciones visuales.
- Asistencia en inspeccion industrial: clasificar atributos de contacto y soporte entre componentes para detectar colocaciones incorrectas en lineas de montaje a partir de pares de imagenes.

## Benchmarks y rendimiento

Resultados auditados con protocolo 1:1 frente a la Tabla I del paper, evaluados post-congelacion sobre `v4_holdout` (72 pares) y `v3_regression` (1000 pares):

| Cabeza | Capa y pooling | Qwen3-VL-8B Dev / v4 Holdout | Adhara2-WSV-Pulsar-12B Dev / v4 Holdout | Delta v4 Holdout | v3 Regression (1000 pares) |
|---|---|---|---|---|---|
| Change | L16_mean_all (ep 18) | 99,84% / 100,00% | 99,64% / 100,00% (360) | 0,00% | 99,50% (5839) |
| Type | L8_mean_all (ep 4) | 98,81% / 100,00% | 99,63% / 100,00% (360) | 0,00% | 99,74% (5839) |
| Relation | L8_mean_all (ep 14) | 83,68% / 82,48% | 88,35% / 91,75% (1096) | +9,27% | 95,13% (2690) |
| Rel-Pos | L16_last (ep 18) | 85,74% / 77,64% | 83,01% / 78,55% (470) | +0,91% | 89,21% (2690) |
| Attrs (contact/support) | L4_mean_all (ep 16) | 98,02% / 94,81% | 99,21% / 98,93% (470) | +4,12% | 99,94% (2690) |
| Media macro-F1 de 5 cabezas | — | 93,22% / 90,99% | 93,97% / 93,85% | +2,86% | 96,70% |

Diagnosticos adicionales post-congelacion sobre `v4_holdout`:

| Metrica | Resultado |
|---|---|
| Falsas alarmas de no-cambio | 0 / 318 (0,00%) |
| Desplazamientos no detectados | 0 / 24 (0,00%) |
| Tasa de falsos positivos explicit-none | 29 / 626 (4,63%, frente a 6,87% en Qwen3-VL-8B) |
| Precision conjunta relacion + posicion relativa | 375 / 470 (79,79%, +4,05% frente a 75,74%) |
| Precision condicional en relaciones positivas aceptadas | 416 / 417 (99,76%) |

Verificacion de stream multimodal unificado en 1x RTX 4090 48G, BF16, 22,88 GiB de VRAM pico:

| Modalidad | Tokens | Tiempo |
|---|---|---|
| Imagen unica | 271 | 1,81 s |
| Par de imagenes | 538 | 4,33 s |
| Multi-imagen (4 fotogramas) | 1061 | 4,13 s |
| Stream de video (8 fotogramas) | 601 | 4,08 s (~70 tokens/fotograma) |

No se han publicado resultados de benchmarks generales tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 22,88 GiB de pico medidos en el runtime unificado sobre una RTX 4090 de 48G, coherente con un modelo denso de 11,96B parametros.
- GPU recomendadas: A100 40/80GB, H100 80GB, RTX 4090 48G (verificado), y en general GPUs con al menos 24-32 GB de VRAM para BF16.
- Cabe en GPU de consumo: si, en modelos con 24 GB o mas de VRAM para cuantizaciones de 8 bits o inferiores; en BF16 requiere tarjetas de 32 GB o superiores. No se documentan cuantizaciones oficiales en la informacion disponible.
- Opciones de despliegue: runtime propio `adhara_pulsar_wsv` (instalable via `pip install -e ".[torch]"`), y al ser compatible con `transformers` y `endpoints_compatible`, puede servirse con frameworks estandar que soporten safetensors y arquitecturas Hugging Face. No se confirma soporte explicito de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput medidos: 1,81 s para imagen unica; 4,33 s para par de imagenes; 4,13 s para 4 imagenes; 4,08 s para stream de 8 fotogramas, todos en una RTX 4090 48G en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens visuales por recorte 224x224 | Macro-F1 v4 Holdout (5 cabezas) | Licencia |
|---|---|---|---|---|---|
| Adhara2-WSV-Pulsar-12B | 11,96B denso | 256K | 256 | 93,85% | Apache-2.0 (backbone) + MIT (cabezas) |
| Qwen3-VL-8B (referencia del paper) | 8B | no disponible en la informacion | 64 | 90,99% | no disponible en la informacion |
| google/gemma-4-12B (backbone base) | 11,96B denso | 256K | 256 | no aplica sin cabezas WSV | Apache-2.0 |

La comparativa se limita a los dos modelos documentados en la informacion proporcionada. No se dispone de datos de otros world models multimodales comparables en el mismo protocolo de evaluacion.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; no hay soporte documentado de castellano ni de otras lenguas.
- Ambito restringido: las cabezas WSV estan entrenadas para cinco tareas concretas de percepcion fisica; no son un modelo generalista de razonamiento visual.
- Protocolo de evaluacion acotado: los resultados de holdout se obtienen sobre 72 pares y 3 familias de escena, por lo que la generalizacion a dominios muy distintos (por ejemplo, imagenes medicas o aereas) no esta validada.
- Riesgo de alucinacion: aunque el modo discriminativo reduce la generacion libre, el backbone puede producir descripciones incorrectas en tareas generativas si se usa fuera del modo estructurado.
- Sesgos: no se documentan analisis de sesgo demografico, cultural o geografico en la informacion disponible.
- Dependencia del backbone: el rendimiento esta ligado a la version concreta de `google/gemma-4-12B`; cambios en el backbone invalidan las cabezas entrenadas.
- Licencias: el uso comercial del backbone esta permitido por Apache-2.0, y las cabezas y el runtime por MIT; conviene verificar los terminos de uso aceptable de Gemma-4 que Google pueda imponer adicionalmente.
- Reproducibilidad: los autores publican splits, semilla y predicciones por fila, pero la verificacion requiere descargar los informes y comprobar los SHA-256 de las cabezas.
- Sin cuantizaciones oficiales publicadas ni soporte confirmado en motores de inferencia de terceros, el despliegue en produccion requiere validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hoilai-ltd/Adhara2-WSV-Pulsar-12B
- Backbone base: https://huggingface.co/google/gemma-4-12B
- Framework predecesor Adhara2-WSV: https://huggingface.co/hoilai-ltd/Adhara2-WSV-Horizon-27B-Preview
- Paper de referencia citado en la model card: *Action-Conditioned Forecasting via a Backbone-Agnostic Physical World-State Interface* (no se proporciona URL en la informacion disponible)
- Informes auditados y predicciones: directorio `reports/` del repositorio del modelo
- Sumas de verificacion SHA-256 de las cabezas: `weights/SHA256SUMS.txt` en el repositorio del modelo
