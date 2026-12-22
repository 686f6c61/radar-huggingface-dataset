# Klarka/SEAR-EVA-CLIP-L

## Resumen

SEAR-EVA-CLIP-L es un adaptador de codificacion de regiones desarrollado por Klarka (Janouskova y colaboradores) dentro del proyecto SEAR-VLM, presentado en el articulo arXiv:2612.35003 (AAAI 2027). A diferencia de un modelo de clasificacion de imagen completa, este modelo codifica una imagen una sola vez y despues agrupa los tokens de parche almacenados en cache sobre una mascara o caja de consulta para obtener un embedding de region que se compara con embeddings de texto. El resultado es un sistema de reconocimiento de regiones de vocabulario abierto (open-vocabulary), capaz de etiquetar cualquier region de una imagen con categorias arbitrarias descritas en lenguaje natural.

El backbone congelado es EVA02-CLIP-L/14 a 336 px (timm/eva02_large_patch14_clip_336.merged2b_s6b_b61k). Lo unico que se entrena es la cabeza de pooling (ultimo bloque de vision, normalizacion final y proyeccion) junto con la escala de logits, lo que da un total de 13,39 millones de parametros aprendidos repartidos en 26 tensores. El repositorio solo contiene esos pesos (0,1 GB), no el modelo base, que se descarga de su fuente original al construir el modelo.

Es relevante porque propone una alternativa eficiente a los enfoques que recodifican cada region por separado: al reutilizar los tokens de parche ya calculados, el coste de evaluar multiples regiones sobre la misma imagen es minimo. El modelo se distribuye con licencia MIT y se entrena sobre el conjunto de anotaciones estructuradas de regiones y texto STRAP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language encoder basado en EVA02-CLIP-L/14 (timm/eva02_large_patch14_clip_336.merged2b_s6b_b61k) con cabeza de pooling entrenada para regiones |
| Parametros totales | 13,39 M de parametros aprendidos (26 tensores) en el adaptador; el backbone congelado no esta incluido en el repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; resolucion de entrada 336 px) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo compara regiones con textos; la model card no detalla idiomas) |
| Licencia | MIT (pesos aprendidos); el modelo base EVA-CLIP de BAAI-Vision mantiene su propia licencia |
| Formato de pesos | safetensors (sear_weights.safetensors) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de EVA02-CLIP-L/14, un transformer de vision con parches de 14 px y resolucion de entrada de 336 px, junto con una torre de texto CLIP. La innovacion de SEAR-VLM esta en el mecanismo de lectura de regiones: la imagen se codifica una vez y los tokens de parche se guardan en cache; para una region dada (mascara booleana o caja delimitadora) se aplica un pooling sobre esos tokens y se proyecta el resultado al espacio compartido con el texto. La similitud entre el embedding de region y los embeddings de texto produce los logits de clasificacion.

Durante el entrenamiento se congelan la mayor parte de la torre de vision y la torre de texto completa, y solo se actualizan la cabeza de pooling (ultimo bloque de vision, normalizacion final y proyeccion) y la escala de logits. El entrenamiento usa las anotaciones estructuradas de region-texto del dataset STRAP con la receta conf/finetune/aaai_s1_qwen_eva02_large_hn.yaml. El checkpoint publicado corresponde al paso 10.730, seleccionado sobre el conjunto de desarrollo. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento de regiones de vocabulario abierto: clasifica cualquier region de una imagen contra un conjunto arbitrario de etiquetas textuales.
- Codificacion de imagen unica con pooling sobre mascaras booleanas (`encode_masks`) o cajas delimitadoras (`encode_boxes`), reutilizando los tokens de parche en cache.
- Clasificacion zero-shot de imagen completa mediante la pipeline estandar zero-shot-image-classification.
- Comparacion region-texto mediante similitud de embeddings (`encode_texts` y `logits`).
- Soporte de multiples regiones por imagen sin recodificar la imagen completa.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, generacion de texto, codigo, matematicas, vision generativa, audio ni modo de pensamiento.

## Casos de uso

