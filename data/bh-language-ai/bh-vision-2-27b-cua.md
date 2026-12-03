# BH-Language-AI/bh-vision-2-27b-cua

## Resumen

BH-Vision-2-27B-CUA es un adaptador LoRA sobre el modelo denso Qwen3.5-27B (27,8B parametros) especializado en grounding de interfaz grafica para computer-use. Desarrollado por BH-Language-AI, el modelo recibe una captura de pantalla y una instruccion en lenguaje natural, y devuelve coordenadas normalizadas (0-1000) del elemento de interfaz sobre el que hay que hacer clic. Es, por tanto, un componente de percepcion para agentes que operan escritorios, no un modelo de proposito general.

El modelo se distribuye como adaptador PEFT (r64 / alpha 128) sobre el base Qwen3.5-27B, con licencia Apache-2.0 tanto para el base como para el adaptador. Soporta bosnio, croata, serbio e ingles, lo que lo orienta a mercados de los Balcanes ademas del uso internacional. El repositorio ocupa 1,3 GB y esta pensado para reproducibilidad de resultados.

Su relevancia actual reside en que el grounding preciso de iconos y elementos no textuales es el cuello de botella de los agentes de computer-use. El modelo reporta un 78,05 % de acierto en el protocolo oficial ScreenSpot-Pro con dos pasadas de zoom, quedando a 2,9 puntos porcentuales del mejor modelo de 8B publicado en el mismo harness.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-27B) + adaptador LoRA (r64, alpha 128) |
| Parametros totales | 27,8B (base) + adaptador LoRA |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en bf16; el adaptador se puede combinar con el base en bf16) |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | apache-2.0 (base y adaptador) |
| Formato de pesos | safetensors (adaptador PEFT), libreria peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alpha 128 sobre Qwen3.5-27B, un transformer denso de 27,8B parametros con capacidad de vision (image-text-to-text). El adaptador se entrena en bf16 con DDP sobre 8 GPUs MI250X en el cluster LUMI-G. Los datos de entrenamiento combinan GroundCUA (408k pares profesionales de escritorio) con un 15 % de pares propios de accesibilidad de Windows. El entrenamiento consistio en 320 pasos de optimizacion con acumulacion 2 (aproximadamente 5.100 muestras), learning rate 1e-6 y resolucion de 2 MP.

La innovacion practica documentada no esta en la arquitectura sino en el procedimiento de inferencia: una segunda pasada de zoom sobre un recorte del 50 % alrededor de la primera prediccion, con reescalado obligatorio del recorte al tamano original mediante BICUBIC. Sin ese reescalado el zoom solo aporta +2,5 pp; con el, +6,3 pp, porque un recorte del 50 % tiene 4 veces menos pixeles y sin reescalar el modelo recibe menos tokens. El modelo no fue entrenado con ScreenSpot-Pro, por lo que no hay contaminacion del conjunto de test.

## Capacidades

- Grounding de elementos de interfaz de escritorio: devuelve coordenadas normalizadas (0-1000) del elemento solicitado en una captura de pantalla.
- Soporte de tool calling mediante la funcion `computer_use` con accion `left_click` y parametro `coordinate`, en formato JSON dentro de etiquetas tool_call.
- Razonamiento visual sobre capturas de pantalla con resolucion nativa de hasta 1e8 pixeles (`max_pixels=1e8`) y `smart_resize` con factor 32.
- Procesamiento de instrucciones en ingles, bosnio, croata y serbio.
- Capacidad de two-pass zoom para refinar la prediccion sobre regiones pequenas.
- Integracion como componente de percepcion en pipelines de agentes de computer-use.

## Casos de uso

- Automatizacion de tareas de escritorio: un agente recibe una instruccion como "abre el panel de ajustes de red" y el modelo localiza el elemento exacto sobre el que hacer clic, devolviendo coordenadas que el orquestador traduce a eventos de raton.
- Testing de interfaces de usuario: dado un conjunto de capturas de una aplicacion en distintas resoluciones e idiomas, el modelo verifica que los elementos esperados son localizables, detectando regresiones de layout en CI.
- Asistentes de accesibilidad: localizacion de controles para usuarios con dificultades motoras, traduciendo instrucciones verbales en coordenadas de clic sobre la pantalla activa.
- RPA (automatizacion robotica de procesos) sobre aplicaciones legacy: el modelo permite sustituir selectores fragiles por grounding visual, mas robusto ante cambios de DOM o de framework.
- Soporte multilingue en los Balcanes: atencion y automatizacion en bosnio, croata y serbio, con instrucciones nativas en esos idiomas sin traduccion intermedia.
- Agentes de computer-use multi-paso: el modelo actua como modulo de percepcion dentro de un bucle de planificacion, donde cada paso requiere localizar un control concreto antes de ejecutar la accion.
- Generacion de datasets de grounding: uso del modelo para anotar automaticamente capturas de escritorio con coordenadas, ampliando corpus de entrenamiento para otros modelos.

## Benchmarks y rendimiento