- Etiquetado de regiones en imagenes medicas o de satelite: se codifica la imagen una vez y se consultan multiples regiones (lesiones, parcelas, edificios) contra un vocabulario textual definido por el usuario, aprovechando el pooling sobre tokens en cache para reducir el coste frente a recodificar cada recorte.
- Anotacion asistida de datasets: dado un conjunto de cajas propuestas por un detector, el modelo asigna etiquetas de vocabulario abierto a cada caja, acelerando la creacion de anotaciones sin entrenar un clasificador especifico por clase.
- Busqueda visual por region: el usuario selecciona una region y el embedding resultante se compara con textos o con embeddings de regiones de una base de datos para recuperar imagenes o zonas similares.
- Segmentacion guiada por texto: combinando las mascaras propuestas por un segmentador con el pooling del modelo, se puede seleccionar la mascara cuya etiqueta textual tenga mayor similitud, sin reentrenamiento.
- Sistemas de inspeccion industrial: clasificar zonas concretas de una pieza (soldaduras, superficies, componentes) contra un catalogo textual de defectos, con un unico pase de codificacion por imagen.
- Analisis de escenas para robos o conduccion: identificar objetos sobre cajas o mascaras de regiones candidatas y contrastarlos con instrucciones en lenguaje natural, aprovechando la naturaleza open-vocabulary para anadir categorias sin reentrenar.
- Evaluacion comparativa de modelos de regiones: usar el checkpoint como linea base reproducible sobre el benchmark LVIS region-recognition con el script dense_bench del repositorio.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| LVIS v1 val (subconjunto de 5.000 imagenes, 1.203 clases) | Micro top-1 region recognition (mascaras GT, readout region_pool) | 48,53 |

El checkpoint publicado obtiene 48,53, identico al checkpoint de entrenamiento completo bajo las mismas condiciones. La model card indica que el resto de resultados completos se consulten en el articulo. No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.), que ademas no aplican a un modelo de vision.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador ocupa 0,1 GB en disco; el backbone EVA02-CLIP-L/14 a 336 px debe anadirse en memoria, pero la model card no publica cifras de VRAM.
- GPU recomendadas: no disponible. El ejemplo de uso emplea `device="cuda"` sin especificar modelo de GPU.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada; depende del backbone EVA02-CLIP-L/14, no del adaptador.
- Opciones de despliegue: el modelo se carga desde el repositorio de SEAR-VLM con `SEAR.from_pretrained("hf://Klarka/SEAR-EVA-CLIP-L", device="cuda")`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SEAR-EVA-CLIP-L | 13,39 M aprendidos (backbone EVA02-CLIP-L/14 congelado) | 336 px | 48,53 micro top-1 en LVIS region-recognition | MIT (adaptador) | Hugging Face (Klarka/SEAR-EVA-CLIP-L) |
| SFF-CLIP | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible |
| EVA02-CLIP-L/14 (base) | No disponible en la informacion proporcionada | 336 px | No disponible | Licencia de BAAI-Vision (no detallada) | timm/eva02_large_patch14_clip_336.merged2b_s6b_b61k |

La model card menciona que el entrenamiento se realizo para la comparacion con SFF-CLIP, pero no incluye cifras de ese modelo en la informacion disponible. No se dispone de datos suficientes para una comparativa numerica con otras alternativas.

## Limitaciones y advertencias

- El repositorio solo contiene los pesos aprendidos (13,39 M de parametros); el backbone EVA02-CLIP-L/14 se descarga de su fuente original y esta sujeto a su propia licencia, distinta de la MIT del adaptador.
- La carga requiere el repositorio SEAR-VLM y sus dependencias; no es un checkpoint autonomo cargable con transformers sin el codigo del proyecto.
- El modelo esta especializado en reconocimiento de regiones; no genera texto ni realiza tareas de razonamiento o codigo.
- No se documentan sesgos conocidos, tasas de alucinacion ni cobertura linguistica; la model card no detalla idiomas soportados.
- El unico resultado publicado es sobre LVIS v1 val con mascaras de ground truth; el rendimiento con cajas o mascaras ruidosas no se reporta en la informacion disponible.
- El checkpoint corresponde al paso 10.730 seleccionado sobre el conjunto de desarrollo; no se detalla el protocolo completo de seleccion ni posibles riesgos de sobreajuste.
- La licencia MIT cubre los pesos aprendidos; para uso comercial debe verificarse tambien la licencia del backbone EVA-CLIP de BAAI-Vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Klarka/SEAR-EVA-CLIP-L
- Articulo (arXiv): https://arxiv.org/abs/2612.35003
- Codigo: https://github.com/klarajanouskova/SEAR-VLM
- Pagina del proyecto: https://klarajanouskova.github.io/SEAR-VLM/
- Dataset STRAP: https://huggingface.co/datasets/vrg-prague/STRAP
- Modelo base: https://huggingface.co/timm/eva02_large_patch14_clip_336.merged2b_s6b_b61k
- Receta de entrenamiento: https://github.com/klarajanouskova/SEAR-VLM/blob/main/conf/finetune/aaai_s1_qwen_eva02_large_hn.yaml