Resultados medidos con el harness oficial `likaixin2000/ScreenSpot-Pro-GUI-Grounding` (ruta Qwen3-VL), `max_pixels=1e8`, `smart_resize(factor=32)`, decodificacion greedy, prompt de tool call y metrica point-in-bbox inclusiva sin tolerancia, sobre las 1.581 anotaciones completas:

| Modo | Avg | Text (977) | Icon (604) | Fallos de parseo |
|---|---|---|---|---|
| Sin zoom | 71,73 % | 83,0 % | 53,5 % | 0 |
| Con zoom 50 % (2 pasadas, reescalado al original) | 78,05 % | 87,1 % | 63,4 % | 0 |

Comparativa con el mismo harness y valores publicados:

| Modelo | Avg | Text | Icon |
|---|---|---|---|
| Cascade Indeed-UI-32B + KV-Ground-8B | 85,1 | 92,1 | 73,8 |
| Indeed-UI-32B + zoom-in | 82,73 | 90,4 | 70,4 |
| Indeed-UI-8B + zoom-in | 80,96 | 89,9 | 66,6 |
| KV-Ground-8B + zoom | 80,5 | 90,0 | 65,2 |
| Este modelo + zoom 50 % | 78,05 | 87,1 | 63,4 |

La brecha con el mejor modelo de 8B es de 2,9 pp, concentrada casi por completo en los iconos.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen3.5-27B en bf16 requiere aproximadamente 56 GB de VRAM para los pesos; el adaptador anade una cantidad marginal. Con cuantizacion de 8 bits se reduce a unos 28 GB, y a 4 bits a unos 14-16 GB, aunque no se documentan cuantizaciones oficiales del adaptador.
- GPU recomendadas: A100 80 GB o H100 80 GB para bf16 sin offloading; MI250X (usadas en entrenamiento) tambien son compatibles.
- Cabe en GPU de consumo: en bf16 no cabe en ninguna GPU de consumo actual; con cuantizacion de 4 bits podria caber en una RTX 4090 (24 GB) o RTX 3090, a costa de degradar el grounding.
- Opciones de despliegue: transformers con peft (ruta documentada), vLLM con soporte de adaptadores LoRA, TGI si soporta el base y el adaptador. llama.cpp/Ollama requeririan conversion del base a GGUF y no estan documentados para este adaptador.
- Latencia y throughput: no disponibles. El modo de dos pasadas duplica el coste de inferencia respecto a una sola pasada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-Pro (avg) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Vision-2-27B-CUA | 27,8B denso + LoRA | no disponible | 78,05 % (con zoom 50 %) | apache-2.0 | Hugging Face |
| Indeed-UI-8B | 8B | no disponible | 80,96 % (con zoom-in) | no disponible | Hugging Face |
| KV-Ground-8B | 8B | no disponible | 80,5 % (con zoom) | no disponible | Hugging Face |
| Indeed-UI-32B | 32B | no disponible | 82,73 % (con zoom-in) | no disponible | Hugging Face |

El modelo compite en la misma categoria (grounding de GUI para computer-use) pero con mayor numero de parametros y menor rendimiento que alternativas de 8B en el mismo harness, lo que sugiere que el adaptador LoRA no aprovecha del todo la capacidad del base en esta tarea.

## Limitaciones y advertencias

- Los iconos son la principal fuente de error: 63,4 % de acierto frente a 87,1 % en texto.
- Dos etapas de zoom empeoran el resultado (73,86 % sobre 528 muestras): demasiado zoom destruye el contexto.
- Zoom del 35 % en una sola pasada rinde 75,55 % (683 muestras), peor que el 50 %.
- La seleccion de K candidatos con un verificador YES/NO no aporta mejora cuando la prediccion base es buena, porque las puntuaciones se saturan; el oracle@8 es 84,5 % pero el selector no captura esa ganancia.
- El reescalado del recorte al tamano original es obligatorio para obtener la mejora del zoom; omitirlo reduce la ganancia a +2,5 pp.
- El modelo no fue entrenado con ScreenSpot-Pro, lo que descarta contaminacion pero tambien implica que su rendimiento en dominios no representados en GroundCUA o en los pares de accesibilidad de Windows puede ser inferior.
- Cobertura linguistica limitada a bosnio, croata, serbio e ingles; no se documenta soporte de castellano.
- Riesgo de alucinacion de coordenadas cuando el elemento no existe o es ambiguo; el prompt del autor indica que el modelo debe adivinar en caso de duda, lo que puede producir clics erroneos.
- Uso comercial permitido por Apache-2.0, pero conviene verificar la licencia del base Qwen3.5-27B y de los datos de entrenamiento GroundCUA para produccion.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera de ScreenSpot-Pro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-vision-2-27b-cua
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Coleccion BH-Vision: https://huggingface.co/collections/BH-Language-AI/bh-vision
- Cascade medido del sistema: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Repositorio de evaluacion y scorer: https://github.com/gamai-io/cua
- DOI del benchmark: https://doi.org/10.5281/zenodo.24732632
- DOI de evidencia de acciones firmadas: https://doi.org/10.5281/zenodo.24732646
- Harness ScreenSpot-Pro: https://huggingface.co/datasets/likaixin2000/ScreenSpot-Pro-GUI-Grounding
